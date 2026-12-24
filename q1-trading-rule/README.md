# Question 1: Can One Trading Rule Beat Every Market?

## Documents

- [q1-result.md](q1-result.md): Full Markdown statement of Question 1 and the three-part result with proof outlines.
- [q1-result.pdf](q1-result.pdf) (source: [q1-result.tex](q1-result.tex)): Compiled PDF version.

## Summary

With three stocks and cumulative quadratic variation $A_t = \sum_{i=1}^3 [\mu_i]_t \ge t$, Larsson and Ruf (2021) proved that every sufficiently volatile market admits relative arbitrage above $T_{\ast} = \sqrt{3}/(2\pi) \approx 0.2757$, while their static quadratic generator works across all markets only above $2/3 \approx 0.6667$.

1. **Positive result (Theorem 1):** For every fixed deadline $T > T_{\ast}$, one single long-only strategy beats every admissible market when it tracks both current weights $\mu_t$ and cumulative realized volatility $A_t$.
2. **Obstruction below $2/3$ (Theorem 2):** Any deterministic rule depending only on current weights and calendar time fails to guarantee relative arbitrage across all markets for $T \le 2/3$.
3. **Deadline dependence (Theorem 3):** No single rule can guarantee outperformance at every horizon $T > T_{\ast}$ simultaneously without fixing a deadline in advance.

## Verification and next steps

- Lean 4 formalization: [../lean/RelativeArbitrage/Q1.lean](../lean/RelativeArbitrage/Q1.lean) (builds with `lake build`, zero `sorry`).
- Explanation: piece-by-piece study walkthrough in `explanation.md`.
