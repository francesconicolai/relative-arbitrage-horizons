"""
Question 9: Empirical Performance of Clock-Generated SPT Portfolios and Low-Drift Group Selection
CRSP U.S. Common Stocks (1964-2024) + Fama-French 5 Factors + Momentum (fivefactors_daily)

Tests six closed-form, long-only, self-financing SPT portfolios against the cap-weighted
market benchmark of each closed basket:
  1. Add_Herf      : Additive Herfindahl (alpha = 2, Larsson & Ruf 2021)
  2. Add_Tsallis05 : Additive Tsallis diversity (alpha = 0.50, Karatzas & Ruf 2017)
  3. Mult_Div75    : Multiplicative Fernholz diversity-p (p = 0.75)
  4. Mult_Div50    : Multiplicative Fernholz diversity-p (p = 0.50)
  5. Mult_Entropy  : Multiplicative Shannon entropy (alpha = 1, Fernholz 2002)
  6. Mult_EW       : Multiplicative geometric-mean R_d / Equal-weighted (1/d)

Evaluates gross and net-of-cost (5 bps and 25 bps one-way) performance, daily vs. monthly
rebalancing, Sharpe ratio, Information ratio, CAPM / FF3 / FF5+Mom alphas (Newey-West HAC),
relative max drawdown, turnover, historical decades, random multi-year periods, random stock
groups, and strictly out-of-sample ex-ante "low-drift" stock group selectors.
"""

import time
from pathlib import Path
import duckdb
import numpy as np
import pandas as pd

CRSP_DIR = "F:/WRDS/crsp_q_stock"
FF_DIR = "F:/WRDS/ff_all"
OUT_DIR = Path(__file__).resolve().parent / "results"
OUT_DIR.mkdir(parents=True, exist_ok=True)

SEED = 20261225
STRATS = ["MKT", "Add_Herf", "Add_Tsallis05", "Mult_Div75", "Mult_Div50", "Mult_Entropy", "Mult_EW"]


def g_alpha(mu: np.ndarray, alpha: float) -> float:
    pos = mu[mu > 0]
    if abs(alpha - 1.0) < 1e-12:
        return float(-np.sum(pos * np.log(pos)))
    return float((1.0 - np.sum(pos ** alpha)) / (alpha * (alpha - 1.0)))


def g_alpha_ud(d: int, alpha: float) -> float:
    if abs(alpha - 1.0) < 1e-12:
        return float(np.log(d))
    return float((1.0 - d ** (1.0 - alpha)) / (alpha * (alpha - 1.0)))


def nw_ols(y: np.ndarray, X: np.ndarray, lags: int = 5):
    """OLS with Newey-West HAC standard errors. Returns (beta, se, tstat, r2)."""
    y = np.asarray(y, dtype=np.float64)
    X = np.asarray(X, dtype=np.float64)
    n, k = X.shape
    xtx_inv = np.linalg.inv(X.T @ X)
    beta = xtx_inv @ (X.T @ y)
    u = y - X @ beta
    S = (X * u[:, None]).T @ (X * u[:, None])
    for lag in range(1, min(lags, n - 1) + 1):
        w = 1.0 - lag / (lags + 1.0)
        G = (X[lag:] * u[lag:, None]).T @ (X[:-lag] * u[:-lag, None])
        S += w * (G + G.T)
    cov = xtx_inv @ S @ xtx_inv
    se = np.sqrt(np.maximum(np.diag(cov), 1e-30))
    tstat = beta / se
    r2 = 1.0 - np.sum(u ** 2) / np.sum((y - y.mean()) ** 2)
    return beta, se, tstat, float(r2)


