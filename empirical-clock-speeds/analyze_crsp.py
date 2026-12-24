"""
Question 8: Empirical Volatility-Clock Speeds in U.S. Equities (CRSP, 1963-2024)

Measures scale-free relative-arbitrage clock speeds across the power (Tsallis)
family A_t^(alpha) (alpha in {0, 0.25, 0.50, 0.75, 1.00, 1.25, 1.50, 2.00, 3.00})
and the geometric-mean clock R_d on closed self-financing daily equity baskets
from the local WRDS CRSP mirror (NYSE/AMEX/NASDAQ common stocks, shrcd in {10, 11},
exchcd in {1, 2, 3}, 1963-2024).

Modules:
  1. Top-d market-cap universes (d = 3, 5, 10, 25, 50, 100, 250, 500, All), 1963-2024
  2. Decade / regime subperiods (1963-1972 through 2013-2024) and annual time series
  3. Random periods (B = 400 random multi-year windows of length L in {1, 3, 5, 10} yrs)
  4. Random stock groups (M = 200 random baskets across size d in {3, 10, 30, 50, 100}
     under three sampling designs: All CRSP, Top 500, and Ranks 501-1500)
  5. Fixed-d size tiers (d = 50) and major SIC industry sectors (d = 30)
  6. Homogeneous-market benchmark decomposition separating dimension scaling from
     empirical Pareto skewness and small-cap excess volatility

Outputs small summary CSVs (no raw CRSP data) into empirical-clock-speeds/results/.
"""

import os
import time
from pathlib import Path
import duckdb
import numpy as np
import pandas as pd

CRSP_DIR = "F:/WRDS/crsp_q_stock"
OUT_DIR = Path(__file__).resolve().parent / "results"
OUT_DIR.mkdir(parents=True, exist_ok=True)

ALPHAS = [0.0, 0.25, 0.50, 0.75, 1.00, 1.25, 1.50, 2.00, 3.00]
POS_ALPHAS = [a for a in ALPHAS if a > 0.0]
SEED = 20261224


def g_alpha_vec(mu: np.ndarray, alpha: float) -> np.ndarray:
    """Tsallis diversity generator G_alpha(mu) evaluated row-wise on (T, d)."""
    if alpha == 0.0:
        return np.full(mu.shape[0], np.inf)
    if abs(alpha - 1.0) < 1e-12:
        with np.errstate(divide="ignore", invalid="ignore"):
            term = np.where(mu > 0, -mu * np.log(np.where(mu > 0, mu, 1.0)), 0.0)
        return np.sum(term, axis=1)
    return (1.0 - np.sum(np.where(mu > 0, mu ** alpha, 0.0), axis=1)) / (alpha * (alpha - 1.0))


def g_alpha_ud(d: int, alpha: float) -> float:
    """Worst-case static horizon G_alpha(u_d) at equal weights u_d = (1/d, ..., 1/d)."""
    if alpha == 0.0:
        return float("inf")
    if abs(alpha - 1.0) < 1e-12:
        return float(np.log(d))
    return float((1.0 - d ** (1.0 - alpha)) / (alpha * (alpha - 1.0)))


def q2_sharp_bound_half(d: int) -> float:
    """Question 2 upper bound B_d / 2 in normalized alpha = 2 clock units."""
    if d < 3:
        return 0.0
    b_d = np.sqrt(1.0 - 2.0 / d) / np.arccos(-1.0 / (d - 1.0))
    return 0.5 * float(b_d)


def newey_west_se(x: np.ndarray, lags: int = 3) -> float:
    """Newey-West HAC standard error of the sample mean."""
    x = np.asarray(x, dtype=np.float64)
    x = x[np.isfinite(x)]
    n = len(x)
    if n < 2:
        return float("nan")
    xc = x - x.mean()
    gamma0 = np.dot(xc, xc) / n
    var = gamma0
    for k in range(1, min(lags, n - 1) + 1):
        w = 1.0 - k / (lags + 1.0)
        gammak = np.dot(xc[k:], xc[:-k]) / n
        var += 2.0 * w * gammak
    return float(np.sqrt(max(var, 0.0) / n))


