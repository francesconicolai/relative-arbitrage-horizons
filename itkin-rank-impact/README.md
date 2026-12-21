# Itkin (2026, Remark 4.3): Rank Portfolios with Endogenous Price Impact

## Question

In a market with endogenous price impact (Itkin 2026, arXiv:2506.07993v3, Remark 4.3), rank-based portfolio rules switch names discontinuously at rank collisions, while the self-financing condition involves quadratic variations of holdings. Can the bottom-rank additive generator be constructed as a continuous, self-financing trading rule through multiple collisions, and what happens to collision local time, smooth approximations, and trading capacity?

## Proposed result (Rank-impact manuscript)

1. **Master equation and continuous holdings (Theorem 3.1):** For constant positive diagonal linear impact with exponential decay, replacing the discontinuous rank gradient by its full supporting face leads to a convex projection $F(c, x, b)$ and a locally $C^{1,1}$ scalar inversion $c = \chi(U, X, b)$ that enforce exact self-financing. Holdings are continuous semimartingales, observed gap local time cancels, and the growth term is $dc = d\Gamma = \frac{1}{2M}\sum_i D_i d[u_i]$.
2. **Exact positivity boundary (Corollary 3.3):** Constant-exposure rank generation preserves strictly positive observed prices for every strictly positive continuous semimartingale input if and only if all decay rates agree; for any unequal rates $\rho_i < \rho_j$, a deterministic finite-variation counterexample hits zero observed capitalization.
3. **Smooth approximations and joint limits (Theorems 4.1, 4.4, 5.1; Proposition 5.4):** Concave smooth approximations converge before exit given consistent initialization. For log-sum-exp (Gibbs) smoothing at fixed impact, curvature growth vanishes and impact growth converges to $\Gamma$. In the joint small-impact and smoothing limit $\varepsilon/\delta \to \eta \in [0, \infty]$, reflection at ties produces a continuum of limiting wealths indexed by $\eta$.
4. **Round-trip payoff and dollar capacity (Theorems 6.1, 7.1; Proposition 7.2):** In a two-stock round trip with permanent impact, fundamental dollar outperformance saturates above a finite fund size, and positive accounting growth can coexist with a realized trading loss. Under an Ornstein-Uhlenbeck fundamental model, the full bottom-rank rule is optimal when $\gamma\sigma^2 \le \kappa d$, and expected dollar capacity is concave and saturates at $d_* = r / \min(\alpha, 1 - \alpha)$.
5. **Extensions (Appendices A-B):** The projection construction extends to concave functions smooth in ranked coordinates (Theorem A.1) and locally to smooth nonlinear transient impact with memory kernels (Theorem B.1).

## Contents

- Place the *Rank portfolios with endogenous price impact* PDF here.
- [verify.py](verify.py): Independently verifies Example 4.3 (smooth Gibbs approximation hitting zero observed price while fundamentals remain strictly positive) and Proposition 7.2 (nondecreasing, concave piecewise-affine capacity $f_y(d)$). Run with `python itkin-rank-impact/verify.py`.
- Lean 4 target: [../lean/](../lean/) (`RankImpact.lean` for two-asset clipping, discrete linear-book block execution (6.1), and concavity of $f_y(d)$).
- Explanation: add piece-by-piece walkthrough notes in `explanation.md`.
