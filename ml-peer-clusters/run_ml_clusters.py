"""
Question 10: Unsupervised Machine Learning for Low-Drift, Fast-Clock SPT Peer Groups
and Cap-Weighted Cluster-Stratified SPT Portfolios (CRSP Top 500, 1964-2024)

Strictly out-of-sample (zero look-ahead): each December of year y - 1, uses ONLY
year y - 1 daily returns and market capitalizations to partition the Top 500 stocks
into K = 12 peer clusters via four unsupervised ML algorithms:
  1. PCA_KMeans     : K-Means on 5-factor PCA loadings + log cap + lagged return
  2. Hier_Ward      : Ward agglomerative clustering on 5-factor PCA loadings + log cap
  3. Spectral_Graph : Spectral clustering on k-NN affinity graph in PCA + log cap space
  4. GMM_Core       : Gaussian Mixture Model retaining core members (posterior >= 0.70)

Evaluates three deployment modes strictly out of sample in year y:
  - Single-cluster selector ("Best"): lower-drift half of valid clusters (15 <= d <= 80),
    then fastest lagged rebalancing clock, plus adaptive optimal power clock alpha*.
  - Equal-weighted full-partition average ("AllAvg"): average of within-cluster SPT across
    all valid clusters.
  - Cap-weighted cluster-stratified Top 500 ("Strat_*"): pi_i = W_c(t) * pi_i^(c)(t),
    keeping exact Top-500 cap weights across clusters while rebalancing strictly inside
    each ML peer cluster, benchmarked against the exact Top-500 cap-weighted index.

Outputs compact summary CSVs into ml-peer-clusters/results/.
"""

import time
import warnings
from pathlib import Path
import duckdb
import numpy as np
import pandas as pd
from sklearn.cluster import KMeans, AgglomerativeClustering, SpectralClustering
from sklearn.mixture import GaussianMixture
from sklearn.preprocessing import StandardScaler

warnings.filterwarnings("ignore")

CRSP_DIR = "F:/WRDS/crsp_q_stock"
FF_DIR = "F:/WRDS/ff_all"
OUT_DIR = Path(__file__).resolve().parent / "results"
OUT_DIR.mkdir(parents=True, exist_ok=True)

SEED = 20261226
POWER_GRID = [0.25, 0.50, 0.75, 1.00, 1.50, 2.00]
K_CLUSTERS = 12


def g_alpha_ud(d: int, alpha: float) -> float:
    if abs(alpha - 1.0) < 1e-12:
        return float(np.log(d))
    return float((1.0 - d ** (1.0 - alpha)) / (alpha * (alpha - 1.0)))


def nw_ols(y: np.ndarray, X: np.ndarray, lags: int = 5):
    n, _ = X.shape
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
    return beta, se, beta / se


def eval_cluster_lagged(col_idx: np.ndarray, init_me: np.ndarray, gross_mat: np.ndarray) -> dict:
    d = len(col_idx)
    gross = gross_mat[:, col_idx]
    T = gross.shape[0]
    me0 = init_me[col_idx]
    cum = np.empty((T + 1, d), dtype=np.float64)
    cum[0] = me0
    np.cumprod(gross, axis=0, out=cum[1:])
    cum[1:] *= me0
    mu = cum / cum.sum(axis=1, keepdims=True)
    mu_prev = mu[:-1]
    dmu = mu[1:] - mu_prev
    dmu2 = dmu * dmu
    pos = mu_prev > 0
    mu_safe = np.where(pos, mu_prev, 1.0)

    best_a, best_yrs = 0.50, np.inf
    for a in POWER_GRID:
        w = np.where(pos, mu_safe ** (a - 2.0), 0.0)
        a_tot = 0.5 * float(np.sum(w * dmu2))
        yrs = g_alpha_ud(d, a) / a_tot if a_tot > 1e-12 else np.inf
        if yrs < best_yrs:
            best_yrs, best_a = yrs, a

    w50 = np.where(pos, np.sqrt(mu_safe), 0.0)
    w50 /= w50.sum(axis=1, keepdims=True)
    r_d = gross - 1.0
    log_v = float(np.sum(np.log1p(np.sum(w50 * r_d, axis=1)) - np.log1p(np.sum(mu_prev * r_d, axis=1))))
    D50_0 = float(np.sum(np.sqrt(mu[0][mu[0] > 0])) ** 2)
    D50_T = float(np.sum(np.sqrt(mu[-1][mu[-1] > 0])) ** 2)
    drift = float(np.log(D50_T / D50_0)) if (D50_0 > 0 and D50_T > 0) else -1.0
    return {"d": d, "lag_clock": log_v - drift, "lag_drift": drift, "lag_abs_drift": abs(drift), "best_alpha": best_a}


