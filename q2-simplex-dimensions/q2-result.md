# How Fast Can You Beat a Volatile Market with Four or More Stocks?

> **What this paper does.** In a sufficiently volatile market, how long must you wait before beating the market portfolio is guaranteed? Larsson and Ruf (2021) found the exact answer for three stocks (about $0.276$) and gave a simple upper bound ($1 - 1/d$) for larger markets, leaving four or more stocks open. We do two things. First, we prove an elementary bound that strictly beats $1 - 1/d$ in every dimension from four onward without using geometric PDEs (placing the four-stock threshold between $0.2757$ and $0.7413$). Second, by evolving a single two-dimensional curve-shortening profile between two vertices of the simplex, we derive a proposed exact formula for every number of stocks (giving about $0.3701$ for four stocks and rising smoothly toward $2/\pi \approx 0.6366$ in large markets). Because both sides of the equality proof rely on the same planar curve construction, the exact formula is the main claim to send to a geometric PDE specialist for external review.

## 1. The Question

Consider a frictionless $d$-stock market ($d \ge 3$) whose market-cap weights $\mu_t$ form a continuous semimartingale in the closed simplex $\Delta_d = \{x \in [0, 1]^d : \sum_{i=1}^d x_i = 1\}$, with cumulative quadratic variation $A_t = \sum_{i=1}^d [\mu_i]_t \ge t$ for all $t \ge 0$. Define the critical relative arbitrage horizon $M_d$ as the infimum of horizons $T > 0$ such that every sufficiently volatile $d$-stock market admits relative arbitrage over $[0, T]$.

By Larsson and Ruf (2021, Theorems 3.1 and 5.1) and their companion paper, $M_d$ equals the longest deterministic time a unit-trace continuous martingale can remain inside $\Delta_d$:

$$
v(x) = \sup\bigl\{s \ge 0 : X_0 = x,\; X_r \in \Delta_d,\; \operatorname{tr}[X]_r = r \text{ for } 0 \le r \le s\bigr\}, \qquad M_d = \max_{x \in \Delta_d} v(x) = v(u_d),
$$

where $u_d = (1/d, \dots, 1/d)$ is the center of the simplex. Larsson and Ruf evaluated $M_3 = \sqrt{3}/(2\pi) \approx 0.2757$ and proved the elementary upper bound $M_d \le 1 - 1/d$ via the quadratic portfolio $Q(x) = 1 - |x|^2$.

In Section 6 of Larsson and Ruf (2021), the second open question asks for sharper quantitative bounds (or the exact value) of $M_d$ for $d \ge 4$.

## 2. Plain-Language Summary of the Answer

We provide two complementary results:

1. **Independent elementary bounds for every $d \ge 4$ (PDE-free).** Using a simple degree-12 polynomial test function, we strictly beat the quadratic bound $1 - 1/d$ in every dimension $d \ge 4$ without using geometric PDEs, placing $M_4 \in [0.2756644, 0.7412501]$.
2. **A proposed exact formula for every $d \ge 3$.** Evolving a single planar curve-shortening profile on the half-sector between two vertex rays yields matching lower and upper viscosity barriers and the proposed exact value

$$
M_d = R^2 \frac{\sin \alpha}{\alpha} = \frac{\sqrt{1 - 2/d}}{\arccos(-1/(d-1))} \qquad (d \ge 3),
$$

where $R^2 = 1 - 1/d$ and $\alpha = \arccos(-1/(d-1))$ is the angle between two centered vertex rays. This recovers $M_3$, gives $M_4 = 0.3700902757112868\dots$, and increases strictly to $\lim_{d \to \infty} M_d = 2/\pi \approx 0.6366$. Because both sides of the equality proof rely on the same planar profile construction, this exact formula is the claim most in need of external review by a geometric PDE specialist.

## 3. Theorem 1: Independent Elementary Bounds (PDE-Free)

> **Theorem 1.** For every $d \ge 4$,
>
> $$
> \max\left\{M_3,\; \frac{1}{2} - \frac{1}{d}\right\} \le M_d \le \frac{203}{200}\left(1 - \frac{1}{d}\right) - \frac{1}{50}\left(1 - d^{-11}\right) < 1 - \frac{1}{d}.
> $$
>
> For $d = 4$, this gives $M_4 \in [0.2756644, 0.7412501]$ independently of the geometric PDE construction below.

