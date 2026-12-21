# How Fast Can You Beat a Volatile Market with Four or More Stocks?

> **What this paper does.** In a sufficiently volatile market, how long must you wait before beating the market portfolio is guaranteed? Larsson and Ruf (2021) found the exact answer for three stocks (about $0.276$) and gave a simple upper bound ($1 - 1/d$) for larger markets, leaving four or more stocks open. We establish three things. First, we prove an elementary bound that strictly beats $1 - 1/d$ in every dimension from four onward without geometric PDEs (placing the four-stock threshold between $0.2757$ and $0.7413$). Second, by evolving a single two-dimensional curve-shortening profile between two vertices of the simplex, we prove the sharp upper bound $M_d \le \sqrt{1 - 2/d}/\arccos(-1/(d-1))$ (about $0.3701$ for four stocks, rising smoothly toward $2/\pi \approx 0.6366$ in large markets) using a direct probabilistic argument with locally enclosing balls and optional sampling, and we verify the same bound independently via viscosity comparison. Third, we give a matching lower-bound construction from the same planar profile, proposing that $M_d$ equals this formula in every dimension $d \ge 3$. Because the upper bound now has two independent complete proofs, the matching lower bound and attainment at equality are the remaining claims most in need of external review.

## 1. The Question

Consider a frictionless $d$-stock market ($d \ge 3$) whose market-cap weights $\mu_t$ form a continuous semimartingale in the closed simplex $\Delta_d = \{x \in [0, 1]^d : \sum_{i=1}^d x_i = 1\}$, with cumulative quadratic variation $A_t = \sum_{i=1}^d [\mu_i]_t \ge t$ for all $t \ge 0$. Define the critical relative arbitrage horizon $M_d$ as the infimum of horizons $T > 0$ such that every sufficiently volatile $d$-stock market admits relative arbitrage over $[0, T]$.

By Larsson and Ruf (2021, Theorems 3.1 and 5.1) and their companion paper, $M_d$ equals the longest deterministic time a unit-trace continuous martingale can remain inside $\Delta_d$,

$$
v(x) = \sup\bigl\{s \ge 0 : X_0 = x,\; X_r \in \Delta_d,\; \operatorname{tr}[X]_r = r \text{ for } 0 \le r \le s\bigr\}, \qquad M_d = \max_{x \in \Delta_d} v(x) = v(u_d),
$$

where $u_d = (1/d, \dots, 1/d)$ is the center of the simplex. Larsson and Ruf evaluated $M_3 = \sqrt{3}/(2\pi) \approx 0.2757$ and proved the elementary upper bound $M_d \le 1 - 1/d$ via the quadratic portfolio $Q(x) = 1 - |x|^2$.

In Section 6 of Larsson and Ruf (2021), the second open question asks for sharper quantitative bounds (or the exact value) of $M_d$ for $d \ge 4$.

## 2. Plain-Language Summary of the Answer

We provide three linked results:

1. **Independent elementary bounds for every $d \ge 4$ (PDE-free).** Using a degree-12 polynomial test function, we strictly beat the quadratic bound $1 - 1/d$ in every dimension $d \ge 4$ without using geometric PDEs, placing $M_4 \in [0.2756644, 0.7412501]$.
2. **Sharp upper bound for every $d \ge 3$ (two independent proofs).** Evolving a single smooth planar curve-shortening profile on the half-sector between two vertex rays gives the upper bound

$$
M_d \le B_d := R^2 \frac{\sin \alpha}{\alpha} = \frac{\sqrt{1 - 2/d}}{\arccos(-1/(d-1))} \qquad (d \ge 3),
$$

