Training to run a sub-30:00 10k requires running intervals at 2:50/km. Similarly, in my experience, you learn a topic much better once you try to push the knowledge boundary a little bit. The goal of this repository is to do the same with a subject that was slightly beyond my knowledge and see what we can learn by directly attacking open research problems.

The first topic I chose is stochastic portfolio theory (SPT), a field I was only partially familiar with and always wanted to understand at a deeper level. Starting immediately from the research frontier instead of a standard textbook (e.g., Fernholz 2002, *Stochastic Portfolio Theory*), I follow four steps:

1. **Choose open problems** from the literature. I start from the four open questions in Larsson and Ruf (2021, Section 6), because they are clearly stated in a research paper. After learning from them, I added an open question from Itkin (2026, Remark 4.3) on rank-based portfolios with endogenous price impact, and a follow-up question on bounded pricing kernels that grew directly out of Question 4.
2. **Generate and audit candidate proofs** with LLMs. This is probably the most important, yet least instructive, step. I see it as akin to running a regression in R after choosing the specification, since the LLM can almost autonomously produce semi-convincing answers.
3. **Formalize the core algebraic and discrete steps in Lean 4.** Once the target lemmas are set, Lean checks the deterministic inequalities and identities, while an explicit audit ledger separates what is machine-checked from what remains a continuous-time paper proof.
4. **Walk through each result piece by piece** with an LLM. This is like interpreting the results of a regression. You work through the proofs, see which assumptions are essential and which are secondary, and learn the subject by tracing why each step is needed.

## The setting

In standard asset pricing, ruling out arbitrage over a horizon $[0, T]$ is equivalent to the existence of an equivalent martingale measure $Q \sim P$ (a stochastic discount factor). Stochastic portfolio theory asks a sharper question about equity markets using the value-weighted market portfolio as numeraire. Market-cap weights $\mu_t = (\mu_{1,t}, \dots, \mu_{d,t})$ evolve as a continuous semimartingale in the closed simplex $\Delta_d = \{x \in [0, 1]^d : \sum_{i=1}^d x_i = 1\}$. A **relative arbitrage** over $[0, T]$ is a self-financing, nonnegative-wealth strategy whose terminal wealth relative to the market portfolio satisfies $V_T \ge 1$ almost surely and $\mathbb{P}(V_T > 1) > 0$. By the Fundamental Theorem of Asset Pricing, relative arbitrage exists over $[0, T]$ precisely when no equivalent probability $Q \sim P$ can keep $\mu$ as a $Q$-martingale inside $\Delta_d$ through $T$.

Why can volatility alone force relative arbitrage? Whenever market weights fluctuate, rebalancing across stocks harvests a diversification return. Larsson and Ruf (2021) formalize a sufficiently volatile market by requiring cumulative quadratic variation to grow at least linearly, $A_t = \sum_{i=1}^d [\mu_i]_t \ge t$ for all $t \ge 0$. They prove that the shortest horizon $M_d$ above which *every* sufficiently volatile $d$-stock market admits relative arbitrage equals the longest deterministic time a continuous unit-trace martingale ($\operatorname{tr}[X]_s = s$) can remain inside $\Delta_d$. For three stocks they obtain the exact threshold $M_3 = \sqrt{3}/(2\pi) \approx 0.2757$ via planar curve-shortening flow, and in Section 6 they pose four open questions that anchor this repository.

## Open problems and proposed results

### 1. Can one trading rule beat every volatile market? ([q1-trading-rule/](q1-trading-rule/))

**Question.** With three stocks, Larsson and Ruf prove that every sufficiently volatile market admits relative arbitrage once the horizon exceeds $T_{\ast} = \sqrt{3}/(2\pi) \approx 0.276$. However, the explicit functionally generated portfolio they construct works across all admissible markets only above $T = 2/3 \approx 0.667$. Inside the gap $T_{\ast} < T \le 2/3$, does a single model-free trading rule beat every admissible market, and what state variables must it track?

**Proposed result.** Fix any deadline $T > T_{\ast}$. There exists a single long-only strategy that outperforms the market portfolio across every admissible model by a guaranteed positive margin, provided it tracks both current weights $\mu_t$ and cumulative realized quadratic variation $A_t$ (established by two independent proofs, one via curve-shortening flow and an exponential generator, and one via Brownian exit times on binary trees). Conversely, for $0 < T \le 2/3$, any deterministic rule that conditions only on current weights and calendar time fails to guarantee relative arbitrage across all models. Finally, the strategy must commit to a deadline $T$ in advance, because no single rule can guarantee outperformance at every horizon $T > T_{\ast}$ simultaneously.

