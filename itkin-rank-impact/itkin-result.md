# Trading Small-Cap Rank Portfolios Under Endogenous Price Impact

> **What this paper does.** A fund that buys the smallest stocks by market capitalization pushes those stocks' prices up, which can change which firms are small. In Itkin's (2026) price-impact model, standard rank-based strategies jump discontinuously whenever two stocks cross in size, breaking the self-financing condition. We resolve this by letting the fund split its holdings continuously across tied stocks through a convex projection paired with a scalar financing equation. We prove that the resulting holdings are continuous semimartingales, that classical collision local time cancels out of portfolio growth (leaving only impact-weighted variance earned while stocks are tied), and that observed prices stay positive for all inputs if and only if all stocks share the same impact decay rate. We also identify the continuum of small-impact smoothing limits and show in a two-stock round trip when dollar profits saturate and how positive accounting growth can coexist with a realized trading loss.

## 1. The Question

In Itkin's (2026, arXiv:2506.07993v3) model of stochastic portfolio theory with endogenous linear price impact and exponential decay, fundamental capitalizations $X_i = N_i S_i$ are strictly positive continuous semimartingales, and observed capitalizations $Y_i = N_i P_i$ satisfy

$$
Y = X + D(q - b), \qquad db = \rho(q - b)\,dt, \qquad b_0 = q_0,
$$

where $q_i = Q_i / (a N_i)$ are normalized share holdings, $D = \mathrm{diag}(D_i)$ ($D_i = a \lambda_i N_i^2 > 0$) are impact slopes, $\rho = \mathrm{diag}(\rho_i)$ ($\rho_i \ge 0$) are decay rates, $M = \mathbf{1}^\top Y$, and $\mu = Y / M$. With no bank account, self-financing requires the quadratic-variation bracket correction

$$
d(q^\top Y) = q^\top dY + \frac{1}{2}\sum_{i=1}^n D_i\,d[q_i], \qquad dV = q^\top d\mu + \frac{1}{2M}\sum_{i=1}^n D_i\,d[q_i],
$$

where $V = q^\top \mu$ is relative accounting wealth.

In Remark 4.3, Itkin identifies a fundamental difficulty for rank-based portfolio generation (such as the bottom-$m$ weight sum $G_k(\mu) = \min_{u \in K} u^\top \mu$ for $K = \{u \in [0, 1]^n : \mathbf{1}^\top u = m\}$, $m = n - k$): the frictionless rank rule switches holdings discontinuously whenever two stocks cross in size, breaking the continuous semimartingale self-financing condition. How should the bottom-rank generator trade through multiple rank collisions under endogenous price impact, and what happens to collision local time, smooth approximations, and trading capacity?

## 2. Plain-Language Summary of the Answer

1. **Continuous endogenous holdings and local-time cancellation (Theorem 3.1).** Replacing the discontinuous rank gradient by its full supporting face leads to a convex projection $F(c, x, b)$ and a locally $C^{1,1}$ scalar inversion that enforce exact self-financing through multiple collisions. Holdings are continuous semimartingales, the observed gap local time cancels from portfolio growth, and growth equals impact-weighted quadratic variation accumulated on fractional (tied) allocations: $dc = d\Gamma = \frac{1}{2M}\sum_i D_i\,d[u_i]$.
2. **Exact positivity boundary (Corollary 3.3).** Observed prices remain strictly positive for every strictly positive input if and only if all decay rates agree ($\min_i Y_i \ge \min_i X_i$); for any unequal decay rates $\rho_i < \rho_j$, a deterministic finite-variation path drives an observed capitalization to zero.
3. **Smooth approximations and joint limits (Theorems 4.1, 4.4, 5.1; Proposition 5.4).** Smooth concave approximations converge before exit when initialized consistently. For log-sum-exp (Gibbs) smoothing at fixed impact, curvature growth vanishes while impact growth converges to $\Gamma$. In the joint small-impact and smoothing limit $\varepsilon/\delta \to \eta \in [0, \infty]$, reflection at ties yields a continuum of limiting wealths indexed by $\eta$.
4. **Round-trip payoff saturation and optimal exposure (Theorems 6.1, 7.1; Proposition 7.2).** In a two-stock round trip with permanent impact, fundamental dollar profits plateau above a finite fund size, and positive accounting growth can coexist with a realized trading loss. Under an Ornstein-Uhlenbeck fundamental model, the full bottom-rank rule is optimal iff $\gamma\sigma^2 \le \kappa d$, and expected dollar capacity is concave and saturates at $d_{\ast} = r / \min(\alpha, 1 - \alpha)$.

