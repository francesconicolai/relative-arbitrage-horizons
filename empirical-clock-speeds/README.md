# Question 8: Which Volatility Clocks Run Fastest in U.S. Equities? Evidence from CRSP (1963-2024)

## Documents

- [empirical-result.md](empirical-result.md): Full empirical study of scale-free volatility-clock speeds across U.S. equities (CRSP daily common stocks, 1963-2024), covering market-cap Top-$d$ universes, historical decades, random multi-year periods, random stock groups across three sampling pools, fixed-$d$ size tiers, industry sectors, and a homogeneous-market decomposition.
- [empirical-result.pdf](empirical-result.pdf) (source: [empirical-result.tex](empirical-result.tex)): Compiled PDF version with embedded vector figures.
- [analyze_crsp.py](analyze_crsp.py): Reproducible DuckDB/Python script computing all six empirical modules from the local WRDS CRSP daily mirror (`dsf`, `dsenames`, `dsedelist`) and writing summary tables into [results/](results/).
- [make_figures.py](make_figures.py) (using [paperfig.py](paperfig.py)): Generates the four publication figures in [figures/](figures/).
