Training to run a sub-30:00 10k requires running intervals at 2:50/km. Similarly, in my experience, you learn a topic much better once you try to push the knowledge boundary a little bit. The goal of this repository is to do the same with a subject that was slightly beyond my knowledge and see what we can learn by directly attacking open research problems. This is the first step in seeing whether the same approach can work in standard MSc courses, teaching students a topic by having them attack an open problem.

The first topic I chose is stochastic portfolio theory (SPT), a field I was only partially familiar with and always wanted to understand at a deeper level. Starting immediately from the research frontier instead of a standard textbook (e.g., Fernholz 2002, *Stochastic Portfolio Theory*), I follow four steps:

1. **Choose open problems** from the literature. I start from the four open questions in Larsson and Ruf (2021, Section 6), because they are clearly stated in a research paper. To understand the paper and the solutions better, I stumbled upon an open question from Itkin (2026, Remark 4.3) that considers endogenous price impact, something I am more familiar with from my standard non-LLM research. Eventually, while going back and forth with models, we came up with a follow-up question on bounded pricing kernels that grew directly out of my attempt to understand Q4.
2. **Generate candidate proofs** with LLMs. This is probably what in the past would have been the hardest and most important step. Nowadays, it is probably one of the easiest and least instructive. I see it as akin to running a regression after choosing the specification, since the LLM can almost autonomously produce semi-convincing answers.
3. **Formalize the math in Lean.** Once the target lemmas have been derived, we check the deterministic inequalities and identities in Lean. Unfortunately, Lean does not have a module to check continuous-time stochastic calculus yet.
4. **Walk through each result piece by piece** with an LLM. I see this part like interpreting the results of a regression with an infinitely knowledgeable instructor. We work through the proofs, see which assumptions are essential and which are secondary, and learn the subject by tracing why each step is needed. This is where all the learning happens. Realistically, and very humbling for many scholars, state-of-the-art models have a knowledge that is beyond any expert in the field, so 100% of the effort is about asking the right questions.

## The setting

In standard asset pricing, ruling out arbitrage is equivalent to the existence of an equivalent martingale measure $Q \sim P$ (or a stochastic discount factor that lets us go from one to another). This is what we learn in first-year graduate asset pricing classes. The question that stochastic portfolio theory asks is slightly different. We want to see if a mechanical strategy that depends only on measurable quantities (e.g., current market-cap weights, time passed, or the history of market-cap weights) exists that outperforms the market or a benchmark portfolio. It is convenient to assume that market-cap weights $\mu_t = (\mu_{1,t}, \dots, \mu_{d,t})$ evolve as a continuous semimartingale in the closed simplex $\Delta_d = \{x \in [0, 1]^d : \sum_{i=1}^d x_i = 1\}$. For instance, with three assets, this is equivalent to assuming that they are in the simplex with vertices $((1,0,0),(0,1,0),(0,0,1))$. We define a **relative arbitrage** over the fixed time period $[0, T]$ as a self-financing, nonnegative-wealth strategy whose terminal wealth relative to the market portfolio satisfies $V_T \ge 1$ almost surely and $\mathbb{P}(V_T > 1) > 0$. In the worst case our portfolio performs as well as the market portfolio, and with positive probability it performs strictly better. Going back to standard asset pricing theory, by the Fundamental Theorem of Asset Pricing, relative arbitrage exists over $[0, T]$ only if no equivalent probability $Q \sim P$ can keep $\mu$ as a $Q$-martingale inside $\Delta_d$.

The next step is to understand why volatility alone can force relative arbitrage. Market weights fluctuate all the time, so one can try to implement a strategy that, roughly speaking, rebalances from larger caps toward smaller caps. The crux of the argument is how to do it optimally in a way that guarantees sure outperformance for every market. Larsson and Ruf (2021) compute a market-cap-weighted average weight, which is nothing more than the Herfindahl index $H(\mu_t) = \sum_{i=1}^d \mu_{i,t}^2$, and then apply the relative tilt

