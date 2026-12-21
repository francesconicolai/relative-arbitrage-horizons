# Which Observable Market Constraints Shorten the Time to Beat the Market?

> **What this paper does.** Standard relative-arbitrage horizons assume the market can move freely anywhere inside the simplex. Real markets often obey extra constraints on concentration, single-stock weights, covariance structure, or net weight movement. We build a general linear-programming test over occupation measures that decides, for any compact state and convex covariance constraint, whether a no-arbitrage market can survive through a given horizon; whenever it cannot, the test outputs a single long-only strategy that beats every admissible market. We then compute exact closed-form horizons for Herfindahl concentration bands, reciprocal weight caps, net one-way movement caps, and covariance-dispersion phase boundaries, and explain why a cap on *expected* concentration can leave the horizon unchanged even when a hard cap shortens it.

## 1. The Question

In Larsson and Ruf (2021), the unrestricted critical relative arbitrage horizon on the $d$-asset simplex $\Delta_d$ under the cumulative clock $A_t = \sum_{i=1}^d [\mu_i]_t \ge \eta t$ ($\eta > 0$) is $M_d / \eta$. Real markets often obey additional observable restrictions on portfolio weights (such as concentration or single-name caps), covariance structure (such as eigenvalue bounds or effective rank), net movement, or physical-probability statistics.

Section 6 of Larsson and Ruf (2021) asks which observable restrictions strictly shorten the critical arbitrage horizon below $M_d / \eta$, and what the resulting sharp thresholds are.

## 2. Plain-Language Summary of the Answer

Setting $\eta = 1$ (divide every threshold below by $\eta$ under $A_t \ge \eta t$):

| Restriction ($d \ge 3$) | Sharp horizon or comparison |
| :--- | :--- |
| Compact state graph + convex characteristic fibers (Theorem 1) | Exact linear occupation-measure feasibility test; infeasibility gives a polynomial generating a long-only strong relative arbitrage |
| Herfindahl concentration band $\ell \le \sum_i \mu_i^2 \le h$ ($1/d \le \ell < h \le 1/2$) | $h - \ell$ (fixed start $x$: $h - \sum_i x_i^2$) |
| Reciprocal weight cap $\max_i \mu_i \le 1/k$ ($1 \le k < d$) | $(1/k - 1/d)\sin(\alpha_k)/\alpha_k$, $\cos\alpha_k = 1 - d/[k(d-k)]$ (for $d=4, k=2$: $1/(2\pi)$) |
| General weight cap $\max_i \mu_i \le m < 1$ | Strictly below $M_d$: at most $M_d - 4\delta^2(M_d - B^2)$ |
| Terminal one-way movement cap $\frac{1}{2}\|\mu_T - \mu_0\|_1 \le L \le 1/3$ (free start) | $3\sqrt{3}L^2/\pi$ |
| Compact convex covariance shape set $\mathcal{C}$ with $\min_{a \in \mathcal{C}} q^\top a q > 0$ for some unit $q$ | $0$ (necessary and sufficient for zero horizon) |
| Full instantaneous rank without a uniform eigenvalue floor | $M_d$ (no improvement) |
| Largest normalized eigenvalue at most $\rho < 1$ | Strictly below $M_d$: at most $M_d / (1 + c^2 M_d)$ |
| Physical expectation cap $\mathbb{E}_{\mathbb{P}} H(Y_{\alpha S}) \le h$ | $M_d$ (no improvement, unlike a hard cap) |

## 3. Theorem 1: Linear Characterization for Hard Restrictions

Work in intrinsic time $s \in [0, S]$ with observed state $y = (x, z)$, where $x \in \Delta_d$ denotes weights and $z$ stores a finite list of observable continuous finite-variation statistics (such as realized brackets or integrated concentration). Fix compact endpoint sets $I, F$ and a compact state-and-characteristic graph $\mathcal{D} = \{(s, y, a, b) : y \in K_s,\; (a, b) \in C(s, y)\}$ whose nonempty fibers $C(s, y)$ are convex. Define the generator $\mathcal{L}^{a,b} p = p_s + b \cdot D_z p + \frac{1}{2} a : D_{xx}^2 p$.

