# Which Observable Market Constraints Shorten the Time to Beat the Market?

> How much can observable market restrictions shorten the time needed to beat the market? We give an occupation-measure test for hard constraints and derive bounds for concentration, individual weights, covariance and net movement. A cap on expected concentration has a sharp discontinuity. Even a cap on the expected maximum leaves the unrestricted horizon unchanged whenever it exceeds $1/d$. At $1/d$ a single observation guarantees arbitrage, while the running cap is infeasible at every positive horizon.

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
| Single observation or running maximum with physical expectation cap $h>1/d$ | $M_d$ for both caps (Theorem 6) |
| $\mathbb E_P[H(Y_{\alpha S})]\le 1/d$ with $0<\alpha<1$ | $0$ by a stopped long-only trade |
| $\mathbb E_P[\sup_{0\le s\le S}H(Y_s)]\le 1/d$ | $0$ because the market class is empty for $S>0$ |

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

The balanced-polytope geometric theorem (Draft F, Theorem 9) states that if $K$ satisfies $\sup_{x \in K} x \cdot n \le C\cos\psi(n) + e$ for unit vectors $\{a_i\}$ of minimum mutual angle $2b < \pi$, then $M(K) \le e^2 + 2eC(\sin b)/b + C^2(\sin b \cos b)/b$, with equality for $K = \mathrm{conv}\{R a_i\}$ when nearest-neighbor tangents balance to zero.

1. **General weight cap (Theorem 3):** For $K_m = \{x \in \Delta_d : \max_i x_i \le m\}$ ($1/d \le m < 1$) and $\delta = \min(1 - m, 1/2)$, the identity $\cos\theta + \cos(2b - \theta) = 2\cos b\cos(b - \theta) \le 2\cos b$ gives support bound $(1 - 2\delta)R\cos\theta + 2\delta B$ (with $B = R\cos b = \sqrt{1/2 - 1/d}$), yielding

$$
M(K_m) \le M_d - 4\delta^2(M_d - B^2) < M_d.
$$

2. **Exact reciprocal caps:** For $m = 1/k$ ($1 \le k < d$), vertices put $1/k$ on each $k$-subset, with centered squared radius $R_k^2 = 1/k - 1/d$, nearest-neighbor angle $\cos\alpha_k = 1 - d/[k(d - k)]$, and balanced tangents, giving $M(K_{1/k}) = (1/k - 1/d)\sin(\alpha_k)/\alpha_k$. For $d = 4, k = 2$, $M(K_{1/2}) = 1/(2\pi)$.
3. **Net one-way movement (Theorem 7):** Under $\frac{1}{2}\|\mu_T - \mu_0\|_1 \le L \le 1/3$, conditional expectation confines displacements to $L\mathrm{conv}\{e_i - e_j : i \ne j\}$ (radius $\sqrt{2}L$, nearest angle $\pi/3$, balanced tangents), giving upper bound $3\sqrt{3}L^2/\pi$, attained by a centered regular hexagon inside a three-name face.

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

### Physical expectations and the observation clock

Let $d\ge 3$, $u=(1/d,\ldots,1/d)$, and $H(x)=\sum_i x_i^2$. Market weights $\mu$ are continuous simplex-valued semimartingales under the physical law $P$. With $A_t=\sum_i[\mu_i]_t\ge\eta t$ and $S=\eta T$, set

$$
\tau_s=\inf\{t\ge 0:A_t\ge s\},\qquad Y_s=\mu_{\tau_s},\qquad 0\le s\le S.
$$

Continuity gives $A_{\tau_s}=s$ and $\tau_s\le s/\eta$. Fix $0<\alpha<1$. We compare a single observation with the largest concentration observed over the entire clock interval,

$$
D_S=H(Y_{\alpha S}),\qquad R_S=\sup_{0\le s\le S}H(Y_s).
$$

We use a supremum because a flat interval of $A$ can cause a jump of its inverse. The first-passage inverse is left-continuous on $(0,S]$, so the supremum is measurable by taking rational levels and zero. We cap $\mathbb E_P[R_S]$, which also bounds $\sup_s\mathbb E_P[H(Y_s)]$.