def compute_basket_clocks(
    col_idx: np.ndarray,
    init_me_all: np.ndarray,
    ret_mat: np.ndarray,
    years_elapsed: float = 1.0,
    compute_bregman: bool = True,
) -> dict | None:
    """
    Evolve closed self-financing market-cap weights M_{i,t} = M_{i,t-1} * (1 + r_{i,t})
    and compute:
      - A_alpha: quadratic-variation clock sum 0.5 * mu_{t-1}^{alpha-2} * (dmu)^2
      - Gam_alpha: exact discrete Bregman/Tsallis compensator (optional)
      - G0_alpha, GT_alpha: start and end diversity G_alpha(mu_0), G_alpha(mu_T)
      - V_alpha: terminal relative wealth of static additive G_alpha portfolio
      - R_tot, init_R: geometric-mean clock and initial R_d(mu_0)
      - H0: initial Herfindahl concentration sum(mu_0^2)
      - ew_var, cw_var: annualized equal- and cap-weighted idiosyncratic return variance
    """
    d = len(col_idx)
    if d < 2:
        return None
    gross = ret_mat[:, col_idx]
    init_me = init_me_all[col_idx]
    if init_me.sum() <= 0:
        return None

    n_days = gross.shape[0]
    cum = np.empty((n_days + 1, d), dtype=np.float64)
    cum[0] = init_me
    np.cumprod(gross, axis=0, out=cum[1:])
    cum[1:] *= init_me
    totals = cum.sum(axis=1, keepdims=True)
    mu = cum / totals

    mu_prev = mu[:-1]
    mu_next = mu[1:]
    dmu = mu_next - mu_prev
    dmu2 = dmu * dmu
    pos = mu_prev > 0
    mu_safe = np.where(pos, mu_prev, 1.0)

    # Return dispersion metrics (annualized)
    r_daily = gross - 1.0
    r_mkt = np.sum(mu_prev * r_daily, axis=1, keepdims=True)
    rel_sq = (r_daily - r_mkt) ** 2
    cw_var = float(np.sum(mu_prev * rel_sq)) / years_elapsed
    ew_var = float(np.mean(np.sum(rel_sq, axis=0))) / years_elapsed

    out = {
        "d": d,
        "n_days": n_days,
        "years": years_elapsed,
        "H0": float(np.sum(mu[0] ** 2)),
        "cw_var": cw_var,
        "ew_var": ew_var,
    }

    for a in ALPHAS:
        w = np.where(pos, mu_safe ** (a - 2.0), 0.0)
        out[f"A_{a}"] = 0.5 * float(np.sum(w * dmu2))
        if a > 0.0:
            if compute_bregman:
                G_path = g_alpha_vec(mu, a)
                g0 = float(G_path[0])
                gT = float(G_path[-1])
                if abs(a - 1.0) < 1e-12:
                    grad_prev = np.where(pos, -np.log(mu_safe) - 1.0, 0.0)
                else:
                    grad_prev = np.where(pos, -(mu_safe ** (a - 1.0)) / (a - 1.0), 0.0)
                gam_inc = G_path[:-1] - G_path[1:] + np.sum(grad_prev * dmu, axis=1)
                gam_tot = float(np.sum(np.maximum(0.0, gam_inc)))
            else:
                g0 = float(g_alpha_vec(mu[:1], a)[0])
                gT = float(g_alpha_vec(mu[-1:], a)[0])
                gam_tot = out[f"A_{a}"]
            out[f"G0_{a}"] = g0
            out[f"GT_{a}"] = gT
            out[f"Gam_{a}"] = gam_tot
            gud = g_alpha_ud(d, a)
            out[f"V_{a}"] = 1.0 + (gT - g0 + gam_tot) / gud
        else:
            out[f"G0_{a}"] = float("inf")

    # Geometric-mean clock R_d
    all_pos = np.all(mu > 0, axis=1)
    if all_pos[0]:
        with np.errstate(divide="ignore"):
            R_path = np.where(all_pos, np.exp(np.mean(np.log(np.where(mu > 0, mu, 1.0)), axis=1)), 0.0)
        out["init_R"] = float(R_path[0])
        active = all_pos[:-1]
        if np.any(active):
            grad_R_dot = (R_path[:-1][active] / d) * np.sum(dmu[active] / mu_prev[active], axis=1)
            r_inc = R_path[:-1][active] - R_path[1:][active] + grad_R_dot
            out["R_tot"] = float(np.sum(np.maximum(0.0, r_inc)))
        else:
            out["R_tot"] = 0.0
    else:
        out["init_R"] = 0.0
        out["R_tot"] = 0.0
    return out