where $R^2 = 1 - 1/d$ and $\alpha = \arccos(-1/(d-1))$ is the angle between two centered vertex rays. Our primary proof eliminates viscosity comparison completely by placing a locally enclosing ball around a minimizing contact point and applying bounded optional sampling to $|X_s - z|^2 - s$. We also retain a completed viscosity comparison proof as an independent verification.
3. **Proposed matching lower bound and exact formula.** Placing the reflected evolving arcs inside the $\binom{d}{2}$ vertex-pair triangles yields a matching lower bound $M_d \ge B_d$, giving $M_4 = 0.3700902757112868\dots$ and $\lim_{d \to \infty} M_d = 2/\pi \approx 0.6366$. While the upper bound $M_d \le B_d$ is now supported by two independent complete proofs, the matching lower inequality and equality attainment remain the main pieces to certify independently.

## 3. Theorem 1: Independent Elementary Bounds (PDE-Free)

> **Theorem 1.** For every $d \ge 4$,
>
> $$
> \max\left\{M_3,\; \frac{1}{2} - \frac{1}{d}\right\} \le M_d \le \frac{203}{200}\left(1 - \frac{1}{d}\right) - \frac{1}{50}\left(1 - d^{-11}\right) < 1 - \frac{1}{d}.
> $$
>
> For $d = 4$, this gives $M_4 \in [0.2756644, 0.7412501]$ independently of any geometric PDE construction.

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

## 4. Theorem 2: Sharp Upper Bound and Proposed Exact Formula

Center the simplex at $u_d$ inside $E = \mathbf{1}^\perp \subset \mathbb{R}^d$, putting $K = \Delta_d - u_d$, vertices $v_i = e_i - u_d$, radius $R = |v_i| = \sqrt{1 - 1/d}$, unit vertex rays $a_i = v_i / R$, and mutual angle $\alpha = 2b = \arccos(-1/(d-1))$ (so $\pi/4 < b \le \pi/3$). The value function $v$ solves the minimum curvature PDE

$$
F(Dv, D^2 v) = 1, \qquad F(p, M) = -\frac{1}{2} \max_{|e|=1,\, e \perp p} e^\top M e,
$$

with lower and upper envelopes at $p = 0$ given by $F_{\ast}(0, M) = -\lambda_1(M)/2$ and $F^{\ast}(0, M) = -\lambda_2(M)/2$ (for eigenvalues $\lambda_1 \ge \lambda_2 \ge \cdots$).

> **Theorem 2 (Upper bound and proposed exact horizon).** For every $d \ge 3$,
>
> $$
> M_d \le B_d := R^2 \frac{\sin \alpha}{\alpha} = \frac{\sqrt{1 - 2/d}}{\arccos(-1/(d-1))}.
> $$
>
> In particular, $M_4 \le 0.37009027571128684\dots$, and every horizon $T > B_d$ forces relative arbitrage. The matching lower-bound construction in Step 4 below proposes equality $M_d = B_d$ (with an optimal martingale from $u_d$ ruling out relative arbitrage through $B_d$).

### Step 1: Smooth half-sector evolution and continuation to extinction

In each vertex-pair triangle $P_{ij} = \operatorname{conv}\{0, v_i, v_j\}$, the support profile of the two vertices on $[0, b]$ is $h_\triangle(\theta) = R\cos\theta$. For small $\varepsilon > 0$, approximate $R\sin b\,\delta_b$ by the smooth positive nondecreasing density

$$
\rho_\varepsilon^0(\theta) = \varepsilon + \frac{R\sin b}{\varepsilon}\,\eta\!\left(\frac{b - \theta}{\varepsilon}\right) \qquad (\theta \in [0, b]),
$$

where $\eta \ge 0$ is smooth, supported in $[0, 1)$, nonincreasing on $[0, 1)$, and integrates to $1$. Solve $\bar{h}_\varepsilon'' + \bar{h}_\varepsilon = \rho_\varepsilon^0$ with Neumann data $\bar{h}_\varepsilon'(0) = \bar{h}_\varepsilon'(b) = 0$ using the positive Green kernel

$$
G(\theta, u) = \frac{\cos(\min\{\theta, u\})\cos(b - \max\{\theta, u\})}{\sin b}.
$$

