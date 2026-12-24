# Question 7: Which Volatility Clocks Guarantee Relative Arbitrage, and When Are Simple Diversity Portfolios Optimal?

## Documents

- [diversity-result.md](diversity-result.md): Full Markdown statement of Question 7, the four-regime classification across the power volatility-clock family $A_t^{(\alpha)}$ ($\alpha \in \mathbb{R}$), the universal face-cascade sandwich and resolution of Larsson and Ruf's (2021, Section 6) geometric-mean conjecture in all dimensions (Theorem 2), the unified exponential upper bound and asymptotic optimality for $0 < \alpha \le 1$ (Theorem 3), the permanent dimension-free inefficiency gap for every $\alpha > 1$ (Theorem 4), prior-art comparison table, and the Lean 4 formalization boundary.
- [diversity-result.pdf](diversity-result.pdf) (source: [diversity-result.tex](diversity-result.tex)): Compiled PDF version.
- [verify.py](verify.py): Independently checks the $\alpha \le 0$ Lipschitz envelope, the geometric-mean three-coordinate tangent concavity identity, the pairwise merging inequality and subentropic upper-bound root, the Taylor remainder inequality and universal gap $c(\alpha) > 0$ for $\alpha > 1$, and the exact rational certificate $c(2) \ge 1/96$. Run with `python diversity-clocks/verify.py`.

## Verification

- Lean 4 formalization: [../lean/RelativeArbitrage/DiversityClocks.lean](../lean/RelativeArbitrage/DiversityClocks.lean) (builds with `lake build`, zero `sorry`, 8 theorems).