def sector_mask(sic: np.ndarray, name: str) -> np.ndarray:
    if name == "Tech":
        return ((sic >= 3570) & (sic <= 3579)) | ((sic >= 3670) & (sic <= 3679)) | ((sic >= 7370) & (sic <= 7379))
    if name == "Financials":
        return (sic >= 6000) & (sic <= 6999)
    if name == "Energy":
        return ((sic >= 1300) & (sic <= 1399)) | ((sic >= 2900) & (sic <= 2999))
    if name == "Healthcare":
        return ((sic >= 2830) & (sic <= 2839)) | ((sic >= 3840) & (sic <= 3849)) | ((sic >= 8000) & (sic <= 8099))
    if name == "Industrials":
        return ((sic >= 3500) & (sic <= 3569)) | ((sic >= 3700) & (sic <= 3799))
    if name == "Utilities":
        return (sic >= 4900) & (sic <= 4999)
    return np.zeros_like(sic, dtype=bool)


def main():
    t0 = time.time()
    rng = np.random.default_rng(SEED)
    con = duckdb.connect()
    con.execute("PRAGMA threads=8")

    print("1. Loading year-end CRSP common-stock cohorts (1962-2023) and delisting returns...", flush=True)
    cohorts_df = con.execute(f"""
        WITH filtered AS (
            SELECT
                d.permno,
                d.date,
                EXTRACT(YEAR FROM d.date)::INT AS yr,
                ABS(d.prc) * d.shrout AS me,
                n.siccd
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
              AND d.prc IS NOT NULL
              AND d.shrout IS NOT NULL
              AND ABS(d.prc) * d.shrout > 0
        ),
        ranked_dec AS (
            SELECT permno, yr, me, siccd,
                   ROW_NUMBER() OVER (PARTITION BY permno, yr ORDER BY date DESC) AS rn
            FROM filtered
        )
        SELECT permno, yr + 1 AS target_yr, me AS init_me, siccd
        FROM ranked_dec
        WHERE rn = 1 AND yr BETWEEN 1962 AND 2023
    """).df()

    dl_df = con.execute(f"""
        SELECT permno, dlstdt AS date, dlret
        FROM read_parquet('{CRSP_DIR}/dsedelist/*.parquet')
        WHERE dlstdt >= DATE '1963-01-01' AND dlstdt <= DATE '2024-12-31' AND dlret IS NOT NULL
    """).df()
    print(f"   Cohorts: {len(cohorts_df):,} stock-years; Delistings: {len(dl_df):,} ({time.time()-t0:.1f}s)", flush=True)

    # Also collect month-end Top-500 & Top-100 & Top-10 cohorts for Module 3 (random start dates)
    # Wait: using annual cohorts at random calendar years (or monthly start dates) over L in {1, 3, 5, 10} yrs!
    # Let's build monthly-start cohorts for 1963-2023 (732 month-ends) for Top 10, Top 50, Top 500!
    print("2. Loading month-end Top-500 cohorts for random multi-year period tests...", flush=True)
    month_cohorts_df = con.execute(f"""
        WITH filtered AS (
            SELECT
                d.permno,
                d.date,
                DATE_TRUNC('month', d.date) AS ym,
                ABS(d.prc) * d.shrout AS me
            FROM read_parquet('{CRSP_DIR}/dsf/*.parquet') d
            JOIN read_parquet('{CRSP_DIR}/dsenames/*.parquet') n
              ON d.permno = n.permno
             AND d.date >= n.namedt
             AND d.date <= COALESCE(n.nameendt, DATE '2099-12-31')
            WHERE d.date >= DATE '1962-12-01'
              AND d.date <= DATE '2024-12-31'
              AND n.shrcd IN (10, 11)
              AND n.exchcd IN (1, 2, 3)
              AND d.prc IS NOT NULL
              AND d.shrout IS NOT NULL
              AND ABS(d.prc) * d.shrout > 0
        ),
        last_day AS (
            SELECT permno, ym, me,
                   ROW_NUMBER() OVER (PARTITION BY permno, ym ORDER BY date DESC) AS rn
            FROM filtered
        ),
        ranked AS (
            SELECT permno, ym, me,
                   ROW_NUMBER() OVER (PARTITION BY ym ORDER BY me DESC) AS mrank
            FROM last_day
            WHERE rn = 1
        )
        SELECT permno, ym, me AS init_me, mrank
        FROM ranked
        WHERE mrank <= 500
    """).df()
    print(f"   Loaded {len(month_cohorts_df):,} month-end Top-500 rows ({time.time()-t0:.1f}s)", flush=True)

    # =========================================================================
    # MODULES 1, 2, 4, 5: Annual closed cohorts (1963-2024) + Random stock groups
    # =========================================================================
    print("3. Running Modules 1, 2, 4, 5 across 1963-2024...", flush=True)
    annual_rows = []
    random_group_rows = []

    # Pre-sample 200 random (year) slots per (design, d) so we evaluate them cleanly inside the decade pass
    RAND_DESIGNS = ["All_CRSP", "Top500", "Small_501_1500"]
    RAND_DS = [3, 10, 30, 50, 100]
    M_GROUPS = 200
    rand_schedule = {}  # yr -> list of (design, d, draw_id)
    for design in RAND_DESIGNS:
        for d_sz in RAND_DS:
            yrs_drawn = rng.integers(1963, 2025, size=M_GROUPS)
            for draw_id, y in enumerate(yrs_drawn):
                rand_schedule.setdefault(int(y), []).append((design, d_sz, draw_id))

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
            if len(c_yr) < 100 or len(d_yr) < 100:
                continue
            p_all = c_yr["permno"].values.astype(np.int64)
            m_all = c_yr["init_me"].values.astype(np.float64)
            s_all = c_yr["siccd"].fillna(-1).values.astype(np.int64)

            order = np.argsort(p_all)
            p_sorted = p_all[order]
            dp = d_yr["permno"].values.astype(np.int64)
            pos_p = np.searchsorted(p_sorted, dp)
            valid = (pos_p < len(p_sorted)) & (p_sorted[np.minimum(pos_p, len(p_sorted) - 1)] == dp)
            if not np.any(valid):
                continue
            dp_v = order[pos_p[valid]]
            dt_v = d_yr["date"].values[valid]
            ret_v = d_yr["ret"].values[valid].astype(np.float64)

            uniq_dates, dt_idx = np.unique(dt_v, return_inverse=True)
            ret_mat = np.ones((len(uniq_dates), len(p_all)), dtype=np.float64)
            ret_mat[dt_idx, dp_v] = np.maximum(0.0, 1.0 + ret_v)

            all_idx = np.arange(len(p_all))
            baskets = [
                ("Top3", all_idx[:3]),
                ("Top5", all_idx[:5]),
                ("Top10", all_idx[:10]),
                ("Top25", all_idx[:25]),
                ("Top50", all_idx[:50]),
                ("Top100", all_idx[:100]),
                ("Top250", all_idx[:250]),
                ("Top500", all_idx[:500]),
                ("All", all_idx),
                ("Tier_1_50", all_idx[0:50]),
                ("Tier_51_100", all_idx[50:100]),
                ("Tier_201_250", all_idx[200:250]),
                ("Tier_501_550", all_idx[500:550]),
            ]
            if len(p_all) >= 1050:
                baskets.append(("Tier_1001_1050", all_idx[1000:1050]))
            for sec in ["Tech", "Financials", "Healthcare", "Energy", "Industrials", "Utilities"]:
                sm = np.where(sector_mask(s_all, sec))[0]
                if len(sm) >= 30:
                    baskets.append((f"Sec_{sec}_30", sm[:30]))

            for bname, bidx in baskets:
                res = compute_basket_clocks(bidx, m_all, ret_mat, years_elapsed=1.0, compute_bregman=True)
                if res is not None:
                    res["yr"] = yr
                    res["basket"] = bname
                    annual_rows.append(res)

            # Module 4: Random stock groups scheduled for this year
            for design, d_sz, draw_id in rand_schedule.get(yr, []):
                if design == "All_CRSP":
                    pool = all_idx
                elif design == "Top500":
                    pool = all_idx[:min(500, len(all_idx))]
                else:
                    hi = min(1500, len(all_idx))
                    pool = all_idx[500:hi]
                if len(pool) < d_sz:
                    continue
                chosen = rng.choice(pool, size=d_sz, replace=False)
                res = compute_basket_clocks(chosen, m_all, ret_mat, years_elapsed=1.0, compute_bregman=False)
                if res is not None:
                    res["yr"] = yr
                    res["design"] = design
                    res["draw_id"] = draw_id
                    random_group_rows.append(res)

        print(f"   Finished annual + random groups {start_yr}-{end_yr} ({time.time()-t0:.1f}s)", flush=True)

    annual_df = pd.DataFrame(annual_rows)
    rand_grp_df = pd.DataFrame(random_group_rows)
    annual_df.to_csv(OUT_DIR / "annual_baskets.csv", index=False)
    rand_grp_df.to_csv(OUT_DIR / "random_groups.csv", index=False)

    # =========================================================================
    # MODULE 3: Random multi-year periods (L in {1, 3, 5, 10} years, B = 250 each)
    # =========================================================================
    print("4. Running Module 3: Random multi-year periods (L = 1, 3, 5, 10 yrs)...", flush=True)
    # Pull daily returns ONLY for permnos that ever appear in month_cohorts_df (Top 500 at any month-end)
    top500_permnos = sorted(month_cohorts_df["permno"].unique().tolist())
    con.register("t500_p", pd.DataFrame({"permno": top500_permnos}))
    t500_daily = con.execute(f"""
        SELECT d.permno, d.date, d.ret
        FROM read_parquet('{CRSP_DIR}/dsf/*.parquet') d
        JOIN t500_p p ON d.permno = p.permno
        WHERE d.date >= DATE '1963-01-01'
          AND d.date <= DATE '2024-12-31'
          AND d.ret IS NOT NULL
        ORDER BY d.date
    """).df()
    # Merge delisting returns
    t500_daily = t500_daily.merge(dl_df, on=["permno", "date"], how="left")
    has_dl = t500_daily["dlret"].notna()
    t500_daily.loc[has_dl, "ret"] = (1.0 + t500_daily.loc[has_dl, "ret"]) * (1.0 + t500_daily.loc[has_dl, "dlret"]) - 1.0
    t500_daily.drop(columns=["dlret"], inplace=True)

    # Index daily table by date boundaries for fast slicing
    all_dates = t500_daily["date"].values
    uniq_all_dates = np.unique(all_dates)
    print(f"   Loaded Top-500 daily panel: {len(t500_daily):,} rows across {len(uniq_all_dates):,} trading days ({time.time()-t0:.1f}s)", flush=True)

    avail_yms = sorted(month_cohorts_df["ym"].unique())
    # Group month_cohorts_df by ym for O(1) lookup
    mc_by_ym = {ym: grp.sort_values("mrank") for ym, grp in month_cohorts_df.groupby("ym")}

    rand_period_rows = []
    B_PERIODS = 250
    for L_yrs in [1, 3, 5, 10]:
        # Valid start month-ends: target window starts month after ym, ends L_yrs later <= 2024-12-31
        max_start_ym = pd.Timestamp(f"{2024 - L_yrs}-12-01")
        valid_yms = [ym for ym in avail_yms if pd.Timestamp(ym) <= max_start_ym]
        sampled_yms = rng.choice(valid_yms, size=B_PERIODS, replace=True)
        for draw_id, ym in enumerate(sampled_yms):
            ym_ts = pd.Timestamp(ym)
            # Window is (ym_ts + 1 month start) to (ym_ts + 1 month + L_yrs - 1 day)
            win_start = (ym_ts + pd.offsets.MonthBegin(1)).to_datetime64()
            win_end = (ym_ts + pd.offsets.MonthEnd(1) + pd.DateOffset(years=L_yrs)).to_datetime64()
            i0 = int(np.searchsorted(all_dates, win_start, side="left"))
            i1 = int(np.searchsorted(all_dates, win_end, side="right"))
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
            if not np.any(valid):
                continue
            dp_v = order[pos_p[valid]]
            dt_v = all_dates[i0:i1][valid]
            ret_v = t500_daily["ret"].values[i0:i1][valid].astype(np.float64)

            udts, dt_idx = np.unique(dt_v, return_inverse=True)
            ret_mat = np.ones((len(udts), len(p_all)), dtype=np.float64)
            ret_mat[dt_idx, dp_v] = np.maximum(0.0, 1.0 + ret_v)

            for d_sub, label in [(10, "Top10"), (50, "Top50"), (500, "Top500")]:
                if len(p_all) < d_sub:
                    continue
                res = compute_basket_clocks(
                    np.arange(d_sub), m_all, ret_mat, years_elapsed=float(L_yrs), compute_bregman=True
                )
                if res is not None:
                    res["L_yrs"] = L_yrs
                    res["start_ym"] = str(ym_ts.date())
                    res["basket"] = label
                    res["draw_id"] = draw_id
                    rand_period_rows.append(res)
        print(f"   Finished random {L_yrs}-year windows ({time.time()-t0:.1f}s)", flush=True)

    rand_per_df = pd.DataFrame(rand_period_rows)
    rand_per_df.to_csv(OUT_DIR / "random_periods.csv", index=False)

    # =========================================================================
    # PRINT SUMMARY DIAGNOSTICS
    # =========================================================================
    print("\n" + "=" * 90)
    print("SUMMARY 1: TOP-d UNIVERSES (1963-2024, 62 years) - Worst-Case Years & NW SE")
    print("=" * 90)
    for b in ["Top3", "Top5", "Top10", "Top25", "Top50", "Top100", "Top250", "Top500", "All"]:
        sub = annual_df[annual_df["basket"] == b]
        d_avg = sub["d"].mean()
        parts = []
        for a in [0.25, 0.50, 0.75, 1.00, 1.50, 2.00]:
            gud = np.mean([g_alpha_ud(int(x), a) for x in sub["d"]])
            rate = sub[f"A_{a}"].mean()
            se_rate = newey_west_se(sub[f"A_{a}"].values, lags=3)
            yrs = gud / rate
            se_yrs = yrs * (se_rate / rate)
            parts.append(f"a={a:.2f}:{yrs:6.1f}({se_yrs:4.1f})")
        r_num = np.mean([1.0 / x for x in sub["d"]])
        r_yrs = r_num / sub["R_tot"].mean()
        print(f"{b:7s} (d={d_avg:6.1f}) | " + " ".join(parts) + f" | R_d:{r_yrs:5.1f}")

    print("\n" + "=" * 90)
    print("SUMMARY 2: DECADES (Top 500, Worst-Case Years)")
    print("=" * 90)
    sub500 = annual_df[annual_df["basket"] == "Top500"]
    decades = [(1963, 1972), (1973, 1982), (1983, 1992), (1993, 2002), (2003, 2012), (2013, 2024)]
    for y0, y1 in decades:
        dsub = sub500[(sub500["yr"] >= y0) & (sub500["yr"] <= y1)]
        vals = [f"a={a:.2f}:{g_alpha_ud(500, a)/dsub[f'A_{a}'].mean():6.1f}" for a in [0.25, 0.50, 0.75, 1.00, 1.50, 2.00]]
        r_yrs = (1.0 / 500.0) / dsub["R_tot"].mean()
        print(f"{y0}-{y1} | " + " ".join(vals) + f" | R_d:{r_yrs:5.1f}")

    print("\n" + "=" * 90)
    print("SUMMARY 3: RANDOM MULTI-YEAR PERIODS (Top 500, B=250 draws each)")
    print("=" * 90)
    for L_yrs in [1, 3, 5, 10]:
        psub = rand_per_df[(rand_per_df["basket"] == "Top500") & (rand_per_df["L_yrs"] == L_yrs)]
        y05 = g_alpha_ud(500, 0.50) / (psub["A_0.5"] / L_yrs)
        y10 = g_alpha_ud(500, 1.00) / (psub["A_1.0"] / L_yrs)
        y20 = g_alpha_ud(500, 2.00) / (psub["A_2.0"] / L_yrs)
        win_05_vs_10 = float(np.mean(y05 < y10)) * 100
        win_05_vs_20 = float(np.mean(y05 < y20)) * 100
        v05_med = float(np.median(psub["V_0.5"]))
        v10_med = float(np.median(psub["V_1.0"]))
        v20_med = float(np.median(psub["V_2.0"]))
        v05_beat = float(np.mean(psub["V_0.5"] > 1.0)) * 100
        v10_beat = float(np.mean(psub["V_1.0"] > 1.0)) * 100
        v20_beat = float(np.mean(psub["V_2.0"] > 1.0)) * 100
        print(
            f"L={L_yrs:2d}y | med yrs a=0.5:{np.median(y05):5.1f} [{np.percentile(y05,25):5.1f},{np.percentile(y05,75):5.1f}]"
            f" a=1:{np.median(y10):5.1f} a=2:{np.median(y20):6.1f} | "
            f"win(0.5<1):{win_05_vs_10:5.1f}% win(0.5<2):{win_05_vs_20:5.1f}% | "
            f"P(V>1) 0.5:{v05_beat:4.1f}% 1.0:{v10_beat:4.1f}% 2.0:{v20_beat:4.1f}%"
        )

    print("\n" + "=" * 90)
    print("SUMMARY 4: RANDOM STOCK GROUPS (M=200 random baskets per design and d)")
    print("=" * 90)
    for design in RAND_DESIGNS:
        for d_sz in [3, 10, 30, 50, 100]:
            gsub = rand_grp_df[(rand_grp_df["design"] == design) & (rand_grp_df["d"] == d_sz)]
            if len(gsub) == 0:
                continue
            y025 = g_alpha_ud(d_sz, 0.25) / gsub["A_0.25"]
            y050 = g_alpha_ud(d_sz, 0.50) / gsub["A_0.5"]
            y075 = g_alpha_ud(d_sz, 0.75) / gsub["A_0.75"]
            y100 = g_alpha_ud(d_sz, 1.00) / gsub["A_1.0"]
            y200 = g_alpha_ud(d_sz, 2.00) / gsub["A_2.0"]
            w_05_10 = float(np.mean(y050 < y100)) * 100
            w_05_20 = float(np.mean(y050 < y200)) * 100
            print(
                f"{design:14s} d={d_sz:3d} | med yrs 0.25:{np.median(y025):5.1f} 0.50:{np.median(y050):5.1f}"
                f" 0.75:{np.median(y075):5.1f} 1.00:{np.median(y100):5.1f} 2.00:{np.median(y200):6.1f} | "
                f"0.5<1:{w_05_10:5.1f}% 0.5<2:{w_05_20:5.1f}%"
            )

    print(f"\nAll modules completed in {time.time()-t0:.1f}s.")


if __name__ == "__main__":
    main()