def simulate_strategies(
    col_idx: np.ndarray,
    init_me_all: np.ndarray,
    ret_mat: np.ndarray,
    rebal_mask: np.ndarray | None = None,
):
    """
    Simulate all 7 strategies (MKT + 6 SPT strategies) on a closed basket over T days.
    ret_mat: (T, N_all) gross returns 1 + r_{t,i}.
    rebal_mask: optional boolean array of length T (True = rebalance at start of day t).
                If None, rebalances daily.
    Returns dict of strategy -> {ret: (T,), to: (T,), drift_log: float, reb_log: float}
    """
    d = len(col_idx)
    gross = ret_mat[:, col_idx]  # (T, d)
    T = gross.shape[0]
    r_daily = gross - 1.0

    # Market-cap weight path (buy-and-hold closed cohort)
    cum = np.empty((T + 1, d), dtype=np.float64)
    init_me = init_me_all[col_idx]
    cum[0] = init_me
    np.cumprod(gross, axis=0, out=cum[1:])
    cum[1:] *= init_me
    mu = cum / cum.sum(axis=1, keepdims=True)  # (T+1, d)

    # Market daily return
    mkt_ret = np.sum(mu[:-1] * r_daily, axis=1)

    # Compute target weights pi_target[t] at start of day t (from mu[t]) for each strategy
    mu_t = mu[:-1]  # (T, d)
    pos = mu_t > 0
    mu_safe = np.where(pos, mu_t, 1.0)

    # Precompute multiplicative target weights (vectorized across all T days)
    w_div75 = np.where(pos, mu_safe ** 0.75, 0.0)
    w_div75 /= w_div75.sum(axis=1, keepdims=True)

    w_div50 = np.where(pos, np.sqrt(mu_safe), 0.0)
    w_div50 /= w_div50.sum(axis=1, keepdims=True)

    w_ent = np.where(pos, -mu_safe * np.log(mu_safe), 0.0)
    s_ent = w_ent.sum(axis=1, keepdims=True)
    w_ent = np.where(s_ent > 1e-15, w_ent / np.where(s_ent > 1e-15, s_ent, 1.0), mu_t)

    w_ew = np.where(pos, 1.0, 0.0)
    w_ew /= np.maximum(w_ew.sum(axis=1, keepdims=True), 1.0)

    # Additive strategies need running relative wealth V_t (fast 1D loop over T days)
    g2_ud = g_alpha_ud(d, 2.0)
    g05_ud = g_alpha_ud(d, 0.5)
    w_add_herf = np.empty((T, d), dtype=np.float64)
    w_add_ts05 = np.empty((T, d), dtype=np.float64)

    V_h = 1.0
    V_t05 = 1.0
    for t in range(T):
        m = mu_t[t]
        H_m = float(np.sum(m * m))
        # Additive Herfindahl: theta_i = V + (H - m_i) / g2_ud, pi_i = m_i * theta_i / V
        th_h = np.maximum(0.0, V_h + (H_m - m) / g2_ud)
        pi_h = m * th_h
        s_h = pi_h.sum()
        pi_h = pi_h / s_h if s_h > 0 else m
        w_add_herf[t] = pi_h
        # Update relative wealth V_h
        r_p = float(np.dot(pi_h, r_daily[t]))
        r_m = float(mkt_ret[t])
        if 1.0 + r_m > 0:
            V_h *= (1.0 + r_p) / (1.0 + r_m)

        # Additive Tsallis-0.5: grad_i = 2 * m_i^{-0.5}, mean grad = 2 * sum m_j^{0.5}
        p_mask = m > 0
        ms = np.where(p_mask, m, 1.0)
        sq = np.where(p_mask, np.sqrt(ms), 0.0)
        sum_sq = float(sq.sum())
        inv_sq = np.where(p_mask, 1.0 / np.sqrt(ms), 0.0)
        th_05 = np.maximum(0.0, V_t05 + 2.0 * (inv_sq - sum_sq) / g05_ud)
        pi_05 = m * th_05
        s_05 = pi_05.sum()
        pi_05 = pi_05 / s_05 if s_05 > 0 else m
        w_add_ts05[t] = pi_05
        r_p05 = float(np.dot(pi_05, r_daily[t]))
        if 1.0 + r_m > 0:
            V_t05 *= (1.0 + r_p05) / (1.0 + r_m)

    target_map = {
        "MKT": mu_t,
        "Add_Herf": w_add_herf,
        "Add_Tsallis05": w_add_ts05,
        "Mult_Div75": w_div75,
        "Mult_Div50": w_div50,
        "Mult_Entropy": w_ent,
        "Mult_EW": w_ew,
    }

    out = {}
    for name, w_tgt in target_map.items():
        if rebal_mask is None:
            # Daily rebalancing: at start of day t, rebalance from drifted w_{t-1} to w_tgt[t]
            ret_s = np.sum(w_tgt * r_daily, axis=1)
            # Drifted weights after day t return
            w_end = w_tgt * gross
            w_end /= np.maximum(w_end.sum(axis=1, keepdims=True), 1e-15)
            to_s = np.zeros(T, dtype=np.float64)
            if T > 1:
                to_s[1:] = 0.5 * np.sum(np.abs(w_tgt[1:] - w_end[:-1]), axis=1)
        else:
            # Periodic (e.g. monthly) rebalancing
            ret_s = np.empty(T, dtype=np.float64)
            to_s = np.zeros(T, dtype=np.float64)
            w_cur = w_tgt[0].copy()
            for t in range(T):
                if t > 0 and rebal_mask[t]:
                    to_s[t] = 0.5 * float(np.sum(np.abs(w_tgt[t] - w_cur)))
                    w_cur = w_tgt[t].copy()
                r_p = float(np.dot(w_cur, r_daily[t]))
                ret_s[t] = r_p
                w_cur = w_cur * gross[t]
                sw = w_cur.sum()
                if sw > 0:
                    w_cur /= sw
        out[name] = {"ret": ret_s, "to": to_s}

    # Master-formula diversity drift log(G(mu_T)/G(mu_0)) for multiplicative portfolios
    mu0, muT = mu[0], mu[-1]
    def safe_log_ratio(num, den):
        return float(np.log(num / den)) if (num > 0 and den > 0) else float("nan")

    D75_0 = float(np.sum(mu0[mu0 > 0] ** 0.75) ** (1.0 / 0.75))
    D75_T = float(np.sum(muT[muT > 0] ** 0.75) ** (1.0 / 0.75))
    D50_0 = float(np.sum(np.sqrt(mu0[mu0 > 0])) ** 2)
    D50_T = float(np.sum(np.sqrt(muT[muT > 0])) ** 2)
    S_0 = g_alpha(mu0, 1.0)
    S_T = g_alpha(muT, 1.0)
    R_0 = float(np.exp(np.mean(np.log(mu0)))) if np.all(mu0 > 0) else 0.0
    R_T = float(np.exp(np.mean(np.log(muT)))) if np.all(muT > 0) else 0.0

    out["_meta"] = {
        "drift_Div75": safe_log_ratio(D75_T, D75_0),
        "drift_Div50": safe_log_ratio(D50_T, D50_0),
        "drift_Entropy": safe_log_ratio(S_T, S_0),
        "drift_EW": safe_log_ratio(R_T, R_0),
        "H0": float(np.sum(mu0 ** 2)),
        "HT": float(np.sum(muT ** 2)),
    }
    return out


