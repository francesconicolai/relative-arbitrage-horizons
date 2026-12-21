# Question 4: Which Extra Market Constraints Shorten the Horizon?

## Documents

- [q4-result.md](q4-result.md): Full Markdown statement of Question 4, the linear occupation-measure test (Theorem 1), concentration/cap/movement thresholds (Theorems 2, 3, 7, 9), covariance and physical-probability results (Theorems 4, 5, 6, 10), and the Lean 4 formalization boundary.
- [q4-result.pdf](q4-result.pdf) (source: [q4-result.tex](q4-result.tex)): Compiled PDF version.
- [verify.py](verify.py): Checks the four-name half-cap $M(K_{1/2}) = 1/(2\pi)$, three-asset net-movement ratios, and the synthetic cosine check. Run with `python q4-observable-restrictions/verify.py`.

## Verification and next steps

- Lean 4 formalization: [../lean/RelativeArbitrage/Q4.lean](../lean/RelativeArbitrage/Q4.lean) (builds with `lake build`, zero `sorry`, 8 theorems).
- Explanation: piece-by-piece study walkthrough in `explanation.md`.
