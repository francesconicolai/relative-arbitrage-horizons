# Lean 4 Verification

This single Lake workspace holds the Lean 4 formalizations for the four Larsson and Ruf (2021, Section 6) questions and the Itkin (2026, Remark 4.3) rank-impact problem so that Mathlib is built once and shared across modules.

## Planned modules

- `VovkHedge.lean` (Q1): Adjacent displacement-grid telescoping identity and square-identity hedge bound.
- `SimplexGeometry.lean` (Q2): Independent $d \ge 4$ polynomial bound $W(x)$ and balanced-polytope tangent identities.
- `EntropyCertificate.lean` (Q3): Polynomial identities ($D$, $N$) and the 133-coefficient negativity check for $s^{15}C$.
- `ObservableRestrictions.lean` (Q4): Weight-ceiling cosine inequality (Theorem 3) and reciprocal-cap radius/angle formulas.
- `RankImpact.lean` (Itkin): Two-asset clipping equivalence, discrete linear-book block execution (6.1), and piecewise-affine concavity of $f_y(d)$ (Proposition 7.2).