def summarize_daily_series(
    dates: np.ndarray,
    ret_p: np.ndarray,
    ret_m: np.ndarray,
    to_p: np.ndarray,
    ff_df: pd.DataFrame,
    tc_bps: float = 0.0,
) -> dict:
    """Compute standard asset-pricing performance metrics on a daily return series."""
    df = pd.DataFrame({"date": pd.to_datetime(dates), "rp": ret_p, "rm": ret_m, "to": to_p})
    df["rp_net"] = df["rp"] - (tc_bps / 10000.0) * df["to"]
    df = df.merge(ff_df, on="date", how="inner")
    n = len(df)
    ann = 252.0
    yrs = n / ann

    rp = df["rp_net"].values
    rm = df["rm"].values
    rf = df["rf"].values
    act = rp - rm

    # Geometric CAGR and active CAGR
    cagr_p = float(np.exp(np.sum(np.log1p(rp)) / yrs) - 1.0)
    cagr_m = float(np.exp(np.sum(np.log1p(rm)) / yrs) - 1.0)
    act_arith = float(np.mean(act) * ann)
    act_vol = float(np.std(act, ddof=1) * np.sqrt(ann))
    ir = act_arith / act_vol if act_vol > 1e-12 else 0.0

    ex_p = rp - rf
    sharpe = float(np.mean(ex_p) * ann / (np.std(ex_p, ddof=1) * np.sqrt(ann)))
    ex_m = rm - rf
    sharpe_m = float(np.mean(ex_m) * ann / (np.std(ex_m, ddof=1) * np.sqrt(ann)))

    # Relative wealth V_t and relative max drawdown
    log_v = np.cumsum(np.log1p(rp) - np.log1p(rm))
    v_path = np.exp(log_v)
    peak = np.maximum.accumulate(np.concatenate(([1.0], v_path)))[1:]
    rel_mdd = float(np.min(v_path / peak - 1.0))

    # Annualized one-way turnover
    ann_to = float(np.sum(df["to"].values) / yrs)

    # Factor regressions on excess return (rp_net - rf)
    ones = np.ones((n, 1))
    X_capm = np.column_stack([ones, df["mktrf"].values])
    b_capm, _, t_capm, _ = nw_ols(ex_p, X_capm, lags=5)

    X_ff3 = np.column_stack([ones, df["mktrf"].values, df["smb"].values, df["hml"].values])
    b_ff3, _, t_ff3, _ = nw_ols(ex_p, X_ff3, lags=5)

    X_ff6 = np.column_stack([
        ones, df["mktrf"].values, df["smb"].values, df["hml"].values,
        df["rmw"].values, df["cma"].values, df["umd"].values
    ])
    b_ff6, _, t_ff6, _ = nw_ols(ex_p, X_ff6, lags=5)

    # Also active CAPM alpha vs basket's own market (rp - rm on mktrf)
    b_act, _, t_act, _ = nw_ols(act, X_capm, lags=5)

    return {
        "n_days": n,
        "cagr_p": cagr_p * 100.0,
        "cagr_m": cagr_m * 100.0,
        "act_cagr": (cagr_p - cagr_m) * 100.0,
        "act_arith": act_arith * 100.0,
        "act_vol": act_vol * 100.0,
        "sharpe": sharpe,
        "sharpe_m": sharpe_m,
        "ir": ir,
        "rel_mdd": rel_mdd * 100.0,
        "ann_to": ann_to,
        "capm_alpha": float(b_capm[0] * ann * 100.0),
        "capm_t": float(t_capm[0]),
        "capm_beta": float(b_capm[1]),
        "ff3_alpha": float(b_ff3[0] * ann * 100.0),
        "ff3_t": float(t_ff3[0]),
        "ff3_smb": float(b_ff3[2]),
        "ff3_hml": float(b_ff3[3]),
        "ff6_alpha": float(b_ff6[0] * ann * 100.0),
        "ff6_t": float(t_ff6[0]),
        "act_alpha": float(b_act[0] * ann * 100.0),
        "act_alpha_t": float(t_act[0]),
        "term_V": float(v_path[-1]),
    }


def sector_mask(sic: np.ndarray, name: str) -> np.ndarray:
    if name == "Tech":
        return ((sic >= 3570) & (sic <= 3579)) | ((sic >= 3670) & (sic <= 3679)) | ((sic >= 7370) & (sic <= 7379))
    if name == "Financials":
        return (sic >= 6000) & (sic <= 6999)
    if name == "Utilities":
        return (sic >= 4900) & (sic <= 4999)
    return np.zeros_like(sic, dtype=bool)


