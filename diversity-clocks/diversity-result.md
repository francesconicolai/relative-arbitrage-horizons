# Which Volatility Clocks Guarantee Relative Arbitrage, and When Are Simple Diversity Portfolios Optimal?

> **What this paper does.** Questions 2 and 3 measure market volatility with two different clocks and find opposite large-market behavior. Under raw squared weight changes (Question 2), Larsson and Ruf's simple quadratic portfolio needs horizon $1 - 1/d$, whereas the shortest guaranteed horizon stays below $2/\pi \approx 0.6366$ even with infinitely many stocks. Under the Shannon entropy clock (Question 3), Fernholz's simple entropy portfolio needs horizon $\log d$, and the gap between $\log d$ and the shortest guaranteed horizon shrinks to zero as $d$ grows. Here we embed both clocks into the full one-parameter family of power (Tsallis) volatility clocks $A_t^{(\alpha)}$ for $\alpha \in \mathbb{R}$, alongside general symmetric concave generators $G$. We map out four distinct regimes across the real line. For $\alpha \le 0$ (including the equal-weighted log-return variance clock at $\alpha = 0$), no finite horizon ever guarantees relative arbitrage once Vervuurt and Karatzas's (2015) positive weight floor is dropped, because a single shrinking micro-cap can run the clock forever while total market weights remain a martingale. For every $\alpha > 0$, two-stock markets admit arbitrage immediately ($T_2(\alpha) = 0$), while markets with $d \ge 3$ stocks satisfy a universal sandwich $G_\alpha(u_d) - G_\alpha(u_2) \le T_d(\alpha) < G_\alpha(u_d)$ so static power portfolios are strictly suboptimal in every finite dimension. As the number of stocks grows ($d \to \infty$), $\alpha = 1$ (Shannon entropy) is a sharp phase transition. Static diversity portfolios become asymptotically optimal ($T_d(\alpha) / G_\alpha(u_d) \to 1$) if and only if $0 < \alpha \le 1$, whereas every concentration-weighted clock $\alpha > 1$ retains a permanent, dimension-free efficiency gap. The same face-cascade construction also settles Larsson and Ruf's (2021, Section 6) geometric-mean horizon conjecture in every dimension, yielding $T_2(R_2) = 0$ for two stocks and $T_d(R_d) = 1/d$ for all $d \ge 3$.

## 1. The Question and Setup

Fix $d \ge 2$ stocks whose market-capitalization weights $\mu_t = (\mu_{1,t}, \dots, \mu_{d,t})$ evolve as a continuous semimartingale in the closed simplex $\Delta_d = \{x \in [0, 1]^d : \sum_{i=1}^d x_i = 1\}$, with open interior $\Delta_d^\circ = \{x \in (0, 1)^d : \sum_{i=1}^d x_i = 1\}$ and equal-weight center $u_d = (1/d, \dots, 1/d)$. For each real exponent $\alpha \in \mathbb{R}$, define the **power volatility clock**

$$
A_t^{(\alpha)} := \frac{1}{2} \sum_{i=1}^d \int_0^t 1_{\{\mu_{i,s} > 0\}}\,\mu_{i,s}^{\alpha - 2}\,d[\mu_i]_s, \qquad t \ge 0.
$$

A market $\mu$ is $\alpha$-sufficiently volatile if $A_t^{(\alpha)} \ge t$ almost surely for all $t \ge 0$. Define the critical relative arbitrage horizon $T_d(\alpha) \in [0, +\infty]$ as the infimum of deadlines $T > 0$ such that every $\alpha$-sufficiently volatile market in $\Delta_d$ admits relative arbitrage with respect to the market portfolio over $[0, T]$ (with $\inf \varnothing = +\infty$).

Varying $\alpha$ changes how the clock weights small-cap movements against mega-cap movements:

1. At $\alpha = 2$, the occupation-times formula gives $\int_0^t 1_{\{\mu_{i,s} = 0\}}\,d[\mu_i]_s = 0$, so $A_t^{(2)} = \frac{1}{2}\sum_{i=1}^d [\mu_i]_t = \frac{1}{2} A_t$ is half the raw quadratic-variation clock of Larsson and Ruf (2021), and $T_d(2) = \frac{1}{2} M_d$ from Questions 1 and 2.
2. At $\alpha = 1$, $A_t^{(1)} = \frac{1}{2}\sum_{i=1}^d \int_0^t 1_{\{\mu_{i,s} > 0\}}\,\mu_{i,s}^{-1}\,d[\mu_i]_s = A_t^H$ is the Shannon entropy (excess-growth) clock of Larsson and Ruf (2021, Definition 6.1), so $T_d(1) = T_d$ from Question 3.
3. For $0 < \alpha < 1$, $A_t^{(\alpha)}$ weights small-cap quadratic variation by $\mu_{i,s}^{\alpha - 2}$, matching the additive compensator clock of Fernholz's (2002) diversity-$p$ family ($p = \alpha$).
4. At $\alpha = 0$, on $\Delta_d^\circ$, $A_t^{(0)} = \frac{1}{2}\sum_{i=1}^d \int_0^t \mu_{i,s}^{-2}\,d[\mu_i]_s = \frac{1}{2}\sum_{i=1}^d [\log \mu_i]_t$ sums the log-weight quadratic variations with equal weights across firms regardless of market share (the compensator of Burg log-diversity $-\sum_{i=1}^d \log x_i$).

For $\alpha > 0$, the associated normalized **Tsallis diversity generator** on $\Delta_d$ is

$$
G_\alpha(x) := \begin{cases} \dfrac{1 - \sum_{i=1}^d x_i^\alpha}{\alpha(\alpha - 1)}, & \alpha > 0,\; \alpha \ne 1, \\[10pt] -\sum_{i=1}^d x_i \log x_i, & \alpha = 1, \end{cases}
$$

with $0^\alpha = 0$ and $0 \log 0 = 0$. On every open face $\Delta_I^\circ = \{x \in \Delta_d : x_i > 0 \iff i \in I\}$, $-\partial_{ij}^2 G_\alpha(x) = \delta_{ij} x_i^{\alpha - 2}$ ($i, j \in I$), $\min_{\Delta_d} G_\alpha = 0$ at the corners, and $\max_{\Delta_d} G_\alpha = G_\alpha(u_d)$, where $G_\alpha(u_d) = \frac{1 - d^{1 - \alpha}}{\alpha(\alpha - 1)}$ for $\alpha \ne 1$ and $G_1(u_d) = \log d$. When a deflator exists (or $\mu_t \in \Delta_d^\circ$ for all $t$, and unconditionally for $\alpha \ge 2$), additive functional generation by $G_\alpha$ (Karatzas and Ruf 2017, Proposition 4.3 and Theorem 5.1; Fernholz, Karatzas, and Ruf 2018, Corollary 4.4) produces a model-free long-only strategy with relative wealth $V_t = 1 + \bigl(G_\alpha(\mu_t) - G_\alpha(\mu_0) + \Gamma^{G_\alpha}(t)\bigr) / G_\alpha(u_d)$, guaranteeing strong relative arbitrage at every deadline $T > G_\alpha(u_d)$.

More generally, as in Larsson and Ruf (2021, Definition 6.1), for any nonnegative continuous concave generator $G : \Delta_d \to [0, \infty)$ that is $C^2$ on $\Delta_d^\circ$ (and on open subfaces where $G$ is nonconstant) with $\min_{\Delta_d} G = 0$, we denote by $T_d(G)$ the critical horizon under the compensator clock $\Gamma^G(t) \ge t$ for all $t \ge 0$. We ask two questions:

1. For which exponents $\alpha \in \mathbb{R}$ (and general generators $G$) is the critical arbitrage horizon finite, zero, or determinable in closed form?
2. When $d \ge 3$ and $\alpha > 0$, how close does the static diversity portfolio horizon $G_\alpha(u_d)$ come to the true shortest horizon $T_d(\alpha)$, and why do $\alpha = 1$ and $\alpha = 2$ behave differently as $d \to \infty$?

## 2. Summary of the Four-Regime Phase Diagram