## 3. Master Equation, Endogenous Holdings, and Positivity

By Lemma 1.1, the self-financing condition is equivalent to the auxiliary state variable

$$
U = q^\top X + \frac{1}{2}\|q - b\|_D^2, \qquad dU = q^\top dX - (q - b)^\top D\,db, \qquad U_0 = C_0 = \mathbf{1}^\top X_0.
$$

Define the convex projection value function

$$
F(c, x, b) = \min_{v \in K} \left\{ x^\top(c\mathbf{1} + v) + \frac{1}{2}\|c\mathbf{1} + v - b\|_D^2 \right\}, \qquad u(c, x, b) = \mathrm{proj}_K^D(b - c\mathbf{1} - D^{-1}x),
$$

with $q = c\mathbf{1} + u$ and $y = x + D(q - b)$. The optimality condition is $y^\top(v - u) \ge 0$ for all $v \in K$ (so $u$ minimizes $v^\top y$ over $K$ at the *endogenous* observed weights). Its envelope derivatives are $F_x = q$, $F_b = -D(q - b)$, and $F_c = \mathbf{1}^\top y = M > 0$.

> **Theorem 3.1 (Endogenous rank generation).** For every initial split $u_0 \in \arg\min_{u \in K} u^\top X_0$, there is a pathwise unique adapted strong solution up to the first loss of price positivity. The processes $q, j, Y, V$ are continuous semimartingales, holdings are long-only, and
>
> $$
> V_t = 1 + G(\mu_t) - G(\mu_0) + \Gamma_t, \qquad c_t = c_0 + \Gamma_t, \qquad dG(\mu) = u^\top d\mu, \qquad d\Gamma = \frac{1}{2M}\sum_{i=1}^n D_i\,d[u_i] \ge 0.
> $$
>
> On the fractional set $A = \{i : 0 < u_i < 1\}$, with $E_A = D^{1/2}\{v : \mathbf{1}^\top v = 0,\; v_{A^c} = 0\}$, orthogonal projector $\Pi_A$, and $Z^{\ast} = D^{-1/2} X$,
>
> $$
> D^{1/2} dq^m = -\Pi_A\,d(Z^{\ast})^m, \qquad D^{-1/2} dY^m = (I - \Pi_A)\,d(Z^{\ast})^m, \qquad 2M\,d\Gamma = \frac{1}{\sum_{i \in A} D_i^{-1}} \sum_{\substack{i < j \\ i, j \in A}} \frac{d[X_i - X_j]}{D_i D_j}.
> $$

### Proof outline

1. **Scalar inversion and finite variation of $c$.** Because $F$ is locally $C^{1,1}$ with $F_c = M > 0$, the implicit function theorem gives a locally $C^{1,1}$ inverse $c = \chi(U, X, b)$. Substituting into $dU = q^\top dX - \sum_i \rho_i D_i(q_i - b_i)^2\,dt$ and $db_i = \rho_i(q_i - b_i)\,dt$ gives a locally Lipschitz SDE in $(U, b)$. Applying the $C^{1,1}$ chain rule to $U = F(c, X, b)$ yields $M\,dc^m = 0$, proving $c$ has finite variation. Because $u = \mathrm{clip}((h - X_i)/D_i + b_i - c, 0, 1)$ is continuous piecewise affine in $(c, X, b)$, $q$ is a continuous semimartingale.
2. **Nonsmooth chain rule and orthogonal decomposition.** With $h = Y_{(k+1)}$, off $\{Y_i = h\}$ the coordinate $u_i$ is locally constant ($0$ or $1$), so $\sum_i Y_i\,du_i = h\sum_i du_i = 0$ and $\sum_i d[Y_i, u_i] = 0$ by occupation. Hence $dG(\mu) = u^\top d\mu$. On $A$, all $dY_i^m$ coincide while $D^{1/2} dq^m \in E_A$, yielding the orthogonal split and the pair-sum growth formula.
3. **Positivity boundary (Corollary 3.3).** When all decay rates agree, $b = \bar{c}\mathbf{1} + \bar{u}$ with $\bar{c} \le c$ and $\bar{u} \in K$, so at least one $i \in \arg\min Y$ has $u_i \ge \bar{u}_i$, giving $\min Y \ge \min X$. Whenever $\rho_i < \rho_j$, switching a unit from $i$ to $j$ while tied and waiting $s > 0$ produces $v_i + v_j = e^{-\rho_i s} + 1 - e^{-\rho_j s} > 1$, allowing a rescaled allocation $u_l < v_l$ on the tied block that keeps $X_l > 0$ as the common observed level hits $0$.

