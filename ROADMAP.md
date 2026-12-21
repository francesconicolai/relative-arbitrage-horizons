# Study and Formalization Roadmap

This roadmap orders the material from self-contained finite-dimensional algebra and convexity up to continuous-time stochastic calculus and geometric PDEs. Each rung pairs a conceptual study unit with a concrete Lean 4 formalization target.

## Rung 1: Drawdown caps and multi-manager risk allocation
- **Source:** Portfolio Risk note (5% drawdown limit) and Capital Allocation note (multi-manager redeployment).
- **Concepts to master:** Running-peak constraints, inherited vs. reset loss budgets, Rockafellar cyclic monotonicity, Bregman divergence attribution.
- **Lean 4 target (`Drawdown.lean`, `CapitalAllocation.lean`):**
  - Sharp discrete drawdown cap $k_{\max}(V, H, x)$ and compounding identity $V_{i+1} = B_i(f(x_{i+1}) + \delta(\Delta x_i)^2)$.
  - Platform constraints (Proposition 1) and the cyclic-monotonicity sufficiency bound (Proposition 2).
  - Quadratic dispersion-tilt Bregman identity $D_F(x', x) = \frac{\eta}{2}\operatorname{Var}_b(\Delta x)$.

## Rung 2: Pathwise quadratic variation and Vovk's discrete hedge (LR Q1)
- **Source:** Draft A (Sections 1-3), Draft B (Sections 2-4, 9), Draft C (Sections 2-4, 8-9).
- **Concepts to master:** Self-financing holdings in market-weight coordinates, why cumulative quadratic variation beats calendar time, why static generators fail for $T \le 2/3$, and Vovk's pathwise square-identity hedge.
- **Lean 4 target (`VovkHedge.lean`):**
  - Exact telescoping identity on adjacent displacement grids ($D = q_{m+1} - q_m$, $\Delta D = 2(a_m - a_{m+1})\cdot \Delta X$).
  - Nonnegativity and payoff bound $(Cd^2 + D^2 - \sum(\Delta D)^2)/\beta_m^2 \ge D^2/\beta_m^2$.

## Rung 3: Simplex geometry and quantitative bounds (LR Q2 & Q4)
- **Source:** Overview p. 4, Draft D (Sections 2-10), Draft F (Sections 6-9, 12, 16-20).
- **Concepts to master:** Minimum curvature flow and martingale exit times, tangent-balance identities on regular polytopes, Herfindahl concentration budgets, and covariance-dispersion phase boundaries.
- **Lean 4 target (`SimplexGeometry.lean`):**
  - Independent $d \ge 4$ polynomial bound $W(x)$ (nonnegativity and tangent Hessian estimate).
  - Balanced-polytope tangent sum $\sum_{j \ne i} q_{ij} = 0$ and the weight-ceiling cosine bound (Draft F, Theorem 3).
  - Reciprocal-cap radius and angle formulas for $K_{1/k}$.

## Rung 4: Entropy bounds and polynomial certificates (LR Q3)
- **Source:** Draft E (Sections 1-16).
- **Concepts to master:** Facewise Fisher-Rao clock, Jensen-gap compactness, deterministic splitting games, and affine vs. Levi-Civita Hessians.
- **Lean 4 target (`EntropyCertificate.lean`):**
  - Exact polynomial identities for $D$, $N$, and the 133-coefficient negativity certificate of $s^{15}C$ (Section 10).
  - Elementary bounds $H \ge 2(\log 2)Q$ and $0 \le H - P_n \le d/(n+1)$.

## Rung 5: Rank portfolios with endogenous price impact
- **Source:** *Rank portfolios with endogenous price impact* (Sections 1-8, Appendices A-C).
- **Concepts to master:** Convex projection $F(c, x, b)$ and $C^{1,1}$ scalar inversion, why local time cancels under endogenous impact, Gibbs smoothing limits ($\varepsilon/\delta \to \eta$), and dollar capacity saturation.
- **Lean 4 target (`RankImpact.lean`):**
  - Two-asset clipping equivalence (Section 2) and discrete linear-book block identity (Section 6.1).
  - Piecewise-affine concavity of $f_y(d) = y^\top \operatorname{proj}_{d K_0}(y)$ (Proposition 7.2).