def main():
    t0 = time.time()
    rng = np.random.default_rng(SEED)
    con = duckdb.connect()
    con.execute("PRAGMA threads=8")

    print("1. Loading Fama-French 5 factors + Momentum (daily) and CRSP year-end cohorts (1962-2023)...", flush=True)
    ff_df = con.execute(f"""
        SELECT date, mktrf, smb, hml, rmw, cma, rf, umd
        FROM read_parquet('{FF_DIR}/fivefactors_daily/*.parquet')
        WHERE date >= DATE '1963-07-01' AND date <= DATE '2024-12-31'
        ORDER BY date
    """).df()
    ff_df["date"] = pd.to_datetime(ff_df["date"])

    ff_mktrf = con.execute(f"""
        SELECT date, mktrf, rf
        FROM read_parquet('{FF_DIR}/factors_daily/*.parquet')
        WHERE date >= DATE '1963-01-01' AND date <= DATE '2024-12-31'
        ORDER BY date
    """).df()
    ff_mktrf["date"] = pd.to_datetime(ff_mktrf["date"])

    cohorts_df = con.execute(f"""
        WITH filtered AS (
            SELECT
                d.permno, d.date, EXTRACT(YEAR FROM d.date)::INT AS yr,
                ABS(d.prc) * d.shrout AS me, n.siccd
            FROM read_parquet('{CRSP_DIR}/dsf/*.parquet') d
            JOIN read_parquet('{CRSP_DIR}/dsenames/*.parquet') n
              ON d.permno = n.permno
             AND d.date >= n.namedt
             AND d.date <= COALESCE(n.nameendt, DATE '2099-12-31')
            WHERE d.date >= DATE '1962-12-01'
              AND d.date <= DATE '2024-12-31'
              AND EXTRACT(MONTH FROM d.date) = 12
              AND n.shrcd IN (10, 11)
              AND n.exchcd IN (1, 2, 3)
              AND d.prc IS NOT NULL AND d.shrout IS NOT NULL AND ABS(d.prc) * d.shrout > 0
        ),
        ranked AS (
            SELECT permno, yr, me, siccd,
                   ROW_NUMBER() OVER (PARTITION BY permno, yr ORDER BY date DESC) AS rn
            FROM filtered
        )
        SELECT permno, yr + 1 AS target_yr, me AS init_me, siccd
        FROM ranked
        WHERE rn = 1 AND yr BETWEEN 1962 AND 2023
    """).df()

    dl_df = con.execute(f"""
        SELECT permno, dlstdt AS date, dlret
        FROM read_parquet('{CRSP_DIR}/dsedelist/*.parquet')
        WHERE dlstdt >= DATE '1963-01-01' AND dlstdt <= DATE '2024-12-31' AND dlret IS NOT NULL
    """).df()
    print(f"   Loaded FF ({len(ff_df):,} days), cohorts ({len(cohorts_df):,}), delistings ({len(dl_df):,}) in {time.time()-t0:.1f}s", flush=True)

    # Storage for chained daily return series (1964-2024)
    # Keys: (universe_label, rebal_freq) -> {dates: [], strat: {ret: [], to: []}}
    chained = {}
    def init_chain(key):
        if key not in chained:
            chained[key] = {"dates": [], "ret": {s: [] for s in STRATS}, "to": {s: [] for s in STRATS}}

    annual_perf_rows = []
    low_drift_annual_rows = []
    rand_group_rows = []

    # Pre-schedule 200 random 30-stock groups across 1964-2024 for Top500 and Small_501_1500
    rand_sched = {}
    for pool in ["Top500", "Small_501_1500"]:
        for draw_id, y in enumerate(rng.integers(1964, 2025, size=200)):
            rand_sched.setdefault(int(y), []).append((pool, draw_id))

    # Keep lagged year stats (beta, idio_vol, cum_ret) per permno for strictly ex-ante Module 5
    lag_stats = {}  # permno -> (beta, idio_vol, cum_ret, n_obs)

    print("2. Running annual chained backtests (1964-2024), random groups, and ex-ante low-drift selectors...", flush=True)
    for start_yr in range(1963, 2025, 10):
        end_yr = min(2024, start_yr + 9)
        sub_df = con.execute(f"""
            SELECT d.permno, d.date, EXTRACT(YEAR FROM d.date)::INT AS yr, d.ret
            FROM read_parquet('{CRSP_DIR}/dsf/*.parquet') d
            WHERE d.date >= DATE '{start_yr}-01-01'
              AND d.date <= DATE '{end_yr}-12-31'
              AND d.ret IS NOT NULL
        """).df()
        dl_sub = dl_df[
            (dl_df["date"] >= pd.Timestamp(f"{start_yr}-01-01"))
            & (dl_df["date"] <= pd.Timestamp(f"{end_yr}-12-31"))
        ]
        if len(dl_sub) > 0:
            sub_df = sub_df.merge(dl_sub, on=["permno", "date"], how="left")
            has_dl = sub_df["dlret"].notna()
            sub_df.loc[has_dl, "ret"] = (1.0 + sub_df.loc[has_dl, "ret"]) * (1.0 + sub_df.loc[has_dl, "dlret"]) - 1.0
            sub_df.drop(columns=["dlret"], inplace=True)

        for yr in range(start_yr, end_yr + 1):
            c_yr = cohorts_df[cohorts_df["target_yr"] == yr].sort_values("init_me", ascending=False).reset_index(drop=True)
            d_yr = sub_df[sub_df["yr"] == yr]
            if len(c_yr) < 150 or len(d_yr) < 100:
                continue
            p_all = c_yr["permno"].values.astype(np.int64)
            m_all = c_yr["init_me"].values.astype(np.float64)
            s_all = c_yr["siccd"].fillna(-1).values.astype(np.int64)

            order = np.argsort(p_all)
            p_sorted = p_all[order]
            dp = d_yr["permno"].values.astype(np.int64)
            pos_p = np.searchsorted(p_sorted, dp)
            valid = (pos_p < len(p_sorted)) & (p_sorted[np.minimum(pos_p, len(p_sorted) - 1)] == dp)
            dp_v = order[pos_p[valid]]
            dt_v = d_yr["date"].values[valid]
            ret_v = d_yr["ret"].values[valid].astype(np.float64)

            uniq_dates, dt_idx = np.unique(dt_v, return_inverse=True)
            T = len(uniq_dates)
            ret_mat = np.ones((T, len(p_all)), dtype=np.float64)
            ret_mat[dt_idx, dp_v] = np.maximum(0.0, 1.0 + ret_v)

            # Monthly rebalance mask (first trading day of each month)
            dt_pd = pd.to_datetime(uniq_dates)
            months = dt_pd.month.values
            rebal_m = np.zeros(T, dtype=bool)
            rebal_m[0] = True
            if T > 1:
                rebal_m[1:] = months[1:] != months[:-1]

            # Evaluate portfolios for yr >= 1964 (so lag_stats from yr-1 is available)
            if yr >= 1964:
                all_idx = np.arange(len(p_all))
                # Module 1: Top-d universes (daily + monthly rebalancing)
                for u_name, idx in [("Top10", all_idx[:10]), ("Top50", all_idx[:50]),
                                    ("Top100", all_idx[:100]), ("Top500", all_idx[:500])]:
                    for freq, rmask in [("daily", None), ("monthly", rebal_m)]:
                        sim = simulate_strategies(idx, m_all, ret_mat, rebal_mask=rmask)
                        key = (u_name, freq)
                        init_chain(key)
                        chained[key]["dates"].append(uniq_dates)
                        for s in STRATS:
                            chained[key]["ret"][s].append(sim[s]["ret"])
                            chained[key]["to"][s].append(sim[s]["to"])
                        if freq == "daily":
                            # Save annual summary for Top500 / Top100 / Top10
                            mkt_cum = float(np.prod(1.0 + sim["MKT"]["ret"]))
                            row = {"yr": yr, "universe": u_name, **sim["_meta"]}
                            for s in STRATS:
                                s_cum = float(np.prod(1.0 + sim[s]["ret"]))
                                row[f"V_{s}"] = s_cum / mkt_cum
                                row[f"to_{s}"] = float(np.sum(sim[s]["to"]))
                            annual_perf_rows.append(row)

                # Module 5: Ex-ante Low-Drift Stock Group Selectors (d = 30 fixed, strictly out-of-sample)
                top500_idx = all_idx[:min(500, len(all_idx))]
                betas = np.array([lag_stats.get(int(p_all[i]), (np.nan, np.nan, np.nan, 0))[0] for i in top500_idx])
                idios = np.array([lag_stats.get(int(p_all[i]), (np.nan, np.nan, np.nan, 0))[1] for i in top500_idx])
                crets = np.array([lag_stats.get(int(p_all[i]), (np.nan, np.nan, np.nan, 0))[2] for i in top500_idx])
                nobs = np.array([lag_stats.get(int(p_all[i]), (np.nan, np.nan, np.nan, 0))[3] for i in top500_idx])
                ok = np.isfinite(betas) & np.isfinite(idios) & (nobs >= 180)

                groups_30 = [
                    ("Grp_Top30", all_idx[:30]),
                    ("Grp_EqualSizeBand30", all_idx[100:130]),
                ]
                for sec in ["Tech", "Financials", "Utilities"]:
                    sm = np.where(sector_mask(s_all, sec))[0]
                    if len(sm) >= 30:
                        groups_30.append((f"Grp_Sec_{sec}30", sm[:30]))

                # Beta-matched high-idiosyncratic-vol group (beta in [0.85, 1.15], top 30 idio_vol)
                bm_mask = ok & (betas >= 0.85) & (betas <= 1.15)
                if bm_mask.sum() >= 30:
                    cand = top500_idx[bm_mask]
                    cand_idio = idios[bm_mask]
                    pick = cand[np.argsort(cand_idio)[-30:]]
                    groups_30.append(("Grp_BetaMatched_HighIdio30", pick))

                # Beta-matched + middle-60% lagged return (low momentum dispersion) + top 30 idio_vol
                if bm_mask.sum() >= 50:
                    q20, q80 = np.percentile(crets[ok], [20, 80])
                    lm_mask = bm_mask & (crets >= q20) & (crets <= q80)
                    if lm_mask.sum() >= 30:
                        cand2 = top500_idx[lm_mask]
                        cand2_idio = idios[lm_mask]
                        pick2 = cand2[np.argsort(cand2_idio)[-30:]]
                        groups_30.append(("Grp_LowDrift_BetaMom30", pick2))

                # Also a high-beta-dispersion (high systematic drift!) control group: 15 lowest beta + 15 highest beta
                if ok.sum() >= 60:
                    cand_all = top500_idx[ok]
                    ord_b = np.argsort(betas[ok])
                    pick_hi_disp = np.concatenate([cand_all[ord_b[:15]], cand_all[ord_b[-15:]]])
                    groups_30.append(("Grp_HighBetaDisp30", pick_hi_disp))

                for gname, gidx in groups_30:
                    sim = simulate_strategies(gidx, m_all, ret_mat, rebal_mask=None)
                    key = (gname, "daily")
                    init_chain(key)
                    chained[key]["dates"].append(uniq_dates)
                    for s in STRATS:
                        chained[key]["ret"][s].append(sim[s]["ret"])
                        chained[key]["to"][s].append(sim[s]["to"])

                    # Also monthly rebalanced chain for the low-drift groups
                    sim_m = simulate_strategies(gidx, m_all, ret_mat, rebal_mask=rebal_m)
                    key_m = (gname, "monthly")
                    init_chain(key_m)
                    chained[key_m]["dates"].append(uniq_dates)
                    for s in STRATS:
                        chained[key_m]["ret"][s].append(sim_m[s]["ret"])
                        chained[key_m]["to"][s].append(sim_m[s]["to"])

                    mkt_cum = float(np.prod(1.0 + sim["MKT"]["ret"]))
                    row = {"yr": yr, "group": gname, **sim["_meta"]}
                    for s in ["Mult_Div50", "Mult_Entropy", "Mult_EW", "Add_Herf"]:
                        v_s = float(np.prod(1.0 + sim[s]["ret"])) / mkt_cum
                        row[f"V_{s}"] = v_s
                        row[f"logV_{s}"] = float(np.log(v_s))
                    row["reb_Div50"] = row["logV_Mult_Div50"] - row["drift_Div50"]
                    row["reb_Entropy"] = row["logV_Mult_Entropy"] - row["drift_Entropy"]
                    row["reb_EW"] = row["logV_Mult_EW"] - row["drift_EW"]
                    low_drift_annual_rows.append(row)

                # Module 4: Random 30-stock groups scheduled in this year
                for pool, draw_id in rand_sched.get(yr, []):
                    pool_idx = all_idx[:min(500, len(all_idx))] if pool == "Top500" else all_idx[500:min(1500, len(all_idx))]
                    if len(pool_idx) < 30:
                        continue
                    chosen = rng.choice(pool_idx, size=30, replace=False)
                    sim = simulate_strategies(chosen, m_all, ret_mat, rebal_mask=None)
                    mkt_cum = float(np.prod(1.0 + sim["MKT"]["ret"]))
                    r_row = {"yr": yr, "pool": pool, "draw_id": draw_id, **sim["_meta"]}
                    for s in STRATS:
                        if s == "MKT":
                            continue
                        r_p = sim[s]["ret"]
                        r_m = sim["MKT"]["ret"]
                        act = r_p - r_m
                        r_row[f"V_{s}"] = float(np.prod(1.0 + r_p)) / mkt_cum
                        r_row[f"act_{s}"] = float(np.mean(act) * 252.0 * 100.0)
                        sd = float(np.std(act, ddof=1) * np.sqrt(252.0))
                        r_row[f"ir_{s}"] = float(np.mean(act) * 252.0 / sd) if sd > 1e-12 else 0.0
                    rand_group_rows.append(r_row)

            # Update lag_stats using current year yr returns (for use in year yr + 1)
            ff_y = ff_mktrf[(ff_mktrf["date"] >= pd.Timestamp(f"{yr}-01-01")) & (ff_mktrf["date"] <= pd.Timestamp(f"{yr}-12-31"))]
            # Align ff_y to uniq_dates
            ff_map = pd.DataFrame({"date": dt_pd}).merge(ff_y, on="date", how="left")
            mktrf_v = ff_map["mktrf"].fillna(0.0).values
            rf_v = ff_map["rf"].fillna(0.0).values
            # Vectorized CAPM beta and idiosyncratic vol for Top 500 stocks in year yr
            top_n = min(500, len(p_all))
            R_top = ret_mat[:, :top_n] - 1.0 - rf_v[:, None]  # (T, top_n)
            xm = mktrf_v - mktrf_v.mean()
            var_m = float(np.dot(xm, xm))
            lag_stats = {}
            if var_m > 1e-10 and T >= 180:
                ym = R_top - R_top.mean(axis=0, keepdims=True)
                betas_y = (xm @ ym) / var_m
                resid = ym - np.outer(xm, betas_y)
                idio_y = np.std(resid, axis=0, ddof=1) * np.sqrt(252.0)
                cum_r_y = np.prod(ret_mat[:, :top_n], axis=0) - 1.0
                # Count non-zero return days as proxy for active trading days
                n_act = np.sum(np.abs(ret_mat[:, :top_n] - 1.0) > 1e-12, axis=0)
                for j in range(top_n):
                    lag_stats[int(p_all[j])] = (float(betas_y[j]), float(idio_y[j]), float(cum_r_y[j]), int(n_act[j]))

        print(f"   Completed {start_yr}-{end_yr} ({time.time()-t0:.1f}s)", flush=True)

    # =========================================================================
    # SUMMARIZE CHAINED 1964-2024 PORTFOLIOS (Full sample + Decades + Net of TC)
    # =========================================================================
    print("3. Computing CAPM / FF3 / FF6 alphas, Sharpe, IR, turnover, and net-of-cost metrics...", flush=True)
    summary_rows = []
    decade_rows = []
    decades = [(1964, 1972), (1973, 1982), (1983, 1992), (1993, 2002), (2003, 2012), (2013, 2024)]

    for (u_name, freq), data in chained.items():
        dates_all = np.concatenate(data["dates"])
        rm_all = np.concatenate(data["ret"]["MKT"])
        for s in STRATS:
            rp_all = np.concatenate(data["ret"][s])
            to_all = np.concatenate(data["to"][s])
            for tc in ([0.0, 5.0, 25.0] if (u_name in ("Top500", "Top100", "Grp_BetaMatched_HighIdio30", "Grp_LowDrift_BetaMom30")) else [0.0, 5.0]):
                st = summarize_daily_series(dates_all, rp_all, rm_all, to_all, ff_df, tc_bps=tc)
                st["universe"] = u_name
                st["freq"] = freq
                st["strategy"] = s
                st["tc_bps"] = tc
                summary_rows.append(st)

            # Decades for Top500 daily
            if u_name == "Top500" and freq == "daily":
                dt_y = pd.to_datetime(dates_all).year.values
                for y0, y1 in decades:
                    m = (dt_y >= y0) & (dt_y <= y1)
                    st_d = summarize_daily_series(dates_all[m], rp_all[m], rm_all[m], to_all[m], ff_df, tc_bps=0.0)
                    st_d["decade"] = f"{y0}-{y1}"
                    st_d["strategy"] = s
                    decade_rows.append(st_d)

    # Save daily cumulative relative wealth of Top500 (daily & monthly) and Low-Drift groups for figures
    top500_d = chained[("Top500", "daily")]
    dt_500 = pd.to_datetime(np.concatenate(top500_d["dates"]))
    rm_500 = np.concatenate(top500_d["ret"]["MKT"])
    rel_wealth_df = pd.DataFrame({"date": dt_500})
    for s in STRATS:
        rp_500 = np.concatenate(top500_d["ret"][s])
        rel_wealth_df[f"V_{s}"] = np.exp(np.cumsum(np.log1p(rp_500) - np.log1p(rm_500)))
    # Resample to month-end so CSV is compact (~730 rows)
    rel_wealth_df.set_index("date").resample("ME").last().reset_index().to_csv(OUT_DIR / "top500_rel_wealth_monthly.csv", index=False)

    # Save CSVs
    sum_df = pd.DataFrame(summary_rows)
    dec_df = pd.DataFrame(decade_rows)
    ann_df = pd.DataFrame(annual_perf_rows)
    ld_df = pd.DataFrame(low_drift_annual_rows)
    rg_df = pd.DataFrame(rand_group_rows)

    sum_df.to_csv(OUT_DIR / "portfolio_summary.csv", index=False)
    dec_df.to_csv(OUT_DIR / "top500_decades.csv", index=False)
    ann_df.to_csv(OUT_DIR / "annual_perf.csv", index=False)
    ld_df.to_csv(OUT_DIR / "low_drift_annual.csv", index=False)
    rg_df.to_csv(OUT_DIR / "random_groups_perf.csv", index=False)

    # =========================================================================
    # MODULE 3: Random Multi-Year Periods (L = 1, 3, 5, 10 yrs, B = 200, Top 500)
    # =========================================================================
    print("4. Running Module 3: Random multi-year periods (Top 500, L = 1, 3, 5, 10 yrs, B = 200)...", flush=True)
    month_cohorts_df = con.execute(f"""
        WITH filtered AS (
            SELECT d.permno, d.date, DATE_TRUNC('month', d.date) AS ym, ABS(d.prc) * d.shrout AS me
            FROM read_parquet('{CRSP_DIR}/dsf/*.parquet') d
            JOIN read_parquet('{CRSP_DIR}/dsenames/*.parquet') n
              ON d.permno = n.permno AND d.date >= n.namedt AND d.date <= COALESCE(n.nameendt, DATE '2099-12-31')
            WHERE d.date >= DATE '1963-12-01' AND d.date <= DATE '2024-12-31'
              AND n.shrcd IN (10, 11) AND n.exchcd IN (1, 2, 3)
              AND d.prc IS NOT NULL AND d.shrout IS NOT NULL AND ABS(d.prc) * d.shrout > 0
        ),
        last_day AS (
            SELECT permno, ym, me, ROW_NUMBER() OVER (PARTITION BY permno, ym ORDER BY date DESC) AS rn
            FROM filtered
        ),
        ranked AS (
            SELECT permno, ym, me, ROW_NUMBER() OVER (PARTITION BY ym ORDER BY me DESC) AS mrank
            FROM last_day WHERE rn = 1
        )
        SELECT permno, ym, me AS init_me, mrank FROM ranked WHERE mrank <= 500
    """).df()
    top500_permnos = sorted(month_cohorts_df["permno"].unique().tolist())
    con.register("t500_p", pd.DataFrame({"permno": top500_permnos}))
    t500_daily = con.execute(f"""
        SELECT d.permno, d.date, d.ret
        FROM read_parquet('{CRSP_DIR}/dsf/*.parquet') d
        JOIN t500_p p ON d.permno = p.permno
        WHERE d.date >= DATE '1964-01-01' AND d.date <= DATE '2024-12-31' AND d.ret IS NOT NULL
        ORDER BY d.date
    """).df()
    t500_daily = t500_daily.merge(dl_df, on=["permno", "date"], how="left")
    has_dl = t500_daily["dlret"].notna()
    t500_daily.loc[has_dl, "ret"] = (1.0 + t500_daily.loc[has_dl, "ret"]) * (1.0 + t500_daily.loc[has_dl, "dlret"]) - 1.0
    t500_daily.drop(columns=["dlret"], inplace=True)

    all_dates = t500_daily["date"].values
    mc_by_ym = {ym: grp.sort_values("mrank") for ym, grp in month_cohorts_df.groupby("ym")}
    avail_yms = sorted(mc_by_ym.keys())

    rp_rows = []
    for L_yrs in [1, 3, 5, 10]:
        max_ym = pd.Timestamp(f"{2024 - L_yrs}-12-01")
        valid_yms = [ym for ym in avail_yms if pd.Timestamp(ym) <= max_ym]
        sampled_yms = rng.choice(valid_yms, size=200, replace=True)
        for draw_id, ym in enumerate(sampled_yms):
            ym_ts = pd.Timestamp(ym)
            w_start = (ym_ts + pd.offsets.MonthBegin(1)).to_datetime64()
            w_end = (ym_ts + pd.offsets.MonthEnd(1) + pd.DateOffset(years=L_yrs)).to_datetime64()
            i0 = int(np.searchsorted(all_dates, w_start, side="left"))
            i1 = int(np.searchsorted(all_dates, w_end, side="right"))
            if i1 - i0 < 200:
                continue
            c_sub = mc_by_ym[ym]
            p_all = c_sub["permno"].values.astype(np.int64)
            m_all = c_sub["init_me"].values.astype(np.float64)
            order = np.argsort(p_all)
            p_sorted = p_all[order]
            dp = t500_daily["permno"].values[i0:i1].astype(np.int64)
            pos_p = np.searchsorted(p_sorted, dp)
            valid = (pos_p < len(p_sorted)) & (p_sorted[np.minimum(pos_p, len(p_sorted) - 1)] == dp)
            dp_v = order[pos_p[valid]]
            dt_v = all_dates[i0:i1][valid]
            ret_v = t500_daily["ret"].values[i0:i1][valid].astype(np.float64)
            udts, dt_idx = np.unique(dt_v, return_inverse=True)
            ret_mat = np.ones((len(udts), len(p_all)), dtype=np.float64)
            ret_mat[dt_idx, dp_v] = np.maximum(0.0, 1.0 + ret_v)

            sim = simulate_strategies(np.arange(len(p_all)), m_all, ret_mat, rebal_mask=None)
            rm = sim["MKT"]["ret"]
            mkt_cum = float(np.prod(1.0 + rm))
            row = {"L_yrs": L_yrs, "start_ym": str(ym_ts.date()), "draw_id": draw_id, **sim["_meta"]}
            for s in ["Add_Herf", "Mult_Div75", "Mult_Div50", "Mult_Entropy", "Mult_EW"]:
                rp = sim[s]["ret"]
                v_s = float(np.prod(1.0 + rp)) / mkt_cum
                act = rp - rm
                sd = float(np.std(act, ddof=1) * np.sqrt(252.0))
                row[f"V_{s}"] = v_s
                row[f"act_{s}"] = float(np.mean(act) * 252.0 * 100.0)
                row[f"ir_{s}"] = float(np.mean(act) * 252.0 / sd) if sd > 1e-12 else 0.0
            rp_rows.append(row)
        print(f"   Finished random {L_yrs}-year windows ({time.time()-t0:.1f}s)", flush=True)

    rper_df = pd.DataFrame(rp_rows)
    rper_df.to_csv(OUT_DIR / "random_periods_perf.csv", index=False)

    # =========================================================================
    # PRINT HEADLINE TABLES
    # =========================================================================
    print("\n" + "=" * 105)
    print("TABLE 1: TOP 500 CHAINED PORTFOLIOS (1964-2024, Daily Rebalancing, Gross & Net of 5 bps / 25 bps)")
    print("=" * 105)
    t1 = sum_df[(sum_df["universe"] == "Top500") & (sum_df["freq"] == "daily") & (sum_df["tc_bps"] == 0.0)]
    for _, r in t1.iterrows():
        print(
            f"{r['strategy']:14s} | CAGR:{r['cagr_p']:5.2f}% Act:{r['act_cagr']:+5.2f}% | "
            f"SR:{r['sharpe']:.2f} IR:{r['ir']:+.2f} | "
            f"CAPM a:{r['capm_alpha']:+5.2f}%({r['capm_t']:+.2f}) FF3 a:{r['ff3_alpha']:+5.2f}%({r['ff3_t']:+.2f}) "
            f"FF6 a:{r['ff6_alpha']:+5.2f}%({r['ff6_t']:+.2f}) | TO:{r['ann_to']:4.2f}x MDD:{r['rel_mdd']:6.1f}%"
        )

    print("\n--- Top 500 Monthly Rebalancing (Gross vs 25 bps TC) ---")
    t1m = sum_df[(sum_df["universe"] == "Top500") & (sum_df["freq"] == "monthly") & (sum_df["tc_bps"].isin([0.0, 25.0]))]
    for _, r in t1m.iterrows():
        if r["strategy"] in ["MKT", "Mult_Div75", "Mult_Div50", "Mult_Entropy", "Mult_EW"]:
            print(
                f"{r['strategy']:14s} (tc={r['tc_bps']:2.0f}bp) | CAGR:{r['cagr_p']:5.2f}% Act:{r['act_cagr']:+5.2f}% | "
                f"SR:{r['sharpe']:.2f} IR:{r['ir']:+.2f} | FF3 a:{r['ff3_alpha']:+5.2f}%({r['ff3_t']:+.2f}) | TO:{r['ann_to']:4.2f}x"
            )

    print("\n" + "=" * 105)
    print("TABLE 2: EX-ANTE LOW-DRIFT STOCK GROUP SELECTORS (d = 30, 1964-2024, Mult_Div50 & Mult_EW vs Group MKT)")
    print("=" * 105)
    for gname in ["Grp_Top30", "Grp_EqualSizeBand30", "Grp_Sec_Tech30", "Grp_Sec_Financials30",
                  "Grp_Sec_Utilities30", "Grp_BetaMatched_HighIdio30", "Grp_LowDrift_BetaMom30", "Grp_HighBetaDisp30"]:
        sub_g = sum_df[(sum_df["universe"] == gname) & (sum_df["freq"] == "daily") & (sum_df["tc_bps"] == 0.0)]
        ld_g = ld_df[ld_df["group"] == gname]
        if len(sub_g) == 0:
            continue
        r50 = sub_g[sub_g["strategy"] == "Mult_Div50"].iloc[0]
        rew = sub_g[sub_g["strategy"] == "Mult_EW"].iloc[0]
        win50 = float(np.mean(ld_g["V_Mult_Div50"] > 1.0)) * 100.0
        winew = float(np.mean(ld_g["V_Mult_EW"] > 1.0)) * 100.0
        drift50 = float(ld_g["drift_Div50"].mean() * 100.0)
        reb50 = float(ld_g["reb_Div50"].mean() * 100.0)
        print(
            f"{gname:27s} | Div50 Act:{r50['act_cagr']:+5.2f}% IR:{r50['ir']:+.2f} Win:{win50:4.1f}% "
            f"(drift:{drift50:+5.2f}% reb:{reb50:+5.2f}%) | "
            f"EW Act:{rew['act_cagr']:+5.2f}% IR:{rew['ir']:+.2f} Win:{winew:4.1f}% SR:{rew['sharpe']:.2f} FF3a:{rew['ff3_alpha']:+5.2f}%({rew['ff3_t']:+.2f})"
        )

    print("\n" + "=" * 105)
    print("TABLE 3: RANDOM MULTI-YEAR PERIODS (Top 500, B=200) - Outperformance P(V > 1) and Median Active Return")
    print("=" * 105)
    for L_yrs in [1, 3, 5, 10]:
        sub_p = rper_df[rper_df["L_yrs"] == L_yrs]
        parts = []
        for s in ["Add_Herf", "Mult_Div75", "Mult_Div50", "Mult_Entropy", "Mult_EW"]:
            win = float(np.mean(sub_p[f"V_{s}"] > 1.0)) * 100.0
            med = float(np.median(sub_p[f"act_{s}"]))
            parts.append(f"{s}:{win:4.1f}%({med:+4.2f}%)")
        print(f"L={L_yrs:2d}y | " + "  ".join(parts))

    print("\n" + "=" * 105)
    print("TABLE 4: RANDOM 30-STOCK GROUPS (M=200 each) - Outperformance P(V > 1) and Median Active Return")
    print("=" * 105)
    for pool in ["Top500", "Small_501_1500"]:
        sub_r = rg_df[rg_df["pool"] == pool]
        parts = []
        for s in ["Add_Herf", "Mult_Div75", "Mult_Div50", "Mult_Entropy", "Mult_EW"]:
            win = float(np.mean(sub_r[f"V_{s}"] > 1.0)) * 100.0
            med = float(np.median(sub_r[f"act_{s}"]))
            parts.append(f"{s}:{win:4.1f}%({med:+4.2f}%)")
        print(f"{pool:14s} | " + "  ".join(parts))

    print(f"\nQuestion 9 backtests finished in {time.time()-t0:.1f}s.")


if __name__ == "__main__":
    main()