$$
\frac{\pi_{i,t} - \mu_{i,t}}{\mu_{i,t}} = \frac{2\bigl(H(\mu_t) - \mu_{i,t}\bigr)}{V_t},
$$

where $V_t$ is wealth relative to the market portfolio. In terms of shares held, $\theta_{i,t} = V_t\frac{\pi_{i,t}}{\mu_{i,t}} = V_t + 2(H(\mu_t) - \mu_{i,t})$ shares of stock $i$. We can plug this into the self-financing condition $dV_t = \sum_{i=1}^d \theta_{i,t}\,d\mu_{i,t}$. Since $\sum_{i=1}^d d\mu_{i,t} = 0$, we have $dV_t = -2\sum_{i=1}^d \mu_{i,t}\,d\mu_{i,t}$. We then apply Ito's formula to $H(\mu_t)$ to get $dH(\mu_t) = 2\sum_{i=1}^d \mu_{i,t}\,d\mu_{i,t} + dA_t$, where $A_t = \sum_{i=1}^d [\mu_i]_t$ is cumulative quadratic variation. We put the two together and get

$$
V_t = 1 + A_t + H(\mu_0) - H(\mu_t),
$$

with holdings $\theta_{i,t} = A_t + H(\mu_0) + |\mu_t - e_i|^2 \ge 0$, so the strategy is automatically long-only. Because $H(\mu_t)$ is bounded between $1/d$ and $1$, once volatility satisfies $A_t \ge t$ for a horizon $T > 1 - 1/d$ (so $T > 2/3$ for three stocks), the rebalancing gain $A_T$ beats the worst possible concentration rise $H(\mu_T) - H(\mu_0)$, forcing $V_T > 1$ almost surely. This is Larsson and Ruf's (2021) explicit construction. However, it is not optimal, and our first contribution is to show how to devise a strategy that does better than this.

## Open problems and proposed results

### 1. Can one trading rule beat every volatile market? ([q1-trading-rule/](q1-trading-rule/))

**Question.** With three stocks, Larsson and Ruf (2021) prove that every sufficiently volatile market admits relative arbitrage once the horizon exceeds $T_{\ast} = \sqrt{3}/(2\pi) \approx 0.276$. We have just discussed how their explicit strategy works only after $T = 2/3 \approx 0.667$. The first question is whether there is a single model-free trading rule that beats every admissible market in the interval $T_{\ast} < T \le 2/3$.

**Proposed result.** Fix a deadline $T > T_{\ast}$. We show that such a strategy exists (via two independent proofs, one using curve-shortening flow and one using Brownian exit times on binary trees). The requirement is that the strategy must also depend on cumulative realized quadratic variation $A_t$. The key is the condition $A_t \ge t$. As soon as $A_t \ge T$, we know the strategy has harvested enough rebalancing profit to beat the market, so we can switch to holding market weights. Conversely, when $0 < T \le 2/3$, any rule that tracks only current weights and calendar time $t$ places the same weights whether $A_t = t$ or $A_t \gg t$, and we can construct an admissible market where that rule fails to beat the market. Finally, the deadline $T$ must be fixed in advance, because no single rule can guarantee relative arbitrage at every horizon $T > T_{\ast}$ simultaneously.

### 2. How fast can you beat a market with four or more stocks? ([q2-simplex-dimensions/](q2-simplex-dimensions/))

**Question.** Larsson and Ruf (2021) focus on $d = 3$ stocks. What happens for $d \geq 4$ stocks?

**Proposed result.** The result is probably the most interesting, yet the most technical. Larsson and Ruf (2021) already prove a loose bound of $M_d \leq 1 - 1/d$. We propose a tighter bound and conjecture this is the tightest one. Here my understanding of the proof is only partial. What I understand is that a market that is free from arbitrage up to time $L$ corresponds to a martingale that starts in the center $u_d = (1/d, \dots, 1/d)$ and keeps wandering around inside the simplex (e.g. the triangle for three stocks). Now $A_t/t \geq 1$, therefore the martingale's expected squared distance from any point must grow at rate of at least 1 per unit of time while staying inside the simplex. Here the strategy seems to be to construct a "balloon" that fills the entire simplex from the center in

