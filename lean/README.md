# Lean 4 Verification

This single Lake workspace (`leanprover/lean4:v4.37.1`, zero external dependencies) holds machine-checked Lean 4 formalizations of the finite-dimensional algebraic, convex-analytic, and discrete pathwise cores across the repository's open problems (76 public compiled theorems, zero `sorry`), all audited under the FormalEcon-Lean ledger in [ledger/STATUS.md](ledger/STATUS.md).

## Build

```powershell
cd lean
lake build
```

## Modules

- [RelativeArbitrage/Q1.lean](RelativeArbitrage/Q1.lean) (compiled, zero `sorry`, 15 theorems, FormalEcon-Lean audited `PASS`): Formalizes the algebraic and discrete cores of **both** proofs of Question 1 Theorem 1 (Proof 1: curve-shortening exponential generator and Vovk adjacent-grid telescoping hedge; Proof 2: Brownian exit-time binary-tree midpoint convexity, second-difference Hessian lower bound, compensator nonnegativity, long-only holdings, and gain bound) plus the $T = 2/3$ vertex-tie sharpness of Theorem 2.
- [RelativeArbitrage/Q2.lean](RelativeArbitrage/Q2.lean) (compiled, zero `sorry`, 12 theorems, FormalEcon-Lean audited `PASS`): Formalizes the algebraic and geometric cores of Question 2 Theorem 1 (exact rational tangent Hessian bound, strict improvement over $1 - 1/d$ for $d \ge 4$, and $d = 4$ enclosure) and Theorem 2 ($(R^2\sin\alpha)^2 = 1 - 2/d$, shared-ray tangent balance, Tso's curvature bound $Q_t \le Q^2(1 - ak/2)$, the direct enclosing-ball local containment, speed $r/(cP) < 1$, and localized optional-sampling contradiction, plus the independent viscosity supersolution Hessian cancellations).
- [RelativeArbitrage/Q3.lean](RelativeArbitrage/Q3.lean) (compiled, zero `sorry`, 10 theorems, FormalEcon-Lean audited `PASS`): Formalizes the splitting-game $G_n$ cancellation (Section 6), Fisher-Rao correction zero-sum (Section 8), Section 10 tangency, $D$, branch ratio, and rational integrand identities, Section 16 quadrature normalization bounds, and Section 12 large-$d$ barrier inequalities.
- [RelativeArbitrage/Q4.lean](RelativeArbitrage/Q4.lean) (compiled, zero `sorry`, 23 theorems, FormalEcon-Lean audited `PASS` / `PASS-WITH-RECORD-FIX` fixed): Formalizes Theorem 1 long-only scaling, Theorem 2 Herfindahl holdings value and nonnegativity, Theorem 3 weight-ceiling support expansion, Section 7 reciprocal-cap radius/cosine identities, Theorem 10 eigenvalue-ceiling optimization, Section 13 discrete squared-distance telescoping, 10 deterministic lemmas supporting Theorem 6's discontinuity and expected-maximum invariance (`herfindahl_centering` through `cap_horizon_dichotomy`), and 5 algebraic core lemmas for the bounded pricing kernel and peak concentration follow-up (`bounded_kernel_necessary_bound` through `peak_schur_complement_iff`).
- [RelativeArbitrage/RankImpact.lean](RelativeArbitrage/RankImpact.lean) (compiled, zero `sorry`, 8 theorems, FormalEcon-Lean audited `PASS-WITH-RECORD-FIX` fixed): Formalizes two-asset clipping optimality (Section 2), two-asset orthogonal-projector pair-sum formula (3.4), discrete linear-book block execution (6.1), round-trip $M^2$ identity and martingale drag (Theorem 6.1), cash-settlement and OU financing identities (Theorem 7.1), and free-set slope bounds (Proposition 7.2).
- [RelativeArbitrage/DiversityClocks.lean](RelativeArbitrage/DiversityClocks.lean) (compiled, zero `sorry`, 8 theorems, FormalEcon-Lean audited `PASS`): Formalizes the Question 7 $\alpha = 0$ linear volatility envelope (Theorem 1), three-coordinate skew-gradient tangency/orthogonality and geometric-mean $R_d$ sum-of-squares decomposition and strict concavity for $d \ge 3$ (Theorem 2), general finite-support Popoviciu variance bound (Theorem 3), stopped-martingale linear diversity cancellation, Markov stopping-duration contradiction, and exact rational Herfindahl gap certificate $c(2) \ge 1/96$ (Theorem 4).

## Why some parts cannot be formalized in Lean 4 yet

Lean 4 and Mathlib are strong for algebra, finite-dimensional inequalities, and discrete-time reasoning, while three analytical layers used in these papers are not yet available as mature Mathlib libraries:

1. **Continuous-time stochastic calculus:** Full continuous semimartingale theory (Ito's formula for $C^2$ functions of semimartingales, quadratic variation $[X]_t$, Doob-Meyer decompositions, stochastic exponentials, local times, reflected Brownian motion, and Brownian taboo diffusions) is not yet available as a unified library in Mathlib.
2. **Geometric PDE regularity and viscosity solutions:** Curve-shortening flow interior regularity ($w \in C(K) \cap C^3(D)$), arrival-time Hessian estimates, and Crandall-Ishii viscosity comparison are outside current Mathlib PDE infrastructure.
3. **Weak convergence on continuous path space:** Prokhorov's theorem on $C([0, S], \mathbb{R}^d)$, Burkholder-Davis-Gundy fourth-moment tightness, and martingale-problem stability (used in Proof 2 of Question 1 to extract the uniform exit probability $\delta > 0$) are not yet packaged in Mathlib.

Splitting each theorem cleanly into a **Lean-verified algebraic/discrete core** and a **paper-verified continuous-time/PDE layer** keeps the verification boundary explicit and lets us machine-check every sign, holding formula, and telescoping bound today.