> **Theorem 1.** Consider probability measures $\nu_0$ on $I$, $\nu_S$ on $F$, and a nonnegative measure $m$ of mass $S$ on $\mathcal{D}$ satisfying
>
> $$
> \int p(S, y)\,d\nu_S - \int p(0, y)\,d\nu_0 - \int \mathcal{L}^{a,b} p\,dm = 0 \qquad \text{for every polynomial } p(s, x, z).
> $$
>
> This linear system is feasible if and only if a normalized martingale witness exists. If it is infeasible, some polynomial $p$ satisfies
>
> $$
> \delta = \min_F p(S, \cdot) - \max_I p(0, \cdot) - S \max_{\mathcal{D}} \mathcal{L}^{a,b} p > 0,
> $$
>
> which generates a single bounded, long-only, strong relative arbitrage in every admissible market.

### Proof outline

1. **Feasibility via superposition.** Disintegrating $m = ds\,\nu_s(dy)\,\pi_{s,y}(da, db)$ and averaging $(a, b)$ conditionally preserves graph membership by convexity of the fibers. Polynomial tests extend to smooth tests on a compact box and yield a narrowly continuous flow $\nu_s$; Trevisan's superposition principle (Theorem 2.5) produces a continuous martingale witness with marginals $\nu_s$ and characteristics $(\bar{a}, \bar{b})$.
2. **Infeasibility via polynomial separation.** Because the triples $(\nu_0, \nu_S, m)$ form a compact convex set, infeasibility holds for finitely many polynomial tests, and strict Hahn-Banach separation yields a single polynomial $p$ with $\delta > 0$.
3. **Physical-time trading.** Up to $\tau = \inf\{t : A_t \ge S\}$, hold exposure $h_t = D_x p(A_t, \mu_t, z_t)$. Ito's formula gives raw gain $G_t = \int_0^{t \wedge \tau} h \cdot d\mu = p(A_{t\wedge\tau}, \mu_{t\wedge\tau}, z_{t\wedge\tau}) - p(0, \mu_0, z_0) - \int_0^{t\wedge\tau} \mathcal{L}^{a,b} p\,dA$, valid even across flat clock intervals. With $|G_t| \le B = 2\|p\|_\infty + S\|\mathcal{L} p\|_\infty$ and $0 < \lambda < 1/(1 + B + 2\|h\|_\infty)$, the scaled wealth $V_t = 1 + \lambda G_t$ and holdings $\theta_t = V_t \mathbf{1} + \lambda(h_t - (h_t \cdot \mu_t)\mathbf{1})$ stay strictly positive and finish at $V_T \ge 1 + \lambda\delta > 1$.

## 4. Concentration, Weight Caps, and Net Movement

### Herfindahl concentration band (Theorem 2)

Let $H(x) = \sum_{i=1}^d x_i^2$. For $d \ge 3$ and $1/d \le \ell < h \le 1/2$, under $\ell \le H(\mu_t) \le h$ the sharp free-start horizon is $h - \ell$ (and $h - H(x)$ for fixed start $x$).

- **Upper bound:** Exposure $-2\mu$ gives $V_t = 1 + A_t + H(\mu_0) - H(\mu_t)$ and nonnegative holdings $\theta_i(t) = A_t + H(\mu_0) + |\mu_t - e_i|^2 \ge 0$, guaranteeing $V_T - 1 \ge S + H(\mu_0) - h$.
- **Matching martingale:** On the active face of $m$ positive weights with center $c$, $H(x) = 1/m + |x - c|^2$. While $H < 1/2$, we have $m \ge 3$, so the face has dimension at least $2$. Running a planar-rotation martingale $dZ_s = (JZ_s / |Z_s|)\,dW_s$ (with quarter-turn $J$) increases $|Z_s|^2$ at deterministic unit speed; whenever a coordinate hits $0$, restart on the smaller face (still with $m \ge 3$). After at most $d - 2$ restarts, $H(X_s) = H(x) + s$ reaches $h$ at exact time $h - H(x)$, even when $1/(d-1) < h \le 1/2$ cuts the ball by simplex faces.

