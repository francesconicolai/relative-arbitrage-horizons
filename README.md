# Relative Arbitrage Horizons

## Philosophy

Training to run a sub-30:00 10k requires running intervals at 2:50/km. In my experience, you learn a topic much better once you try to push a boundary. The goal of this repository is to do the same with a subject that was slightly beyond my knowledge and see what we can learn by directly attacking open research problems.

The first topic I chose is stochastic portfolio theory, a field I was only partially familiar with and always wanted to understand at a deeper level. Rather than starting with a standard reference textbook (e.g., Fernholz 2002, *Stochastic Portfolio Theory*), I decided to start immediately from the research frontier. I follow four steps:

1. **Choose open problems** from the literature. I start from the four open questions in Larsson and Ruf (2021, Section 6), simply because they are clearly stated in a research paper. After learning from them, I added an open question from Itkin (2026, Remark 4.3) on rank-based portfolio generation in a market with endogenous price impact.
2. **Generate and audit candidate proofs** with LLMs. This is probably the most important, yet least instructive, step. I see it as akin to running a regression in R after choosing the specification. The LLM can almost autonomously produce semi-convincing answers.
3. **Formalize the core results in Lean 4.** This is similar to the step above, in the sense that there is limited human contribution once the target is set.
4. **Walk through each result piece by piece** with an LLM. This is like interpreting the results of a regression. You work through the proofs, see which assumptions are essential and which are secondary, and learn the subject by tracing why each step is needed.

## Proposed results in this folder

The drafts collected in `drafts/` address the four open questions of Larsson and Ruf (2021) together with three companion notes. All claims below are proposed mathematical results from working drafts, verified internally and subject to independent external peer review. No claim of publication priority is made.

### 1. Larsson and Ruf Question 1: Universal trading rules and the volatility clock (Drafts A, B, C)

For three stocks in the closed simplex with cumulative quadratic variation $A_t = \sum_i [\mu_i]_t \ge t$, Larsson and Ruf proved that relative arbitrage exists in every admissible market above $T_* = \sqrt{3}/(2\pi)$, while the static quadratic generator works universally only above $2/3$. Drafts A-C resolve the intermediate interval $(T_*, 2/3]$:

- **Positive result:** For every prescribed deadline $T > T_*$, a single predictable, long-only, self-financing strategy built from the dilated arrival-time function $u(x) = r^2 w(x/r)$ and the cumulative clock $A_t$ via $F(a, x) = 1 - \exp(-\lambda(u(x) + ca))$ beats the market by a strictly positive deterministic margin in every admissible market, both additively and multiplicatively. A separate Vovk-style pathwise game achieves the same threshold on individual continuous paths using adjacent displacement grids.
- **Impossibility for static and calendar-time rules:** For $0 < T \le 2/3$, no deterministic Borel exposure $h(t, X_t)$ (including classical static generators $G(x)$, calendar-time generators $G(t, x)$, and nonsmooth supergradient rules) can guarantee relative arbitrage across all admissible markets. Draft B strengthens the multiplicative obstruction at $T = 2/3$ to strictly interior markets.
- **Horizon dependence:** Draft C proves that no single strategy can work simultaneously for every $T > T_*$ by concatenating a critical martingale up to $T_*$ with a Brownian taboo diffusion on the terminal open edge.

### 2. Larsson and Ruf Question 2: Higher-dimensional simplex horizons (Draft D, Overview p. 4, Draft F Sections 16-20)

Larsson and Ruf asked for quantitative bounds on the critical horizon $M_d$ with $d \ge 4$ assets.

- **Independent elementary bounds:** Without using geometric PDEs, a quartic-style polynomial test $W(x)$ gives strict improvement over the classical quadratic bound $1 - 1/d$ in every dimension $d \ge 4$, placing $M_4 \in [0.2756644, 0.7412501]$.
- **Proposed exact formula:** Using a single planar curve-shortening profile on the angle sector $[0, b]$ with $2b = \alpha = \arccos(-1/(d-1))$, Draft D and Draft F derive matching viscosity subsolution and supersolution bounds yielding

$$M_d = R^2 \frac{\sin \alpha}{\alpha} = \frac{\sqrt{1 - 2/d}}{\arccos(-1/(d-1))} \qquad (d \ge 3).$$

This recovers $M_3 = \sqrt{3}/(2\pi)$, gives $M_4 = 0.3700902757112868\dots$, and increases strictly to $\lim_{d \to \infty} M_d = 2/\pi$. Because both proofs share the same geometric profile construction, this is the result that most warrants external review by a specialist in geometric PDEs.

### 3. Larsson and Ruf Question 3: Shannon entropy horizons and Fisher-Rao flow (Draft E)

Under the entropy clock $A_t^H = \frac{1}{2}\sum_i \int_0^t \frac{1_{\{\mu_i > 0\}}}{\mu_i}\,d[\mu_i]_s \ge t$ (note the factor of $1/2$ relative to Larsson and Ruf equation (1.1), which doubles the numerical threshold):

