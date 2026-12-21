# Question 3: What Changes If Volatility Is Measured by Shannon Entropy?

## Documents

- [q3-result.md](q3-result.md): Full Markdown statement of Question 3, the facewise Fisher-Rao PDE and splitting game (Theorems 1-2), the quantitative three-stock and large-$d$ bounds, and the Lean 4 formalization boundary.
- [q3-result.pdf](q3-result.pdf) (source: [q3-result.tex](q3-result.tex)): Compiled PDF version.
- [verify.py](verify.py): Uses SymPy to independently verify Section 9 $d = 3$ roots, all Section 10 polynomial identities (including all 133 negative coefficients of $s^{15}C$), and the lower-bound integral. Run with `python q3-entropy-horizons/verify.py`.

## Verification and next steps

- Lean 4 formalization: [../lean/RelativeArbitrage/Q3.lean](../lean/RelativeArbitrage/Q3.lean) (builds with `lake build`, zero `sorry`, 10 theorems).
- Explanation: piece-by-piece study walkthrough in `explanation.md`.
