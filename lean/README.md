# Lean 4 Verification

This single Lake workspace (`leanprover/lean4:v4.37.1`, zero external dependencies) holds machine-checked Lean 4 formalizations of the algebraic and discrete pathwise cores for the five open problems.

## Build

```powershell
cd lean
lake build
```

## Modules

- [RelativeArbitrage/Q1.lean](RelativeArbitrage/Q1.lean) (compiled, zero `sorry`): Self-financing planar holdings identities, long-only holdings from concavity, guaranteed gain lower bound, Vovk adjacent-grid squared-displacement difference identity, Vovk square-identity telescoping hedge, and static quadratic vertex-tie sharpness at $T = 2/3$.
- `RelativeArbitrage/Q2.lean` (planned): Independent $d \ge 4$ polynomial bound $W(x)$ and balanced-polytope tangent identities.
- `RelativeArbitrage/Q3.lean` (planned): Polynomial identities ($D$, $N$) and the 133-coefficient negativity check for $s^{15}C$.
- `RelativeArbitrage/Q4.lean` (planned): Weight-ceiling cosine inequality (Theorem 3) and reciprocal-cap radius/angle formulas.
- `RelativeArbitrage/RankImpact.lean` (planned): Two-asset clipping equivalence, discrete linear-book block execution (6.1), and piecewise-affine concavity of $f_y(d)$.
