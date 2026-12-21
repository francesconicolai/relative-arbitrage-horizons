# Itkin (2026, Remark 4.3): Rank Portfolios with Endogenous Price Impact

## Documents

- [itkin-result.md](itkin-result.md): Full Markdown statement of the Itkin (2026, Remark 4.3) problem, endogenous continuous holdings and positivity boundary (Theorem 3.1, Corollary 3.3), smoothing limits (Theorems 4.1, 4.4, 5.1; Proposition 5.4), round-trip capacity and OU optimal intensity (Theorems 6.1, 7.1; Proposition 7.2), and the Lean 4 formalization boundary.
- [itkin-result.pdf](itkin-result.pdf) (source: [itkin-result.tex](itkin-result.tex)): Compiled PDF version.
- [verify.py](verify.py): Independently checks Example 4.3 (smooth Gibbs exit) and Proposition 7.2 (piecewise-affine concavity of $f_y(d)$). Run with `python itkin-rank-impact/verify.py`.

## Verification and next steps

- Lean 4 formalization: [../lean/RelativeArbitrage/RankImpact.lean](../lean/RelativeArbitrage/RankImpact.lean) (builds with `lake build`, zero `sorry`, 8 theorems).
- Explanation: piece-by-piece study walkthrough in `explanation.md`.
