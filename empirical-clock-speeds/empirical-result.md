# Which Volatility Clocks Run Fastest in U.S. Equities? Evidence from CRSP (1963-2024)

> **What this paper does.** Question 7 classified the theoretical arbitrage horizons of the power (Tsallis) volatility clocks $A_t^{(\alpha)}$ and the geometric-mean clock $R_d$, showing that static diversity portfolios become asymptotically horizon-optimal as $d \to \infty$ when $0 < \alpha \le 1$ and remain permanently suboptimal when $\alpha > 1$. Here we take those clocks to 62 years of daily U.S. equity data (CRSP NYSE/AMEX/NASDAQ common stocks, 1963-2024) and measure how many calendar years each clock takes to reach its guaranteed relative-arbitrage horizon. Across market-cap Top-$d$ universes ($d = 3$ to all $\approx 4,621$ common stocks), historical decades, 1,000 random multi-year windows ($L = 1, 3, 5, 10$ years), 3,000 random stock groups drawn from three pools, fixed-$d$ size tiers, and industry sectors, four empirical patterns emerge. First, raw quadratic variation ($\alpha = 2$) collapses as the number of stocks grows, rising from 93.8 years in Top 3 to 2,347.3 years in Top 500 and 3,310.5 years across all common stocks (still over 1,490 years in Top 500 after Question 2's $2/\pi$ speedup). Second, the fastest power clock shifts steadily downward into Fernholz's diversity regime $0 < \alpha < 1$ as $d$ expands, moving from $\alpha \approx 1.50$ (Top 3) to $\alpha = 0.50$ (Top 50, Top 100, and Top 500 at 114.3 years) and $\alpha = 0.25$ across all common stocks (54.8 years worst-case, 35.9 years from actual start weights). Third, in Top 500, $\alpha = 0.50$ beats both Shannon entropy ($\alpha = 1$) and raw quadratic variation ($\alpha = 2$) in every decade from 1963 to 2024 and in 100.0% of random 1-, 3-, 5-, and 10-year windows. Fourth, the geometric-mean clock $R_d$ runs fastest on paper (39.2 years in Top 500, 10.9 years worst-case and 1.4 years actual-start across all stocks) because it equal-weights cross-sectional return variance across tiny, volatile micro-caps, leaving the clock exposed to immediate shutdown if any stock hits zero.

## 1. Empirical Question and Scale-Free Measurement

In Questions 1 through 7, a continuous market of $d$ stocks with capitalization weights $\mu_t = (\mu_{1,t}, \dots, \mu_{d,t}) \in \Delta_d$ admits guaranteed relative arbitrage once a volatility clock crosses a threshold determined by the simplex geometry. Under the power (Tsallis) clock of Question 7,

$$
A_t^{(\alpha)} := \frac{1}{2}\sum_{i=1}^d \int_0^t 1_{\{\mu_{i,s} > 0\}}\,\mu_{i,s}^{\alpha - 2}\,d[\mu_i]_s, \qquad \alpha \in \mathbb{R},
$$

additive functional generation by $G_\alpha(x) = \frac{1 - \sum_{i=1}^d x_i^\alpha}{\alpha(\alpha - 1)}$ ($\alpha > 0, \alpha \ne 1$) or $G_1(x) = -\sum_{i=1}^d x_i \log x_i$ guarantees $V_T > 1$ from any starting allocation once $A_T^{(\alpha)} > G_\alpha(u_d)$, and from the observed initial allocation $\mu_0$ once $A_T^{(\alpha)} > G_\alpha(\mu_0)$. For the geometric-mean generator $R_d(x) = \prod_{i=1}^d x_i^{1/d}$, Question 7 Theorem 2 establishes the exact critical horizon $T_d(R_d) = 1/d$ for all $d \ge 3$.

Raw clock increments $A_t^{(\alpha)}$ carry different units for different exponents $\alpha$, so comparing raw speeds across $\alpha$ is meaningless. To place every clock on a common economic scale, we measure the implied **calendar years to reach the static arbitrage horizon**:

$$
\tau_{\mathrm{worst}}(\alpha) := \frac{G_\alpha(u_d)}{\widehat{\eta}_d(\alpha)}, \qquad \tau_{\mathrm{init}}(\alpha) := \frac{\overline{G_\alpha(\mu_0)}}{\widehat{\eta}_d(\alpha)},
$$

where $\widehat{\eta}_d(\alpha)$ is the annualized clock accumulation rate (clock units per calendar year). Lower values mean a faster clock. At $\alpha = 2$, we also report the sharpened horizon $\tau_{\mathrm{Q2}}(2) = (B_d / 2) / \widehat{\eta}_d(2)$ using Question 2's upper bound $B_d = \sqrt{1 - 2/d}/\arccos(-1/(d-1))$, which cuts calendar time by approximately $1 - 2/\pi \approx 36.3\%$ for large $d$. For $0 < \alpha \le 1$, Question 7 Theorem 3 proves $T_d(\alpha) / G_\alpha(u_d) \to 1$, so $\tau_{\mathrm{worst}}(\alpha)$ already matches the sharp theoretical horizon in large universes.

### Data and closed-market construction

The sample uses daily U.S. common-stock records from the CRSP daily stock file (`dsf`), names file (`dsenames`), and delisting file (`dsedelist`) covering January 1963 through December 2024 ($62$ calendar years, $15,606$ trading days, $286,510$ stock-year cohort observations). We restrict to U.S. common stocks (`shrcd` in $\{10, 11\}$) listed on NYSE, AMEX, or NASDAQ (`exchcd` in $\{1, 2, 3\}$) with strictly positive year-end (or month-end) market capitalization $|\mathrm{prc}| \times \mathrm{shrout}$.

Stochastic portfolio theory models a closed $d$-stock market whose weight changes come purely from asset returns, with no jumps from index additions, removals, or share issuances. For every cohort window, we form a closed basket of $d$ stocks using market capitalizations at the last trading day before the window starts, and evolve each stock's dollar capitalization daily by $M_{i,t} = M_{i,t-1}(1 + r_{i,t})$, combining CRSP delisting returns `dlret` on delisting dates and setting post-delisting returns to zero so remaining proceeds remain inside the closed basket. From daily weights $\mu_{i,t} = M_{i,t} / \sum_j M_{j,t}$, we accumulate both the quadratic-variation proxy

$$
\Delta A_t^{(\alpha)} = \frac{1}{2}\sum_{i=1}^d 1_{\{\mu_{i,t-1} > 0\}}\,\mu_{i,t-1}^{\alpha - 2}\,(\mu_{i,t} - \mu_{i,t-1})^2
$$

and the exact discrete-time Bregman/Tsallis compensator $\Delta \Gamma_t^{(\alpha)} = G_\alpha(\mu_{t-1}) - G_\alpha(\mu_t) + \nabla G_\alpha(\mu_{t-1}) \cdot (\mu_t - \mu_{t-1}) \ge 0$, which equals the exact daily rebalancing gain of the static additive portfolio. Across 1963-2024, the ratio $\overline{\Gamma^{(\alpha)}} / \overline{A^{(\alpha)}}$ lies between $0.999$ and $1.005$ across all $\alpha \in [0.25, 3.00]$ in Top 10 and Top 500 baskets (and between $0.954$ and $1.001$ across all $\approx 4,621$ common stocks), confirming that daily discrete increments track continuous-time stochastic calculus closely.

## 2. Market-Cap Top-$d$ Universes and Dimension Scaling

Table 1 reports average calendar years to the worst-case static horizon $\tau_{\mathrm{worst}}(\alpha)$ across $62$ annual closed cohorts (1963-2024) for market-cap universes from Top 3 to all CRSP common stocks, with Newey-West (3-lag) delta-method standard errors in parentheses.

| Universe | Avg $d$ | $\alpha = 0.25$ | $\alpha = 0.50$ | $\alpha = 0.75$ | $\alpha = 1.00$ (Q3) | $\alpha = 1.50$ | $\alpha = 2.00$ (Q2) | Q2 sharp ($B_d/2$) | $R_d$ yrs |
| :--- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Top 3 | 3.0 | 268.0 (38.9) | 153.8 (22.4) | 118.1 (17.2) | 102.3 (14.9) | **91.8** (13.4) | 93.8 (13.7) | 38.8 | 92.4 |
| Top 5 | 5.0 | 237.2 (37.5) | 145.4 (22.8) | 119.4 (18.5) | **110.8** (17.0) | 115.0 (17.1) | 137.1 (19.6) | 72.8 | 66.8 |
| Top 10 | 10.0 | 222.6 (34.5) | 145.2 (22.5) | **127.9** (19.7) | 128.4 (19.6) | 159.6 (23.7) | 233.9 (32.9) | 138.8 | 54.9 |
| Top 25 | 25.0 | 207.4 (32.2) | 144.1 (22.2) | **136.9** (21.0) | 150.8 (22.9) | 236.9 (34.4) | 457.3 (61.5) | 284.7 | 47.6 |
| Top 50 | 50.0 | 190.7 (27.5) | **138.6** (19.7) | 139.1 (19.7) | 164.1 (23.2) | 308.6 (42.4) | 730.8 (94.1) | 460.8 | 43.0 |
| Top 100 | 100.0 | 174.7 (25.4) | **132.5** (18.6) | 139.8 (19.4) | 175.6 (24.3) | 389.4 (52.9) | 1,102.7 (143.6) | 699.2 | 40.4 |
| Top 250 | 250.0 | 155.9 (21.8) | **123.6** (16.6) | 137.9 (18.3) | 186.9 (24.9) | 509.5 (70.1) | 1,771.3 (248.6) | 1,126.3 | 40.0 |
| Top 500 | 500.0 | 137.8 (17.8) | **114.3** (14.2) | 133.5 (16.5) | 191.1 (24.3) | 598.8 (82.9) | 2,347.3 (347.1) | 1,493.8 | 39.2 |
| All common | 4,621.1 | **54.8** (7.9) | 76.0 (9.0) | 119.0 (12.8) | 197.9 (22.1) | 749.4 (101.2) | 3,310.5 (512.4) | 2,107.6 | 10.9 |

*Notes to Table 1.* Sample is CRSP daily NYSE/AMEX/NASDAQ common stocks (`shrcd` in $\{10, 11\}$, `exchcd` in $\{1, 2, 3\}$), $N = 62$ annual closed cohorts (1963-2024). Entries report $G_\alpha(u_d) / \overline{A_\alpha}$ in calendar years, with Newey-West (3-lag) delta-method standard errors in parentheses. Bold marks the fastest power clock in each row.

![Small-cap-weighted clocks dominate as market size grows](figures/fig1_clock_speed_by_alpha.png)

*Figure 1.* Calendar years to the worst-case static arbitrage horizon $G_\alpha(u_d) / \overline{A_\alpha}$ across power-clock exponents $\alpha \in [0.25, 3.00]$ for four market-cap universes (CRSP daily common stocks, 62 annual closed cohorts, 1963-2024). Vertical dashed line marks the Question 7 phase transition at $\alpha = 1$.

![Raw quadratic variation collapses with dimension while Fernholz diversity stays fast](figures/fig2_dimension_scaling.png)

*Figure 2.* Scaling of worst-case calendar horizons with basket size $d$ ($d = 3$ to all $\approx 4,621$ common stocks, log-log scale) for raw quadratic variation ($\alpha = 2$), Question 2's sharp bound ($B_d/2$), Shannon entropy ($\alpha = 1$), Fernholz diversity ($\alpha = 0.50$), and geometric mean ($R_d$). Shaded bands show 95% Newey-West (3-lag) confidence intervals.

Two sharp patterns stand out in Table 1 and Figures 1-2. First, in a three-stock mega-cap market (Top 3), raw quadratic variation ($\alpha = 2$) is nearly optimal among static clocks (93.8 years vs. 91.8 years at $\alpha = 1.50$), and Question 2's sharp horizon $M_3 = \sqrt{3}/(2\pi)$ cuts Top-3 calendar time to 38.8 years. Once $d$ grows past 10, however, raw quadratic variation collapses rapidly, reaching 730.8 years at Top 50, 2,347.3 years at Top 500 (1,493.8 years even with $B_d/2$), and 3,310.5 years across all common stocks. Second, the fastest power clock shifts steadily downward as $d$ grows, moving from $\alpha = 1.50$ (Top 3) to $\alpha = 0.75$ (Top 10-25), $\alpha = 0.50$ (Top 50-500, where Top 500 drops to 114.3 years), and $\alpha = 0.25$ across all common stocks (54.8 years worst-case, and 35.9 years from actual year-start weights $\overline{G_{0.25}(\mu_0)}$).

### Why $0 < \alpha < 1$ wins: homogeneous scaling vs. small-cap volatility

In an idealized equal-weight market ($\mu_i = 1/d$) with homogeneous idiosyncratic return variance $\bar{\sigma}^2$, daily weight variance satisfies $(d\mu_i)^2 \approx d^{-2}\bar{\sigma}^2\,dt$, giving $dA_t^{(\alpha)} / dt \approx \frac{1}{2} d^{1 - \alpha}\bar{\sigma}^2$. Dividing by $G_\alpha(u_d)$ gives the homogeneous benchmark horizon:

$$
\tau_{\mathrm{hom}}(\alpha) = \frac{G_\alpha(u_d)}{\frac{1}{2} d^{1 - \alpha}\bar{\sigma}^2} = \begin{cases} \dfrac{2(1 - d^{\alpha - 1})}{\alpha(1 - \alpha)\bar{\sigma}^2}, & 0 < \alpha < 1, \\[8pt] \dfrac{2 \log d}{\bar{\sigma}^2}, & \alpha = 1, \\[8pt] \dfrac{2(d^{\alpha - 1} - 1)}{\alpha(\alpha - 1)\bar{\sigma}^2}, & \alpha > 1. \end{cases}
$$

As $d \to \infty$, $\tau_{\mathrm{hom}}(\alpha)$ diverges polynomially as $d^{\alpha - 1}$ for $\alpha > 1$, diverges logarithmically as $2\log d / \bar{\sigma}^2$ at $\alpha = 1$, and converges to a finite constant $\frac{2}{\alpha(1 - \alpha)\bar{\sigma}^2}$ for $0 < \alpha < 1$ (minimized at $\alpha = 1/2$, with value $8 / \bar{\sigma}^2$).

Comparing real CRSP horizons against $\tau_{\mathrm{hom}}(\alpha)$ evaluated at each universe's cap-weighted idiosyncratic variance $\bar{\sigma}_{\mathrm{cw}}^2$ ($0.0359$ in Top 10, $0.0651$ in Top 500, $0.0848$ in All) cleanly separates dimension scaling from real-world market structure. At $\alpha = 1$, the empirical horizon matches $\tau_{\mathrm{hom}}(1)$ to a ratio of $1.00$ across every universe (191.1 vs. 190.9 years in Top 500), because $dA_t^{(1)}$ is exactly half the cap-weighted relative variance. At $\alpha = 2$, Pareto cap concentration raises $H(\mu_t)$ far above $1/d$, speeding up raw QV relative to equal weights by 3.3x in Top 500 (2,347 vs. 7,665 years) and 16.5x in All stocks (3,311 vs. 54,513 years), yet raw QV still runs orders of magnitude slower than $0 < \alpha < 1$. At $\alpha = 0.25$ across all common stocks, equal-weighted idiosyncratic variance ($0.4536$) is 5.3x higher than cap-weighted variance ($0.0848$), cutting the empirical horizon to 44% of the homogeneous benchmark (54.8 vs. 124.3 years) and pulling the empirically optimal exponent below $0.50$ toward $0.25$.

### The geometric-mean clock $R_d$: fast on paper, fragile in practice

Across every universe in Table 1, the geometric-mean clock $R_d$ posts the shortest implied calendar horizon (39.2 years worst-case and 22.6 years actual-start in Top 500; 10.9 years worst-case and 1.4 years actual-start across all common stocks). The Hessian of $R_d$ explains why: $d\Gamma_t^{R_d} = \frac{1}{2} R_d(\mu_t)\,\mathrm{Var}_{\mathrm{EW}}(r_t)\,dt$, so dividing $R_d(\mu_0)$ by the clock rate cancels $R_d$ and leaves $2 / \mathrm{Var}_{\mathrm{EW}}(r_t)$. Because micro-caps have extreme daily return variance, $\mathrm{Var}_{\mathrm{EW}}$ is large. That speed carries an economic catch: $R_d$ vanishes immediately if any single constituent hits zero, shutting off the clock completely, and its additive generating portfolio places extreme turnover and share weight on the smallest, least liquid distressed stocks.

## 3. Historical Regimes and Decades (1963-2024)

Table 2 breaks Top-500 worst-case calendar horizons across six historical subperiods from 1963 through 2024, and Figure 3 plots the year-by-year series.

| Period | $\alpha = 0.25$ | $\alpha = 0.50$ | $\alpha = 0.75$ | $\alpha = 1.00$ | $\alpha = 1.50$ | $\alpha = 2.00$ | $R_{500}$ yrs |
| :--- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 1963-1972 | 202.1 | **169.3** | 201.9 | 295.5 | 906.7 | 2,989.4 | 59.5 |
| 1973-1982 | 150.0 | **122.7** | 143.9 | 210.1 | 694.3 | 2,760.3 | 41.6 |
| 1983-1992 | 164.4 | **131.9** | 152.9 | 223.3 | 792.4 | 3,749.7 | 42.7 |
| 1993-2002 | 78.4 | **65.8** | 76.6 | 108.3 | 335.0 | 1,405.8 | 22.6 |
| 2003-2012 | 136.6 | **114.1** | 133.9 | 193.0 | 632.6 | 2,804.0 | 38.5 |
| 2013-2024 | 166.3 | **138.6** | 160.3 | 222.1 | 605.4 | 1,967.7 | 50.5 |

*Notes to Table 2.* Top-500 annual closed cohorts from CRSP (1963-2024), grouped by decade. Entries report $G_\alpha(u_{500}) / \overline{A_\alpha}$ in calendar years within each subperiod.

![The clock ranking is invariant across 62 years while crises compress horizons](figures/fig3_historical_regimes.png)

*Figure 3.* Annual implied years to worst-case static horizon in Top 500 (1963-2024, log scale) for $\alpha = 2$, $\alpha = 1$, $\alpha = 0.50$, and $R_{500}$. Light grey shading marks major U.S. equity volatility episodes (1973-74 oil shock, 1987 crash, 2000-02 dot-com bust, 2008-09 financial crisis, and 2020 COVID shock).

The ranking of clocks never reverses once in 62 years: $\alpha = 0.50$ beats $\alpha = 1.00$ and $\alpha = 2.00$ in every single calendar year from 1963 to 2024. Volatility regimes move the level dramatically. During the 1993-2002 dot-com decade, Top-500 clocks ran 2.6x faster than in 1963-1972 (65.8 vs. 169.3 years at $\alpha = 0.50$), and in single crisis years (2000, 2008, 2020) the implied horizon at $\alpha = 0.50$ drops to 25-68 years (and 9-27 years for $R_{500}$). In 2013-2024, rising mega-cap concentration sped up raw QV ($\alpha = 2$) from 2,804 years to 1,968 years, leaving it still 14x slower than $\alpha = 0.50$ (138.6 years).

## 4. Random Multi-Year Periods ($L = 1, 3, 5, 10$ Years)

To verify that annual cohort resetting does not drive these results, we draw $B = 250$ random month-end start dates for each window length $L \in \{1, 3, 5, 10\}$ years across 1963-2024 ($1,000$ random windows total), form a closed Top-500 cohort at the start date, and hold that exact closed cohort across the full $L$-year window without rebalancing membership. Table 3 reports the median and interquartile range (IQR) of implied calendar horizons, head-to-head clock win rates, and the empirical fraction of windows in which the static additive portfolio $V_L^{(\alpha)} = 1 + (G_\alpha(\mu_L) - G_\alpha(\mu_0) + \Gamma_L^{(\alpha)}) / G_\alpha(u_{500})$ finishes strictly above the market ($V_L^{(\alpha)} > 1$).

| Window $L$ | $\alpha = 0.50$ med [IQR] | $\alpha = 1.00$ med | $\alpha = 2.00$ med | Win rate $\alpha=0.5 < 1$ | Win rate $\alpha=0.5 < 2$ | $P(V_L > 1)$ at $\alpha=0.5$ | $P(V_L > 1)$ at $\alpha=1.0$ | $P(V_L > 1)$ at $\alpha=2.0$ |
| :--- | :---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 1 year | 147.6 [105.8, 184.7] | 250.3 | 3,384.6 | 100.0% | 100.0% | 64.8% | 63.6% | 55.6% |
| 3 years | 137.3 [108.0, 163.2] | 231.8 | 2,943.9 | 100.0% | 100.0% | 63.2% | 64.4% | 62.8% |
| 5 years | 129.3 [116.2, 152.1] | 220.3 | 2,655.9 | 100.0% | 100.0% | 70.4% | 70.8% | 73.2% |
| 10 years | 138.4 [127.0, 152.3] | 228.5 | 2,564.8 | 100.0% | 100.0% | 70.4% | 74.4% | 81.6% |

*Notes to Table 3.* $B = 250$ random month-end start dates per window length $L$ (CRSP Top-500 closed cohorts, 1963-2024). Implied years equal $G_\alpha(u_{500}) / (A_L^{(\alpha)} / L)$. Realized relative wealth $V_L^{(\alpha)}$ uses the exact discrete compensator $\Gamma_L^{(\alpha)}$.

In **100.0% of all 1,000 random multi-year windows**, $\alpha = 0.50$ runs strictly faster than both Shannon entropy ($\alpha = 1$) and raw quadratic variation ($\alpha = 2$), with a tight 10-year IQR of 127.0 to 152.3 years. Table 3 also highlights an informative distinction between **guaranteed worst-case clock speed** and **realized short-to-medium-horizon outperformance**. Over 1-year random windows, the faster $\alpha = 0.50$ portfolio beats the market more often (64.8% vs. 55.6% for $\alpha = 2$). Over 10-year closed-cohort windows, however, $\alpha = 2$ beats the market in 81.6% of windows versus 70.4% for $\alpha = 0.50$, even though $\alpha = 2$ harvests only 0.4% of its worst-case horizon per decade compared with 7.2% for $\alpha = 0.50$. Because $V_L^{(\alpha)} > 1$ whenever $\Gamma_L^{(\alpha)} + G_\alpha(\mu_L) - G_\alpha(\mu_0) > 0$, mega-cap mean reversion in a closed 10-year cohort often reduces Herfindahl concentration ($G_2(\mu_L) > G_2(\mu_0)$), giving the quadratic portfolio a favorable diversity drift, whereas small-cap delistings and attrition inside a fixed 10-year cohort drag down $G_{0.5}(\mu_L)$.

## 5. Random Stock Groups, Fixed-$d$ Size Tiers, and Industry Sectors

To test whether the clock ranking holds for arbitrary baskets outside cap-ranked market indexes, we draw $M = 200$ random stock groups for each basket size $d \in \{3, 10, 30, 50, 100\}$ across randomly sampled years (1963-2024) from three sampling pools: all CRSP common stocks (`All CRSP`), liquid large caps (`Top 500`), and small-to-mid caps (`Ranks 501-1500`). Table 4 and Figure 4 summarize the distributions.

| Sampling pool | $d$ | $\alpha = 0.25$ med | $\alpha = 0.50$ med | $\alpha = 0.75$ med | $\alpha = 1.00$ med | $\alpha = 2.00$ med | Win rate $0.5 < 1$ | Win rate $0.5 < 2$ |
| :--- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| All CRSP | 3 | 47.7 | **40.5** | 42.0 | 49.6 | 55.5 | 55.5% | 64.0% |
| All CRSP | 10 | 50.9 | **50.4** | 59.4 | 66.8 | 85.0 | 79.0% | 83.0% |
| All CRSP | 50 | **67.0** | 73.5 | 93.5 | 114.8 | 190.0 | 99.5% | 97.5% |
| All CRSP | 100 | **65.2** | 76.8 | 98.7 | 122.9 | 248.2 | 100.0% | 100.0% |
| Top 500 | 3 | 134.8 | 83.0 | 65.8 | 58.6 | **54.2** | 13.0% | 19.5% |
| Top 500 | 10 | 154.9 | 106.9 | **97.9** | 101.0 | 158.0 | 29.5% | 91.0% |
| Top 500 | 30 | 158.1 | 119.7 | **118.6** | 136.0 | 325.3 | 94.5% | 98.5% |
| Top 500 | 50 | 170.4 | **129.2** | 136.2 | 158.1 | 478.6 | 99.0% | 100.0% |
| Top 500 | 100 | 166.9 | **131.7** | 140.4 | 174.8 | 790.6 | 100.0% | 100.0% |
| Small (501-1500) | 3 | 69.4 | 41.0 | 32.9 | 30.0 | **29.2** | 1.5% | 7.5% |
| Small (501-1500) | 10 | 79.0 | 51.5 | **45.4** | 46.2 | 83.7 | 6.5% | 98.0% |
| Small (501-1500) | 50 | 82.9 | 59.5 | **59.1** | 70.6 | 366.4 | 100.0% | 100.0% |
| Small (501-1500) | 100 | 82.9 | **60.5** | 62.6 | 79.0 | 707.7 | 100.0% | 100.0% |

*Notes to Table 4.* $M = 200$ random closed stock baskets per `(pool, d)` sampled uniformly across years 1963-2024 ($3,000$ baskets total across $d \in \{3, 10, 30, 50, 100\}$). Entries report median implied calendar years $G_\alpha(u_d) / A_\alpha$ and head-to-head win rates.

![Random stock groups and random multi-year periods confirm the small-alpha advantage](figures/fig4_random_groups_and_periods.png)

*Figure 4.* Panel A plots median and IQR implied years to worst-case static horizon across $M = 200$ random stock groups per size $d$ drawn from Top 500 ($\alpha = 2, 1, 0.50$) and Small caps Ranks 501-1500 ($\alpha = 0.50$). Panel B plots median, IQR (thick bar), and 5th-95th percentile range (thin whisker) across $B = 250$ random multi-year Top-500 windows of length $L = 1, 3, 5, 10$ years.

Table 4 and Figure 4A reveal a clean dimension crossover across random stock groups. At $d = 3$, raw quadratic variation ($\alpha = 2$) is the fastest power clock inside homogeneous pools (`Top 500`: 54.2 years, beating $\alpha = 0.50$ in 80.5% of draws; `Small 501-1500`: 29.2 years, beating $\alpha = 0.50$ in 92.5% of draws). By $d = 10$, $\alpha = 0.50$ already beats $\alpha = 2$ in 83%-98% of random draws, and by $d = 50$ to $d = 100$, $\alpha = 0.50$ beats both $\alpha = 1$ and $\alpha = 2$ in 97.5%-100.0% of random baskets in every pool.

Regressing $\log \tau_{\mathrm{worst}}(\alpha)$ on initial Herfindahl concentration $\log H(\mu_0)$ and cap-weighted idiosyncratic variance $\log \bar{\sigma}_{\mathrm{cw}}^2$ across the $M = 200$ random 50-stock Top-500 baskets quantifies what drives cross-sectional speed:

1. At $\alpha = 1.00$, $\log \tau = +2.06 + 0.00 \log H(\mu_0) - 1.00 \log \bar{\sigma}_{\mathrm{cw}}^2$ ($R^2 = 1.000$), confirming exact invariance to market-cap concentration.
2. At $\alpha = 0.50$, $\log \tau = +1.71 - 0.08 \log H(\mu_0) - 0.97 \log \bar{\sigma}_{\mathrm{cw}}^2$ ($R^2 = 0.983$), remaining nearly concentration-invariant while capturing the large-$d$ scaling advantage.
3. At $\alpha = 2.00$, $\log \tau = +1.30 - 0.55 \log H(\mu_0) - 1.11 \log \bar{\sigma}_{\mathrm{cw}}^2$ ($R^2 = 0.928$), showing that raw QV slows down sharply whenever a basket becomes well diversified (low $H(\mu_0)$).

Finally, Table 5 holds $d$ fixed across size tiers ($d = 50$) and major SIC industry sectors ($d = 30$) over 1963-2024. Moving from mega-caps (Ranks 1-50) to small caps (Ranks 1001-1050) at fixed $d = 50$ speeds up every clock by roughly 3.1x (from 138.6 to 45.0 years at $\alpha = 0.50$-$0.75$, and from 43.0 to 13.0 years for $R_{50}$). Across sectors at fixed $d = 30$, Tech (88.1 years at $\alpha = 0.50$) runs nearly twice as fast as Utilities (166.6 years at $\alpha = 0.75$), with Financials (114.9 years), Healthcare (117.2 years), and Energy (138.5 years) in between.

| Group (1963-2024) | $d$ | $\alpha = 0.25$ | $\alpha = 0.50$ | $\alpha = 0.75$ | $\alpha = 1.00$ | $\alpha = 2.00$ | $R_d$ yrs |
| :--- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Ranks 1-50 (mega-cap) | 50 | 190.7 | **138.6** | 139.1 | 164.1 | 730.8 | 43.0 |
| Ranks 51-100 | 50 | 144.3 | 101.5 | **100.2** | 118.7 | 709.7 | 27.7 |
| Ranks 201-250 (mid-cap) | 50 | 118.7 | 82.6 | **81.2** | 96.0 | 576.4 | 23.5 |
| Ranks 501-550 | 50 | 90.3 | 62.9 | **61.8** | 73.0 | 421.6 | 18.1 |
| Ranks 1001-1050 (small-cap) | 50 | 65.0 | 45.6 | **45.0** | 53.3 | 309.3 | 13.0 |
| Tech (Top 30) | 30 | 102.1 | **88.1** | 97.9 | 118.4 | 271.9 | 39.7 |
| Financials (Top 30) | 30 | 165.9 | 118.5 | **114.9** | 128.6 | 417.8 | 37.7 |
| Healthcare (Top 30) | 30 | 150.7 | **117.2** | 120.2 | 138.1 | 395.5 | 43.4 |
| Energy (Top 30) | 30 | 166.5 | **138.5** | 151.4 | 182.3 | 426.2 | 59.0 |
| Utilities (Top 30) | 30 | 239.8 | 171.1 | **166.6** | 188.7 | 697.4 | 51.1 |

*Notes to Table 5.* CRSP daily common stocks, $N = 62$ annual closed cohorts (1963-2024; Tech Top 30 has 62 cohorts, Healthcare and Energy 62 cohorts). Entries report worst-case calendar years $G_\alpha(u_d) / \overline{A_\alpha}$.

## 6. Reproducibility and Scope

All empirical tables and figures are reproduced by running `python empirical-clock-speeds/analyze_crsp.py` followed by `python empirical-clock-speeds/make_figures.py` against the local WRDS CRSP daily parquet mirror (`dsf`, `dsenames`, `dsedelist`). Summary CSV outputs are saved in [results/](results/). The analysis measures frictionless daily self-financing rebalancing without transaction costs, bid-ask spreads, or price impact (which Question 5 models explicitly and which would penalize micro-cap-heavy clocks such as $\alpha = 0.25$ and $R_d$ most strongly).
