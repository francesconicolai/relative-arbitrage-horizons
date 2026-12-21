## Philosophy

Training to run a sub-30:00 10k requires running intervals at 2:50/km. Similarly, in my experience, you learn a topic much better once you try to push the knowledge boundary a little bit. The goal of this repository is to do the same with a subject that was slightly beyond my knowledge and see what we can learn by directly attacking open research problems.

The first topic I chose is stochastic portfolio theory (SPT), a field I was only partially familiar with and always wanted to understand at a deeper level. Rather than starting with a standard reference textbook (e.g., Fernholz 2002, *Stochastic Portfolio Theory*), I decided to start immediately from the research frontier. I follow four steps:

1. **Choose open problems** from the literature. I start from the four open questions in Larsson and Ruf (2021, Section 6), simply because they are clearly stated in a research paper. After learning from them, I added an open question from Itkin (2026, Remark 4.3) on rank-based portfolio generation in a market with endogenous price impact.
2. **Generate and audit candidate proofs** with LLMs. This is probably the most important, yet least instructive, step. I see it as akin to running a regression in R after choosing the specification. The LLM can almost autonomously produce semi-convincing answers.
3. **Formalize the core results in Lean 4.** This is similar to the step above, in the sense that there is limited human contribution once the target is set.
4. **Walk through each result piece by piece** with an LLM. This is like interpreting the results of a regression. You work through the proofs, see which assumptions are essential and which are secondary, and learn the subject by tracing why each step is needed.

## Open problems and proposed results

In Larsson and Ruf (2021), market weights $\mu_t$ are continuous semimartingales in the closed $d$-asset simplex $\Delta_d$, and the benchmark is the market portfolio (value one). Relative arbitrage over $[0, T]$ means a self-financing strategy with nonnegative wealth throughout, terminal wealth at least one almost surely, and terminal wealth strictly above one with positive probability. A market is sufficiently volatile under the baseline clock when cumulative quadratic variation satisfies $A_t = \sum_i [\mu_i]_t \ge t$ for all $t \ge 0$. Shared Lean 4 formalizations live in [lean/](lean/).

### 1. Universal trading rules in the intermediate horizon gap ([q1-trading-rule/](q1-trading-rule/))

**Question.** For three stocks, Larsson and Ruf proved that every sufficiently volatile market admits relative arbitrage whenever $T > T_* = \sqrt{3}/(2\pi)$, while their static quadratic generator works across all markets only for $T > 2/3$. In the gap $T_* < T \le 2/3$, can one single trading rule beat the market across every admissible model, and what information must such a rule use?

**Proposed result.** For every prescribed deadline $T > T_*$, a single predictable, long-only, self-financing rule that observes current weights and cumulative quadratic variation $A_t$ beats the market by a strictly positive deterministic margin in every admissible market, both additively and multiplicatively, using $F(a, x) = 1 - \exp(-\lambda(u(x) + ca))$ built from a dilated arrival-time function $u(x) = r^2 w(x/r)$. By contrast, for $0 < T \le 2/3$, no deterministic Borel exposure $h(t, X_t)$ depending only on calendar time and current weights (including static generators $G(x)$, calendar-time generators $G(t, x)$, and nonsmooth supergradient rules) can guarantee relative arbitrage across all admissible markets. Finally, no single rule can work simultaneously for every $T > T_*$ without fixing a deadline in advance.

### 2. Critical horizons in four or more dimensions ([q2-simplex-dimensions/](q2-simplex-dimensions/))

**Question.** Let $M_d$ be the critical horizon above which every sufficiently volatile $d$-asset market admits relative arbitrage (equivalently, the longest deterministic time a unit-trace continuous martingale can stay inside $\Delta_d$). Larsson and Ruf evaluated $M_3 = \sqrt{3}/(2\pi)$ and proved $M_d \le 1 - 1/d$. What are sharper quantitative bounds, or the exact value, of $M_d$ for $d \ge 4$?

**Proposed result.** First, an elementary polynomial test $W(x) = \frac{203}{200}(1 - \sum_i x_i^2) - \frac{1}{50}(1 - \sum_i x_i^{12})$ strictly improves on $1 - 1/d$ in every dimension $d \ge 4$ without using geometric PDEs, placing $M_4 \in [0.2756644, 0.7412501]$. Second, evolving a single planar curve-shortening profile on the angle sector $[0, \alpha/2]$ with $\alpha = \arccos(-1/(d-1))$ produces matching viscosity subsolution and supersolution barriers, yielding the proposed exact formula

$$M_d = R^2 \frac{\sin \alpha}{\alpha} = \frac{\sqrt{1 - 2/d}}{\arccos(-1/(d-1))} \qquad (d \ge 3).$$

This recovers $M_3$, gives $M_4 = 0.3700902757112868\dots$, and increases strictly to $\lim_{d \to \infty} M_d = 2/\pi$. Because both proofs of the equality share the same geometric profile construction, this formula is the claim most in need of external review by a geometric PDE specialist.

### 3. Critical horizons under the Shannon entropy clock ([q3-entropy-horizons/](q3-entropy-horizons/))

**Question.** Replace the quadratic-variation clock $A_t$ by the Shannon entropy clock $A_t^H = \frac{1}{2}\sum_i \int_0^t \frac{1_{\{\mu_i > 0\}}}{\mu_i}\,d[\mu_i]_s \ge t$ (Larsson and Ruf 2021, Definition 6.1). What is the critical horizon $T_d$, what geometric flow characterizes it, and how does it compare to the classical entropy bound $\log d$?