def eval_weights_path(w_tgt: np.ndarray, gross: np.ndarray, rebal_mask: np.ndarray | None = None):
    T = gross.shape[0]
    r_d = gross - 1.0
    if rebal_mask is None:
        ret_s = np.sum(w_tgt * r_d, axis=1)
        w_end = w_tgt * gross
        w_end /= np.maximum(w_end.sum(axis=1, keepdims=True), 1e-15)
        to_s = np.zeros(T, dtype=np.float64)
        if T > 1:
            to_s[1:] = 0.5 * np.sum(np.abs(w_tgt[1:] - w_end[:-1]), axis=1)
        return ret_s, to_s
    ret_s = np.empty(T, dtype=np.float64)
    to_s = np.zeros(T, dtype=np.float64)
    w_cur = w_tgt[0].copy()
    for t in range(T):
        if t > 0 and rebal_mask[t]:
            to_s[t] = 0.5 * float(np.sum(np.abs(w_tgt[t] - w_cur)))
            w_cur = w_tgt[t].copy()
        ret_s[t] = float(np.dot(w_cur, r_d[t]))
        w_cur = w_cur * gross[t]
        sw = w_cur.sum()
        if sw > 0:
            w_cur /= sw
    return ret_s, to_s


def simulate_cluster_oos(col_idx, init_me, gross_mat, adapt_alpha, rebal_mask=None):
    d = len(col_idx)
    gross = gross_mat[:, col_idx]
    T = gross.shape[0]
    me0 = init_me[col_idx]
    cum = np.empty((T + 1, d), dtype=np.float64)
    cum[0] = me0
    np.cumprod(gross, axis=0, out=cum[1:])
    cum[1:] *= me0
    mu = cum / cum.sum(axis=1, keepdims=True)
    mu_t = mu[:-1]
    pos = mu_t > 0
    mu_safe = np.where(pos, mu_t, 1.0)

    w_div50 = np.where(pos, np.sqrt(mu_safe), 0.0)
    w_div50 /= w_div50.sum(axis=1, keepdims=True)

    w_ent = np.where(pos, -mu_safe * np.log(mu_safe), 0.0)
    se = w_ent.sum(axis=1, keepdims=True)
    w_ent = np.where(se > 1e-15, w_ent / np.where(se > 1e-15, se, 1.0), mu_t)

    w_ew = np.where(pos, 1.0, 0.0)
    w_ew /= np.maximum(w_ew.sum(axis=1, keepdims=True), 1.0)

    if abs(adapt_alpha - 1.0) < 1e-9:
        w_adapt = w_ent
    elif adapt_alpha < 1.0:
        w_adapt = np.where(pos, mu_safe ** adapt_alpha, 0.0)
        w_adapt /= w_adapt.sum(axis=1, keepdims=True)
    else:
        w_adapt = np.where(pos, mu_safe ** 0.75, 0.0)
        w_adapt /= w_adapt.sum(axis=1, keepdims=True)

    out = {}
    for name, w_tgt in [("MKT", mu_t), ("Mult_Div50", w_div50), ("Mult_Entropy", w_ent), ("Mult_EW", w_ew), ("Adaptive", w_adapt)]:
        r, to = eval_weights_path(w_tgt, gross, rebal_mask)
        out[name] = {"ret": r, "to": to}

    D50_0 = float(np.sum(np.sqrt(mu[0][mu[0] > 0])) ** 2)
    D50_T = float(np.sum(np.sqrt(mu[-1][mu[-1] > 0])) ** 2)
    drift50 = float(np.log(D50_T / D50_0)) if (D50_0 > 0 and D50_T > 0) else np.nan
    logV50 = float(np.sum(np.log1p(out["Mult_Div50"]["ret"]) - np.log1p(out["MKT"]["ret"])))
    out["_meta"] = {"d": d, "drift50": drift50, "clock50": logV50 - drift50, "logV50": logV50}
    return out