For $F=D$ or $R$, let $M_F(h)$ be the supremum of zero and all $S>0$ for which some admissible market satisfies $\mathbb E_P[F_S]\le h$ and admits no relative arbitrage through $T=S/\eta$. A relative arbitrage starts from one, is self-financing with nonnegative relative wealth, and ends at least at one almost surely and strictly above one with positive probability. The cap is the only additional restriction. We consider both the uniform start and a free choice of start. No uniform bound on changes of probability measure is imposed.

### Theorem 5. Closure of physical expectations

Let $v(x)$ denote the supremal deterministic survival time of a continuous simplex martingale from $x$ with unit trace rate. Write $M_d=\max_x v(x)$. For $0<S<M_d$ and start $u$, define

$$
\Gamma_S=\{\gamma\in C([0,S],\Delta_d):\gamma_0=u,\ v(\gamma_s)\ge S-s\ \text{for all }s\}.
$$

For a bounded continuous vector statistic $f$ on this path space, the closure of the attainable $\mathbb E_P[f(Y)]$ over markets without relative arbitrage is the closed convex hull of $f(\Gamma_S)$. For free starts omit the initial condition.

**Proof outline.** In the absence of relative arbitrage the weights cannot move on a flat clock interval. Indeed, trading $2(\mu-\mu_r)$ from a rational time $r$ until the clock resumes or a rational deadline yields squared displacement with zero intervening bracket. A countable choice of such times detects any movement. The remaining variation at $\tau_s$ must be feasible from $Y_s$ by Theorem 1, applied on compact sets with a strict shortfall. This gives $Y\in\Gamma_S$ almost surely. Conversely, contract a feasible path slightly toward $u$ to obtain interior slack. For $s<S$ the contracted point is interior to the convex superlevel set at $S-s$, since that set contains a neighborhood of $u$. Equality there would give a local minimum excluded by the constant lower viscosity test in Larsson and Ruf (2021, Theorem 5.1). At $S$ use interior positivity. Run isotropic Brownian motion of trace rate one in the simplex hyperplane until first boundary contact, equality of $v(Y_s)$ with $S-s$, or $S$. If necessary, paste a surviving martingale by the measurable selection in Larsson and Ruf, *Minimum curvature flow and martingale exit times*, Proposition 2.2(ii). Brownian full support gives positive probability to a sufficiently small tube around the contracted path. An equivalent change of law can put arbitrarily high probability in that tube. Finite mixtures and limits yield the closed convex hull.

**Scope of the closure statement.** The constant path $u$ minimizes both statistics on $\Gamma_S$. This puts $1/d$ in the closure of attainable expectations. It does not show that any admissible market without relative arbitrage attains that value. The next proof establishes the exact distinction independently of Theorem 5.

### Theorem 6. A discontinuity for expected concentration

For $d\ge3$, $0<\alpha<1$ and either choice of start described above, the two sharp horizons in units of quadratic variation are

$$
\boxed{M_D(h)=M_R(h)=
\begin{cases}
0, & h=1/d,\\
M_d, & h>1/d.
\end{cases}}
$$

For $h<1/d$ both restrictions are infeasible. At $h=1/d$ every market satisfying the single observation cap admits strong relative arbitrage, while the running cap admits no market at any positive horizon. For each $0<S<M_d$ the infimum of either expectation over markets without relative arbitrage is $1/d$ and is never attained. The formula concerns suprema and makes no assertion of attainment at $S=M_d$.

#### Proof, part 1. The endpoint

**One observation.** On the simplex, expanding the square gives

$$
H(x)-1/d=|x-u|^2\ge 0.
$$

Thus $\mathbb E_P[D_S]\le 1/d$ forces $Y_{\alpha S}=u$ almost surely. Trade with exposure $-2\mu$ until $\tau=\tau_{\alpha S}$ and then hold the market. Before stopping, the holdings $\theta_i(t)=A_t+H(\mu_0)+|\mu_t-e_i|^2$ are nonnegative, where $e_i$ is the $i$th coordinate vector. Their value is $1+A_t+H(\mu_0)-H(\mu_t)$. Since $\sum_i d\mu_i=0$, Ito's formula gives $dV_t=-2\mu_t\cdot d\mu_t=\theta_t\cdot d\mu_t$. The switch to $V_\tau$ units of the market preserves the gain. For every $S>0$,