$$
B_d = \frac{\sqrt{1 - 2/d}}{\arccos(-1/(d-1))}.
$$

If the martingale can survive after $B_d$, we could inflate it slower, so its squared radius expands at rate strictly less than 1 per unit of time, but still reaches the walls of the simplex before the martingale finishes. Eventually the martingale must bump into the expanding balloon. This creates the following contradiction: we cannot trap a process whose expected squared distance grows at speed 1 inside a surface whose squared radius grows slower than 1. Therefore it must be the case that $M_d \le B_d$. This is already much tighter than Larsson and Ruf (2021), for instance for $d = 4$ we have $0.3701$ vs $0.75$. Also as $d \to \infty$ we approach $2/\pi \approx 0.6366$.

### 3. What changes when volatility is measured by Shannon entropy? ([q3-entropy-horizons/](q3-entropy-horizons/))

**Question.** In real equity markets, small-cap stocks move much faster in percentage terms than mega-caps. Larsson and Ruf (2021) ask what happens when volatility is measured by the Shannon entropy clock $A_t^H = \frac{1}{2}\sum_i \int_0^t \frac{1_{\{\mu_i > 0\}}}{\mu_i}\,d[\mu_i]_s \ge t$.

**Proposed result.** Quadratic variation, treats a small cap going from 0.5% to 1% the same as AAPL going from 50% to 50.5%. Therefore it is more natural to measure changes in market weights using entropy $S(\mu_t) = -\sum_{i=1}^d \mu_{i,t}\log\mu_{i,t}$. If we apply Ito:

$$
dS(\mu_t) = -\sum_{i=1}^d \log\mu_{i,t}\,d\mu_{i,t} - \frac{1}{2}\sum_{i=1}^d \frac{1_{\{\mu_{i,t} > 0\}}}{\mu_{i,t}}\,d[\mu_i]_t = -\sum_{i=1}^d \log\mu_{i,t}\,d\mu_{i,t} - dA_t^H.
$$

Notice that $S(\mu_t)$ is bounded between $0$ and $\log d$, since all the $\mu_{it}$ are bounded between 0 and 1. This gives the bound $T_d \le \log d$, which is analogous to $1 - 1/d$ in Q2, and is attained by Fernholz's (2002) entropy portfolio $\pi_{i,t} = -\mu_{i,t}\log\mu_{i,t}/S(\mu_t)$. This is a contrarian strategi that is even more aggressive then the strategy based on Herfindahl index from Q1 and Q2. For $d = 3$ this is $log 3$. 

The result of this question is the weakest, and I will try to revisit it in the future. To build some intuition start with $d = 2$ stocks. The weights are in the segment $[0, 1]$. If we start from $(1/2, 1/2)$ the expected entropy clock to reach a corner is $\log 2$. But for $d = 3$ the bound $\log 3$ is loose. To see why we can integrate the SDE from above

$$
S(\mu_T) - S(\mu_0) = -\int_0^T \sum_{i=1}^{d} \log\mu_{i,t}\,d\mu_{i,t} - A_{T}^H.
$$

We can take expectations under $Q$. Since the weights $\mu_t$ are martingales under $Q$ the first term disappears. One way to think about this is that the integral is the profit of a self-financing portfolio which should have zero expected gain under $Q$. If we start from $\mu_0 = (1/3, 1/3, 1/3)$ with $A_T^H = T$ gives $\mathbb{E}_Q[S(\mu_T)] - \log 3 = -T$, or $T = \log 3 - \mathbb{E}_Q[S(\mu_T)]$. Therefore, to reach $T = \log 3$ we need to land on the corners at time $T$ without hitting the segment between two corners early and freezing the clock which is impossible. Therefore $\mathbb{E}_Q[S(\mu_T)] > 0$ and $T_3 < \log 3$. Unfortunately we couldn't find a close form solution for the actual bound. Also we show that, differently from Q2, as $d \to \infty$ then we do converge to $log d$.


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