| Clock family / exponent | $d = 2$ horizon | Finite-$d$ regime ($d \ge 3$) | Large-$d$ static portfolio efficiency $\lim_{d \to \infty} \frac{T_d(\alpha)}{G_\alpha(u_d)}$ |
| :--- | :--- | :--- | :--- |
| $\alpha \le 0$ (equal-weight log-variance & negative diversity) | $T_2(\alpha) = +\infty$ | $T_d(\alpha) = +\infty$ (even on $\Delta_d^\circ$) | Arbitrage fails without a uniform weight floor $\mu_{i,t} \ge \varphi > 0$ |
| $0 < \alpha < 1$ (Fernholz diversity-$p$ clocks) | $T_2(\alpha) = 0$ | $G_\alpha(u_d) - G_\alpha(u_2) \le T_d(\alpha) < G_\alpha(u_d)$ | $1$ (polynomial gap ratio $O(d^{\alpha - 1})$) |
| $\alpha = 1$ (Shannon entropy clock, Q3) | $T_2(1) = 0$ | $\log(d/2) \le T_d(1) < \log d$ | $1$ (logarithmic gap $\Theta(1 / \log d)$ up to $\log\log d$ factors) |
| $\alpha > 1$ (concentration / Herfindahl-type clocks) | $T_2(\alpha) = 0$ | $G_\alpha(u_d) - G_\alpha(u_2) \le T_d(\alpha) \le G_\alpha(u_d) - c(\alpha)$ | Strictly $< 1$ (permanent gap $c(\alpha) > 0$; $2/\pi$ under Q2 at $\alpha = 2$) |
| Geometric mean $R_d(x) = \prod_{i=1}^d x_i^{1/d}$ | $T_2(R_2) = 0$ | $T_d(R_d) = 1/d$ (exact for all $d \ge 3$) | $1$ (attained exactly in every dimension $d \ge 3$) |

## 3. Theorem 1: Explosion Below $\alpha = 0$ and Two-Stock Collapse Above $\alpha = 0$

Vervuurt and Karatzas (2015, Theorem 1) show that negative-parameter diversity portfolios ($p < 0$) achieve long-horizon relative arbitrage under a uniform eigenvalue floor when market weights satisfy a strict no-failure condition $\min_i \mu_{i,t} > \varphi > 0$. Dropping that uniform floor causes an immediate phase transition at $\alpha = 0$.

> **Theorem 1 (Sharp boundary at $\alpha = 0$ and two-stock collapse).**
> 1. For every $\alpha \le 0$ and every dimension $d \ge 2$, $T_d(\alpha) = +\infty$. In fact, there exists a continuous bounded martingale $\mu_t \in \Delta_d^\circ$ starting at $\mu_0 = u_d$ with strictly positive weights for all $t \ge 0$ and $A_t^{(\alpha)} = t$ for all $t \ge 0$, admitting no relative arbitrage on $[0, T]$ for any $T < \infty$.
> 2. For $d = 2$ stocks and every $\alpha > 0$, $T_2(\alpha) = 0$.

### Proof of Theorem 1

**Part 1 ($\alpha \le 0$, $d \ge 2$).** Set $c = 2/d \in (0, 1]$. Freeze $\mu_{3,t} \equiv \dots \equiv \mu_{d,t} \equiv 1/d$ when $d \ge 3$, and set $\mu_{1,t} = X_t$, $\mu_{2,t} = c - X_t$, where $X_0 = c/2 = 1/d$. On $[0, c]$, define

$$
\sigma_\alpha(x) := \frac{\sqrt{2}\, x^p (c - x)^p}{\sqrt{x^{2p} + (c - x)^{2p}}}, \qquad p := 1 - \frac{\alpha}{2} \ge 1,
$$

with $\sigma_\alpha(0) = \sigma_\alpha(c) = 0$. Because $x^{2p} + (c - x)^{2p} \ge 2^{1 - 2p} c^{2p} > 0$ everywhere on $[0, c]$ and $p \ge 1$, the map $\sigma_\alpha$ is $C^1$ on $[0, c]$ (hence globally Lipschitz) and satisfies the linear envelope

$$
0 < \sigma_\alpha(x) \le \sqrt{2}\, x^p \le \sqrt{2}\, c^{p - 1} x \qquad \text{and} \qquad \sigma_\alpha(x) \le \sqrt{2}\, c^{p - 1}(c - x) \qquad \text{for all } x \in (0, c).
$$

On a Brownian filtration, the SDE $dX_t = \sigma_\alpha(X_t)\,dW_t$ with $X_0 = c/2$ admits a unique global strong solution. Since $0$ and $c$ are equilibrium points of the Lipschitz SDE, comparison keeps $X_t \in [0, c]$. To verify strict positivity $X_t \in (0, c)$ for all $t \ge 0$, fix $0 < \varepsilon < c/2$ and let $\tau_\varepsilon = \inf\{t \ge 0 : X_t \notin (\varepsilon, c - \varepsilon)\}$. Applying Ito's formula to $L(x) := -\log x - \log(c - x) \ge -2\log(c/2)$ on $[0, t \wedge \tau_\varepsilon]$ gives

$$
\mathbb{E}\bigl[L(X_{t \wedge \tau_\varepsilon})\bigr] = L(c/2) + \frac{1}{2}\mathbb{E}\left[\int_0^{t \wedge \tau_\varepsilon} \sigma_\alpha(X_s)^2\left(\frac{1}{X_s^2} + \frac{1}{(c - X_s)^2}\right)ds\right] \le L(c/2) + 2 c^{2p - 2} t,
$$

because $\sigma_\alpha(x)^2 / x^2 \le 2 c^{2p - 2}$ and $\sigma_\alpha(x)^2 / (c - x)^2 \le 2 c^{2p - 2}$. On $\{\tau_\varepsilon \le t\}$, $L(X_{t \wedge \tau_\varepsilon}) = -\log\varepsilon - \log(c - \varepsilon) \to +\infty$ as $\varepsilon \downarrow 0$, so Markov's inequality yields $\mathbb{P}(\tau_\varepsilon \le t) \to 0$ as $\varepsilon \downarrow 0$. Hence $X_t \in (0, c)$ for all $t \ge 0$ almost surely, meaning $\mu_t \in \Delta_d^\circ$ for all $t \ge 0$. Direct substitution gives

$$
dA_t^{(\alpha)} = \frac{1}{2}\bigl(X_t^{\alpha - 2} + (c - X_t)^{\alpha - 2}\bigr)\sigma_\alpha(X_t)^2\,dt = \frac{1}{2}\bigl(X_t^{-2p} + (c - X_t)^{-2p}\bigr)\frac{2 X_t^{2p}(c - X_t)^{2p}}{X_t^{2p} + (c - X_t)^{2p}}\,dt = dt,
$$

so $A_t^{(\alpha)} = t$ for all $t \ge 0$. Because $\mu$ is a bounded true martingale under the physical measure $P$, every self-financing nonnegative-wealth strategy $V_t = 1 + \int_0^t \theta_s \cdot d\mu_s \ge 0$ is a nonnegative local martingale, hence a $P$-supermartingale with $\mathbb{E}_P[V_T] \le 1$, ruling out relative arbitrage for every $T \in (0, \infty)$.

**Part 2 ($d = 2$, $\alpha > 0$).** Fix any $T > 0$ and suppose for contradiction that some two-stock market $\mu = (\mu_1, 1 - \mu_1)$ satisfying $A_t^{(\alpha)} \ge t$ admitted no relative arbitrage on $[0, T]$. By Delbaen and Schachermayer (1995, Theorem 1.4; see Larsson and Ruf 2021, Proof of Theorem 3.1), there exists a probability measure $Q \sim P$ on $\mathcal{F}_T$ under which $X_t := \mu_{1, t}$ is a continuous $[0, 1]$-valued martingale on $[0, T]$ with $A_T^{(\alpha)} \ge T$ $Q$-almost surely. Notice first that $X_0 \in (0, 1)$, since $X_0 \in \{0, 1\}$ forces the bounded nonnegative martingale $X$ (or $1 - X$) to stay absorbed at the boundary on $[0, T]$, giving $A_T^{(\alpha)} = 0 < T$. Define the right-continuous time-change $\tau_s := \inf\{t \in [0, T] : A_t^{(\alpha)} > s\} \wedge T$ for $s \in [0, T]$. Whenever $\tau_{s-} < \tau_s$, we have $\int_{\tau_{s-}}^{\tau_s} 1_{\{X_u \in (0, 1)\}}\bigl(X_u^{\alpha - 2} + (1 - X_u)^{\alpha - 2}\bigr)\,d[X]_u = 0$, and because $X_u^{\alpha - 2} + (1 - X_u)^{\alpha - 2} > 0$ on $\{X_u \in (0, 1)\}$ while $\int_{\tau_{s-}}^{\tau_s} 1_{\{X_u \in \{0, 1\}\}}\,d[X]_u = 0$ by the occupation-times formula, $[X]_{\tau_s} = [X]_{\tau_{s-}}$, so $X$ is constant on $[\tau_{s-}, \tau_s]$. Thus $Y_s := X_{\tau_s}$ ($s \in [0, T]$) is a continuous $[0, 1]$-valued $Q$-martingale starting at $Y_0 = X_0 \in (0, 1)$ with $A_s^{(\alpha)}(Y) = s$ for all $s \in [0, T]$.