$$
V_T=V_\tau=1+\alpha S+H(\mu_0)-1/d\ge 1+\alpha S>1.
$$

This case is feasible. For example, in normalized time choose a tangent unit vector $e$ and $0<b<1/d$. Let $Z$ be a scalar Brownian bridge from zero to zero on $[0,\alpha S]$, followed by an independent Brownian motion starting at zero. Set $g_b(x)=\mathrm{dist}(x,2b\mathbb Z)$. Then $u+e\,g_b(Z_t)$ stays in the simplex and returns to $u$ at $\alpha S$. The bridge drift is integrable up to its pinning time $a=\alpha S$ since $\mathbb E|Z_t|/(a-t)\le 1/\sqrt{a-t}$ for $t<a$. The piecewise linear function $g_b$ has slopes of absolute value one away from its countable kinks. The Ito-Tanaka and occupation time formulas therefore give trace $t$.

**Running maximum.** The cap $\mathbb E_P[R_S]\le1/d$ forces all sampled weights to equal $u$ simultaneously almost surely. For a continuous nondecreasing clock, the first-passage substitution and the occupation time formula give

$$
S=\int_0^S \mathbf{1}_{\{Y_s=u\}}\,ds
=\int_0^{\tau_S}\mathbf{1}_{\{\mu_t=u\}}\,dA_t
\le\sum_i\int_0^{\tau_S}\mathbf{1}_{\{\mu_i(t)=1/d\}}\,d[\mu_i]_t=0.
$$

The last equality holds because a singleton has zero Lebesgue measure in the occupation density formula. This contradiction rules out $S>0$ even when $A$ has flat intervals.

#### Proof, part 2. Every strictly larger cap

**A surviving martingale.** Fix $0<S<M_d$ and $h>1/d$. We work with $\eta=1$ and rescale at the end. By the martingale representation of the horizon and quasiconcavity of $v$ (Larsson and Ruf, 2021, Theorems 3.1 and 5.1), $v(u)=M_d$. Indeed, all permutations of a maximizer have the same value, and their average is $u$. The convex superlevel set at that value contains their average. Choose $S<L<M_d$. By the definition of $v(u)$ there is a continuous simplex martingale $X$ from $u$ on $[0,L]$ with $\sum_i[X_i]_t=t$. Equivalently, one can stop a surviving martingale at the inverse of its trace clock. No closed form for $M_d$ is needed.

**Choice of parameters.** Choose $\sqrt{S/L}<c<1$. Put

$$
\varepsilon=\frac{\min(h,1)-1/d}{4},\qquad
r=\frac12\min\left\{\frac{1-c}{d},\varepsilon\right\},\qquad
b=\frac{1-c}{d}-r>0.
$$

Then $0<r<\varepsilon<1$ and
$1/d+r^2+\varepsilon(1-1/d)<h$.

**Construction under the martingale law.** On a product space with law $Q$, let $B$ be a standard scalar Brownian motion independent of $X$. Choose a unit vector $e$ with $\sum_i e_i=0$. Define, for $0\le s\le S$,

$$
\sigma=S\wedge\inf\{t\ge0:|B_t|\ge r\},\qquad
q_s=\frac{(s-\sigma)^+}{c^2},\qquad
Y_s=u+eB_{s\wedge\sigma}+c(X_{q_s}-u).
$$

Before $\sigma$ only the Brownian term moves. Afterwards the independent martingale runs at speed $1/c^2$. The sampling times satisfy $q_s\le S/c^2<L$. The coordinates sum to one and $Y_i(s)\ge 1/d-r-c/d=b$ because $|e_i|\le1$ and $X_i\ge0$.

Use the usual augmentation of the filtration revealing $B$ through $s$ and $X$ through $q_s$. More precisely, start with the sigma field generated by $B_t$ for $t\le s$ and $X_{v\wedge q_s}$ for $0\le v\le L$. The stopped Brownian term remains a martingale if the entire independent $X$ path is revealed at time zero. For the other term, condition on the entire $B$ path. Then $q_s$ is deterministic, so $X_{q_s}$ is a martingale with this path and its own past revealed. Each term is adapted to the smaller common filtration. The tower property and continuity of the bounded processes give the martingale property there and after augmentation.

