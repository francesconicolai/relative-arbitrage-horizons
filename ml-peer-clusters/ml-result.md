# Can Unsupervised Machine Learning Discover Low-Drift SPT Peer Groups?

> **What this paper does.** Question 9 showed that diversity portfolios beat the market when idiosyncratic rebalancing clocks outweigh concentration drift, and that hand-crafted low-drift filters improve out-of-sample performance. Here we ask whether unsupervised machine learning can discover factor-homogeneous, low-drift peer groups directly from lagged returns and market caps, and select the optimal clock inside each group. Testing four unsupervised clustering methods (`PCA-KMeans`, `Hierarchical Ward`, `Spectral Graph`, and `GMM-Core`) strictly out of sample on CRSP Top 500 (1964-2024, 61 years, refit every December using only lagged year $y - 1$ data) yields a sharp structural lesson. Picking a single "fastest-clock" cluster underperforms because it gravitates toward high-volatility, crash-prone peers whose out-of-sample diversity drift (-1.90% to -2.38%/yr) absorbs most of the clock; only `GMM-Core` (which drops ambiguous boundary stocks with posterior probability below 0.70) holds up (+0.51%/yr active for diversity-0.5, IR +0.24, 70.5% annual win rate, and IR +0.26 under adaptive $\alpha^{\ast}$). By contrast, **cluster-stratified ML-SPT**, which partitions Top 500 into $K = 12$ ML peer clusters, runs SPT strictly *inside* each cluster, and preserves exact Top-500 cluster cap weights ($\pi_i^{\mathrm{ML\text{-}SPT}} = W_c(t)\,\pi_i^{(c)}(t)$), delivers a major risk-adjusted improvement against the exact Top-500 benchmark. Hierarchical Ward cluster stratification retains roughly 76% of pooled active return (+0.37%/yr for diversity-0.5, +0.78%/yr for equal-weight), **more than doubles the Information ratio** of diversity-0.5 (+0.19 to +0.39; +0.26 to +0.42 for equal-weight), **cuts relative maximum drawdown by 72%** (-15.9% down to -4.4%) with lower turnover, and reduces 2013-2024 mega-cap underperformance from -1.24%/yr to -0.14%/yr.

## 1. Economic Intuition and Unsupervised ML Design

Inside any closed $d$-stock group $C$, Fernholz's Master Formula decomposes log relative wealth into $\log V_T(C) = \log(G(\mu_T^C)/G(\mu_0^C)) + \int_0^T \gamma_\pi^{\ast}(C, t)\,dt$. Permanent concentration drift inside $C$ arises when constituent stocks carry heterogeneous systematic factor loadings ($\beta_i \ne \beta_j$), because sustained factor shocks push high-loading stocks persistently away from low-loading stocks. Unsupervised clustering in lagged factor-loading and firm-size space groups stocks that share common systematic risk exposures while leaving their firm-specific (idiosyncratic) fluctuations free to run the rebalancing clock.

Every December from 1963 through 2023 (evaluated strictly out of sample over 1964-2024, $N = 61$ years, $15,355$ trading days), we standardize the lagged year $y - 1$ daily returns of Top-500 common stocks (`shrcd` in $\{10, 11\}$, `exchcd` in $\{1, 2, 3\}$, delisting returns included), extract the top five statistical factors via singular value decomposition (`PCA`), combine each stock's five factor loadings with standardized log market cap and lagged 12-month return, and fit four unsupervised models with $K = 12$ clusters:

1. **`PCA-KMeans`.** $k$-Means clustering in the standardized 7-dimensional feature space (five PCA loadings, log cap, lagged 12-month return).
2. **`Hier-Ward`.** Ward agglomerative hierarchical clustering in the 6-dimensional PCA-loading plus log-cap space.
3. **`Spectral-Graph`.** Spectral clustering on a 15-nearest-neighbor affinity graph in PCA-loading plus log-cap space.
4. **`GMM-Core`.** Diagonal-covariance Gaussian Mixture Model in the 7-dimensional feature space, retaining only core peer members with maximum posterior membership probability $p \ge 0.70$ and discarding ambiguous boundary stocks.

We evaluate three deployment architectures strictly out of sample in year $y$:

1. **Single-cluster selector (`Best`).** Among valid clusters ($15 \le d \le 80$), filter to the lower half by lagged absolute diversity drift $|\Delta \log D_{0.5}|$, then pick the cluster with the fastest lagged rebalancing clock. Inside that cluster, we also test **adaptive clock selection**, choosing $\alpha^{\ast} \in \{0.25, 0.50, 0.75, 1.00, 1.50, 2.00\}$ to minimize lagged worst-case horizon $G_\alpha(u_d) / A_{y-1}^{(\alpha)}$.
2. **Equal-weighted full-partition average (`AllAvg`).** Run SPT inside every valid cluster and average the daily active returns across all clusters.
3. **Cap-weighted cluster-stratified Top 500 (`Strat`).** Hold exact benchmark cap weight $W_c(t) = \sum_{i \in c} \mu_{i,t}$ on every cluster $c$ and apply SPT weights $\pi_i^{(c)}(t)$ strictly inside each cluster, yielding $\pi_i^{\mathrm{ML\text{-}SPT}}(t) = W_c(t)\,\pi_i^{(c)}(t)$. Because cluster weights match Top 500 identically, active returns against the exact Top-500 index contain zero cross-cluster factor bets.