- **Characterization and convergence:** The critical horizon $T_d = v_H(u_d)$ is the unique continuous viscosity solution of a facewise curvature equation whose denominator is the categorical Fisher-Rao metric $g_x[q, q] = \sum_{i \in I} q_i^2 / x_i$ while the numerator uses the affine Hessian in probability coordinates. A deterministic binary splitting game converges to $v_H$ across all face transitions, and rational polynomial approximations $P_n$ give a convergent sequence of finite algebraic tests $N_n / n \to T_d$.
- **Quantitative bounds:** For three stocks, a cubic-quartic profile $F = xyz(1 + 12(xy + yz + zx))$ (certified by 133 negative monomial coefficients) and an improved residual-dispersion ODE tighten the classical interval $[\log(3/2), \log 3] \approx [0.4055, 1.0986]$ to $0.541522668 < T_3 < 0.946113879$. As $d \to \infty$, the absolute gap to $\log d$ vanishes at rate

$$\frac{2\log 2 / e + o(1)}{\log d} \le \log d - T_d = O\!\left(\frac{(\log\log d)^2}{\log d}\right).$$

### 4. Larsson and Ruf Question 4: Observable restrictions (Draft F)

Draft F develops a general linear feasibility test over occupation measures (via Trevisan's superposition principle and polynomial separation) for compact state restrictions with convex characteristic fibers, and computes exact thresholds for several economic constraints:

- **Herfindahl concentration band:** Under $\ell \le \sum_i \mu_i^2 \le h$ with $1/d \le \ell < h \le 1/2$, the sharp horizon is $h - \ell$ (or $h - C(\mu_0)$ for a fixed start), attained by a restarting planar-rotation martingale even when the ball is cut by simplex faces.
- **Weight caps and net movement:** For reciprocal caps $\max_i \mu_i \le 1/k$ ($1 \le k < d$), the balanced-polytope theorem gives $(1/k - 1/d)\sin(\alpha_k)/\alpha_k$ (for four stocks capped at $1/2$, this is $1/(2\pi)$). For terminal one-way displacement $\frac{1}{2}\|\mu_T - \mu_0\|_1 \le L \le 1/3$, the free-start threshold is $3\sqrt{3}L^2/\pi$.
- **Covariance dispersion and physical probabilities:** For a compact convex set $\mathcal{C}$ of trace-one covariance shapes, the horizon is zero if and only if some fixed unit spread $q$ has $\min_{a \in \mathcal{C}} q^\top a q > 0$. Full rank without a uniform eigenvalue bound leaves $M_d$ unchanged, while an eigenvalue ceiling $\rho < 1$ strictly reduces $M_d$. Physical-probability constraints are characterized separately by the closed convex hull of expectations over surviving paths, showing why a bound on expected concentration can leave the horizon unchanged when a hard cap shortens it.

### 5. Rank portfolios with endogenous price impact (Companion manuscript)

In a market with diagonal linear price impact and exponential decay (building on Itkin 2026), a fund targeting the bottom-ranked capitalizations changes which firms are small and cannot trade discontinuously across rank collisions.

- **Endogenous continuous holdings:** Replacing the discontinuous rank gradient by its full supporting face leads to a convex projection $F(c, x, b)$ and a $C^{1,1}$ scalar inversion that enforce exact self-financing through multiple collisions. The holdings are continuous semimartingales, the observed gap local time cancels from the growth rate, and the growth term equals $\frac{1}{2M}\sum_i D_i d[u_i]$. Global price positivity holds for all inputs if and only if all decay rates agree.
- **Smoothing limits and capacity:** Smooth concave approximations converge before exit; for log-sum-exp smoothing with $\varepsilon/\delta \to \eta \in [0, \infty]$, reflection at ties produces a continuum of limiting wealths indexed by $\eta$. In a two-stock round trip with permanent impact, fundamental dollar profits saturate above a finite fund size, and positive accounting growth can coexist with a realized trading loss.

### 6. Applied drawdown and multi-manager capital allocation (Companion notes)

Two short notes translate the same convex-duality and quadratic-variation mechanics into portfolio risk management:

- **5% drawdown limit on a bounded spread:** Derives the sharp maintained contrarian coefficient $k_{\max}(V, H, x) = \min\{2(V - 0.95H)/(1 - x^2),\, 0.10V/(1 - 0.05x^2)\}$ in both continuous and discrete time, and links continuous reinvestment to a weighted integral of realized quadratic variation.
- **Multi-manager risk redeployment:** Derives the exact platform transfer constraints when individual books retain inherited loss limits, proves via Rockafellar's cyclic monotonicity that stationary fully-allocated rules stay within the fund drawdown limit if and only if they are subgradients of a convex potential, and isolates the cross-sectional variance gain of dispersion-tilted rebalancing via a Bregman identity.

## Repository layout

- `drafts/`: Research drafts, referee reports, and applied notes (see [drafts/README.md](drafts/README.md)).
- `lean/`: Lean 4 formalization targets for the self-contained algebraic, convex-analytic, and discrete cores (see [lean/README.md](lean/README.md)).
- `scripts/`: Python and SymPy verification scripts reproducing the numerical tables and polynomial certificates (see [scripts/README.md](scripts/README.md)).
- `study/`: Piece-by-piece walkthrough notes and session logs (see [study/README.md](study/README.md)).
- `ROADMAP.md`: Ordered five-rung study and Lean 4 formalization ladder (see [ROADMAP.md](ROADMAP.md)).

## Status and license

This repository is a personal teaching, formalization, and verification experiment. Draft proofs are working research notes subject to independent review, and no empirical performance or publication priority is claimed.

Licensed under the **MIT + NO CLAUDE License (MITNC-1.0)** (`LicenseRef-MITNC-1.0`, see [LICENSE](LICENSE)).