Put $\delta_\varepsilon = \|\bar{h}_\varepsilon - h_\triangle\|_\infty + \varepsilon$, and set the outer initial data $h(\cdot, 0) = \bar{h}_\varepsilon + \delta_\varepsilon > h_\triangle$ and $\rho(\cdot, 0) = \rho_\varepsilon^0 + \delta_\varepsilon$ (and analogously an inner profile $h_\varepsilon^- < h_\triangle$ for the lower bound). Evolving on the reflected circle of period $2b$ by

$$
\rho = h + h'', \qquad k = \frac{1}{\rho}, \qquad h_t = -\frac{k}{2}, \qquad k_t = \frac{1}{2} k^2(k'' + k)
$$

preserves $k' \le 0$ (hence $\rho' \ge 0$) and $h' \le 0$ (by the Dirichlet Poincare eigenvalue $(\pi/b)^2 > 1$). The half-sector area $A(t) = \frac{1}{2}\int_0^b h\rho\,d\theta$ decays at exact rate $A'(t) = -b/2$, giving extinction time $S_\varepsilon = 2A(0)/b$ and the bounds

$$
h_{\min}(t)^2 \le S_\varepsilon - t \le h_{\max}(t)^2, \qquad h_{\min}(t) \ge (\cos b)\,h_{\max}(t),
$$

where $h_{\min}(t) = h(b, t)$ and $h_{\max}(t) = h(0, t)$.

**Continuation up to $\tau = S_\varepsilon$.** Suppose the maximal smooth existence time satisfies $\tau < S_\varepsilon$. Set $2a = (\cos b)\sqrt{S_\varepsilon - \tau} > 0$, so $h(\theta, t) \ge 2a$ on $[0, \tau)$. At any spatial maximum of $Q = k / (h - a)$, Tso's trick gives $Q_t \le Q^2(1 - ak/2)$, bounding $k$ from above; together with $\min k(\cdot, t) \ge \min k(\cdot, 0) > 0$, we obtain uniform positive bounds $m_0 \le k \le M_0$ on $[0, \tau)$. Setting $p = k'$ and $q = k''$, applying the parabolic operator $\mathcal{D} f = f_t - \frac{1}{2} k^2 f''$ to $\sigma q + B p^2$ (for $\sigma = \pm 1$ and $B > 1/m_0$) yields a uniform bound on $|k''|$. Induction via the Leibniz rule then bounds all spatial derivatives $k^{(j)}$ ($j \ge 3$) and time derivatives on $[0, \tau)$, allowing smooth extension past $\tau$ and contradicting $\tau < S_\varepsilon$.

### Step 2: Primary proof of the upper bound (direct ball and optional sampling)

This direct probabilistic proof eliminates viscosity comparison completely. Define $\psi(n) = \min\{b, \min_i d_{\mathbb{S}}(n, a_i)\}$, $H(n, t) = h(\psi(n), t)$, and $P(n, t) = \rho(\psi(n), t)$ on the unit sphere $\mathbb{S}(E)$, so $H_t = -1/(2P)$ is continuous across cap junctions. Because open spherical caps of radius $b$ around the $a_i$ are disjoint, inside a cap the transverse curvature radius satisfies

$$
h + h'\cot\theta = \frac{1}{\sin\theta}\int_0^\theta \rho(u, t)\cos u\,du \le \rho(\theta, t)
$$

by monotonicity of $\rho$. At cap junctions ($\psi = b$), $h'(b, t) = 0$, $h''(b, t) = \rho(b, t) - h(b, t) \ge 0$, and $\psi$ is $1$-Lipschitz. Combining both regimes gives the spherical upper Taylor bound

$$
H(u, t) \le H(n, t) + D_{\mathbb{S}} H(n, t)[w] + \frac{1}{2}(P(n, t) - H(n, t))|w|^2 + o(|w|^2).
$$