### Weight caps and net movement (Theorems 3, 7, and 9)

The balanced-polytope geometric theorem (Draft F, Theorem 9) states that if $K$ satisfies $\sup_{x \in K} x \cdot n \le C\cos\psi(n) + e$ for unit vectors $\{a_i\}$ of minimum mutual angle $2b < \pi$, then $M(K) \le e^2 + 2eC(\sin b)/b + C^2(\sin b \cos b)/b$, with equality for $K = \operatorname{conv}\{R a_i\}$ when nearest-neighbor tangents balance to zero.

1. **General weight cap (Theorem 3):** For $K_m = \{x \in \Delta_d : \max_i x_i \le m\}$ ($1/d \le m < 1$) and $\delta = \min(1 - m, 1/2)$, the identity $\cos\theta + \cos(2b - \theta) = 2\cos b\cos(b - \theta) \le 2\cos b$ gives support bound $(1 - 2\delta)R\cos\theta + 2\delta B$ (with $B = R\cos b = \sqrt{1/2 - 1/d}$), yielding

$$
M(K_m) \le M_d - 4\delta^2(M_d - B^2) < M_d.
$$

2. **Exact reciprocal caps:** For $m = 1/k$ ($1 \le k < d$), vertices put $1/k$ on each $k$-subset, with centered squared radius $R_k^2 = 1/k - 1/d$, nearest-neighbor angle $\cos\alpha_k = 1 - d/[k(d - k)]$, and balanced tangents, giving $M(K_{1/k}) = (1/k - 1/d)\sin(\alpha_k)/\alpha_k$. For $d = 4, k = 2$, $M(K_{1/2}) = 1/(2\pi)$.
3. **Net one-way movement (Theorem 7):** Under $\frac{1}{2}\|\mu_T - \mu_0\|_1 \le L \le 1/3$, conditional expectation confines displacements to $L\operatorname{conv}\{e_i - e_j : i \ne j\}$ (radius $\sqrt{2}L$, nearest angle $\pi/3$, balanced tangents), giving upper bound $3\sqrt{3}L^2/\pi$, attained by a centered regular hexagon inside a three-name face.

## 5. Covariance Dispersion and Physical Probabilities

### Zero-horizon criterion and eigenvalue ceiling (Theorems 4 and 10)

On the $(d - 1)$-dimensional tangent space $E$, let $\mathcal{C}$ be a compact convex set of trace-one covariance shapes, with a bounded closed state set $K$ containing an open ball.

> **Theorem 4.** The critical horizon is zero if and only if some fixed unit vector $q$ satisfies $\min_{a \in \mathcal{C}} q^\top a q > 0$. Otherwise the horizon is at least the squared inradius of $K$ (with equality for a ball).

- **Forward trade:** For a fixed spread $Z = q \cdot \mu$ of range width $w$ with $[Z]_T \ge b_0 > 0$, trading $1 - \exp(k(Z_t - Z_0) - k^2[Z]_t/2)$ for $k > 2w/b_0$ gives strictly positive terminal gain.
- **Converse:** If every direction is killed by some $a \in \mathcal{C}$, running a Brownian integral on a fine time mesh using a Borel choice of shape killing the current radial direction gives $|X_s|^2 - s$ with terminal second moment $\le 4S\Delta \to 0$, producing a limit with $|X_s|^2 = s$ and admissible shape.
- **Eigenvalue ceilings vs. full rank (Theorem 10):** Full rank without a uniform floor leaves $M_d$ unchanged (by adding a small independent full-rank perturbation to a slightly contracted optimal martingale). By contrast, any uniform ceiling $a \le \rho I$ ($\rho < 1$) forces positive conditional orthogonal variance $(1 - \rho)\delta$ over $[T - \delta, T]$, a fourth-moment distance of order $\sqrt{\delta}$ from every simplex edge at $T - \delta$, and hence

