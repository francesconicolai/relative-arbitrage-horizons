# Question 10: Can Unsupervised Machine Learning Discover Low-Drift SPT Peer Groups?

## Documents

- [ml-result.md](ml-result.md): Full out-of-sample empirical study (CRSP Top 500, 1964-2024) testing four unsupervised ML clustering algorithms (`PCA-KMeans`, `Hier-Ward`, `Spectral-Graph`, and `GMM-Core`), adaptive ex-ante clock selection $\alpha^{\ast}$, and cap-weighted cluster-stratified SPT portfolios ($\pi_i^{\mathrm{ML\text{-}SPT}} = W_c(t)\,\pi_i^{(c)}(t)$) directly against the Top-500 cap-weighted index.
- [ml-result.pdf](ml-result.pdf) (source: [ml-result.tex](ml-result.tex)): Compiled PDF version with embedded vector figures.
- [run_ml_clusters.py](run_ml_clusters.py): Reproducible DuckDB/scikit-learn/Python script running all strictly out-of-sample clustering and portfolio backtests and saving summary tables into [results/](results/).
- [make_figures.py](make_figures.py) (using [paperfig.py](paperfig.py)): Generates the three publication figures in [figures/](figures/).