Whenever $x \cdot u \le H(u, t)$ for all $u \in \mathbb{S}(E)$ with equality at $n$, subtracting $x \cdot u = H(n, t) + x \cdot w - \frac{1}{2}H(n, t)|w|^2 + o(|w|^2)$ cancels $H(n, t)$ and yields the contact inequality

$$
0 \le H(u, t) - x \cdot u \le P(n, t)(1 - n \cdot u) + o(|u - n|^2).
$$

Now suppose for contradiction that some unit-trace continuous martingale $X$ stays inside $K$ through a deterministic horizon $L > S_\varepsilon$. Fix $c > 1$ and $s_0 > 0$ with $s_0 + cS_\varepsilon < L$, and form the compact support closure

$$
\mathcal{C} = \overline{\bigl\{(s, x) : s_0 \le s \le L,\; x \in \operatorname{supp}\mathcal{L}(X_s)\bigr\}}.
$$

Minimize the shifted contact index

$$
m = \min\bigl\{s + ct : (s, x) \in \mathcal{C},\; u \in \mathbb{S}(E),\; 0 \le t \le S_\varepsilon,\; x \cdot u \ge H(u, t)\bigr\}.
$$

Because $\mathbb{E}|X_{s_0}|^2 = |X_0|^2 + s_0 \ge s_0 > 0$ and $H(\cdot, t) \to 0$ uniformly as $t \uparrow S_\varepsilon$, we have $m < s_0 + cS_\varepsilon < L$. At a minimizer $(s_{\ast}, x_{\ast}, n, t_{\ast})$, we obtain $s_{\ast} < L$, $0 < t_{\ast} < S_\varepsilon$, $x_{\ast} \cdot n = H(n, t_{\ast})$, and for $t(s) = (m - s)/c$ the global support bound $y \cdot u \le H(u, t(s))$ on $\mathcal{C}$.

Set $P = P(n, t_{\ast}) > 0$ and choose a ball radius $r$ satisfying

$$
P < r < c P, \qquad z = x_{\ast} - r n.
$$

The first inequality ($r > P$) guarantees local containment at time $s_{\ast}$: by the contact inequality,

$$
H(u, t_{\ast}) - z \cdot u = (H(u, t_{\ast}) - x_{\ast} \cdot u) + r(n \cdot u) \le r - (r - P)(1 - n \cdot u) + o(|u - n|^2) \le r
$$

for all $u$ near $n$. Define $B(s, u) = (H(u, t(s)) - z \cdot u)^2$. Then $B(s_{\ast}, u) \le r^2$ near $n$, while the second inequality ($r < cP$) forces the squared radius of the enclosing ball to grow strictly slower than $1$:

$$
\partial_s B(s_{\ast}, n) = 2r\left(-\frac{1}{2P}\right)\left(-\frac{1}{c}\right) = \frac{r}{cP} < 1.
$$

Pick $a \in (r/(cP), 1)$ so that $0 < \partial_s B(s, u) \le a$ on a neighborhood of $(s_{\ast}, n)$. For any $y$ near $x_{\ast}$, setting $u(y) = (y - z)/|y - z|$ gives $|y - z|^2 \le B(s, u(y))$ locally on $\mathcal{C}$.

To reach a contradiction even when the contact point $(s_{\ast}, x_{\ast})$ has probability zero, choose deterministic times $s_j \to s_{\ast}$ in $[s_0, L]$ such that the events $A_j = \{|X_{s_j} - x_{\ast}| < 1/j\} \in \mathcal{F}_{s_j}$ have $\mathbb{P}(A_j) > 0$. Fix small $\delta, h > 0$ inside the local neighborhood and define the stopping times

$$
\tau_j = \inf\{s \ge s_j : |X_s - x_{\ast}| \ge \delta\} \wedge (s_j + h).
$$

On $A_j$, local containment gives $|X_{\tau_j} - z|^2 \le r^2 + a|s_j - s_{\ast}| + a(\tau_j - s_j)$. Since $|X_s - z|^2 - s$ is a bounded continuous martingale, optional sampling conditional on $A_j$ with $D_j = \mathbb{E}_j[\tau_j - s_j]$ yields