The terms move on disjoint time intervals except at $\sigma$, where continuous brackets have no atom. Their cross variation vanishes. The trace of the stopped Brownian term is $s\wedge\sigma$. Conditioning on $B$ gives trace $c^2q_s$ for the second term by deterministic time change. Hence

$$
\sum_i[Y_i]_s=s\wedge\sigma+c^2q_s=s.
$$

#### Proof, part 3. Changing the physical probabilities

The event $E=\{\sup_{s\le S}|B_s|<r\}$ has positive probability. To see this, put $k=\pi/(2r)$. By Ito's formula, $\exp(k^2t/2)\cos(k B_t)$ stopped at $\sigma$ is a bounded martingale up to $S$. At a boundary hit the cosine vanishes. Taking expectations gives

$$
1=e^{k^2 S/2}\mathbb E_Q[\mathbf{1}_E\cos(k B_S)]
\le e^{k^2 S/2} Q(E).
$$

On $E$, $\sigma=S$ and $Y_s=u+eB_s$ throughout the interval, so $R_S\le 1/d+r^2$. On all paths $R_S\le1$. Set

$$
P=(1-\varepsilon)Q(\,\cdot\mid E)+\varepsilon Q,\qquad
\frac{dP}{dQ}=\varepsilon+(1-\varepsilon)\frac{\mathbf{1}_E}{Q(E)}>0.
$$

Thus $P$ and $Q$ are equivalent. The process remains a continuous semimartingale with the same quadratic variation under $P$. Under $Q$ every admissible nonnegative self-financing relative wealth process is a nonnegative local martingale, hence a supermartingale. Equivalence preserves stochastic integrals, almost sure inequalities and events of positive probability. A relative arbitrage under $P$ would therefore contradict the supermartingale bound under $Q$. At the same time,

$$
\begin{aligned}
\mathbb E_P[D_S]\le\mathbb E_P[R_S]
&=(1-\varepsilon)\mathbb E_Q[R_S\mid E]+\varepsilon\mathbb E_Q[R_S]\\
&\le(1-\varepsilon)(1/d+r^2)+\varepsilon\\
&\le 1/d+r^2+\varepsilon(1-1/d)<h.
\end{aligned}
$$

Keeping $\varepsilon>0$ preserves equivalence. Taking $h$ arbitrarily close to $1/d$ proves the infimum claim, while part 1 excludes attainment.

**Extension and sharpness.** If the clock floor is required for all future times, append $Y_{S+t}=Y_S+e\,g_b(W_t)$ for an independent Brownian motion $W$ revealed only after $S$. The coordinate margin $b$ keeps the weights in the simplex and the same folding argument adds trace $t$. Set $\mu_t=Y_{\eta t}$ with the correspondingly rescaled filtration. This yields $A_t=\eta t$ and the desired observations, without changing the argument up to $T$. The uniform start also qualifies when starts are free. Every $S<M_d$ with $S>0$ is therefore possible for each $h>1/d$. Adding a constraint cannot increase the unrestricted supremum $M_d$, proving the matching upper bound.

**Calendar maximum.** The same cutoff holds for $\mathbb E_P[\sup_{0\le t\le T}H(\mu_t)]\le h$. This supremum dominates $R_S$, and the constant-speed construction makes them identical. At the floor the weights would be constant throughout $[0,T]$, contradicting $A_T\ge S>0$.

**Interpretation.** A hard cap limits every path. An expected maximum cap permits rare paths with high concentration. The construction keeps those paths possible under both laws while reducing their physical probability. At the minimum even those rare paths are excluded. For example, with four stocks the horizon jumps from zero at $h=0.25$ to $M_4$ at every $h>0.25$.

**Related lower constraint.** The inequality in the other direction has a different effect. For $1/d<h<1$ and $m(a)=\max\{H(x):v(x)\ge a\}$, the condition $\mathbb E_P[D_S]\ge h$ strictly shortens the horizon when $h>m((1-\alpha)M_d)$. Indeed Theorem 5 bounds $D_S$ by $m((1-\alpha)S)$ under absence of relative arbitrage. Compactness and continuity of $v$ make $m$ upper semicontinuous, so the strict gap persists just below $M_d$. A market without relative arbitrage at $M_d$ would also be without it at every earlier deadline. Applying the same bound at the fixed observation level $\alpha M_d$ and taking deadlines $S'\uparrow M_d$ with observation fractions $\alpha M_d/S'$ rules out that endpoint as well.