def summarize_chain(dates, rp, rm, to, ff_df, tc_bps=0.0, yr_min=1964):
    df = pd.DataFrame({"date": pd.to_datetime(dates), "rp": rp - (tc_bps / 10000.0) * to, "rm": rm, "to": to})
    df = df[df["date"].dt.year >= yr_min].merge(ff_df, on="date", how="inner")
    n = len(df)
    ann = 252.0
    yrs = n / ann
    rp_v, rm_v, rf_v = df["rp"].values, df["rm"].values, df["rf"].values
    act = rp_v - rm_v

    cagr_p = float(np.exp(np.sum(np.log1p(rp_v)) / yrs) - 1.0) * 100.0
    cagr_m = float(np.exp(np.sum(np.log1p(rm_v)) / yrs) - 1.0) * 100.0
    act_vol = float(np.std(act, ddof=1) * np.sqrt(ann))
    ir = float(np.mean(act) * ann / act_vol) if act_vol > 1e-12 else 0.0
    ex_p = rp_v - rf_v
    sr = float(np.mean(ex_p) * ann / (np.std(ex_p, ddof=1) * np.sqrt(ann)))
    v_path = np.exp(np.cumsum(np.log1p(rp_v) - np.log1p(rm_v)))
    rel_mdd = float(np.min(v_path / np.maximum.accumulate(np.concatenate(([1.0], v_path)))[1:] - 1.0)) * 100.0
    ann_to = float(np.sum(df["to"].values) / yrs)

    ones = np.ones((n, 1))
    b_capm, _, t_capm = nw_ols(ex_p, np.column_stack([ones, df["mktrf"].values]))
    b_ff3, _, t_ff3 = nw_ols(ex_p, np.column_stack([ones, df["mktrf"].values, df["smb"].values, df["hml"].values]))
    b_ff6, _, t_ff6 = nw_ols(ex_p, np.column_stack([
        ones, df["mktrf"].values, df["smb"].values, df["hml"].values,
        df["rmw"].values, df["cma"].values, df["umd"].values
    ]))
    return {
        "cagr_p": cagr_p, "act_cagr": cagr_p - cagr_m, "act_vol": act_vol * 100.0,
        "sharpe": sr, "ir": ir, "rel_mdd": rel_mdd, "ann_to": ann_to,
        "capm_a": float(b_capm[0] * ann * 100.0), "capm_t": float(t_capm[0]),
        "ff3_a": float(b_ff3[0] * ann * 100.0), "ff3_t": float(t_ff3[0]),
        "ff6_a": float(b_ff6[0] * ann * 100.0), "ff6_t": float(t_ff6[0]),
    }