$$
(1 - a) D_j \le r^2 - \mathbb{E}_j|X_{s_j} - z|^2 + a|s_j - s_{\ast}| \to 0 \qquad (j \to \infty).
$$

On the other hand, for $1/j < \delta/2$, on $A_j$ either $\tau_j - s_j = h$ or $|X_{\tau_j} - X_{s_j}| \ge \delta/2$. Applying Markov's inequality and $\mathbb{E}_j|X_{\tau_j} - X_{s_j}|^2 = D_j$ gives

$$
1 \le \mathbb{P}_j(\tau_j - s_j = h) + \mathbb{P}_j(|X_{\tau_j} - X_{s_j}| \ge \delta/2) \le \left(\frac{1}{h} + \frac{4}{\delta^2}\right) D_j \to 0,
$$

a contradiction. Therefore $L \le S_\varepsilon$. Sending $\varepsilon \downarrow 0$ yields $M_d \le B_d$.

### Step 3: Independent verification of the upper bound (viscosity comparison)

Define the arrival-time supersolution $W_\varepsilon(x) = \max\{t \in [0, S_\varepsilon] : x \cdot n \le H(n, t) \text{ for all } |n| = 1\}$. For any smooth lower test $\phi$ touching $W_\varepsilon$ at $x \ne 0$ with active normal $n$, evaluating $y \cdot m \le H(m, \phi(y))$ at $y = x + Pse$ and $m = n_s$ gives $P - H/2 \le \frac{1}{2}(P - H) - \frac{1}{4} P D^2\phi[e, e]$, hence $D^2\phi[e, e] \le -2$ for every $e \perp n$. At $x = 0$, every two-plane contains a unit vector $e$ outside all open caps (its unit circle is connected and cannot lie inside a single cap of radius $b < \pi/2$), where $W_\varepsilon(re) \le S_\varepsilon - r^2$ forces $\lambda_2(D^2\phi(0)) \le -2$. Applying Larsson and Ruf's comparison theorem ([2, Lemma 3.1 and Theorem 4.1] with relaxed zero boundary condition) yields $v \le W_\varepsilon$, independently confirming $M_d \le S_\varepsilon \to B_d$.

### Step 4: Matching lower bound (two routes)

- *Route A (Viscosity subsolution on triangles, Draft D Section 6).* Using the inner smooth profile $h_\varepsilon^- < h_\triangle$, place the reflected evolving arc $Y(\theta, t) = h n + h' q$ inside each of the $\binom{d}{2}$ triangles $P_{ij}$, and define $L_\varepsilon$ to equal the arrival time $t$ on each swept region and $0$ elsewhere. Away from rays and the origin, $D^2 f[q, q] = -2$ in the arc tangent direction $q$. Along a shared ray $x = r a_i$, the $d - 1$ incoming tangent directions $q_{ij} = (a_j - \cos\alpha\,a_i)/\sin\alpha$ satisfy $\sum_{j \ne i} q_{ij} = 0$, forcing $D\phi \cdot q_{ij} = 0$ and $D^2\phi[q_{ij}, q_{ij}] \ge -2$ for any upper test $\phi$. At $0$, $L_\varepsilon(r a_i) \ge S_\varepsilon^- - r^2$ gives $\lambda_1(D^2\phi(0)) \ge -2$. Comparison yields $S_\varepsilon^- \le v(0)$.
- *Route B (Reversed-time martingale via polynomial separation, Draft F Section 17).* Reversing time $s = S_\varepsilon^- - t$ on $[\eta, S_\varepsilon^-]$ turns the moving union of arcs into a compact state graph. If no martingale witness existed, a separating polynomial $p$ would satisfy $p_s + \frac{1}{2}D^2 p[q, q] \le 0$ on the graph; the same tangent balance at shared endpoints forces the minimum of $p$ on the moving arcs to be nonincreasing, contradicting separation.

