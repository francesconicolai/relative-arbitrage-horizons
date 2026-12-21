# Question 1: Universal Trading Rule and the Volatility Clock

## Question

For three stocks in the closed simplex with cumulative quadratic variation $A_t = \sum_i [\mu_i]_t \ge t$, Larsson and Ruf (2021) showed that every admissible market admits relative arbitrage for $T > T_* = \sqrt{3}/(2\pi)$, while the static quadratic generator works across all markets only for $T > 2/3$. Can a single trading rule work across all admissible markets in the gap $(T_*, 2/3]$?

## Proposed result (Drafts A, B, C)

1. **Positive construction for each fixed $T > T_*$:** Dilating the arrival-time function $u(x) = r^2 w(x/r)$ and setting $F(a, x) = 1 - \exp(-\lambda(u(x) + ca))$ yields a single predictable, long-only, self-financing strategy (both additively and multiplicatively) with a strictly positive deterministic gain margin in every admissible market. A separate Vovk-style pathwise game achieves the same threshold on individual continuous paths using adjacent displacement grids.
2. **Obstruction for static and calendar-time rules:** For $0 < T \le 2/3$, no deterministic Borel exposure $h(t, X_t)$ guarantees relative arbitrage across all admissible markets. This rules out classical static generators $G(x)$, calendar-time generators $G(t, x)$, and nonsmooth supergradient rules. For positive multiplicative generation at $T = 2/3$, Draft B strengthens the obstruction to strictly interior markets.
3. **No uniform rule across all horizons:** Draft C constructs a single admissible market (critical martingale up to $T_*$, followed by a Brownian taboo diffusion on the terminal open edge) in which no nonnegative self-financing strategy can maintain $V_t \ge V_0$ for all $t > T_*$ with strict gain.

## Contents

- Place Drafts A, B, and C PDFs here.
- Lean 4 target: [../lean/](../lean/) (`VovkHedge.lean` for the discrete adjacent-grid telescoping bound).
- Explanation: add piece-by-piece walkthrough notes in `explanation.md`.
