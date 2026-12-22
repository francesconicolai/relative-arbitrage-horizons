Training to run a sub-30:00 10k requires running intervals at 2:50/km. Similarly, in my experience, you learn a topic much better once you try to push the knowledge boundary a little bit. The goal of this repository is to do the same with a subject that was slightly beyond my knowledge and see what we can learn by directly attacking open research problems.

The first topic I chose is stochastic portfolio theory (SPT), a field I was only partially familiar with and always wanted to understand at a deeper level. Rather than starting with a standard reference textbook (e.g., Fernholz 2002, *Stochastic Portfolio Theory*), I decided to start immediately from the research frontier. I follow four steps:

1. **Choose open problems** from the literature. I start from the four open questions in Larsson and Ruf (2021, Section 6), simply because they are clearly stated in a research paper. After learning from them, I added an open question from Itkin (2026, Remark 4.3) on rank-based portfolio generation in a market with endogenous price impact.
2. **Generate and audit candidate proofs** with LLMs. This is probably the most important, yet least instructive, step. I see it as akin to running a regression in R after choosing the specification. The LLM can almost autonomously produce semi-convincing answers.
3. **Formalize the core results in Lean 4.** This is similar to the step above, in the sense that there is limited human contribution once the target is set.
4. **Walk through each result piece by piece** with an LLM. This is like interpreting the results of a regression. You work through the proofs, see which assumptions are essential and which are secondary, and learn the subject by tracing why each step is needed.

## Open problems and proposed results

In Larsson and Ruf (2021), market-cap weights $\mu_t$ are continuous semimartingales in the closed $d$-asset simplex $\Delta_d$, and the benchmark is the market portfolio. A relative arbitrage over $[0, T]$ is a self-financing strategy with nonnegative wealth, terminal wealth (relative to the market) at least one almost surely, and terminal wealth strictly above one with positive probability. They assume the market is sufficiently volatile, meaning that cumulative quadratic variation satisfies $A_t = \sum_i [\mu_i]_t \ge t$ for all $t \ge 0$.

### 1. Can one trading rule beat every market? ([q1-trading-rule/](q1-trading-rule/))

**Question.** With three stocks, Larsson and Ruf prove that every sufficiently volatile market admits relative arbitrage once the horizon exceeds $T_* = \sqrt{3}/(2\pi) \approx 0.276$. However, the strategy they construct works across all markets only above $T = 2/3 \approx 0.667$. Does a single trading rule exist in this interval that beats every admissible market? What information does it need?

**Proposed result.** We obtain the rule. Let's start by fixing a deadline $T > T_*$. Then we show that there is a single long-only strategy that beats every admissible market  by a guaranteed positive margin. The strategy uses information about current weights and cumulative realized volatility $A_t$. Knowing only today's weights and the calendar date is not enough below $T=2/3$. Second key result is that the strategy is conditional on having chosen a deadline $T$ in advance, while no single rule can guarantee outperformance at every horizon $T > T_*$ at once.

### 2. How fast can you beat a market with four or more stocks? ([q2-simplex-dimensions/](q2-simplex-dimensions/))

**Question.** Let $M_d$ be the shortest horizon above which every sufficiently volatile $d$-stock market admits relative arbitrage. Larsson and Ruf found that $M_3 = \sqrt{3}/(2\pi)$. They also provide a simple upper bound that is not tight: $1 - 1/d$. They then ask if there are sharper bounds.

**Proposed result.** We start by obtaining a simple bound that beats $1 - 1/d$ in every dimension $d \ge 4$. We then propose an exact formula for every $d \ge 3$,

$$M_d = \frac{\sqrt{1 - 2/d}}{\arccos(-1/(d-1))}.$$

This recovers $M_3$, gives $M_4 \approx 0.3701$, and rises smoothly towards $2/\pi \approx 0.6366$ as the number of stocks goes to infinity. 

### 3. What changes if volatility is measured by Shannon entropy? ([q3-entropy-horizons/](q3-entropy-horizons/))

**Question.** In practice, small stocks move faster in relative terms than large stocks. Larsson and Ruf ask what the critical horizon $T_d$ becomes when volatility is measured by the Shannon entropy clock $A_t^H = \frac{1}{2}\sum_i \int_0^t \frac{1_{\{\mu_i > 0\}}}{\mu_i}\,d[\mu_i]_s \ge t$, and how close $T_d$ stays to the classical entropy bound $\log d$.

**Proposed result.** The critical horizon $T_d$ is uniquely characterized by a face-by-face geometric flow governed by the Fisher-Rao metric, and can be approximated arbitrarily closely by a simple binary splitting game. For three stocks, we tighten the classical interval $[\log(3/2), \log 3] \approx [0.4055, 1.0986]$ to $0.5415 < T_3 < 0.9461$ (using a computer-verified polynomial certificate). As the number of stocks grows, the gap $\log d - T_d$ shrinks to zero at rate roughly $1/\log d$.

### 4. Which extra market constraints shorten the horizon? ([q4-observable-restrictions/](q4-observable-restrictions/))

