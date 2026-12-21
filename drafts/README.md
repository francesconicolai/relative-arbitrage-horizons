# Drafts and Audit Index

Place the source PDFs and TeX files in this folder.

## Document inventory

1. **Bundle 1 (85 pages, dated 20 Dec 2026):**
   - `Overview` (pp. 1-11): *The four questions of Larsson and Ruf: What the proofs establish and what remains open*.
   - `Draft A` (pp. 12-19): *Universal portfolio generation and the volatility clock* (LR Q1).
   - `Draft B` (pp. 20-30): *Universal portfolios with three assets: Proof audit and prior work* (LR Q1 referee report).
   - `Draft C` (pp. 31-41): *Universal path-dependent relative arbitrage: The role of the investment horizon* (LR Q1).
   - `Draft D` (pp. 42-51): *Critical horizons for relative arbitrage on the simplex* (LR Q2).
   - `Draft F` (pp. 52-72): *Observable restrictions and sharp relative arbitrage horizons* (LR Q4).
   - `Portfolio Risk` (pp. 73-78): *Maximum exposure under a 5% drawdown limit*.
   - `Capital Allocation` (pp. 79-85): *How much risk can a multi-manager fund redeploy?*
2. **Bundle 2 (25 pages, dated 20 Dec 2026):**
   - `Rank Impact`: *Rank portfolios with endogenous price impact: Continuous holdings, collision occupation and trading capacity*.
3. **Bundle 3 (17 pages, dated 20 Dec 2026):**
   - `Draft E`: *Entropy horizons and geometric flows in relative arbitrage* (LR Q3).

## Minor editorial items noted during initial check

- **Draft B, p. 3 (Bundle 1, p. 22):** Under "Clocks and wealth", the phrase "implementation on page 10" points to Draft A's wealth-feedback paragraph, which is on page 8 of Draft A (page 10 is where Draft B discusses it).
- **Notation consistency across drafts:** Draft F writes $H(x) = \sum x_i^2$ for the Herfindahl index, while the Overview and Draft E use $H(x) = -\sum x_i \log x_i$ for Shannon entropy and $C(x) = \sum x_i^2$ for Herfindahl.
- **Draft A vs. Draft B at $T = 2/3$:** Draft B (Section 8) strengthens the multiplicative obstruction at $T = 2/3$ to strictly interior markets; folding this into Draft A Section 8 would sharpen Theorem 2's multiplicative corollary.
- **Missing external code scripts:** `restricted_arbitrage.py` (Draft F, p. 15), `rank_execution.py` (Rank Impact, p. 20), and `verify_entropy_bounds.py` (Draft E, p. 16) are referenced in the PDFs; core numerical and symbolic checks have been recreated in `../scripts/`.