**Proposed result.** The critical horizon $T_d = v_H(u_d)$ is the unique continuous viscosity solution of a facewise curvature equation whose denominator is the categorical Fisher-Rao metric $g_x[q, q] = \sum_{i \in I} q_i^2 / x_i$ while the numerator uses the affine Hessian in probability coordinates. A deterministic binary splitting game and a sequence of finite rational polynomial tests $N_n / n$ converge to $T_d$ across all face transitions. For three stocks, a cubic-quartic subsolution (certified by 133 negative monomial coefficients) and a residual-dispersion ODE tighten the classical interval $[\log(3/2), \log 3] \approx [0.4055, 1.0986]$ to $0.541522668 < T_3 < 0.946113879$. As $d \to \infty$, the absolute gap to $\log d$ vanishes at rate

$$\frac{2\log 2 / e + o(1)}{\log d} \le \log d - T_d = O\!\left(\frac{(\log\log d)^2}{\log d}\right).$$

(Under Larsson and Ruf equation (1.1), which omits the factor $1/2$ in the clock, the corresponding horizon is $2T_d$.)

### 4. Observable restrictions that shorten the horizon ([q4-observable-restrictions/](q4-observable-restrictions/))

**Question.** Suppose a sufficiently volatile market also satisfies extra observable restrictions on weights, covariance structure, net movement, or physical-probability statistics. Which restrictions strictly shorten the critical arbitrage horizon, and what are the resulting sharp thresholds?

**Proposed result.** For compact state restrictions with convex characteristic fibers, absence of relative arbitrage is characterized by a linear feasibility system over occupation measures, while infeasibility yields a separating polynomial generating a single long-only strong relative arbitrage. Exact thresholds follow for specific constraints. Under a Herfindahl band $\ell \le \sum_i \mu_i^2 \le h$ ($1/d \le \ell < h \le 1/2$), the sharp free-start horizon is $h - \ell$. Under reciprocal weight caps $\max_i \mu_i \le 1/k$ ($1 \le k < d$), the balanced-polytope theorem gives $(1/k - 1/d)\sin(\alpha_k)/\alpha_k$ (equal to $1/(2\pi)$ for four stocks capped at $1/2$). Under a compact convex set $\mathcal{C}$ of trace-one covariance shapes, the horizon is zero if and only if some fixed unit vector $q$ satisfies $\min_{a \in \mathcal{C}} q^\top a q > 0$; full rank alone leaves $M_d$ unchanged, while an eigenvalue ceiling $a \le \rho I$ ($\rho < 1$) strictly reduces $M_d$. Under a terminal one-way movement cap $\frac{1}{2}\|\mu_T - \mu_0\|_1 \le L \le 1/3$, the free-start threshold is $3\sqrt{3}L^2/\pi$. A separate closure theorem for physical expectations shows why a bound on expected concentration can leave the horizon unchanged when a hard cap shortens it.

### 5. Rank-based portfolio generation with endogenous price impact ([itkin-rank-impact/](itkin-rank-impact/))

**Question.** In a market with endogenous price impact (Itkin 2026, Remark 4.3), rank-based portfolio rules switch holdings discontinuously across rank collisions, while the self-financing condition involves quadratic variations of holdings. Can the bottom-rank additive generator be defined as a continuous, self-financing strategy through multiple collisions, and what happens to collision local time, smooth approximations, and trading capacity?

**Proposed result.** Under constant positive diagonal linear impact with exponential decay, replacing the discontinuous rank gradient by its full supporting face leads to a convex projection and a locally $C^{1,1}$ scalar inversion that enforce exact self-financing. Holdings are continuous semimartingales, observed gap local time cancels, and the growth term equals $\frac{1}{2M}\sum_i D_i d[u_i]$. Global price positivity holds for all strictly positive inputs if and only if all decay rates agree. Smooth concave approximations converge before exit; for log-sum-exp smoothing with $\varepsilon/\delta \to \eta \in [0, \infty]$, reflection at ties produces a continuum of limiting wealths indexed by $\eta$. In a two-stock round trip with permanent impact, fundamental dollar profits saturate above a finite fund size, and positive accounting growth can coexist with a realized trading loss.

## Reference papers

- **E. R. Fernholz (2002).** *Stochastic Portfolio Theory*, Springer. Introduces the framework of market-weight portfolios, functionally generated strategies, rank-based portfolios, and relative arbitrage.
- **M. Larsson and J. Ruf (2021).** *Relative Arbitrage: Sharp Time Horizons and Motion by Curvature*, *Mathematical Finance* 31, 885-906 ([arXiv:2003.13601v2](https://arxiv.org/abs/2003.13601v2)), together with the companion paper *Minimum curvature flow and martingale exit times* ([arXiv:2003.13611v2](https://arxiv.org/abs/2003.13611v2)). Establishes that the shortest horizon guaranteeing relative arbitrage in sufficiently volatile markets equals the longest deterministic time a unit-trace martingale can remain inside the simplex, links that value to minimum curvature flow, evaluates the three-stock case $M_3 = \sqrt{3}/(2\pi)$, and poses the four open questions in Section 6.
- **D. Itkin (2026).** *Stochastic portfolio theory with price impact* ([arXiv:2506.07993v3](https://arxiv.org/abs/2506.07993v3)). Extends functionally generated portfolios to markets with endogenous linear price impact and exponential decay, derives the self-financing quadratic-variation correction for smooth generators, and highlights rank-based generation across collisions as an open difficulty in Remark 4.3.

## License

Licensed under the **MIT + NO CLAUDE License (MITNC-1.0)** (`LicenseRef-MITNC-1.0`, see [LICENSE](LICENSE)).