## 4. Smooth Approximations and Joint Limits

- **Stability at fixed impact (Theorem 4.1 & Theorem 4.4):** Any smooth concave $G_e \to G$ uniformly with converging initial slopes gives locally ucp convergence $(P^e, Q^e, J^e, V^e, \Gamma^e, b^e, U^e) \to (P, Q, J, V, \Gamma, b, U)$. For log-sum-exp (Gibbs) smoothing $G_\varepsilon(z) = -\varepsilon\log\sum_I \exp(-v_I^\top z/\varepsilon)$ (perspective gradient $u^\varepsilon = v(p) + \varepsilon\mathcal{L}(p)\mathbf{1}$), the curvature growth $\Gamma_{\mathrm{curv}}^\varepsilon \to 0$ and impact growth $\Gamma_{\mathrm{imp}}^\varepsilon \to \Gamma$ separately.
- **Joint small-impact and smoothing limit (Theorem 5.1 & Proposition 5.4):** Taking $D = \delta D^0$ and $\varepsilon/\delta \to \eta \in [0, \infty]$, the limiting allocation $u_\eta$ minimizes $\frac{1}{2}\|c\mathbf{1} + v(p) - b\|_{D^0}^2 + \eta(\mathbf{1}^\top x)\mathcal{L}(p)$ over laws on minimizing $m$-subsets. Under drift neutrality $1_{\{X_i = X_j\}} d(B_i^X - B_j^X) = 0$, the limiting wealth coincides with the classical frictionless wealth $V^{\mathrm{av}}$ for every $\eta$, while in two assets local time splits between impact and curvature with fraction $I(\eta) = \int_0^1 \frac{1 - u^2}{1 - u^2 + 2\eta C}\,du$. With reflection at a tie (Example 5.3), different $\eta$ yield a continuum of limiting wealths.

## 5. Execution, Round-Trip Payoff, and Dollar Capacity

1. **Exact discrete rebalancing (Section 6.1):** On any time grid, solving $F(c, X_i^{\ast}, b_i) = (q^-)^\top X_i^{\ast} + \frac{1}{2}\|q^- - b_i\|_D^2$ satisfies $(q - q^-)^\top(Y^- + \frac{1}{2}D(q - q^-)) = 0$ (exact linear-book block execution) and converges locally ucp to the continuous rule.
2. **Benchmark-to-benchmark payoff (Theorem 6.1):** In a symmetric two-stock permanent-impact market ($D = dI$, $d = a\ell$, $C$ constant, $l = dr_{\ast}$) that enters and exits at the market portfolio, $M^2 = C^2 + 4d(U - C) + R^2 - (R + d\theta)^2$ holds throughout, and fundamental dollar outperformance is

$$
w(V_{\mathrm{end}} - 1) = \frac{C}{2\ell}\left(\sqrt{C^2 + K_l} - C\right), \qquad K_l = F_l(R_s) - F_l(R_t) + \int_s^t 1_{\{|R| < l\}}\,d[R].
$$