$$
M_d(\rho) \le \frac{M_d}{1 + c^2 M_d} < M_d, \qquad c = \frac{(1 - \rho)^{3/2}}{\sqrt{6(1 + 2\rho)}}\frac{B - \sqrt{1/3 - 1/d}}{R}.
$$

### Physical-probability constraints (Theorems 5 and 6)

For $0 < S < M_d$, let $\Gamma_S$ be the set of continuous simplex paths starting at $u_d$ with $v(\gamma_s) \ge S - s$ for all $s \in [0, S]$. Over markets without relative arbitrage through $T$, the closure of attainable physical expectations $\mathbb{E}_{\mathbb{P}}[f(Y)]$ of a bounded continuous path statistic is $\overline{\operatorname{conv}}\{f(\gamma) : \gamma \in \Gamma_S\}$. Consequently, a low expected concentration $\mathbb{E}_{\mathbb{P}} H(Y_{\alpha S}) \le h$ leaves the horizon at $M_d$ (since the constant path $u_d \in \Gamma_S$ attains minimum concentration), whereas a high expected concentration $\mathbb{E}_{\mathbb{P}} H(Y_{\alpha S}) \ge h$ strictly shortens the horizon whenever $h > m((1 - \alpha)M_d)$.

## 6. Lean 4 Formalization and Its Current Boundary

The Lean 4 module [../lean/RelativeArbitrage/Q4.lean](../lean/RelativeArbitrage/Q4.lean) compiles with zero `sorry` (`lake build`) and machine-checks the algebraic and discrete cores of Question 4:

1. **Theorem 1 scaling:** `theorem1_long_only_scaling` (strict positivity of holdings $\theta_i > 0$ under $0 < \lambda < 1/(1 + B + 2\|h\|_\infty)$).
2. **Theorem 2 (Herfindahl budget):** `herfindahl_value_identity` and `herfindahl_holdings_nonneg` ($\sum \theta_i \mu_i = V$ and $\theta_i \ge 0$).
3. **Theorem 3 & reciprocal caps:** `theorem3_support_expansion` (exact expansion to $M_d - 4\delta^2(M_d - B^2)$) and `reciprocal_cap_radius_and_angle` ($R_k^2 = 1/k - 1/d$ and $\cos\alpha_k = 1 - d/[k(d-k)]$).
4. **Theorem 10 (eigenvalue ceiling):** `eigenvalue_bound_optimization` and `eigenvalue_bound_strict` ($u^2 + (1 - cu)^2 M_d = M_d / (1 + c^2 M_d) < M_d$).
5. **Section 13 (finite rebalancing):** `finite_rebalancing_telescope` (exact discrete squared-distance telescoping identity).

What remains outside Lean 4 for now are Trevisan's superposition principle, weak compactness and martingale-problem stability on path space, Brownian full support / measure tilting for physical-probability closure, and the balanced-polytope PDE comparison (shared with Question 2).

## 7. References

- M. Larsson and J. Ruf (2021). *Relative Arbitrage: Sharp Time Horizons and Motion by Curvature*. *Mathematical Finance* 31, 885-906 (arXiv:2003.13601v2).
- D. Trevisan (2016). *Well-posedness of multidimensional diffusion processes with weakly differentiable coefficients*. *Electronic Journal of Probability* 21, 1-41.
- A. G. Bhatt and V. S. Borkar (1996). *Occupation measures for controlled Markov processes: characterization and optimality*. *Annals of Probability* 24, 1531-1562.
- E. R. Fernholz, I. Karatzas, and J. Ruf (2018). *Volatility and Arbitrage*. *Annals of Applied Probability* 28, 378-417.
- J.-H. Lai, M. Shkolnikov, and H. M. Soner (2025). *Relative arbitrage problem under eigenvalue lower bounds*. arXiv:2512.17702.