### Proof

**Lower bound.** Restricting to a three-stock face gives $M_d \ge M_3$. Running a planar-rotation martingale inside the largest ball centered at $u_d$ that fits in the simplex (radius squared $1/2 - 1/d$ on the Herfindahl level $C = 1/2$, Draft F Theorem 2) gives $M_d \ge \frac{1}{2} - \frac{1}{d}$.

**Upper bound.** Set $a = 203/200$ and define on $\Delta_d$

$$
W(x) = a\left(1 - \sum_{i=1}^d x_i^2\right) - \frac{1}{50}\left(1 - \sum_{i=1}^d x_i^{12}\right).
$$

Because $1 - x^{11} \le 11(1 - x)$ on $[0, 1]$, we have $1 - \sum x_i^{12} \le 11(1 - \sum x_i^2)$, so $W(x) \ge (a - 11/50)(1 - \sum x_i^2) \ge 0$. Take any unit tangent vector $q$ ($\sum q_i = 0$, $\sum q_i^2 = 1$) orthogonal to $DW(x)$, and write $b_i = -D_i W(x)/2 = a x_i - \frac{3}{25} x_i^{11}$. Then $\frac{179}{200} x_i \le b_i \le a x_i$.

If $t = x_1 = \max_i x_i > 1/2$, orthogonality $\sum b_i q_i = 0$ gives $|q_1| \le \frac{203}{179}\frac{1 - t}{t}$, while $x_i \le 1 - t < 1/2$ for $i \ge 2$. Since $t^8(1 - t)^2$ is maximized at $t = 4/5$,

$$
\sum_{i=1}^d x_i^{10} q_i^2 \le \left(\frac{203}{179}\right)^2 \left(\frac{4}{5}\right)^8 \left(\frac{1}{5}\right)^2 + 2^{-10} < 0.00961.
$$

When $t \le 1/2$, the bound $2^{-10}$ alone suffices. Therefore, on every unit tangent $q \perp DW(x)$,

$$
D^2 W(x)[q, q] = -2a + \frac{132}{50} \sum_{i=1}^d x_i^{10} q_i^2 \le -\frac{406}{200} + \frac{132}{50}(0.00961) < -2.
$$

By compactness, adding $-K\,DW \otimes DW$ for large $K > 0$ makes $D^2 W - K\,DW \otimes DW + 2I \prec 0$ on all unit tangents. Applying Ito's formula to $1 - \exp(-K(W(X_s) + s))$ on any normalized unit-trace martingale $X$ started at $u_d$ makes it a supermartingale. Since $W \ge 0$, any deterministic lifetime $L$ satisfies $1 - e^{-KL} \le 1 - e^{-KW(u_d)}$, hence $L \le W(u_d)$.

## 4. Theorem 2: Proposed Exact Formula in Every Dimension

Center the simplex at $u_d$ inside $E = \mathbf{1}^\perp \subset \mathbb{R}^d$, with vertices $v_i = e_i - u_d$, radius $R = |v_i| = \sqrt{1 - 1/d}$, unit vertex rays $a_i = v_i / R$, and mutual angle $\alpha = 2b = \arccos(-1/(d-1))$ (so $\pi/4 < b \le \pi/3$). The value function $v$ solves the minimum curvature PDE

$$
F(Dv, D^2 v) = 1, \qquad F(p, M) = -\frac{1}{2} \max_{|e|=1,\, e \perp p} e^\top M e,
$$

with lower and upper envelopes at $p = 0$ given by $F_{\ast}(0, M) = -\lambda_1(M)/2$ and $F^{\ast}(0, M) = -\lambda_2(M)/2$ (for eigenvalues $\lambda_1 \ge \lambda_2 \ge \cdots$).

> **Theorem 2.** For every $d \ge 3$,
>
> $$
> M_d = R^2 \frac{\sin \alpha}{\alpha} = \frac{\sqrt{1 - 2/d}}{\arccos(-1/(d-1))}.
> $$
>
> Every horizon $T > M_d$ forces relative arbitrage, while an optimal martingale from $u_d$ rules out relative arbitrage through $M_d$ (including equality).

### Proof outline