In particular, $Y$ cannot hit $\{0, 1\}$ strictly before time $T$ with positive $Q$-probability. Indeed, $\{0, 1\}$ are absorbing traps for bounded $[0, 1]$-valued martingales, so on $\{\zeta < T\}$ where $\zeta := \inf\{s \in [0, T] : Y_s \in \{0, 1\}\}$, $Y$ is constant on $[\zeta, T]$ and $A_T^{(\alpha)}(Y) = A_\zeta^{(\alpha)}(Y) = \zeta < T$, a contradiction. On $[0, \zeta)$, however, $d[Y]_s = \frac{2}{Y_s^{\alpha - 2} + (1 - Y_s)^{\alpha - 2}}\,ds =: \tilde{\sigma}_\alpha(Y_s)^2\,ds$, so by Levy's characterization (enlarging the probability space if needed at $\zeta$) $Y$ has the law up to $\zeta$ of the one-dimensional natural-scale diffusion $dY_s = \tilde{\sigma}_\alpha(Y_s)\,dB_s$ on $(0, 1)$ absorbed at $\{0, 1\}$. As $y \downarrow 0$, $\tilde{\sigma}_\alpha(y)^2 \sim 2 y^{2 - \alpha}$ for $0 < \alpha < 2$, $\tilde{\sigma}_2(y)^2 \equiv 1$ for $\alpha = 2$, and $\tilde{\sigma}_\alpha(y)^2 \to 2$ for $\alpha > 2$. In every case $\alpha > 0$, Feller's boundary accessibility integral converges at both endpoints,

$$
\int_0^{1/2} \frac{y}{\tilde{\sigma}_\alpha(y)^2}\,dy < \infty \qquad \text{and} \qquad \int_{1/2}^1 \frac{1 - y}{\tilde{\sigma}_\alpha(y)^2}\,dy < \infty.
$$

Both $0$ and $1$ are regular accessible boundaries (Karatzas and Shreve 1991, Section 5.5), which implies $Q(\zeta < T) > 0$ for every $T > 0$ and every $Y_0 \in (0, 1)$, a contradiction. $\square$

## 4. Theorem 2: Universal Face-Cascade Sandwich and the Geometric-Mean Horizon

For three or more stocks, boundary survival becomes possible because a martingale can diffuse along the level surfaces of a concave generator $G$ inside two-dimensional triangular slices while burning clock time equal to the drop in $G$. Let $\mathcal{G}_{\mathrm{sym}}$ denote the class of permutation-symmetric continuous concave functions $G : \Delta_d \to [0, \infty)$ with $\min_{\Delta_d} G = 0$ that are $C^2$ on the relative interior $\Delta_I^\circ$ of every face with $|I| \ge 2$ and satisfy $g_x = -D^2(G|_{\Delta_I^\circ})(x) > 0$ on the face tangent space $E_I = \{q \in \mathbb{R}^d : \sum_{i \in I} q_i = 0,\; q_j = 0 \text{ off } I\}$. Write $u_2 = (1/2, 1/2, 0, \dots, 0)$ for the midpoint of a two-stock edge.

Larsson and Ruf (2021, Section 6, p. 22) also highlighted the geometric-mean generator $R_d(x) = \prod_{i=1}^d x_i^{1/d}$ (which vanishes on the entire boundary $\partial \Delta_d$, so $R_d \notin \mathcal{G}_{\mathrm{sym}}$ for $d \ge 3$ because $R_d$ is identically zero on proper faces) and noted that its critical horizon "seems to be $\max_{y \in \Delta_d} R_d(y) = 1/d$; see also Fernholz et al. (2018, Remark 6.18)" (where Remark 6.18 treated $d = 3$ from initial points $\mu_0 \ne u_3$). Freezing $d - 3$ coordinates and running a single three-coordinate tangential stage resolves the geometric-mean horizon in every dimension $d \ge 2$.

> **Theorem 2 (Universal face-cascade sandwich and exact geometric-mean horizon).**
> 1. For every dimension $d \ge 3$ and every $G \in \mathcal{G}_{\mathrm{sym}}$,
>
> $$
> G(u_d) - G(u_2) \;\le\; T_d(G) \;\le\; G(u_d).
> $$
>
> 2. For the geometric-mean generator $R_d(x) = \prod_{i=1}^d x_i^{1/d}$ under the compensator clock $\Gamma^{R_d}(t) \ge t$,
>
> $$
> T_d(R_d) = \begin{cases} 0, & d = 2, \\[4pt] \dfrac{1}{d}, & d \ge 3. \end{cases}
> $$

### Proof of Theorem 2