## 6. Scope of the Lean 4 Verification

The Lean 4 module [Q4.lean](../lean/RelativeArbitrage/Q4.lean) checks selected deterministic steps. From the repository's [Lean workspace](../lean/README.md), run `lake build`. The ten new results supporting Theorem 6 cover the following steps.

- **Minimum and equality.** The lemmas `herfindahl_centering`, `sqDist_zero_iff` and `herfindahl_minimum` establish the squared-distance identity and its equality case in any finite dimension over the rationals.
- **Endpoint.** The lemma `finite_expectation_at_floor` treats finite distributions and positive-mass outcomes. Given equality at the observation, `herfindahl_stop_gain` checks the gain bound for every initial concentration at least $1/d$.
- **Continuation.** The lemmas `splice_coordinate_floor` and `splice_clock` check the coordinate margin, the available lifetime and the trace identity after the switch.
- **Strict slack.** The lemmas `strict_slack_parameters` and `mixture_strict_cap` construct rational parameters and bound the mixture given the two component means.
- **Conditional cutoff.** The lemma `cap_horizon_dichotomy` derives the two regimes over a general linear order from an unrestricted upper bound, nonattainment and the infimum property. Its hypotheses about feasible models are proved in the text.

The earlier checks cover the following results.

1. **Theorem 1 scaling:** `theorem1_long_only_scaling` (strict positivity of holdings $\theta_i > 0$ under $0 < \lambda < 1/(1 + B + 2\|h\|_\infty)$).
2. **Theorem 2 (Herfindahl budget):** `herfindahl_value_identity` and `herfindahl_holdings_nonneg` ($\sum \theta_i \mu_i = V$ and $\theta_i \ge 0$).
3. **Theorem 3 & reciprocal caps:** `theorem3_support_expansion` (exact expansion to $M_d - 4\delta^2(M_d - B^2)$) and `reciprocal_cap_radius_and_angle` ($R_k^2 = 1/k - 1/d$ and $\cos\alpha_k = 1 - d/[k(d-k)]$).
4. **Theorem 10 (eigenvalue ceiling):** `eigenvalue_bound_optimization` and `eigenvalue_bound_strict` ($u^2 + (1 - cu)^2 M_d = M_d / (1 + c^2 M_d) < M_d$).
5. **Section 13 (finite rebalancing):** `finite_rebalancing_telescope` (exact discrete squared-distance telescoping identity $-2\sum (x_k - c)\Delta x_k = \sum (\Delta x_k)^2 + (x_0 - c)^2 - (x_N - c)^2$).

The continuous-time arguments are mathematical proofs in the text. The Lean module does not construct Brownian paths, prove the existence of the surviving martingale, establish the filtration and occupation time arguments, or formalize the change of law. The general superposition, compactness and geometric PDE arguments are also outside this module.

## 7. References

- M. Larsson and J. Ruf (2021). *Relative Arbitrage: Sharp Time Horizons and Motion by Curvature*. *Mathematical Finance* 31, 885-906 ([arXiv:2003.13601v2](https://arxiv.org/abs/2003.13601v2), Theorems 3.1 and 5.1).
- M. Larsson and J. Ruf. *Minimum curvature flow and martingale exit times* ([arXiv:2003.13611](https://arxiv.org/abs/2003.13611), Proposition 2.2).
- D. Trevisan (2016). *Well-posedness of multidimensional diffusion processes with weakly differentiable coefficients*. *Electronic Journal of Probability* 21, 1-41.
- A. G. Bhatt and V. S. Borkar (1996). *Occupation measures for controlled Markov processes: characterization and optimality*. *Annals of Probability* 24, 1531-1562.
- E. R. Fernholz, I. Karatzas, and J. Ruf (2018). *Volatility and Arbitrage*. *Annals of Applied Probability* 28, 378-417.
- J.-H. Lai, M. Shkolnikov, and H. M. Soner (2025). *Relative arbitrage problem under eigenvalue lower bounds*. arXiv:2512.17702.