**Step 1 (Smooth half-sector evolution up to extinction).** In each vertex-pair triangle $P_{ij} = \operatorname{conv}\{0, v_i, v_j\}$, the support profile of the two vertices on $[0, b]$ is $h_\triangle(\theta) = R\cos\theta$. Approximate $R\sin b\,\delta_b$ by smooth positive nondecreasing densities $\rho_\ell$ on $[0, b]$ and solve $h_\ell'' + h_\ell = \rho_\ell$ with Neumann data $h_\ell'(0) = h_\ell'(b) = 0$ using the positive Green kernel

$$
G(\theta, s) = \frac{\cos(\min\{\theta, s\})\cos(b - \max\{\theta, s\})}{\sin b}.
$$

Scale $h_\ell$ slightly down to $h_\ell^- < h_\triangle$ and slightly up to $h_\ell^+ > h_\triangle$. Evolving either smooth profile on the reflected circle of period $2b$ by

$$
\rho = h + h'', \qquad k = \frac{1}{\rho}, \qquad h_t = -\frac{k}{2}, \qquad k_t = \frac{1}{2} k^2(k'' + k)
$$

preserves $k' \le 0$ (hence $\rho' \ge 0$) and $h' \le 0$ (by the Dirichlet Poincare eigenvalue $(\pi/b)^2 > 1$). The half-sector area $A(t) = \frac{1}{2}\int_0^b h\rho\,d\theta$ decays at exact rate $A'(t) = -b/2$, giving candidate extinction time $S = 2A(0)/b$ and $h(b, t)^2 \le S - t \le h(0, t)^2$. Before $S$, $h \ge 2a > 0$; at a spatial maximum of $Q = k/(h - a)$, Tso's trick gives $Q_t \le Q^2(1 - ak/2)$, bounding $k$. Higher spatial derivatives are bounded by parabolic maximum principles on $k'' \pm B(k')^2$ and induction, proving smooth existence all the way up to extinction at $S$.

**Step 2 (Lower bound: two routes).**
- *Route A (Viscosity subsolution on triangles, Draft D Section 6).* Place the reflected evolving arc $Y(\theta, t) = h n + h' q$ inside each of the $\binom{d}{2}$ triangles $P_{ij}$, and define $L_\ell$ to equal the arrival time $t$ on each swept region and $0$ elsewhere. Away from rays and the origin, $D^2 f[q, q] = -2$ in the arc tangent direction $q$. Along a shared ray $x = r a_i$, the $d - 1$ incoming tangent directions $q_{ij} = (a_j - \cos\alpha\,a_i)/\sin\alpha$ satisfy $\sum_{j \ne i} q_{ij} = 0$, forcing $D\phi \cdot q_{ij} = 0$ and $D^2\phi[q_{ij}, q_{ij}] \ge -2$ for any upper test $\phi$. At $0$, $L_\ell(r a_i) \ge S_\ell^- - r^2$ gives $\lambda_1(D^2\phi(0)) \ge -2$. Comparison yields $S_\ell^- \le v(0)$.
- *Route B (Reversed-time martingale via polynomial separation, Draft F Section 17).* Reversing time $s = S_\ell^- - t$ on $[\varepsilon, S_\ell^-]$ turns the moving union of arcs into a compact state graph. If no martingale witness existed, a separating polynomial $p$ would satisfy $p_s + \frac{1}{2}D^2 p[q, q] \le 0$ on the graph; the same tangent balance at shared endpoints forces the minimum of $p$ on the moving arcs to be nonincreasing, contradicting separation.

**Step 3 (Upper bound via clipped spherical support).** Using $h_\ell^+$, define $\psi(n) = \min\{b, \min_i \arccos(n \cdot a_i)\}$, $H(n, t) = h(\psi(n), t)$, and $P(n, t) = \rho(\psi(n), t)$ on the unit sphere of $E$, and set

$$
W_\ell(x) = \max\bigl\{t \in [0, S_\ell^+] : x \cdot n \le H(n, t) \text{ for all } |n| = 1\bigr\}.
$$

Because open spherical caps of radius $b$ around the $a_i$ are disjoint, inside a cap the transverse curvature radius satisfies

$$
h + h'\cot\theta = \frac{1}{\sin\theta}\int_0^\theta \rho(s, t)\cos s\,ds \le \rho(\theta, t)
$$