### Step 5: Matching limits and asymptotics

As $\varepsilon \downarrow 0$, both $S_\varepsilon^-$ and $S_\varepsilon$ converge to

$$
\frac{1}{b} \int_0^b (R\cos\theta)(R\sin b\,\delta_b) = \frac{R^2 \sin b \cos b}{b} = R^2 \frac{\sin \alpha}{\alpha} = \frac{\sqrt{1 - 2/d}}{\arccos(-1/(d-1))}.
$$

With $a = 2/\pi$, expanding $\sqrt{1 - 2/d}$ and $\arccos(-1/(d-1))$ gives

$$
B_d = a - a(1 + a) d^{-1} + a\left(a^2 - \frac{1}{2}\right) d^{-2} + O(d^{-3}) \uparrow \frac{2}{\pi}.
$$

## 5. Lean 4 Formalization and Its Current Boundary

The Lean 4 module [../lean/RelativeArbitrage/Q2.lean](../lean/RelativeArbitrage/Q2.lean) compiles with zero `sorry` (`lake build`) and is audited under the FormalEcon-Lean ledger in [../lean/ledger/STATUS.md](../lean/ledger/STATUS.md). It machine-checks the finite-dimensional algebraic and geometric cores of Theorem 1 and both upper-bound proofs of Theorem 2:

1. **Theorem 1 (PDE-free elementary bound):** Exact rational verification of the tangent Hessian inequality `elem_bound_hessian_strict`, strict improvement over $1 - 1/d$ for $d \ge 4$ (`elem_bound_strictly_better_than_quad`), and the $d = 4$ upper enclosure `elem_bound_d4_enclosure`.
2. **Theorem 2 (Exact simplex geometry and continuation):** Exact rational proof of $(R^2 \sin\alpha)^2 = 1 - 2/d$ (`simplex_numerator_identity`), shared-ray tangent balance (`shared_ray_tangent_balance`, `nonneg_sum_zero_all_zero`), and Tso's curvature identity $Q_t \le Q^2(1 - ak/2)$ (`curvature_tso_bound`).
3. **Theorem 2 (Direct probabilistic upper bound):** Machine-checked local containment (`direct_ball_local_containment`), enclosing-ball growth rate $\partial_s B(s_{\ast}, n) = r/(cP) < 1$ (`direct_ball_speed_lt_one`), and the localized optional-sampling contradiction (`direct_ball_optional_sampling_contradiction`).
4. **Theorem 2 (Independent viscosity upper bound):** Supersolution quadratic cancellation $D^2\phi[e, e] \le -2$ (`supersolution_tangent_hessian`) and center Hessian bound (`supersolution_center_hessian`).

Because the direct probabilistic proof removes viscosity comparison from the upper bound, only two analytical layers remain outside Lean for $M_d \le B_d$ (and are verified on paper and numerically in [verify.py](verify.py)): quasilinear parabolic PDE continuation up to extinction on $S^1$, and bounded optional sampling for continuous martingales. Viscosity comparison (Crandall-Ishii) and continuous-path martingale attainment remain outside Lean for the alternative verification and the lower bound.

## 6. References

- M. Larsson and J. Ruf (2021). *Relative Arbitrage: Sharp Time Horizons and Motion by Curvature*. *Mathematical Finance* 31, 885-906 (arXiv:2003.13601v2).
- M. Larsson and J. Ruf (2020). *Minimum curvature flow and martingale exit times*. arXiv:2003.13611v2.
- C. Mantegazza and L. Martinazzi (2012). *A note on quasilinear parabolic equations on manifolds*. *Annali della Scuola Normale Superiore di Pisa* 11, 857-874.
- M. G. Crandall, H. Ishii, and P.-L. Lions (1992). *User's guide to viscosity solutions of second order partial differential equations*. *Bulletin of the AMS* 27, 1-67.