**Upper bounds.** Suppose no relative arbitrage exists on $[0, T]$ for a market $\mu$ satisfying $\Gamma^G(t) \ge t$. By FTAP (Larsson and Ruf 2021, Theorem 3.1), there exists $Q \sim P$ on $\mathcal{F}_T$ making $\mu$ a continuous $\Delta_d$-valued $Q$-martingale on $[0, T]$ (so a deflator exists). By Karatzas and Ruf (2017, Theorem 3.6(iii) and Remark 3.3), $G(\mu_t) + \Gamma^G(t)$ is a bounded $Q$-martingale (for $G_\alpha$ with $\alpha > 0$, this also follows directly by applying $C^2$ Ito's formula to $G_\alpha^\varepsilon(x)$ with shifted coordinates $x_i + \varepsilon$ and letting $\varepsilon \downarrow 0$ via monotone convergence and $\int_0^T 1_{\{\mu_{i,s} = 0\}}\,d[\mu_i]_s = 0$; for $R_d$, stopping at $\tau_m = \inf\{t : \min_i \mu_{i,t} \le 1/m\}$ before the absorbing boundary $\partial \Delta_d$ gives the same identity). Taking $Q$-expectations yields

$$
T \le \mathbb{E}_Q[\Gamma^G(T)] = G(\mu_0) - \mathbb{E}_Q[G(\mu_T)] \le G(u_d),
$$

proving $T_d(G) \le G(u_d)$ and $T_d(R_d) \le R_d(u_d) = 1/d$.

**Part 1 lower bound ($G \in \mathcal{G}_{\mathrm{sym}}$, $d \ge 3$).** Fix arbitrary $\delta_1, \dots, \delta_{d-2} > 0$. Starting from $X_0 = u_d$ at $T_0 = 0$, we construct a continuous $\Delta_d$-valued martingale through at most $d - 2$ stages so that each stage reduces the active support $I(x) = \{i : x_i > 0\}$ by at least one coordinate while accumulating deterministic clock time up to $\delta_r$ slack.

At the start $T_{r-1}$ of stage $r \in \{1, \dots, d - 2\}$, if $|I(X_{T_{r-1}})| \le 2$, set $T_r = T_{r-1}$. Otherwise pick the three smallest indices $i_1 < i_2 < i_3$ in $I(X_{T_{r-1}})$ and write $s = X_{i_1, T_{r-1}} + X_{i_2, T_{r-1}} + X_{i_3, T_{r-1}} > 0$, keeping all remaining $d - 3$ coordinates frozen throughout stage $r$.

- *Substep (a) (symmetry-breaking split if the three coordinates coincide).* On the event $\{X_{i_1, T_{r-1}} = X_{i_2, T_{r-1}} = X_{i_3, T_{r-1}} = s/3\}$, choose $\rho_r > 0$ by uniform continuity of $G$ on $\Delta_d$ so that $|x - y| \le \sqrt{2}\rho_r \implies |G(x) - G(y)| \le \delta_r$, set $\varepsilon_r = \min(\rho_r, s/6)$, and evolve $dX_{i_1, t} = -dX_{i_2, t} = \sqrt{2 / g_{X_t}[e_{i_1} - e_{i_2}, e_{i_1} - e_{i_2}]}\,dW_t$ up to $\tilde{T}_{r-1} := \inf\{t \ge T_{r-1} : |X_{i_1, t} - s/3| = \varepsilon_r\}$. Because $X_{i_1}, X_{i_2} \in [s/6, s/2]$ on $[T_{r-1}, \tilde{T}_{r-1}]$, the denominator is bounded away from $0$ and $\infty$, so $\tilde{T}_{r-1} < \infty$ almost surely, $A_{\tilde{T}_{r-1}}^G - A_{T_{r-1}}^G = \tilde{T}_{r-1} - T_{r-1} \ge 0$, $G(X_{\tilde{T}_{r-1}}) \ge G(X_{T_{r-1}}) - \delta_r$, and $X_{i_1, \tilde{T}_{r-1}} \ne X_{i_2, \tilde{T}_{r-1}}$. On the complementary event, set $\tilde{T}_{r-1} = T_{r-1}$.
- *Substep (b) (three-coordinate tangential level-set diffusion).* On the open slice $\Delta_{3, s}^\circ = \{(y_1, y_2, y_3) \in (0, s)^3 : y_1 + y_2 + y_3 = s\}$ (with the other $d - 3$ coordinates fixed), consider the skew-gradient vector

$$
b(x) := (\partial_{i_3} G(x) - \partial_{i_2} G(x))\,e_{i_1} + (\partial_{i_1} G(x) - \partial_{i_3} G(x))\,e_{i_2} + (\partial_{i_2} G(x) - \partial_{i_1} G(x))\,e_{i_3}.
$$

Clearly $\sum_{m=1}^d b_m(x) = 0$ and $\nabla G(x) \cdot b(x) = 0$. By permutation symmetry of $G$ and strict concavity on $E_I$, the slice restriction of $G$ has a unique critical point (its strict global maximizer) at $c_s = (s/3, s/3, s/3)$. Hence $b(x) \ne 0$ and $g_x[b(x), b(x)] > 0$ on $U_s := \Delta_{3, s}^\circ \setminus \{c_s\}$. At time $\tilde{T}_{r-1}$, $\ell_0 := G(X_{\tilde{T}_{r-1}}) < G(c_s)$, so for each integer $m \ge 1$ the set $K_m := \{y \in \Delta_{3, s} : \min(y_1, y_2, y_3) \ge 1/m,\; G(y) \le \ell_0\}$ is a compact subset of $U_s$ on which $\sigma(x) := \sqrt{2}\,b(x) / \sqrt{g_x[b(x), b(x)]}$ is continuous and bounded (and $C^1$ whenever $G$ is $C^3$ on open faces, as for all $G_\alpha$ and $R_d$). Solving $dX_t = \sigma(X_t)\,dW_t$ up to the exit time $\tau_m$ from $K_m$ (strongly when $G \in C^3$, or weakly via Skorokhod existence for $G \in C^2$) yields $G(X_t) = \ell_0 - (t - \tilde{T}_{r-1})$ and $A_t^G - A_{\tilde{T}_{r-1}}^G = t - \tilde{T}_{r-1}$ on $[\tilde{T}_{r-1}, \tau_m]$. Because $G(X_t) \le \ell_0$, $X$ can exit $K_m$ only where $\min(X_{i_1}, X_{i_2}, X_{i_3}) = 1/m$, and $G \ge 0$ bounds $\tau_m - \tilde{T}_{r-1} \le \ell_0$. As $m \to \infty$, $\tau_m \uparrow T_r \le \tilde{T}_{r-1} + \ell_0 < \infty$; by Doob's upcrossing inequality for bounded continuous martingales, $X_{T_r} := \lim_{t \uparrow T_r} X_t$ exists almost surely with $\min(X_{i_1, T_r}, X_{i_2, T_r}, X_{i_3, T_r}) = 0$, $|I(X_{T_r})| \le |I(X_{T_{r-1}})| - 1$, and $T_r - \tilde{T}_{r-1} = G(X_{\tilde{T}_{r-1}}) - G(X_{T_r})$.

After $d - 2$ stages, $|I(X_{T_{d-2}})| \le 2$, so $X_{T_{d-2}}$ lies on a two-stock edge where symmetry and concavity bound $G(X_{T_{d-2}}) \le G(u_2)$ almost surely. Telescoping the stage durations gives

$$
T_{d-2} \ge G(u_d) - G(X_{T_{d-2}}) - \sum_{r=1}^{d-2} \delta_r \;\ge\; G(u_d) - G(u_2) - \sum_{r=1}^{d-2} \delta_r =: S \qquad \text{almost surely,}
$$

with $A_t^G(X) = t$ for all $t \in [0, S]$. Speeding up time slightly via $\tilde{X}_t = X_{(1 + \varepsilon)t}$ on $[0, S/(1 + \varepsilon)]$ creates a clock buffer $\varepsilon S / (1 + \varepsilon) > 0$, allowing an exponential inward drift $\bar{\mu}_t = e^{-\kappa(t - S')}\tilde{X}_{S'} + (1 - e^{-\kappa(t - S')})u_d$ followed by the nonvanishing circular interior diffusion $\bar{\mu}_t + \frac{r_0}{4}(\cos(C B_t)\,v_1 + \sin(C B_t)\,v_2)$ (with orthonormal tangent vectors $v_1, v_2$ and large $C$) to extend $\tilde{X}$ to all $t \ge 0$ with $A_t^G \ge t$ for all $t \ge 0$ while keeping $\mu$ a martingale on $[0, S/(1 + \varepsilon)]$. Sending $\varepsilon \downarrow 0$ and $\delta_r \downarrow 0$ proves $T_d(G) \ge G(u_d) - G(u_2)$.

**Part 2 (exact geometric-mean horizon $T_d(R_d)$).** For $d = 2$, $R_2(x, 1 - x) = \sqrt{x(1 - x)}$ is bounded and continuous on $\Delta_2$ with $-D^2 R_2[q, q] = \frac{1}{4} x^{-3/2}(1 - x)^{-3/2}(q_1 - q_2)^2$ on $\Delta_2^\circ$, so the unit-clock volatility $\tilde{\sigma}(x)^2 = 8 x^{3/2}(1 - x)^{3/2}$ satisfies $\int_0^{1/2} \frac{x}{8 x^{3/2}(1 - x)^{3/2}}\,dx < \infty$. By the same Feller accessibility argument as in Theorem 1 Part 2 (or Proposition 5.13 of Fernholz, Karatzas, and Ruf 2018), $T_2(R_2) = 0$.

For $d \ge 3$, write $p = 1/d \in (0, 1/3]$. At any interior point $x \in \Delta_d^\circ$ and any three-coordinate tangent vector $q = (q_1, q_2, q_3, 0, \dots, 0) \ne 0$ with $q_1 + q_2 + q_3 = 0$, setting $u_i = q_i / x_i$ ($i = 1, 2, 3$) and using $3(u_1^2 + u_2^2 + u_3^2) - (u_1 + u_2 + u_3)^2 = (u_1 - u_2)^2 + (u_2 - u_3)^2 + (u_3 - u_1)^2$ yields the exact identity

$$
\frac{-D^2 R_d(x)[q, q]}{R_d(x)} = p\sum_{i=1}^3 u_i^2 - p^2\left(\sum_{i=1}^3 u_i\right)^2 = p(1 - 3p)\sum_{i=1}^3 u_i^2 + p^2\bigl[(u_1 - u_2)^2 + (u_2 - u_3)^2 + (u_3 - u_1)^2\bigr].
$$

Because $1 - 3p = 1 - 3/d \ge 0$ for all $d \ge 3$ and $u_1 = u_2 = u_3 = c$ would imply $0 = q_1 + q_2 + q_3 = c(x_1 + x_2 + x_3)$, forcing $c = 0$ and $q = 0$, we have $-D^2 R_d(x)[q, q] > 0$ strictly for every nonzero three-coordinate tangent $q$ on $\Delta_d^\circ$. Running **Stage 1 alone** from $X_0 = u_d$ on $(X_1, X_2, X_3)$ while freezing $X_4 \equiv \dots \equiv X_d \equiv 1/d$ keeps $X_t \in \Delta_d^\circ$ throughout $[0, T_1)$ and drives $\min(X_{1, T_1}, X_{2, T_1}, X_{3, T_1})$ to $0$ at time $T_1$. Because $R_d(x) = \prod_{i=1}^d x_i^{1/d}$ vanishes immediately as soon as a single coordinate hits $0$, we have $R_d(X_{T_1}) = 0$ and $T_1 \ge R_d(u_d) - 0 - \delta_1 = \frac{1}{d} - \delta_1$ almost surely. Stopping at $S = \frac{1}{d} - 2\delta_1 < T_1$ keeps $\min_i X_{i, t} \ge \delta_1^d > 0$ strictly inside $\Delta_d^\circ$ on $[0, S]$, where the circular interior extension continues $\mu_t \in \Delta_d^\circ$ for all $t \ge S$ with $\Gamma^{R_d}(t) \ge t$ for all $t \ge 0$. Letting $\delta_1 \downarrow 0$ establishes $T_d(R_d) = 1/d$ for every $d \ge 3$. $\square$

## 5. Theorem 3: Strict Finite-$d$ Gap and Large-$d$ Optimality for $0 < \alpha \le 1$

Unlike the geometric mean $R_d$, the power generator $G_\alpha$ ($\alpha > 0$) does not vanish when the first stock hits zero, since $G_\alpha(u_2) > 0$ on every two-stock edge. As a result, static power portfolios are strictly suboptimal in every finite dimension $d \ge 3$. For $0 < \alpha \le 1$, we establish an explicit exponential slack inequality that unifies $0 < \alpha < 1$ continuously with Question 3 ($\alpha = 1$).

> **Theorem 3 (Unified exponential upper bound and large-$d$ optimality for $0 < \alpha \le 1$).**
> For every dimension $d \ge 3$ and every $\alpha \in (0, 1]$,
>
> $$
> G_\alpha(u_d) - G_\alpha(u_2) \;\le\; T_d(\alpha) \;<\; T_d(\alpha) + G_\alpha(u_2)\exp\bigl(1 - \tfrac{2}{d} - 2T_d(\alpha)\bigr) \;\le\; G_\alpha(u_d),
> $$
>
> and the static Tsallis portfolio is asymptotically horizon-optimal as $d \to \infty$, with
>
> $$
> \lim_{d \to \infty} \frac{T_d(\alpha)}{G_\alpha(u_d)} = 1 \qquad \text{for all } \alpha \in (0, 1].
> $$

### Proof of Theorem 3

The lower bound $T_d(\alpha) \ge G_\alpha(u_d) - G_\alpha(u_2)$ follows from Theorem 2 Part 1 since $G_\alpha \in \mathcal{G}_{\mathrm{sym}}$. At $\alpha = 1$, $G_1(u_d) = \log d$ and $G_1(u_2) = \log 2$, so $\frac{T_d(1)}{\log d} \ge 1 - \frac{\log 2}{\log d} \to 1$; for $0 < \alpha < 1$,

$$
\frac{T_d(\alpha)}{G_\alpha(u_d)} \;\ge\; 1 - \frac{G_\alpha(u_2)}{G_\alpha(u_d)} = 1 - \frac{2^{1 - \alpha} - 1}{d^{1 - \alpha} - 1} = 1 - O(d^{\alpha - 1}) \longrightarrow 1 \qquad (d \to \infty).
$$

For the strict upper bound, the case $\alpha = 1$ is Theorem 2 of Question 3, and the same merging-and-whitening method extends to all $\alpha \in (0, 1]$ without invoking viscosity comparison:

1. **Pairwise merging inequality $G_\alpha(x) \ge 2 G_\alpha(u_2) Q(x)$.** Write $Q(x) = 1 - \sum_{i=1}^d x_i^2$. For $0 < \alpha < 1$ and $u \in [-1, 1]$, the binomial series $(1 \pm u)^\alpha = 1 \pm \alpha u - \sum_{k=2}^\infty c_k (\pm u)^k$ has $c_k > 0$, so $(1 + u)^\alpha + (1 - u)^\alpha = 2 - 2\sum_{m=1}^\infty c_{2m} u^{2m} \ge 2 - (2\sum_{m=1}^\infty c_{2m}) u^2 = 2 - (2 - 2^\alpha)u^2$. Setting $p = \frac{1 + u}{2} \in [0, 1]$ gives $G_\alpha(p, 1 - p) \ge 4 G_\alpha(u_2) p(1 - p)$. Merging any two positive weights $(a, b)$ into $(a + b, 0)$ reduces $Q$ by $(a + b)^2 - (a^2 + b^2) = 2ab$ and reduces $G_\alpha$ by

$$
(a + b)^\alpha G_\alpha\!\left(\frac{a}{a + b}, \frac{b}{a + b}\right) \;\ge\; (a + b)^\alpha \cdot 4 G_\alpha(u_2) \frac{ab}{(a + b)^2} = 2 G_\alpha(u_2)\,(2ab)\,(a + b)^{\alpha - 2} \;\ge\; 2 G_\alpha(u_2)\,(2ab),
$$

since $a + b \le 1$ and $\alpha - 2 < 0$. Iterating $d - 1$ merges down to $(1, 0, \dots, 0)$ yields $G_\alpha(x) \ge 2 G_\alpha(u_2) Q(x)$ for all $x \in \Delta_d$.
2. **Fisher whitening and quadratic diversity decay.** Take any continuous $\Delta_d$-valued martingale $X$ on $[0, T]$ starting at an arbitrary $x_0 \in \Delta_d$ with $A_t^{(\alpha)}(X) = t$ on $[0, T]$ (after time-changing $A^{(\alpha)}$ as in Theorem 1 Part 2). Because $X_{i,s} \in (0, 1]$ and $\alpha - 2 \le -1$, $X_{i,s}^{\alpha - 2} \ge X_{i,s}^{-1}$, so $\sum_{i : X_{i,s} > 0} X_{i,s}^{-1}\,d[X_i]_s \le 2\,ds$. For any vector $v \in \mathbb{R}^d$ with $\sum_{i=1}^d v_i = 0$ and $v_i = 0$ when $x_i = 0$, setting $w_i = v_i / \sqrt{x_i}$ and $u_i = \sqrt{x_i}$ gives $w \perp u$ and $|v|^2 = w^\top (P \mathrm{diag}(x) P) w$, where $P = I - u u^\top$. The nonzero eigenvalues of $P \mathrm{diag}(x) P$ match those of $\mathrm{diag}(x) - x x^\top$; for any unit vector $z$, $z^\top (\mathrm{diag}(x) - x x^\top) z = \mathrm{Var}_x(z_J)$ is bounded both by $\mathrm{tr}(\mathrm{diag}(x) - x x^\top) = Q(x)$ and, via Popoviciu's inequality on $[\min_i z_i, \max_i z_i]$ (length $\le \sqrt{2}$), by $\frac{1}{4}(\sqrt{2})^2 = \frac{1}{2}$. Hence $\sum_{i=1}^d d[X_i]_s \le \min\bigl(1, 2Q(X_s)\bigr)\,ds$. Writing $m(t) := \mathbb{E}[Q(X_t)]$ with $m(0) = q_0 := Q(x_0) \le 1 - 1/d$, Ito's formula on $Q(X_t)$ and Jensen's inequality yield $m(s) - m(t) \le \int_s^t \min(1, 2m(r))\,dr$, which integrates to $m(T) \ge \Phi(q_0, T)$ where $\Phi(q, T) = \frac{1}{2}e^{2q - 1 - 2T}$ for $q \ge 1/2$ and $\Phi(q, T) = q e^{-2T}$ for $0 \le q < 1/2$. Combining $T = G_\alpha(x_0) - \mathbb{E}[G_\alpha(X_T)]$ with $G_\alpha(X_T) \ge 2 G_\alpha(u_2) Q(X_T)$ gives

$$
T + 2 G_\alpha(u_2)\,\Phi(q_0, T) \;\le\; G_\alpha(x_0).
$$

3. **Eliminating arbitrary initial states $x_0 \in \Delta_d$.** Define $\Psi(T) := T + G_\alpha(u_2) e^{1 - 2/d - 2T}$. Because $y \mapsto \frac{t^y - 1}{\log t}$ ($y = 1 - \alpha \ge 0$) is increasing in $t > 1$, $G_\alpha(u_2) \le \frac{\log 2}{\log d} G_\alpha(u_d)$, so $\Psi(0) = G_\alpha(u_2) e^{1 - 2/d} \le \frac{\log 2}{\log d} e^{1 - 2/d} G_\alpha(u_d) < G_\alpha(u_d)$ for all $d \ge 3$ (the prefactor is $0.8805$ at $d = 3$ and strictly decreases in $d$). Since $\Psi$ is strictly convex with $\Psi(T) \to \infty$ as $T \to \infty$, $\{T \ge 0 : \Psi(T) \le G_\alpha(u_d)\} = [0, T^{\ast}]$ for a unique $T^{\ast} > 0$. Moreover, at $T_0 := G_\alpha(u_d) - \frac{1}{4}$, using $w := G_\alpha(u_3) \ge \log 3 > 1/2$ and $G_\alpha(u_2) \le \frac{\log 2}{\log 3} w$ gives

$$
2 G_\alpha(u_2) e^{1 - 2/d - 2T_0} \le 2 G_\alpha(u_2) e^{5/6 - 2w} \le \frac{2\log 2}{\log 3}\,w\,e^{5/6 - 2w} \le \frac{2\log 2}{9} e^{5/6} \approx 0.3544 < \frac{1}{2},
$$

which implies $\Psi(T_0) = G_\alpha(u_d) - \frac{1}{4} + G_\alpha(u_2) e^{1 - 2/d - 2T_0} < G_\alpha(u_d) - \frac{1}{4} + \frac{1}{8} < G_\alpha(u_d)$, so $T^{\ast} > G_\alpha(u_d) - \frac{1}{4}$. Now suppose some martingale survived from some $x_0 \in \Delta_d$ to a horizon $T > T^{\ast}$. Then $T > T_0$, so $2 G_\alpha(u_2) e^{1 - 2/d - 2T} < \frac{1}{2}$. Because $\partial_q \Phi(q, T) \le e^{1 - 2/d - 2T}$ on $[0, 1 - 1/d]$ while $-\partial_{ii}^2(G_\alpha - \frac{1}{2}Q)(x) = x_i^{\alpha - 2} - 1 \ge 0$ makes $G_\alpha - \frac{1}{2}Q$ concave and permutation-symmetric on $\Delta_d$ (hence maximized at $u_d$), we obtain

$$
2 G_\alpha(u_2)\bigl(\Phi(Q(u_d), T) - \Phi(q_0, T)\bigr) \le 2 G_\alpha(u_2) e^{1 - 2/d - 2T}\bigl(Q(u_d) - q_0\bigr) \le \frac{1}{2}\bigl(Q(u_d) - q_0\bigr) \le G_\alpha(u_d) - G_\alpha(x_0).
$$

Adding $T + 2 G_\alpha(u_2)\Phi(q_0, T) \le G_\alpha(x_0)$ gives $\Psi(T) \le G_\alpha(u_d)$, contradicting $T > T^{\ast}$. Thus $T_d(\alpha) \le T^{\ast}$, and $\Psi(T_d(\alpha)) \le G_\alpha(u_d)$. $\square$

## 6. Theorem 4: Sharp Large-$d$ Phase Transition Above $\alpha = 1$

Why does the large-$d$ efficiency ratio $T_d(\alpha) / G_\alpha(u_d)$ converge to $1$ for $0 < \alpha \le 1$, whereas at $\alpha = 2$ (Question 2) $\frac{T_d(2)}{G_2(u_d)} = \frac{M_d}{1 - 1/d} \le \frac{B_d}{1 - 1/d} \to \frac{2}{\pi} \approx 0.6366 < 1$?

From an asset-pricing perspective, for $0 < \alpha \le 1$ the total available diversity $G_\alpha(u_d)$ diverges as $d \to \infty$ ($d^{1 - \alpha} / (\alpha(1 - \alpha)) \to \infty$ or $\log d \to \infty$), whereas the diversity trapped on a two-stock edge $G_\alpha(u_2)$ remains $O(1)$. Nearly all of the clock time is harvested while weights disperse across hundreds of small stocks before any single stock dominates the index. By contrast, for every $\alpha > 1$, total diversity $G_\alpha(u_d) = \frac{1 - d^{1 - \alpha}}{\alpha(\alpha - 1)}$ stays bounded by $\frac{1}{\alpha(\alpha - 1)} < \infty$ as $d \to \infty$, and finishing the final stretch from $\max_i \mu_i = 1 - \eta$ to a corner $\max_i \mu_i = 1$ requires pushing one mega-cap stock to $100\%$ of the market while $1 - \max_i \mu_i$ is a nonnegative martingale bounded by Markov's inequality. A completely elementary two-stopping-time optional-sampling argument proves that this final stretch leaves a strictly positive, **dimension-free** gap $c(\alpha) > 0$ for every $\alpha > 1$.

> **Theorem 4 (Permanent dimension-free inefficiency gap for every $\alpha > 1$).**
> 1. For every $\alpha > 1$ and every dimension $d \ge 3$, define on $\eta \in (0, 1/4]$
>
> $$
> r_{\ast}(\eta; \alpha) := 4\eta^2 + \frac{2^\alpha \eta^\alpha}{\alpha(\alpha - 1)}, \qquad c(\alpha) := \sup_{\eta \in (0, 1/4]} \left[\frac{1 - (1 - \eta)^{\alpha - 1}}{\alpha(\alpha - 1)} - r_{\ast}(\eta; \alpha)\right].
> $$
>
> Then $c(\alpha) > 0$ strictly for every $\alpha > 1$, and for all $d \ge 3$,
>
> $$
> G_\alpha(u_d) - T_d(\alpha) \;\ge\; c(\alpha) \;>\; 0.
> $$
>
> Consequently, as $d \to \infty$,
>
> $$
> 2^{1 - \alpha} \;\le\; \liminf_{d \to \infty} \frac{T_d(\alpha)}{G_\alpha(u_d)} \;\le\; \limsup_{d \to \infty} \frac{T_d(\alpha)}{G_\alpha(u_d)} \;\le\; 1 - \alpha(\alpha - 1)\,c(\alpha) \;<\; 1.
> $$
>
> 2. Moreover, for every $\alpha \ge 2$ and $d \ge 3$, pointwise dominance $A_t^{(\alpha)} \le \frac{1}{2} A_t$ gives $T_d(\alpha) \le \frac{1}{2} M_d \le \frac{1}{2} B_d < \frac{1}{\pi}$, where $B_d = \frac{\sqrt{1 - 2/d}}{\arccos(-1/(d-1))}$ is the Question 2 upper bound, yielding $\limsup_{d \to \infty} \frac{T_d(\alpha)}{G_\alpha(u_d)} \le \frac{\alpha(\alpha - 1)}{\pi}$ whenever $\alpha \ge 2$ (which equals $2/\pi \approx 0.6366$ at $\alpha = 2$).

### Proof of Theorem 4

**Strict positivity of $c(\alpha)$ for every $\alpha > 1$.** Set $m_\alpha := \frac{1}{\alpha}\min\bigl(1, (3/4)^{\alpha - 2}\bigr) > 0$. By the mean-value theorem on $t \mapsto t^{\alpha - 1}$ (and concavity for $1 < \alpha \le 2$), $\frac{1 - (1 - \eta)^{\alpha - 1}}{\alpha(\alpha - 1)} \ge m_\alpha \eta$ for all $\eta \in (0, 1/4]$. Evaluating at the explicit witness $\eta_{\#}(\alpha) := \min\bigl(\frac{1}{4},\, \frac{m_\alpha}{16},\, (\frac{\alpha(\alpha - 1)m_\alpha}{4 \cdot 2^\alpha})^{1/(\alpha - 1)}\bigr) \in (0, 1/4]$ gives $4\eta_{\#}^2 \le \frac{1}{4}m_\alpha\eta_{\#}$ and $\frac{2^\alpha \eta_{\#}^\alpha}{\alpha(\alpha - 1)} \le \frac{1}{4}m_\alpha\eta_{\#}$, so $c(\alpha) \ge \frac{1}{2}m_\alpha\eta_{\#}(\alpha) > 0$ for every $\alpha > 1$. (For example, at $\alpha = 2$ and $\eta = 1/24$, $\frac{\eta}{2} - 4\eta^2 - 2\eta^2 = \frac{\eta}{2} - 6\eta^2 = \frac{1}{96} > 0$, giving an explicit rational PDE-free universal gap $G_2(u_d) - T_d(2) \ge 1/96$ for all $d \ge 3$.)

**Two-stopping-time optional-sampling proof of $G_\alpha(u_d) - T_d(\alpha) \ge c(\alpha)$.** Fix $\alpha > 1$, $d \ge 3$, $\eta \in (0, 1/4]$, and any continuous $\Delta_d$-valued martingale $X$ on $[0, T]$ starting from an arbitrary $x_0 \in \Delta_d$ with $A_t^{(\alpha)}(X) = t$ on $[0, T]$. Note first that if $T \le r_{\ast}(\eta; \alpha)$, then because $1 - \eta \ge 3/4 > 1/3 \ge 1/d$ implies $(1 - \eta)^{\alpha - 1} > d^{1 - \alpha}$, we immediately have

$$
G_\alpha(u_d) - T \;\ge\; \frac{1 - d^{1 - \alpha}}{\alpha(\alpha - 1)} - r_{\ast}(\eta; \alpha) \;>\; \frac{1 - (1 - \eta)^{\alpha - 1}}{\alpha(\alpha - 1)} - r_{\ast}(\eta; \alpha).
$$

Assume therefore that $T > r_{\ast}(\eta; \alpha)$. Let $\tau := \inf\{t \in [0, T] : \max_{1 \le i \le d} X_{i, t} \ge 1 - \eta\} \wedge T$. We claim that $\tau \ge T - r_{\ast}(\eta; \alpha)$ almost surely.

Suppose for contradiction that there exists $r_0 \in \bigl(r_{\ast}(\eta; \alpha),\, T\bigr]$ such that the event $E := \{\tau < T - r_0\} \in \mathcal{F}_\tau$ has $\mathbb{P}(E) > 0$. On $E$, $\max_{1 \le i \le d} X_{i, \tau} \ge 1 - \eta > 1/2$, so there is a unique index $I$ ($\mathcal{F}_\tau$-measurable) with $X_{I, \tau} = 1 - \eta_0 \ge 1 - \eta$, where $\eta_0 := 1 - X_{I, \tau} \in [0, \eta]$ (if $\tau > 0$, continuity forces $\eta_0 = \eta$; if $\tau = 0$, $\eta_0 \in [0, \eta]$). Note that $\eta_0 > 0$ on $E$, because $\eta_0 = 0$ would place $X_\tau$ at vertex $e_I$, absorbing $X$ on $[\tau, T]$ and contradicting $A_T^{(\alpha)} - A_\tau^{(\alpha)} = T - \tau > r_0 > 0$.

On $E$, track the complementary weight $Z_t := 1 - X_{I, t} = \sum_{j \ne I} X_{j, t} \in [0, 1]$ for $t \ge \tau$ (with $Z_\tau = \eta_0$), and define the second stopping time

$$
\sigma := \begin{cases} \inf\bigl\{t \in [\tau, \tau + r_0] : Z_t \ge 2\eta_0\bigr\} \wedge (\tau + r_0), & \text{on } E, \\ \tau, & \text{on } E^c. \end{cases}
$$

Clearly $\tau \le \sigma \le T$. We bound $G_\alpha(X_\tau)$ from above and $G_\alpha(X_\sigma)$ from below on $E$:

1. *Upper bound at $\tau$.* Dropping $\sum_{j \ne I} X_{j, \tau}^\alpha \ge 0$ and applying Bernoulli's inequality $(1 - \eta_0)^\alpha \ge 1 - \alpha \eta_0$ (valid for all $\alpha > 1$ and $\eta_0 \in [0, 1]$) gives

$$
G_\alpha(X_\tau) \;\le\; \frac{1 - (1 - \eta_0)^\alpha}{\alpha(\alpha - 1)} \;\le\; \frac{\eta_0}{\alpha - 1}.
$$

2. *Lower bound at $\sigma$.* On $E$, $0 \le Z_\sigma \le 2\eta_0 \le 2\eta \le 1/2$, and superadditivity of $t \mapsto t^\alpha$ ($\alpha > 1$) gives $\sum_{j \ne I} X_{j, \sigma}^\alpha \le \bigl(\sum_{j \ne I} X_{j, \sigma}\bigr)^\alpha = Z_\sigma^\alpha$. Furthermore, for every $z \in [0, 1/2]$ and $\alpha > 1$, Taylor's theorem with integral remainder gives

$$
(1 - z)^\alpha = 1 - \alpha z + \alpha(\alpha - 1)\int_0^z (z - u)(1 - u)^{\alpha - 2}\,du \;\le\; 1 - \alpha z + \alpha(\alpha - 1) z^2,
$$

because on $0 \le u \le z \le 1/2$, when $\alpha \ge 2$ we have $(1 - u)^{\alpha - 2} \le 1$ so the integral is at most $z^2 / 2 \le z^2$, and when $1 < \alpha < 2$ we have $(1 - u)^{\alpha - 2} \le (1/2)^{\alpha - 2} < 2$ so the integral is at most $2(z^2 / 2) = z^2$. Substituting both bounds into $G_\alpha(X_\sigma) = \frac{1 - (1 - Z_\sigma)^\alpha - \sum_{j \ne I} X_{j,\sigma}^\alpha}{\alpha(\alpha - 1)}$ yields

$$
G_\alpha(X_\sigma) \;\ge\; \frac{Z_\sigma}{\alpha - 1} - Z_\sigma^2 - \frac{Z_\sigma^\alpha}{\alpha(\alpha - 1)}.
$$

3. *Optional-sampling cancellation vs. Markov duration.* Because $Z_t$ is a bounded martingale, $\mathbb{E}[Z_\sigma \mid \mathcal{F}_\tau] = Z_\tau = \eta_0$ on $E$, which cancels the leading linear term $\frac{\eta_0}{\alpha - 1}$ identically. Using $0 \le Z_\sigma \le 2\eta_0$ to bound $Z_\sigma^2 \le (2\eta_0)Z_\sigma$ and $Z_\sigma^\alpha \le (2\eta_0)^{\alpha - 1} Z_\sigma$ ($\alpha > 1$) before taking conditional expectations, optional sampling on the martingale $G_\alpha(X_t) + t$ (via $G_\alpha^\varepsilon$ and monotone convergence as in Theorem 2) gives, on $E$,

$$
\mathbb{E}[\sigma - \tau \mid \mathcal{F}_\tau] = G_\alpha(X_\tau) - \mathbb{E}[G_\alpha(X_\sigma) \mid \mathcal{F}_\tau] \;\le\; 2\eta_0^2 + \frac{2^{\alpha - 1}\eta_0^\alpha}{\alpha(\alpha - 1)} = \frac{1}{2}\,r_{\ast}(\eta_0; \alpha) \;\le\; \frac{1}{2}\,r_{\ast}(\eta; \alpha).
$$

On the other hand, $Z_\sigma \ge 0$ and Markov's inequality give $\mathbb{P}(Z_\sigma \ge 2\eta_0 \mid \mathcal{F}_\tau) \le \frac{\mathbb{E}[Z_\sigma \mid \mathcal{F}_\tau]}{2\eta_0} = \frac{1}{2}$ on $E$. On the conditional complementary event $\{Z_\sigma < 2\eta_0\} \cap E$ (which has conditional probability at least $1/2$), continuity of $Z$ forces $\sigma - \tau = r_0$, so

$$
\mathbb{E}[\sigma - \tau \mid \mathcal{F}_\tau] \;\ge\; r_0\,\mathbb{P}(Z_\sigma < 2\eta_0 \mid \mathcal{F}_\tau) \;\ge\; \frac{1}{2}\,r_0 \;>\; \frac{1}{2}\,r_{\ast}(\eta; \alpha) \qquad \text{on } E,
$$

a contradiction.

Hence $\mathbb{P}(E) = 0$ for every $r_0 > r_{\ast}(\eta; \alpha)$, proving $\tau \ge T - r_{\ast}(\eta; \alpha)$ almost surely. At deterministic time $t_{\ast} := T - r_{\ast}(\eta; \alpha) \in (0, T]$, we have $t_{\ast} \le \tau$, so $\max_{1 \le i \le d} X_{i, t_{\ast}} \le 1 - \eta$ almost surely. Because $X_{i, t_{\ast}}^\alpha \le (1 - \eta)^{\alpha - 1} X_{i, t_{\ast}}$ for every $i$, summing over $i = 1, \dots, d$ gives $\sum_{i=1}^d X_{i, t_{\ast}}^\alpha \le (1 - \eta)^{\alpha - 1}$, and thus

$$
G_\alpha(X_{t_{\ast}}) \;\ge\; \frac{1 - (1 - \eta)^{\alpha - 1}}{\alpha(\alpha - 1)} \qquad \text{almost surely.}
$$

Applying $t_{\ast} = G_\alpha(x_0) - \mathbb{E}[G_\alpha(X_{t_{\ast}})] \le G_\alpha(u_d) - \frac{1 - (1 - \eta)^{\alpha - 1}}{\alpha(\alpha - 1)}$ and rearranging $t_{\ast} = T - r_{\ast}(\eta; \alpha)$ yields $G_\alpha(u_d) - T \ge \frac{1 - (1 - \eta)^{\alpha - 1}}{\alpha(\alpha - 1)} - r_{\ast}(\eta; \alpha)$. Taking the supremum over $X$ and $\eta \in (0, 1/4]$ proves $G_\alpha(u_d) - T_d(\alpha) \ge c(\alpha) > 0$. Combining this with $T_d(\alpha) \ge G_\alpha(u_d) - G_\alpha(u_2)$ and $\lim_{d \to \infty} G_\alpha(u_d) = \frac{1}{\alpha(\alpha - 1)}$, $\frac{G_\alpha(u_d) - G_\alpha(u_2)}{G_\alpha(u_d)} \to 1 - (1 - 2^{1 - \alpha}) = 2^{1 - \alpha}$ yields the asymptotic interval in Part 1.

**Part 2 ($\alpha \ge 2$).** On $\{\mu_{i,s} > 0\}$, $\mu_{i,s} \le 1$ and $\alpha - 2 \ge 0$ imply $\mu_{i,s}^{\alpha - 2} \le 1$, so $A_t^{(\alpha)} \le A_t^{(2)} = \frac{1}{2} A_t$. Every $\alpha$-sufficiently volatile market therefore satisfies $A_t \ge 2t$, giving $T_d(\alpha) \le \frac{1}{2} M_d \le \frac{1}{2} B_d < \frac{1}{\pi}$ by Theorem 2 of Question 2. $\square$

## 7. Relationship to Prior Literature

| Source | What the source establishes | What is new in Theorems 1-4 |
| :--- | :--- | :--- |
| Vervuurt & Karatzas (2015), *Ann. Finance* 11, Thm. 1 | Long-horizon relative arbitrage for negative-parameter diversity portfolios ($p < 0$) under uniform ellipticity (ND) and a strict no-failure floor $\min_i \mu_{i,t} > \varphi > 0$. | Theorem 1(1) proves the sharp failure without the floor: for every $\alpha \le 0$ and $d \ge 2$, $T_d(\alpha) = +\infty$ even among strictly positive markets $\mu_t \in \Delta_d^\circ$. |
| Karatzas & Ruf (2017), *Finance Stoch.* 21, Props. 4.3-4.4 & Thm. 5.1 | Additive functional generation $V^\varphi = G(\mu) + \Gamma^G$ and long-only outperformance above $\max_{\Delta_d} G$ under a deflator or on $\Delta_d^\circ$. | Supplies the upper benchmark $T_d(G) \le G(u_d)$; does not establish lower bounds, strict sub-optimality $T_d(\alpha) < G_\alpha(u_d)$, or the $\alpha = 1$ large-$d$ transition. |
| Fernholz, Karatzas & Ruf (2018), *Ann. Appl. Probab.* 28, Prop. 5.13, Thm. 6.16 & Rem. 6.18 | $T_2(G) = 0$ for bounded concave $G$ on $\Delta_2$ (Prop. 5.13); general $d = 3$ lower bound via level curves on $\Delta_3$ (Thm. 6.16), giving $T_3(R_3) = 1/3$ only from $\mu_0 \ne u_3$ (Rem. 6.18). | Theorem 2 extends the level-set lower bound to all $d \ge 3$ via the $(d - 2)$-stage 3-coordinate face cascade from $u_d$, proving $T_d(R_d) = 1/d$ for every $d \ge 3$ (while $T_2(R_2) = 0$). |
| Pal & Wong (2018), *Ann. Probab.* 46; Pal (2019), *SPA* 129 | Information geometry of exponentially concave portfolios; asymptotic short-term arbitrage as $d \to \infty$ under high-dimensional excess-growth scaling. | Studies discrete rebalancing geometry and diverging-$d$ volatility regimes; does not analyze the fixed-clock efficiency ratio $T_d(\alpha) / G_\alpha(u_d)$ across $\alpha \in \mathbb{R}$. |
| Larsson & Ruf (2021), *Math. Finance* 31, Sec. 6 & Def. 6.1 | Poses the general $G$-clock critical-horizon problem and conjectures $T_d(R_d) = 1/d$. | Theorems 1-4 classify the entire power-clock real line $\alpha \in \mathbb{R}$, prove the $\alpha = 1$ large-$d$ optimality transition, and confirm $T_d(R_d) = 1/d$ for all $d \ge 3$. |

## 8. Lean 4 Formalization and Its Current Boundary

The Lean 4 module [../lean/RelativeArbitrage/DiversityClocks.lean](../lean/RelativeArbitrage/DiversityClocks.lean) compiles with zero `sorry` under `lake build`. Over exact rationals `Rat`, it machine-checks eight load-bearing algebraic and finite-stopping cores across Theorems 1-4:

1. `alpha0_sigma_linear_envelope` proves the algebraic envelope $2 x^2 y^2 \le 2 x^2 (x^2 + y^2)$ underlying the $\alpha = 0$ Lipschitz bound $\sigma_0(x)^2 \le 2x^2$ in Theorem 1.
2. `level_set_tangent_sum_and_orthogonality` verifies zero-sum and gradient-orthogonality of the three-coordinate skew-gradient $b(x)$ in Theorem 2.
3. `geom_mean_three_tangent_concavity` proves the exact sum-of-squares decomposition $p\sum_{i=1}^3 u_i^2 - p^2(\sum_{i=1}^3 u_i)^2 = p(1 - 3p)\sum_{i=1}^3 u_i^2 + p^2[(u_1 - u_2)^2 + (u_2 - u_3)^2 + (u_3 - u_1)^2]$ in Theorem 2.
4. `geom_mean_three_tangent_strict` proves strict positivity of $-D^2 R_d[q, q] / R_d$ for every nonzero three-coordinate tangent vector when $0 < p \le 1/3$ ($d \ge 3$) in Theorem 2.
5. `popoviciu_finite_variance_bound` proves the discrete Popoviciu variance upper bound $\mathrm{Var}_x(z) \le \frac{1}{4}(z_{\max} - z_{\min})^2 \le \frac{1}{2}(z_{\max}^2 + z_{\min}^2)$ for arbitrary finite support in Theorem 3.
6. `optional_sampling_linear_cancellation` proves the exact cancellation of the leading $\frac{\eta_0}{\alpha - 1}$ diversity term in Theorem 4.
7. `markov_stopping_contradiction` proves the incompatibility of the optional-sampling upper bound $D \le \frac{1}{2} r_{\ast}$ and the Markov lower bound $D \ge (1 - p_{\mathrm{hit}}) r_0$ when $p_{\mathrm{hit}} \le 1/2$ and $r_0 > r_{\ast}$ in Theorem 4.
8. `herfindahl_universal_gap_certificate` proves at $\alpha = 2$, $\eta = 1/24$ that $\frac{1 - (1 - \eta)}{2} - 4\eta^2 - 2\eta^2 = \frac{1}{96} > 0$, certifying the dimension-free gap $G_2(u_d) - T_d(2) \ge 1/96$ for all $d \ge 3$.

In addition, [verify.py](verify.py) numerically checks all inequalities in Theorems 1-4, tabulates $c(\alpha)$ and the efficiency intervals across $\alpha \in (0, 4]$ and dimensions $d \in \{3, \dots, 100\}$, and solves a discrete radial-symmetric dynamic program illustrating the transition across $\alpha = 1$. Continuous-time SDE existence, Feller accessibility integrals, Bouleau-Yor occupation-time support, and Doob's upcrossing limit at stage hitting times remain paper proofs outside current Lean 4 / Mathlib libraries.

## 9. References

- F. Delbaen and W. Schachermayer (1995). *The existence of absolutely continuous local martingale measures*. *Annals of Applied Probability* 5, 926-945.
- E. R. Fernholz (2002). *Stochastic Portfolio Theory*, Springer.
- E. R. Fernholz, I. Karatzas, and J. Ruf (2018). *Volatility and Arbitrage*. *Annals of Applied Probability* 28, 378-417 ([arXiv:1608.06121](https://arxiv.org/abs/1608.06121)).
- I. Karatzas and J. Ruf (2017). *Trading strategies generated by Lyapunov functions*. *Finance and Stochastics* 21, 753-787 ([arXiv:1603.08245](https://arxiv.org/abs/1603.08245)).
- I. Karatzas and S. E. Shreve (1991). *Brownian Motion and Stochastic Calculus*, 2nd ed., Springer.
- M. Larsson and J. Ruf (2021). *Relative Arbitrage: Sharp Time Horizons and Motion by Curvature*. *Mathematical Finance* 31, 885-906 ([arXiv:2003.13601v2](https://arxiv.org/abs/2003.13601v2)).
- S. Pal (2019). *Exponentially concave functions and high dimensional stochastic portfolio theory*. *Stochastic Processes and their Applications* 129, 3116-3128 ([arXiv:1603.01865v2](https://arxiv.org/abs/1603.01865v2)).
- S. Pal and T.-K. L. Wong (2018). *Exponentially concave functions and a new information geometry*. *Annals of Probability* 46, 1070-1113 ([arXiv:1605.05819v5](https://arxiv.org/abs/1605.05819v5)).
- A. Vervuurt and I. Karatzas (2015). *Diversity-weighted portfolios with negative parameter*. *Annals of Finance* 11, 411-432 ([arXiv:1504.01026v2](https://arxiv.org/abs/1504.01026v2)).
