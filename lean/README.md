# Lean 4 Formalization

This folder holds Lean 4 formalizations of the self-contained algebraic, convex-analytic, and discrete-time cores of the project.

## Strategy

Full continuous-time stochastic calculus (Ito integrals, local times, Doob-Meyer decompositions) and Crandall-Ishii viscosity comparison are heavy to build from scratch in Lean 4. To get immediate, honest machine verification while learning the mathematics, we split each theorem into:

1. **Formalized in Lean 4:** Finite-dimensional algebraic identities, convex projections, discrete telescoping inequalities, tangent-balance lemmas, and polynomial sign certificates.
2. **Checked analytically and in Python:** Continuous-time limit passages, stochastic integration, and numerical quadrature.

## Planned modules

- `Drawdown.lean`: Sharp 5% drawdown cap and discrete compounding identity.
- `CapitalAllocation.lean`: Multi-manager platform constraints, cyclic monotonicity bound, and Bregman dispersion identity.
- `VovkHedge.lean`: Adjacent displacement-grid telescoping identity and square-identity hedge.
- `SimplexGeometry.lean`: Independent $d \ge 4$ bound $W(x)$ and balanced-polytope cosine inequalities.
- `EntropyCertificate.lean`: Polynomial identities and 133-coefficient negativity check for $T_3$.
- `RankImpact.lean`: Two-asset clipping, discrete linear-book execution identity, and piecewise-affine concavity of $f_y(d)$.
