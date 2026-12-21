# Question 2: How Fast Can You Beat a Market with Four or More Stocks?

## Documents

- [q2-result.md](q2-result.md): Full Markdown statement of Question 2, the PDE-free elementary bounds (Theorem 1), the sharp upper bound (proved directly via locally enclosing balls and optional sampling, and verified independently via viscosity comparison) plus the proposed matching lower bound (Theorem 2), and the Lean 4 formalization boundary.
- [q2-result.pdf](q2-result.pdf) (source: [q2-result.tex](q2-result.tex)): Compiled PDF version.
- [verify.py](verify.py): Independently checks the $d \ge 4$ elementary bound, the 15-digit $B_d$ table, and the $O(d^{-3})$ asymptotics. Run with `python q2-simplex-dimensions/verify.py`.

## Verification and next steps

- Lean 4 formalization: [../lean/RelativeArbitrage/Q2.lean](../lean/RelativeArbitrage/Q2.lean) (builds with `lake build`, zero `sorry`, audited under the FormalEcon-Lean ledger in [../lean/ledger/STATUS.md](../lean/ledger/STATUS.md)).
- Explanation: piece-by-piece study walkthrough in `explanation.md`.