### 2. How fast can you beat a market with four or more stocks? ([q2-simplex-dimensions/](q2-simplex-dimensions/))

**Question.** Let $M_d$ be the critical horizon above which every sufficiently volatile $d$-stock market admits relative arbitrage. Larsson and Ruf evaluated $M_3 = \sqrt{3}/(2\pi)$ and proved the elementary quadratic upper bound $M_d \le 1 - 1/d$, leaving sharper bounds or exact values for $d \ge 4$ open.

**Proposed result.** First, a PDE-free degree-12 polynomial test function strictly beats $1 - 1/d$ in every dimension $d \ge 4$, placing $M_4 \in [0.2757, 0.7413]$. Second, evolving a single planar curve-shortening profile between two vertex rays yields the sharp upper bound

$$
M_d \le B_d := \frac{\sqrt{1 - 2/d}}{\arccos(-1/(d-1))} \qquad (d \ge 3),
$$

which recovers $M_3$, gives $M_4 \le 0.3701$, and increases smoothly toward $2/\pi \approx 0.6366$ as $d \to \infty$. Our primary upper-bound proof eliminates viscosity PDE comparison completely by placing a locally enclosing ball around a minimizing contact point and applying bounded optional sampling to $|X_s - z|^2 - s$, and we retain a completed viscosity comparison proof as an independent verification. A matching lower-bound construction from the same planar profile proposes equality $M_d = B_d$, leaving the lower inequality and equality attainment as the main claims for independent geometric-PDE review.

### 3. What changes when volatility is measured by Shannon entropy? ([q3-entropy-horizons/](q3-entropy-horizons/))

**Question.** In real equity markets, small-cap stocks move much faster in percentage terms than mega-caps. Larsson and Ruf ask what the critical horizon $T_d$ becomes when volatility is measured by the Shannon entropy clock $A_t^H = \frac{1}{2}\sum_i \int_0^t \frac{1_{\{\mu_i > 0\}}}{\mu_i}\,d[\mu_i]_s \ge t$ (which weights variance inversely by market weight), and how close $T_d$ stays to the classical entropy bound $\log d$.

**Proposed result.** The critical horizon $T_d$ is uniquely characterized by a face-by-face geometric flow governed by the Fisher-Rao metric and can be approximated arbitrarily closely by a finite binary splitting game. For three stocks, a computer-verified polynomial certificate tightens the classical interval $[\log(3/2), \log 3] \approx [0.4055, 1.0986]$ to $0.5415 < T_3 < 0.9461$. As the number of stocks grows, the gap $\log d - T_d$ shrinks to zero at rate $O(1/\log d)$.

### 4. Which observable market constraints shorten the horizon? ([q4-observable-restrictions/](q4-observable-restrictions/))

**Question.** Real markets satisfy observable restrictions beyond total volatility, such as caps on market concentration, single-stock weights, covariance dispersion, or net turnover. Which observable constraints strictly shorten the horizon below $M_d$, and by how much?

**Proposed result.** For compact state and covariance constraints, the sharp horizon reduces to a linear occupation-measure feasibility problem whose dual directly outputs a long-only strong relative arbitrage. Closed-form thresholds follow for several economic restrictions: keeping the Herfindahl concentration index $H(\mu_t) = \sum_i \mu_{i,t}^2$ inside $[\ell, h]$ (with $h \le 1/2$) gives sharp horizon $h - \ell$; reciprocal weight caps $\max_i \mu_i \le 1/k$ give exact thresholds (cutting the four-stock horizon to $1/(2\pi) \approx 0.1592$ at $k = 2$); and capping terminal one-way weight movement at $L \le 1/3$ gives $3\sqrt{3}L^2/\pi$. On covariance, the horizon collapses to zero if and only if some fixed spread has a uniform variance floor, while full rank without a uniform floor leaves $M_d$ unchanged. Finally, capping *expected* concentration under the physical probability $P$ exhibits a sharp discontinuity: even capping the expected running maximum $\mathbb{E}_P[\sup_{0 \le s \le S} H(Y_s)] \le h$ leaves the horizon at $M_d$ for every $h > 1/d$, whereas at $h = 1/d$ the horizon drops to zero.

### 5. How do small-cap rank strategies trade through price impact? ([itkin-rank-impact/](itkin-rank-impact/))

**Question.** A fund that buys the smallest stocks by market cap pushes those stocks up and can change which firms are small. In Itkin's (2026, Remark 4.3) linear price-impact model, standard rank-based holdings jump discontinuously when two stocks cross in size, breaking the self-financing condition. How should a rank portfolio trade through rank collisions with price impact, and how does impact limit its profits?