def main():
    t0 = time.time()
    con = duckdb.connect()
    con.execute("PRAGMA threads=8")

    ff_df = con.execute(f"""
        SELECT date, mktrf, smb, hml, rmw, cma, rf, umd
        FROM read_parquet('{FF_DIR}/fivefactors_daily/*.parquet')
        WHERE date >= DATE '1963-07-01' AND date <= DATE '2024-12-31'
        ORDER BY date
    """).df()
    ff_df["date"] = pd.to_datetime(ff_df["date"])

    cohorts_df = con.execute(f"""
        WITH filtered AS (
            SELECT d.permno, d.date, EXTRACT(YEAR FROM d.date)::INT AS yr, ABS(d.prc) * d.shrout AS me
            FROM read_parquet('{CRSP_DIR}/dsf/*.parquet') d
            JOIN read_parquet('{CRSP_DIR}/dsenames/*.parquet') n
              ON d.permno = n.permno AND d.date >= n.namedt AND d.date <= COALESCE(n.nameendt, DATE '2099-12-31')
            WHERE d.date >= DATE '1962-12-01' AND d.date <= DATE '2024-12-31'
              AND EXTRACT(MONTH FROM d.date) = 12
              AND n.shrcd IN (10, 11) AND n.exchcd IN (1, 2, 3)
              AND d.prc IS NOT NULL AND d.shrout IS NOT NULL AND ABS(d.prc) * d.shrout > 0
        ),
        ranked AS (
            SELECT permno, yr, me, ROW_NUMBER() OVER (PARTITION BY permno, yr ORDER BY date DESC) AS rn FROM filtered
        ),
        top500 AS (
            SELECT permno, yr + 1 AS target_yr, me AS init_me, ROW_NUMBER() OVER (PARTITION BY yr ORDER BY me DESC) AS mrank
            FROM ranked WHERE rn = 1 AND yr BETWEEN 1962 AND 2023
        )
        SELECT permno, target_yr, init_me FROM top500 WHERE mrank <= 500
    """).df()

    dl_df = con.execute(f"""
        SELECT permno, dlstdt AS date, dlret
        FROM read_parquet('{CRSP_DIR}/dsedelist/*.parquet')
        WHERE dlstdt >= DATE '1963-01-01' AND dlstdt <= DATE '2024-12-31' AND dlret IS NOT NULL
    """).df()

    all_p = sorted(cohorts_df["permno"].unique().tolist())
    con.register("p500", pd.DataFrame({"permno": all_p}))
    daily_df = con.execute(f"""
        SELECT d.permno, d.date, EXTRACT(YEAR FROM d.date)::INT AS yr, d.ret
        FROM read_parquet('{CRSP_DIR}/dsf/*.parquet') d
        JOIN p500 p ON d.permno = p.permno
        WHERE d.date >= DATE '1963-01-01' AND d.date <= DATE '2024-12-31' AND d.ret IS NOT NULL
    """).df()
    daily_df = daily_df.merge(dl_df, on=["permno", "date"], how="left")
    has_dl = daily_df["dlret"].notna()
    daily_df.loc[has_dl, "ret"] = (1.0 + daily_df.loc[has_dl, "ret"]) * (1.0 + daily_df.loc[has_dl, "dlret"]) - 1.0

    yr_data = {}
    for yr in range(1963, 2025):
        c_yr = cohorts_df[cohorts_df["target_yr"] == yr].sort_values("init_me", ascending=False).reset_index(drop=True)
        d_yr = daily_df[daily_df["yr"] == yr]
        p_all = c_yr["permno"].values.astype(np.int64)
        m_all = c_yr["init_me"].values.astype(np.float64)
        order = np.argsort(p_all)
        p_sorted = p_all[order]
        dp = d_yr["permno"].values.astype(np.int64)
        pos_p = np.searchsorted(p_sorted, dp)
        valid = (pos_p < len(p_sorted)) & (p_sorted[np.minimum(pos_p, len(p_sorted) - 1)] == dp)
        udts, dt_idx = np.unique(d_yr["date"].values[valid], return_inverse=True)
        rmat = np.ones((len(udts), len(p_all)), dtype=np.float64)
        rmat[dt_idx, order[pos_p[valid]]] = np.maximum(0.0, 1.0 + d_yr["ret"].values[valid].astype(np.float64))
        yr_data[yr] = {"permnos": p_all, "init_me": m_all, "dates": udts, "gross": rmat}

    METHODS = ["PCA_KMeans", "Hier_Ward", "Spectral_Graph", "GMM_Core"]
    STRAT_KEYS = ["MKT", "Mult_Div50", "Mult_Entropy", "Mult_EW", "Adaptive"]

    chains = {}
    def add_chain(key, dates, sim):
        if key not in chains:
            chains[key] = {"dates": [], "ret": {s: [] for s in STRAT_KEYS}, "to": {s: [] for s in STRAT_KEYS}}
        chains[key]["dates"].append(dates)
        for s in STRAT_KEYS:
            chains[key]["ret"][s].append(sim[s]["ret"])
            chains[key]["to"][s].append(sim[s]["to"])

    strat_chains = {}
    def rec_s(k, dts, r, to):
        if k not in strat_chains:
            strat_chains[k] = {"dates": [], "ret": [], "to": []}
        strat_chains[k]["dates"].append(dts)
        strat_chains[k]["ret"].append(r)
        strat_chains[k]["to"].append(to)

    annual_ml_rows = []
    for yr in range(1964, 2025):
        prev, curr = yr_data[yr - 1], yr_data[yr]
        prev_map = {int(p): i for i, p in enumerate(prev["permnos"])}
        n_tot = len(curr["permnos"])
        common_curr, common_prev = [], []
        for j, p in enumerate(curr["permnos"]):
            pi = prev_map.get(int(p))
            if pi is not None and np.std(prev["gross"][:, pi] - 1.0) > 1e-6:
                common_curr.append(j)
                common_prev.append(pi)
        common_curr = np.array(common_curr, dtype=np.int64)
        common_prev = np.array(common_prev, dtype=np.int64)

        R_prev = prev["gross"][:, common_prev] - 1.0
        R_cent = R_prev - R_prev.mean(axis=0, keepdims=True)
        stds = np.std(R_cent, axis=0, ddof=1)
        R_std = R_cent / np.where(stds > 1e-8, stds, 1.0)
        _, S_sv, Vt = np.linalg.svd(R_std, full_matrices=False)
        k_pca = min(5, Vt.shape[0])
        loadings = (Vt[:k_pca].T) * (S_sv[:k_pca] / np.sqrt(R_std.shape[0]))
        log_me = np.log(curr["init_me"][common_curr])
        lag_ret = np.clip(np.prod(prev["gross"][:, common_prev], axis=0) - 1.0, -0.8, 3.0)
        X_feat = StandardScaler().fit_transform(np.column_stack([loadings, log_me[:, None], lag_ret[:, None]]))

        labels_map = {
            "PCA_KMeans": KMeans(n_clusters=K_CLUSTERS, n_init=10, random_state=SEED + yr).fit_predict(X_feat),
            "Hier_Ward": AgglomerativeClustering(n_clusters=K_CLUSTERS, linkage="ward").fit_predict(X_feat[:, :k_pca + 1]),
            "Spectral_Graph": SpectralClustering(n_clusters=K_CLUSTERS, affinity="nearest_neighbors", n_neighbors=15, random_state=SEED + yr).fit_predict(X_feat[:, :k_pca + 1]),
        }
        gmm = GaussianMixture(n_components=K_CLUSTERS, covariance_type="diag", n_init=3, random_state=SEED + yr)
        gmm_lab = gmm.fit_predict(X_feat)
        gmm_prob = gmm.predict_proba(X_feat).max(axis=1)
        labels_map["GMM_Core"] = np.where(gmm_prob >= 0.70, gmm_lab, -1)

        gross = curr["gross"]
        T = gross.shape[0]
        dt_pd = pd.to_datetime(curr["dates"])
        months = dt_pd.month.values
        rebal_m = np.zeros(T, dtype=bool); rebal_m[0] = True
        if T > 1:
            rebal_m[1:] = months[1:] != months[:-1]

        # Full Top-500 weight path for pooled & cap-weighted stratified benchmarks
        cum = np.empty((T + 1, n_tot))
        cum[0] = curr["init_me"]
        np.cumprod(gross, axis=0, out=cum[1:])
        cum[1:] *= curr["init_me"]
        mu = cum / cum.sum(axis=1, keepdims=True)
        mu_t = mu[:-1]
        pos = mu_t > 0
        mu_safe = np.where(pos, mu_t, 1.0)

        r_mkt, to_mkt = eval_weights_path(mu_t, gross, None)
        rec_s(("MKT", "daily"), curr["dates"], r_mkt, to_mkt)

        w_p50 = np.where(pos, np.sqrt(mu_safe), 0.0); w_p50 /= w_p50.sum(axis=1, keepdims=True)
        w_pew = np.where(pos, 1.0, 0.0); w_pew /= w_pew.sum(axis=1, keepdims=True)
        for nm, w in [("Pooled_Div50", w_p50), ("Pooled_EW", w_pew)]:
            for fr, rm in [("daily", None), ("monthly", rebal_m)]:
                r, to = eval_weights_path(w, gross, rm)
                rec_s((nm, fr), curr["dates"], r, to)

        # Cap-weighted cluster-stratified portfolios for PCA_KMeans and Hier_Ward
        for mname, short in [("PCA_KMeans", "PCAKM"), ("Hier_Ward", "Ward")]:
            full_lab = np.full(n_tot, -1)
            full_lab[common_curr] = labels_map[mname]
            w_s50 = mu_t.copy()
            w_sew = mu_t.copy()
            for cid in range(K_CLUSTERS):
                idx = np.where(full_lab == cid)[0]
                if len(idx) < 2:
                    continue
                mc = mu_t[:, idx]
                Wc = mc.sum(axis=1, keepdims=True)
                pos_c = mc > 0
                mc_s = np.where(pos_c, mc, 1.0)
                p50_c = np.where(pos_c, np.sqrt(mc_s), 0.0)
                p50_c /= np.maximum(p50_c.sum(axis=1, keepdims=True), 1e-15)
                pew_c = np.where(pos_c, 1.0, 0.0)
                pew_c /= np.maximum(pew_c.sum(axis=1, keepdims=True), 1.0)
                w_s50[:, idx] = Wc * p50_c
                w_sew[:, idx] = Wc * pew_c
            for nm, w in [(f"Strat_{short}_Div50", w_s50), (f"Strat_{short}_EW", w_sew)]:
                for fr, rm in [("daily", None), ("monthly", rebal_m)]:
                    r, to = eval_weights_path(w, gross, rm)
                    rec_s((nm, fr), curr["dates"], r, to)

        # Single-cluster Best and equal-weighted AllAvg across all 4 ML methods
        for mname in METHODS:
            labs = labels_map[mname]
            valid_clusters = []
            for cid in range(K_CLUSTERS):
                members = np.where(labs == cid)[0]
                if 15 <= len(members) <= 80:
                    lag_info = eval_cluster_lagged(common_prev[members], prev["init_me"], prev["gross"])
                    lag_info["curr_idx"] = common_curr[members]
                    valid_clusters.append(lag_info)
            if not valid_clusters:
                continue
            med_drift = float(np.median([c["lag_abs_drift"] for c in valid_clusters]))
            best_c = max([c for c in valid_clusters if c["lag_abs_drift"] <= med_drift + 1e-12], key=lambda c: c["lag_clock"])

            sim_d = simulate_cluster_oos(best_c["curr_idx"], curr["init_me"], gross, best_c["best_alpha"], None)
            sim_m = simulate_cluster_oos(best_c["curr_idx"], curr["init_me"], gross, best_c["best_alpha"], rebal_m)
            add_chain((mname, "Best", "daily"), curr["dates"], sim_d)
            add_chain((mname, "Best", "monthly"), curr["dates"], sim_m)

            avg_sim = {s: {"ret": np.zeros(T), "to": np.zeros(T)} for s in STRAT_KEYS}
            drifts_all, clocks_all = [], []
            for c_obj in valid_clusters:
                sc = simulate_cluster_oos(c_obj["curr_idx"], curr["init_me"], gross, c_obj["best_alpha"], None)
                for s in STRAT_KEYS:
                    avg_sim[s]["ret"] += sc[s]["ret"] / len(valid_clusters)
                    avg_sim[s]["to"] += sc[s]["to"] / len(valid_clusters)
                drifts_all.append(sc["_meta"]["drift50"])
                clocks_all.append(sc["_meta"]["clock50"])
            add_chain((mname, "AllAvg", "daily"), curr["dates"], avg_sim)

            mkt_cum = float(np.prod(1.0 + sim_d["MKT"]["ret"]))
            annual_ml_rows.append({
                "yr": yr, "method": mname, "d_best": best_c["d"], "n_valid_clusters": len(valid_clusters),
                "adapt_alpha": best_c["best_alpha"],
                "best_drift50": sim_d["_meta"]["drift50"], "best_clock50": sim_d["_meta"]["clock50"],
                "all_avg_drift50": float(np.nanmean(drifts_all)), "all_avg_clock50": float(np.nanmean(clocks_all)),
                "V_Div50": float(np.prod(1.0 + sim_d["Mult_Div50"]["ret"])) / mkt_cum,
                "V_EW": float(np.prod(1.0 + sim_d["Mult_EW"]["ret"])) / mkt_cum,
                "V_Adaptive": float(np.prod(1.0 + sim_d["Adaptive"]["ret"])) / mkt_cum,
            })

    pd.DataFrame(annual_ml_rows).to_csv(OUT_DIR / "ml_clusters_annual.csv", index=False)

    # Save single-cluster & AllAvg summary
    sum_rows = []
    for (mname, sel, freq), data in chains.items():
        dts = np.concatenate(data["dates"])
        rm = np.concatenate(data["ret"]["MKT"])
        for s in STRAT_KEYS:
            rp = np.concatenate(data["ret"][s])
            to = np.concatenate(data["to"][s])
            for tc in ([0.0, 25.0] if sel == "Best" else [0.0]):
                st = summarize_chain(dts, rp, rm, to, ff_df, tc_bps=tc)
                st.update({"method": mname, "selection": sel, "freq": freq, "strategy": s, "tc_bps": tc})
                sum_rows.append(st)
    pd.DataFrame(sum_rows).to_csv(OUT_DIR / "ml_clusters_summary.csv", index=False)

    # Save cap-weighted cluster-stratified summary (full sample 1964-2024 + modern era 2013-2024)
    dts_s = np.concatenate(strat_chains[("MKT", "daily")]["dates"])
    rm_s = np.concatenate(strat_chains[("MKT", "daily")]["ret"])
    strat_rows = []
    rw_df = pd.DataFrame({"date": pd.to_datetime(dts_s)})
    for nm in ["Pooled_Div50", "Strat_PCAKM_Div50", "Strat_Ward_Div50", "Pooled_EW", "Strat_PCAKM_EW", "Strat_Ward_EW"]:
        rp_d = np.concatenate(strat_chains[(nm, "daily")]["ret"])
        rw_df[f"V_{nm}"] = np.exp(np.cumsum(np.log1p(rp_d) - np.log1p(rm_s)))
        for freq in ["daily", "monthly"]:
            rp = np.concatenate(strat_chains[(nm, freq)]["ret"])
            to = np.concatenate(strat_chains[(nm, freq)]["to"])
            for tc in [0.0, 5.0, 25.0]:
                for period, y0 in [("1964-2024", 1964), ("2013-2024", 2013)]:
                    st = summarize_chain(dts_s, rp, rm_s, to, ff_df, tc_bps=tc, yr_min=y0)
                    st.update({"portfolio": nm, "freq": freq, "tc_bps": tc, "period": period})
                    strat_rows.append(st)

    pd.DataFrame(strat_rows).to_csv(OUT_DIR / "stratified_summary.csv", index=False)
    rw_df.set_index("date").resample("ME").last().reset_index().to_csv(OUT_DIR / "stratified_rel_wealth_monthly.csv", index=False)
    print(f"Saved all Question 10 ML results in {time.time()-t0:.1f}s.")


if __name__ == "__main__":
    main()
