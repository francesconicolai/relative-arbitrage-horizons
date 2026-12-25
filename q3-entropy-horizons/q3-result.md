# Relative Arbitrage Horizons Under Shannon Entropy Volatility

> **What this paper does.** Smaller stocks move more in relative terms than giant stocks. Larsson and Ruf (2021) asked how the shortest guaranteed horizon to beat the market changes when volatility is measured by Shannon entropy (weighting each stock's variance inversely by its market share) rather than raw squared weight moves. We characterize the exact critical horizon in every dimension as the unique solution of a face-by-face geometric flow governed by the Fisher-Rao metric, and show that a simple binary splitting game (and finite polynomial tests) converges to it across all boundary faces. For three stocks, we shrink the classical interval $[0.4055, 1.0986]$ to $[0.5415, 0.9461]$ using a computer-verified polynomial certificate. For large markets, we prove that the gap between the exact horizon and the classical $\log d$ benchmark vanishes at rate roughly $1/\log d$.

## 1. The Question

Fix $d \ge 2$, write $\Delta_d = \{x \ge 0 : \sum_{i=1}^d x_i = 1\}$ with center $u_d = (1/d, \dots, 1/d)$, and let $H(x) = -\sum_{i=1}^d x_i \log x_i$ be Shannon entropy (natural logarithms, $0 \log 0 = 0$). Replacing the quadratic-variation clock by the **Shannon entropy clock** in Definition 6.1 of Larsson and Ruf (2021),

$$
A_t^H = \frac{1}{2} \sum_{i=1}^d \int_0^t \frac{1_{\{\mu_i(s) > 0\}}}{\mu_i(s)}\,d[\mu_i]_s \ge t \qquad \text{for all } t \ge 0,
$$

define $T_d$ as the infimum of horizons $T > 0$ at which every continuous semimartingale market in $\Delta_d$ satisfying $A_t^H \ge t$ admits relative arbitrage over $[0, T]$. (Note that equation (1.1) of Larsson and Ruf omits the factor $1/2$, which doubles the corresponding horizon to $2T_d$.)

Classical entropy generation guarantees relative arbitrage above $\log d$, while moving along entropy level sets in three stocks gives the lower bound $\log(3/2) \approx 0.4055$. Section 6 of Larsson and Ruf (2021) asks what characterizes $T_d$, what geometric flow governs it, and how $T_d$ compares to $\log d$.

## 2. Plain-Language Summary of the Answer

1. **Exact characterization via a facewise Fisher-Rao PDE and a splitting game (Theorems 1-2).** The critical horizon $T_d = v_H(u_d)$ is the unique continuous viscosity solution of a face-by-face curvature equation whose denominator is the Fisher-Rao metric $g_x[q, q] = \sum_{i \in I} q_i^2 / x_i$, while the numerator uses the affine Hessian in probability coordinates (distinct from the Fisher-Rao Levi-Civita Hessian). A deterministic binary splitting game and a sequence of finite rational polynomial tests $N_n / n$ converge to $T_d$ across all face transitions.
2. **Tighter three-stock bounds.** We tighten the classical interval $[\log(3/2), \log 3] \approx [0.4055, 1.0986]$ to

$$
0.541522668 < T_3 < 0.946113879.
$$

3. **Vanishing absolute gap as $d \to \infty$.** For every $d \ge 3$, $\log(d/2) \le T_d < \log d$, and as $d \to \infty$,

$$
\frac{2\log 2 / e + o(1)}{\log d} \le \log d - T_d = O\!\left(\frac{(\log\log d)^2}{\log d}\right).
$$

4. **Arbitrary continuous concave generators (Theorem 3).** Extending to general concave generators (including flat directions and nonsmooth kinks) via a Doob-Meyer compensator clock yields a compact control characterization $\mathcal{T}(G) = \max_{P \in \mathcal{P}} \mathrm{ess\,inf}_P A_\infty^G = \lim_{\varepsilon \downarrow 0} \mathcal{T}(G + \varepsilon Q)$.

## 3. Theorems 1 and 2: Facewise Fisher-Rao PDE and the Splitting Game

Let $\mathcal{G}$ be the class of continuous concave functions $G$ on $\Delta_d$ that are $C^2$ on the relative interior of each positive-dimensional face with $g_x = -D^2 G(x) > 0$ on the face tangent space $E_I = \{q : \sum q_i = 0,\; q_i = 0 \text{ off } I\}$, where $I = \{i : x_i > 0\}$. Under the facewise clock $A_t^G = \frac{1}{2}\int_0^t g_{\mu_s} : d[\mu]_s$, absence of relative arbitrage reduces to continuous simplex martingales $X$ such that both $X_t$ and $G(X_t) + t$ are martingales on $[0, S]$:

$$
v_G(x) = \sup\bigl\{S \ge 0 : X_0 = x,\; X \in \Delta_d \text{ continuous},\; X_t \text{ and } G(X_t) + t \text{ martingales on } [0, S]\bigr\}.
$$

> **Theorem 1 & Theorem 2.** For $G \in \mathcal{G}$, the value $v_G$ is continuous, vanishes on all vertices and edges, and on every open face of dimension at least two is the unique continuous viscosity solution of
>
> $$
> F(x, Dv, D^2 v) = 1, \qquad F(x, p, M) = \min_{\substack{q \in E_I \setminus \{0\} \\ p \cdot q = 0}} \frac{-M[q, q]}{g_x[q, q]},
> $$
>
> with boundary values on each face equal to the solutions on its subfaces. For Shannon entropy, $T_d = v_H(u_d) = \lim_{n \to \infty} N_n / n$, where $N_n$ is determined by finite polynomial feasibility tests. Every $T > T_d$ forces relative arbitrage, an optimal martingale rules it out at $T_d$, and $u_d$ is the unique maximizer for $d \ge 3$. Requiring strictly positive weights preserves the infimum.

### Proof outline

1. **Compactness and attainment.** For bounded stopping times $\tau \le \sigma \le \tau + h$, conditional Jensen gives $\mathbb{E} J_G(X_\tau, X_\sigma) \le h/2$ for the midpoint gap $J_G(x, y) = G((x+y)/2) - \frac{1}{2}(G(x) + G(y))$. Strict concavity gives a uniform positive lower bound on $\{|x - y| \ge r\}$, yielding Aldous tightness and attainment of $v_G(x)$.
2. **Viscosity subsolution and comparison.** At $p = 0$, the semicontinuous envelopes are $F_{\ast}(x, 0, M) = -\lambda_1$ and $F^{\ast}(x, 0, M) = -\lambda_2$, where $\lambda_1 \ge \lambda_2 \ge \cdots$ are the eigenvalues of $g_x^{-1/2} M g_x^{-1/2}$. If $F_{\ast} > 1$ at an upper contact $\phi$, then $D^2\phi + g - K D\phi \otimes D\phi < 0$ for large $K$, so $1 - \exp(-K(\phi(X_s) + s - v_G(x)))$ has strictly negative drift, contradicting nonnegativity. Comparison on each face uses the quartic penalty $\delta u(x) - w(y) - |x - y|^4/(4\varepsilon)$ and the Crandall-Ishii theorem of sums.
3. **Deterministic splitting game.** Fix $h > 0$. At state $x$, choose $z$ with $x \pm z \in \Delta_d$ and $G(x) - \frac{1}{2}(G(x+z) + G(x-z)) = h$; an opponent picks the sign. Let $U_h^G(x)$ be $h$ times the maximum depth of a complete binary tree of legal moves. Sampling fair signs gives $\limsup U_{h_n}^{G_n}(x_n) \le v_G(x)$. For the lower limit $w(x) = \liminf U_n(y)$, embedding smaller simplices transfers the lower bound on proper faces by induction. At an interior lower contact $\phi$ of $w$, setting $\psi = \phi - G$ and picking an equal-value split $(G_n + \psi)(x_n + z_n) = (G_n + \psi)(x_n - z_n)$ by oddness on any two-plane cancels $G_n$ identically and gives $\psi(x_n) \ge \frac{1}{2}(\psi(x_n + z_n) + \psi(x_n - z_n)) - o(|z_n|^2)$, proving $F^{\ast} \ge 1$. Comparison forces $v_G = w$.
4. **Finite polynomial tests.** Approximate $H$ uniformly by rational polynomials $P_n(x) = \sum_{i=1}^d x_i \sum_{k=1}^n (1 - x_i)^k / k \in \mathcal{G}$, which satisfy $0 \le H - P_n \le d/(n+1)$. Then $N_n / n = U_{1/n}^{P_n}(u_d) \to v_H(u_d) = T_d$.
5. **Affine vs. Fisher-Rao Levi-Civita Hessian.** Under the isometry $y_i = 2\sqrt{x_i}$ onto the sphere of radius $2$, a Fisher-Rao geodesic has $x_i''(0) = \frac{1}{2}(q_i^2/x_i - x_i g_x[q, q])$, so

$$
\mathrm{Hess}^{\mathrm{FR}} v[q, q] = D^2 v[q, q] + \frac{1}{2}\sum_{i=1}^d \partial_i v\left(\frac{q_i^2}{x_i} - x_i g_x[q, q]\right).
$$

The correction terms sum to zero yet need not vanish on level-set tangents; the PDE uses the affine (mixture-connection) Hessian $D^2 v$, while the Fisher-Rao metric enters in the clock denominator.

## 4. Quantitative Bounds in Dimension Three and Large $d$

### Analytic upper bounds (every $d \ge 3$ and sharper $d = 3$)

For any normalized covariance $a$ with $g_x : a = 2$, Fisher whitening gives $a \preceq 2(\mathrm{diag} x - xx^\top)$ and $\mathrm{tr} a \le \min(1, 2Q(x))$, where $Q(x) = 1 - |x|^2$. Setting $m(t) = \mathbb{E} Q(X_t)$ gives $m' \ge -\min(1, 2m)$ from $m(0) = 1 - 1/d$. Because binary entropy satisfies $h(p) \ge 4(\log 2)p(1 - p)$, repeated merging of weights gives $H(x) \ge 2(\log 2)Q(x)$, yielding

$$
T_d + (\log 2)\exp(1 - 2/d - 2T_d) \le \log d \qquad (d \ge 3).
$$

At $d = 3$, this gives $T_3 < 0.955510800$. Sharpening the trace bound on $\Delta_3$ using the larger eigenvalue $\lambda_{\max}$ of $\mathrm{diag} x - xx^\top$ on the tangent plane gives $\mathrm{tr} a \le 2\lambda_{\max} = q + \sqrt{q^2 - 12p} \le \psi(q)$ (where $\psi(q) = 2q$ for $q \le 1/2$ and $2(1 + \sqrt{1 - 3q/2})/3$ for $q \ge 1/2$), yielding

$$
T_3 + \frac{16}{81}(\log 2)e^{2 - 2T_3} \le \log 3 \implies T_3 < 0.946113879.
$$

### Stronger three-asset lower bound

Write $(x, y, z)$ for the weights, $e = xy + yz + zx$, $p = xyz$, $L = 1 + 12e$, and $F = pL$. The tangent vector $q_x = x(y - z)(L + 12yz)$ (cyclically) satisfies $\sum q_i = DF \cdot q = 0$. Setting $D = g_x[q, q]$ and $N = -D^2 F[q, q]/p$, both $D$ and $N$ are explicit polynomials in $(e, p)$:

$$
D(e, p) = 144e^3 - 3600e^2 p + 24e^2 + 360ep + e + 432p^2 + 39p,
$$
$$
N(e, p) = -34560e^4 + 4896e^3 + 51840e^2 p + 1440e^2 - 103680ep^2 - 6048ep + 90e - 4320p^2 - 864p + 2.
$$

On each fixed level of $F$, the ratio $-D^2 F[q, q]/g_x[q, q] = FN/(LD)$ decreases with $e$ because after sorting $(x, y, z) = (a+b+c, b+c, c)/s$ ($s = a + 2b + 3c$), all **133** nonzero coefficients of the degree-15 numerator $s^{15} C$ are strictly negative (largest $-2$). Evaluating the maximum along the smaller-root equal-weight branch $e = 2t - 3t^2$, $p = t^2(1 - 2t)$ ($t \in [0, 1/3]$) and reparametrizing $J \circ F$ into a subsolution gives

$$
T_3 \ge \int_0^{1/3} \frac{2(1 - 3t)(1 + 36t - 60t^2)}{(1 - 2t)(1 + 24t - 24t^2)}\,dt > 0.541522668.
$$

For exact quadrature on $t \in [0, 1/3]$, the normalized deviations satisfy $q_1 = 3t - 1/2 \in [-1/2, 1/2]$ and $q_2 = 1 - \frac{3}{11}(1 + 24t - 24t^2) \in [-8/11, 8/11]$.

### Large-$d$ asymptotics

- **Lower bound on $\log d - T_d$:** Stopping at the first time any coordinate hits $p \in (1/2, 1)$ and using the submartingale $e^{2t} X_i(1 - X_i)$ gives $\log d - T_d \ge 4(\log 2)p(1 - p)e^{-2L_d(p)}$, where $L_d(p) = h(p) + (1 - p)\log(d - 1)$. Choosing $p = 1 - 1/(2\log d)$ yields $\log d - T_d \ge (2\log 2/e + o(1))/\log d$.
- **Upper bound on $\log d - T_d$:** On the $\binom{d}{2}$ two-dimensional sections $(x, y, z/n, \dots, z/n)$ ($n = d - 2$, $B = \log n$, $\varepsilon = 100/B$), the upper semicontinuous barrier $L = (H - \Phi)_+$ satisfies the subsolution test near the rays (for $\ell \ge 1$, negative definite Hessian of $\Phi$ via Schur complement $18\ell - 176\ell^2 < 0$), at shared rays (strict positive derivative along $d - 1$ balanced inward rays), and away from the rays ($D^2\Phi[(1, t),(1, t)]/(fm) \le -1 + 8/(\varepsilon B) + 24/(\varepsilon B)^2 < 0$). Comparison gives $\log d - T_d \le 4\varepsilon^2 + 100\varepsilon\log^2(4/\varepsilon) = O((\log\log d)^2/\log d)$.

## 5. Lean 4 Formalization and Its Current Boundary

The Lean 4 module [../lean/RelativeArbitrage/Q3.lean](../lean/RelativeArbitrage/Q3.lean) compiles with zero `sorry` (`lake build`) and machine-checks the algebraic and polynomial engines of Question 3:

1. **Splitting-game cancellation:** `splitting_game_cancellation` (exact cancellation of $G_n$ at an equal-value split in Section 6).
2. **Fisher-Rao geometry:** `fisher_rao_correction_sum_zero` (the Levi-Civita correction coefficients sum to $0$ on $\Delta_3$).
3. **Section 10 polynomial identities:** `section10_tangent_sum_zero`, `section10_tangent_orthogonal_grad`, `section10_D_identity`, `section10_branch_ratio_identity`, `section10_integrand_identity`, and `section16_normalization_bounds`.
4. **Large-$d$ barrier inequalities (Section 12):** `large_d_near_ray_schur` and `large_d_away_from_ray_bound`.

In addition, [verify.py](verify.py) independently verifies all 133 negative coefficients of $s^{15}C$ in SymPy, the Section 9 roots, and the Section 10 integral. What remains outside Lean 4 for now are continuous-time martingale compactness (Aldous tightness), Crandall-Ishii viscosity comparison on faces, transcendental logarithm/integral enclosures, and the Doob-Meyer clock stability estimate for arbitrary continuous concave generators.

## 6. References

- M. Larsson and J. Ruf (2021). *Relative Arbitrage: Sharp Time Horizons and Motion by Curvature*. *Mathematical Finance* 31, 885-906 (arXiv:2003.13601v2).
- E. R. Fernholz, I. Karatzas, and J. Ruf (2018). *Volatility and Arbitrage*. *Annals of Applied Probability* 28, 378-417.
- I. Karatzas and J. Ruf (2017). *Trading strategies generated by Lyapunov functions*. *Finance and Stochastics* 21, 753-787.
- M. G. Crandall, H. Ishii, and P.-L. Lions (1992). *User's guide to viscosity solutions of second order partial differential equations*. *Bulletin of the AMS* 27, 1-67.
- D. Aldous (1978). *Stopping times and tightness*. *Annals of Probability* 6, 335-340.