by monotonicity of $\rho$. At cap junctions ($\psi = b$), $h'(b, t) = 0$, $h''(b, t) = \rho(b, t) - h(b, t) \ge 0$, and $\psi$ is $1$-Lipschitz, so the upper second-order spherical expansion $H(n_s, t) \le H(n, t) + s D_e H + \frac{1}{2}(P - H)s^2 + o(s^2)$ holds everywhere. For any smooth lower test $\phi$ touching $W_\ell$ at $x \ne 0$ with active normal $n$, evaluating $y \cdot m \le H(m, \phi(y))$ at $y = x + Pse$ and $m = n_s$ gives $P - H/2 \le \frac{1}{2}(P - H) - \frac{1}{4} P D^2\phi[e, e]$, hence $D^2\phi[e, e] \le -2$ for every $e \perp n$. At $x = 0$, every two-plane contains a unit vector $e$ outside all open caps (its unit circle is connected and cannot fit inside one cap of radius $b < \pi/2$), where $W_\ell(re) \le S_\ell^+ - r^2$ forces $\lambda_2(D^2\phi(0)) \le -2$. Comparison (either [2, Theorem 4.1] or the self-contained Crandall-Ishii quartic-penalty argument in Draft F Section 20) yields $v \le W_\ell$, hence $M_d \le S_\ell^+$.

**Step 4 (Matching limits and asymptotics).** As $\ell \to \infty$, both $S_\ell^-$ and $S_\ell^+$ converge to

$$
\frac{1}{b} \int_0^b (R\cos\theta)(R\sin b\,\delta_b) = \frac{R^2 \sin b \cos b}{b} = R^2 \frac{\sin \alpha}{\alpha} = \frac{\sqrt{1 - 2/d}}{\arccos(-1/(d-1))}.
$$

With $a = 2/\pi$, expanding $\sqrt{1 - 2/d}$ and $\arccos(-1/(d-1))$ gives

$$
M_d = a - a(1 + a) d^{-1} + a\left(a^2 - \frac{1}{2}\right) d^{-2} + O(d^{-3}) \uparrow \frac{2}{\pi}.
$$

## 5. Lean 4 Formalization and Its Current Boundary

The Lean 4 module [../lean/RelativeArbitrage/Q2.lean](../lean/RelativeArbitrage/Q2.lean) compiles with zero `sorry` (`lake build`) and machine-checks the finite-dimensional algebraic and geometric cores of both Theorem 1 and Theorem 2:

1. **Theorem 1 (PDE-free elementary bound):** Exact rational verification of the tangent Hessian inequality `elem_bound_hessian_strict`, strict improvement over $1 - 1/d$ for $d \ge 4$ (`elem_bound_strictly_better_than_quad`), and the $d = 4$ upper enclosure `elem_bound_d4_enclosure`.
2. **Theorem 2 (Exact simplex geometry):** Exact rational proof of $(R^2 \sin\alpha)^2 = 1 - 2/d$ (`simplex_numerator_identity`), shared-ray tangent balance (`shared_ray_tangent_balance`, `nonneg_sum_zero_all_zero`), Tso's curvature identity $Q_t \le Q^2(1 - ak/2)$ (`curvature_tso_bound`), the supersolution quadratic cancellation $D^2\phi[e, e] \le -2$ (`supersolution_tangent_hessian`), and the center bound (`supersolution_center_hessian`).

Three analytical layers remain verified on paper (and numerically in [verify.py](verify.py)) because current Lean 4 / Mathlib libraries do not yet supply them: quasilinear parabolic PDE existence and continuation up to extinction on $S^1$, viscosity comparison (Crandall-Ishii theorem of sums) for degenerate elliptic curvature equations, and martingale exit-time attainment on continuous path space.

## 6. References

- M. Larsson and J. Ruf (2021). *Relative Arbitrage: Sharp Time Horizons and Motion by Curvature*. *Mathematical Finance* 31, 885-906 (arXiv:2003.13601v2).
- M. Larsson and J. Ruf (2020). *Minimum curvature flow and martingale exit times*. arXiv:2003.13611v2.
- C. Mantegazza and L. Martinazzi (2012). *A note on quasilinear parabolic equations on manifolds*. *Annali della Scuola Normale Superiore di Pisa* 11, 857-874.
- M. G. Crandall, H. Ishii, and P.-L. Lions (1992). *User's guide to viscosity solutions of second order partial differential equations*. *Bulletin of the AMS* 27, 1-67.
