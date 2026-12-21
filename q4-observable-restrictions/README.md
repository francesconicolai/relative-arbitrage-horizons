# Question 4: Observable Restrictions and Sharp Horizons

## Question

Which additional observable restrictions on market weights, covariance shapes, or net movement strictly shorten the critical relative arbitrage horizon, and by how much?

## Proposed result (Draft F)

1. **General linear feasibility test (Theorem 1):** For compact state restrictions with convex characteristic fibers, existence of a no-arbitrage martingale witness is equivalent to a linear occupation-measure feasibility system (via Trevisan's superposition principle); infeasibility yields a separating polynomial generating a single long-only strong relative arbitrage.
2. **Concentration and weight caps (Theorems 2-3):** Under a Herfindahl band $\ell \le \sum_i \mu_i^2 \le h$ ($1/d \le \ell < h \le 1/2$), the sharp free-start horizon is $h - \ell$ (and $h - C(\mu_0)$ for a fixed start). Under reciprocal caps $\max_i \mu_i \le 1/k$ ($1 \le k < d$), the balanced-polytope theorem gives $(1/k - 1/d)\sin(\alpha_k)/\alpha_k$, with $\cos\alpha_k = 1 - d/[k(d-k)]$.
3. **Covariance dispersion and net movement (Theorems 4, 7, 10):** For a compact convex set $\mathcal{C}$ of trace-one covariance shapes, the horizon is zero if and only if some fixed unit vector $q$ satisfies $\min_{a \in \mathcal{C}} q^\top a q > 0$. Full rank without a uniform eigenvalue bound leaves $M_d$ unchanged, while an eigenvalue ceiling $a \le \rho I$ ($\rho < 1$) strictly lowers $M_d$. A terminal one-way displacement cap $\frac{1}{2}\|\mu_T - \mu_0\|_1 \le L \le 1/3$ has free-start threshold $3\sqrt{3}L^2/\pi$.
4. **Physical-probability restrictions (Theorems 5-6):** Characterizes the closure of attainable physical expectations of continuous path statistics under no arbitrage via paths satisfying $v(\gamma_s) \ge S - s$, showing why an expectation bound on concentration can leave the horizon unchanged when a hard cap shortens it.

## Contents

- Place Draft F PDF here.
- [verify.py](verify.py): Checks the four-name half-cap $M(K_{1/2}) = 1/(2\pi)$, the three-asset net-movement ratios, and the synthetic cosine check in Draft F Section 15. Run with `python q4-observable-restrictions/verify.py`.
- Lean 4 target: [../lean/](../lean/) (`ObservableRestrictions.lean` for Theorem 3's cosine bound and the balanced-polytope radius/angle formulas).
- Explanation: add piece-by-piece walkthrough notes in `explanation.md`.