## 2. Cap-Weighted Cluster-Stratified ML-SPT vs. Pooled Top 500

Table 1 and Figures 1-2 compare cap-weighted cluster-stratified ML-SPT against pooled Top-500 SPT over the full 61-year sample (1964-2024) and the modern mega-cap concentration era (2013-2024), benchmarked against the exact same Top-500 cap-weighted index.

| Portfolio vs. exact Top-500 MKT | Rebal. & TC | 1964-2024 Act. (%) | IR | Sharpe | Rel. MDD (%) | Turnover | 2013-2024 Act. (%) |
| :--- | :--- | ---: | ---: | ---: | ---: | ---: | ---: |
| `Pooled Div-0.50` (standard Top 500) | Daily, 0 bp | +0.48 | +0.19 | 0.45 | -15.9 | 0.73x | -1.24 |
| `Strat-PCAKM Div-0.50` (ML-stratified) | Daily, 0 bp | +0.34 | +0.34 | 0.44 | -6.3 | 0.62x | -0.32 |
| `Strat-Ward Div-0.50` (ML-stratified) | Daily, 0 bp | +0.37 | **+0.39** | 0.44 | **-4.4** | **0.61x** | **-0.14** |
| `Pooled EW` (standard Top 500) | Daily, 0 bp | +1.03 | +0.26 | 0.47 | -22.3 | 1.55x | -1.70 |
| `Strat-PCAKM EW` (ML-stratified) | Daily, 0 bp | +0.75 | +0.38 | 0.46 | -10.3 | 1.27x | -0.50 |
| `Strat-Ward EW` (ML-stratified) | Daily, 0 bp | +0.78 | **+0.42** | 0.46 | **-10.0** | **1.27x** | **-0.32** |
| `Pooled Div-0.50` | Monthly, 25 bp | +0.15 | +0.06 | 0.43 | -17.6 | 0.15x | -- |
| `Strat-PCAKM Div-0.50` | Monthly, 25 bp | +0.06 | +0.08 | 0.43 | -7.4 | 0.12x | -- |
| `Strat-Ward Div-0.50` | Monthly, 25 bp | +0.09 | **+0.11** | 0.43 | **-4.9** | **0.12x** | -- |
| `Pooled EW` | Monthly, 25 bp | +0.28 | +0.08 | 0.43 | -25.8 | 0.32x | -- |
| `Strat-PCAKM EW` | Monthly, 25 bp | +0.12 | +0.08 | 0.43 | -12.6 | 0.25x | -- |
| `Strat-Ward EW` | Monthly, 25 bp | +0.17 | **+0.12** | 0.43 | **-10.6** | **0.25x** | -- |

*Notes to Table 1.* Strictly out-of-sample CRSP Top-500 backtests (1964-2024, $N = 15,355$ trading days). All portfolios are evaluated against the exact same Top-500 cap-weighted index (`CAGR 10.39%`, `Sharpe 0.42`). Turnover is annualized one-way turnover; Rel. MDD is maximum peak-to-trough drawdown of cumulative relative wealth $V_t$.

![Ward cluster-stratified ML-SPT slashes relative drawdown while preserving active return](figures/fig1_stratified_vs_pooled_wealth.png)

*Figure 1.* Cumulative relative wealth $V_t$ (log scale) against CRSP Top 500 (1964-2024) for pooled Top-500 SPT (dashed) versus Ward cluster-stratified ML-SPT (solid) for both diversity-0.5 (blue) and equal-weight (purple).

![Cluster stratification doubles Information ratio and cuts drawdown by up to 72 percent](figures/fig2_ir_and_drawdown_comparison.png)

*Figure 2.* Information ratio (Panel A) and maximum relative drawdown magnitude (Panel B) against CRSP Top 500 (1964-2024, daily gross) for pooled Top-500 SPT versus PCA-KMeans and Hierarchical Ward cluster-stratified SPT.