It saturates completely once $w \ge C\sup_{[s, t]}|R|/(\ell r_{\ast})$. If $R$ is a bounded martingale, $\mathbb{E}(V_{\mathrm{end}} - 1) = -(d/C)\mathbb{E}[(V_{\mathrm{end}} - 1)^2] \le 0$, so positive accounting growth $\Gamma$ can coexist with a realized trading loss.
3. **Optimal exposure and dollar capacity (Theorem 7.1 & Proposition 7.2):** Under an Ornstein-Uhlenbeck fundamental model $dR = -\kappa R\,dt + \sigma\Pi\,dB$ stopped at $\max_i |R_i| = r$, maximizing $\mathbb{E}[Z_T - \gamma[Z]_T/2]$ subject to rank-monotone observed holdings yields $v^{\ast} = \mathrm{proj}_{K_0}(-pR)$ with $p = \min\{\kappa/(\gamma\sigma^2), 1/d\}$. The full bottom-rank rule is optimal if and only if $\gamma\sigma^2 \le \kappa d$, and expected excess cash $\mathbb{E}[a Z_T] = \frac{\kappa}{\ell}\mathbb{E}\int_0^{T\wedge\tau} f_{-R_t}(d)\,dt$ is concave and saturates at $d_{\ast} = r / \min(\alpha, 1 - \alpha)$.

## 6. Lean 4 Formalization and Its Current Boundary

The Lean 4 module [../lean/RelativeArbitrage/RankImpact.lean](../lean/RelativeArbitrage/RankImpact.lean) compiles with zero `sorry` (`lake build`) and machine-checks eight core algebraic and discrete theorems of the manuscript:

1. `two_asset_clipping_optimality`: Sufficiency of $p = \mathrm{clip}(-B/L, 0, 1)$ for minimizing $v(B + Lp)$ over $v \in [0, 1]$ (Section 2).
2. `pair_sum_trace_identity`: Exact two-asset orthogonal-projector pair-sum formula (3.4).
3. `discrete_linear_book_identity`: Forward implication from discrete rebalancing (6.1) to exact linear-book block execution $(q - q^-)^\top(Y^- + \frac{1}{2}D(q - q^-)) = 0$.
4. `round_trip_M_squared_identity` and `martingale_financing_drag`: Exact expansion $M^2 = C^2 + 4d(U - C) + R^2 - (R + d\theta)^2$ and exit drag $C(V_{\mathrm{end}} - 1) = -d(V_{\mathrm{end}} - 1)^2$ (Theorem 6.1).
5. `cash_settlement_identity`, `ou_financing_identity`, and `free_set_slope_in_bounds`: Section 7 frozen-book cash-settlement identity $q^\top Y - \frac{d}{2}\|q\|^2 = U - \frac{3}{2}d$ ($n = 3$), Theorem 7.1 OU financing identity $q^\top X + \frac{d}{2}\|q - 1\|^2 = C + A + v^\top R + \frac{p^{-1}}{2}\|v\|^2$ under $Cs + \frac{3d}{2}s^2 = A + \frac{p^{-1} - d}{2}\|v\|^2$ ($n = 3$, $\sum R_i = \sum v_i = 0$), and Proposition 7.2 free-set slope bound $-\alpha \le h' = (\alpha L - (1 - \alpha)H)/F \le 1 - \alpha$ for $H + L + F = n$, $F > 0$, $\alpha = m/n$, $H \le m$, and $L \le n - m$.

What remains outside Lean 4 for now (and verified on paper, with numerical checks in [verify.py](verify.py)) are continuous-time semimartingale SDE existence/stability, $C^{1,1}$ mollified Ito calculus and occupation-density local-time cancellation, Gibbs Hessian convergence, and weak/ucp convergence of joint limits.

## 7. References

- D. Itkin (2026). *Stochastic portfolio theory with price impact*. arXiv:2506.07993v3.
- R. Fernholz (2001). *Equity portfolios generated by functions of ranked market weights*. *Finance and Stochastics* 5, 469-486.
- A. D. Banner and R. Ghomrasni (2008). *Local times of ranked continuous semimartingales*. *Stochastic Processes and their Applications* 118, 1244-1253.
- I. Karatzas and J. Ruf (2017). *Trading strategies generated by Lyapunov functions*. *Finance and Stochastics* 21, 753-787.
- M. E. Sander, J. Puigcerver, J. Djolonga, G. Peyre, and M. Blondel (2023). *Fast, differentiable and sparse top-k: a convex analysis perspective*. PMLR 202, 29919-29936.