**Question.** Real markets often obey extra constraints, such as limits on single-stock weights, concentration, correlation structure, or net weight movement. Which observable constraints actually shorten the time needed to beat the market, and by how much?

**Proposed result.** For a broad class of compact state and covariance constraints, the exact threshold reduces to a linear feasibility problem whose failure directly outputs a long-only strategy that beats the market. Several economic constraints admit closed-form answers: capping the Herfindahl concentration index between $\ell$ and $h$ (up to $1/2$) gives sharp horizon $h - \ell$; capping every stock weight at $1/2$ in a four-stock market cuts the threshold to $1/(2\pi) \approx 0.1592$; and capping net one-way weight movement at $L \le 1/3$ gives $3\sqrt{3}L^2/\pi$. On covariance, the horizon collapses to zero if and only if some fixed spread always has positive variance, while requiring full rank without a uniform floor leaves the horizon unchanged. Finally, capping *expected* concentration under the physical measure has a sharp discontinuity: even capping the expected running maximum leaves the horizon at $M_d$ for every $h > 1/d$, whereas at $h = 1/d$ the horizon drops to zero.

### 5. What happens to small-cap rank strategies under price impact? ([itkin-rank-impact/](itkin-rank-impact/))

**Question.** A fund that buys the smallest stocks by market cap can push those stocks up and change which firms are small. In Itkin's (2026, Remark 4.3) price-impact model, standard rank strategies jump discontinuously when two stocks cross in size, breaking the self-financing condition. How should a rank portfolio trade through rank collisions with price impact, and how does impact limit its profits?

**Proposed result.** Under linear price impact with exponential decay, the fund trades continuously through rank collisions by splitting its allocation across tied stocks via a convex projection. The holdings remain continuous, the classical collision local time cancels out, and portfolio growth comes entirely from impact-weighted volatility accumulated while stocks are tied. Observed prices stay positive for all inputs if and only if all stocks share the same impact decay rate. In a two-stock round trip with permanent impact, dollar profits plateau above a finite fund size, and positive accounting growth can coexist with a realized trading loss.

### 6. What happens when pricing kernels are bounded? ([bounded-pricing-kernels/](bounded-pricing-kernels/))

**Question.** In Question 4, capping expected concentration above $1/d$ leaves the arbitrage horizon unchanged because an equivalent martingale measure can assign arbitrarily large density $Z = dQ/dP$ to rare high-concentration paths. What happens to the horizon and to achievable trading performance if we cap the pricing density at $0 < dQ/dP \le K$?

**Proposed result.** Under a single-date expected concentration cap $\mathbb{E}_P[H(\mu_{\alpha T})] \le h$, the sharp horizon becomes $\min\{M_d, K(h - 1/d)/\alpha\}$ (in volatility time). Under a cap on the expected running maximum $\mathbb{E}_P[\sup_{t \le T} H(\mu_t)] \le h$, the horizon is determined by the minimum expected peak cost $C_d(S)$, which stays linear up to $1/2 - 1/d$ (and strictly further for $d \ge 4$) but turns strictly nonlinear for three stocks above $1/6$, with a proposed exponential onset $\exp(-(\mathcal{A} + o(1))/q)$ where $\mathcal{A} = \frac{\pi^2}{6}(3\sinh(1/3) - 1) \approx 0.03063$ and endpoint value $C_3(M_3) \approx 0.34676$. For every finite $K$, the Question 4 discontinuity disappears (the limits $h \downarrow 1/d$ and $K \to \infty$ do not commute), and crossing the threshold guarantees a long-only strategy with positive average relative gain in the worst $1/K$ fraction of outcomes (Expected Shortfall duality).

## Reference papers

- **E. R. Fernholz (2002).** *Stochastic Portfolio Theory*, Springer. Introduces the framework of market-weight portfolios, functionally generated strategies, rank-based portfolios, and relative arbitrage.
- **M. Larsson and J. Ruf (2021).** *Relative Arbitrage: Sharp Time Horizons and Motion by Curvature*, *Mathematical Finance* 31, 885-906 ([arXiv:2003.13601v2](https://arxiv.org/abs/2003.13601v2)), together with the companion paper *Minimum curvature flow and martingale exit times* ([arXiv:2003.13611v2](https://arxiv.org/abs/2003.13611v2)). Establishes that the shortest horizon guaranteeing relative arbitrage in sufficiently volatile markets equals the longest deterministic time a unit-trace martingale can remain inside the simplex, links that value to minimum curvature flow, evaluates the three-stock case $M_3 = \sqrt{3}/(2\pi)$, and poses the four open questions in Section 6.
- **D. Itkin (2026).** *Stochastic portfolio theory with price impact* ([arXiv:2506.07993v3](https://arxiv.org/abs/2506.07993v3)). Extends functionally generated portfolios to markets with endogenous linear price impact and exponential decay, derives the self-financing quadratic-variation correction for smooth generators, and highlights rank-based generation across collisions as an open difficulty in Remark 4.3.

## License

Licensed under the **MIT + NO CLAUDE License (MITNC-1.0)** (`LicenseRef-MITNC-1.0`, see [LICENSE](LICENSE)).