The risk-adjusted gain from ML cluster stratification is large and consistent across rebalancing frequencies and cost assumptions. Under daily rebalancing, `Strat-Ward Div-0.50` keeps 77% of pooled active return (+0.37% vs. +0.48%/yr) while more than doubling the Information ratio (+0.19 to +0.39), slashing relative max drawdown by 72% (-15.9% down to -4.4%), lowering turnover (0.61x vs. 0.73x), and cutting 2013-2024 mega-cap drag from -1.24%/yr to -0.14%/yr. Under monthly rebalancing net of 25 bps, `Strat-Ward` nearly doubles the Information ratio of diversity-0.5 (+0.06 to +0.11) and cuts relative drawdown from -17.6% to -4.9% at just 0.12x annual turnover. Equal-weighting across all valid ML clusters (`AllAvg`, Table 2) raises Information ratios even further to +0.49 to +0.51 for diversity-0.5 and +0.55 to +0.56 for equal-weight (Sharpe 0.49-0.50).

## 3. Single-Cluster ML Selection and Adaptive Clock Choice

Table 2 and Figure 3 compare picking a single "fastest-clock, low-drift" cluster (`Best`) against the equal-weighted average across all valid ML clusters (`AllAvg`).

| ML method & deployment (1964-2024, daily gross) | Avg $d$ / $K$ | Div-0.5 Act. (%) | Div-0.5 IR | Win (%) | Drift (%) | Clock (%) | EW Act. (%) | EW IR | Adapt. $\alpha^{\ast}$ IR |
| :--- | :---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| `PCA-KMeans` (all clusters avg) | $K = 11.3$ | +0.43 | **+0.51** | -- | -1.31 | +1.71 | +0.94 | **+0.56** | -- |
| `Hier-Ward` (all clusters avg) | $K = 10.3$ | +0.41 | +0.49 | -- | **-1.27** | +1.65 | +0.91 | +0.55 | -- |
| `Spectral-Graph` (all clusters avg) | $K = 11.6$ | +0.32 | +0.41 | -- | -1.34 | +1.63 | +0.71 | +0.45 | -- |
| `GMM-Core` (all clusters avg) | $K = 10.0$ | +0.32 | +0.35 | -- | -1.36 | +1.66 | +0.74 | +0.40 | -- |
| `GMM-Core` (best single cluster) | $d = 31.9$ | **+0.51** | +0.24 | **70.5** | -2.05 | +2.53 | **+0.92** | +0.24 | **+0.26** |
| `Spectral-Graph` (best single cluster) | $d = 40.9$ | +0.31 | +0.16 | 63.9 | -1.90 | +2.18 | +0.57 | +0.16 | +0.21 |
| `Hier-Ward` (best single cluster) | $d = 38.5$ | +0.23 | +0.13 | 63.9 | -2.27 | +2.48 | +0.52 | +0.15 | +0.10 |
| `PCA-KMeans` (best single cluster) | $d = 37.5$ | +0.24 | +0.07 | 57.4 | -2.38 | +2.60 | +0.64 | +0.13 | +0.03 |

*Notes to Table 2.* Strictly out-of-sample CRSP Top-500 ML peer clusters (1964-2024, $N = 61$ annual partitions). Drift and Clock columns decompose annualized $\log V_T$ for `Mult_Div50`. Adaptive $\alpha^{\ast}$ chooses $\alpha \in \{0.25, 0.50, 0.75, 1.00, 1.50, 2.00\}$ ex ante to minimize lagged worst-case horizon $G_\alpha(u_d)/A_{y-1}^{(\alpha)}$.

![Single fastest-clock clusters suffer higher drift than full-partition ML averages](figures/fig3_single_cluster_ml_decomposition.png)

*Figure 3.* Master Formula decomposition of annualized $\log V_T$ for `Mult_Div50` comparing full-partition ML averages (`AllAvg`) against single fastest-clock clusters (`Best`).

Figure 3 explains why full-partition stratification beats single-cluster picking. Picking the single highest-clock cluster concentrates into the single most volatile corner of the market, pushing out-of-sample diversity drift from -1.3%/yr down to -1.9% to -2.4%/yr. Only `GMM-Core` partially mitigates this selection bias by stripping out ambiguous boundary stocks ($p < 0.70$), achieving a 70.5% annual win rate, +0.51%/yr active return, and staying positive under monthly rebalancing net of 25 bps (+0.11%/yr). Inside selected clusters, adaptive clock choice picks $\alpha^{\ast} = 0.75$ in 56 of 61 years and $\alpha^{\ast} = 0.50$ in 5 of 61 years (matching Question 8's optimal exponent for $d \approx 35$) and raises `GMM-Core`'s Information ratio from +0.24 to +0.26 with lower turnover.

## 4. Reproducibility and Scope

All tables and figures are reproduced by running `python ml-peer-clusters/run_ml_clusters.py` followed by `python ml-peer-clusters/make_figures.py` against the local WRDS CRSP and Fama-French mirrors. Summary CSVs are stored in [results/](results/). All clustering models use fixed $K = 12$ and linear proportional trading-cost sensitivity without endogenous price impact.