**Proposed result.** Under linear price impact with exponential decay, the fund trades continuously through rank collisions by splitting its allocation across tied stocks via a convex projection. Holdings remain continuous, the classical collision local time cancels out, and portfolio growth comes entirely from impact-weighted volatility accumulated while stocks are tied. Observed prices stay strictly positive for all inputs if and only if all stocks share the same impact decay rate. In a two-stock round trip with permanent impact, dollar profits plateau above a finite fund size, and positive accounting growth can coexist with a realized trading loss.

### 6. What happens when pricing kernels are bounded? ([bounded-pricing-kernels/](bounded-pricing-kernels/))

**Question.** In Question 4, capping expected concentration above $1/d$ leaves the arbitrage horizon unchanged because an equivalent martingale measure can assign arbitrarily large pricing density $Z = dQ/dP$ to rare high-concentration paths. What happens to the horizon and to achievable investment performance if we restrict the pricing kernel to satisfy $0 < dQ/dP \le K$ (a good-deal style bound on the stochastic discount factor)?

**Proposed result.** Under a single-date cap $\mathbb{E}_P[H(\mu_{\alpha T})] \le h$, the sharp horizon becomes $\min\{M_d, K(h - 1/d)/\alpha\}$ in volatility time. Under a running-maximum cap $\mathbb{E}_P[\sup_{0 \le t \le T} H(\mu_t)] \le h$, the horizon is governed by the minimum expected peak cost $C_d(S) = \min_Q \mathbb{E}_Q[\max_{s \le S} H(\mu_s) - 1/d]$, which stays linear up to $1/2 - 1/d$ (and strictly further for $d \ge 4$) but turns strictly nonlinear for three stocks above $1/6$, with a proposed exponential onset $\exp(-(\mathcal{A} + o(1))/q)$ where $\mathcal{A} = \frac{\pi^2}{6}(3\sinh(1/3) - 1) \approx 0.03063$ and numerical endpoint $C_3(M_3) \approx 0.34676$. For every finite $K$, the Question 4 discontinuity disappears (the limits $h \downarrow 1/d$ and $K \to \infty$ do not commute), and crossing the threshold guarantees a long-only strategy with strictly positive average relative gain in the worst $1/K$ fraction of outcomes (Expected Shortfall duality).

## Verification and scope

All deterministic algebraic, convex-analytic, and discrete pathwise cores across the repository are formalized in [lean/](lean/) (67 compiled Lean 4 theorems, zero `sorry`), with recent Q2 and Q4 additions audited under a FormalEcon-style ledger in [lean/ledger/STATUS.md](lean/ledger/STATUS.md). Continuous-time stochastic calculus (Ito decompositions, optional sampling, local times), geometric PDE regularity and viscosity comparison, and weak convergence on continuous path space remain paper proofs, supplemented by reproducible numerical checks in Python (`verify.py` in each folder) and C++ (`bounded-pricing-kernels/C3_Endpoint.cpp`). All results are working drafts shared for learning and independent scrutiny.

## Reference papers

- **E. R. Fernholz (2002).** *Stochastic Portfolio Theory*, Springer. Introduces market-weight portfolios, functionally generated strategies, rank-based portfolios, and relative arbitrage.
- **M. Larsson and J. Ruf (2021).** *Relative Arbitrage: Sharp Time Horizons and Motion by Curvature*, *Mathematical Finance* 31, 885-906 ([arXiv:2003.13601v2](https://arxiv.org/abs/2003.13601v2)), together with *Minimum curvature flow and martingale exit times* ([arXiv:2003.13611v2](https://arxiv.org/abs/2003.13611v2)). Proves that the critical relative arbitrage horizon equals the maximal survival time of a unit-trace simplex martingale, connects it to minimum curvature flow, evaluates $M_3 = \sqrt{3}/(2\pi)$, and poses the four open questions in Section 6.
- **D. Itkin (2026).** *Stochastic portfolio theory with price impact* ([arXiv:2506.07993v3](https://arxiv.org/abs/2506.07993v3)). Extends functionally generated portfolios to markets with endogenous linear price impact and exponential decay, derives the self-financing quadratic-variation correction for smooth generators, and highlights rank-based generation across collisions in Remark 4.3.
- **M. Herdegen and C. Munari (2023).** *An elementary proof of the dual representation of Expected Shortfall*, together with M. Herdegen and N. Khan, *Mean-$\rho$ portfolio selection and $\rho$-arbitrage for coherent risk measures*. Provides the Expected Shortfall duality used in the bounded pricing kernel extension.

## License

Licensed under the **MIT + NO CLAUDE License (MITNC-1.0)** (`LicenseRef-MITNC-1.0`, see [LICENSE](LICENSE)).
