# Question 4: Which Extra Market Constraints Shorten the Horizon?

[Read the paper](q4-result.md) or open the [PDF](q4-result.pdf) and [LaTeX source](q4-result.tex).

## Expected concentration discontinuity

[Theorem 6 and its proof](q4-result.md#theorem-6-a-discontinuity-for-expected-concentration) compare concentration at one positive fraction of the variation clock with the running maximum over the entire interval. Expectations are under the physical law, and the start can be uniform or freely chosen.

| Cap on the expectation | One observation | Running maximum |
| :--- | :--- | :--- |
| $h > 1/d$ | Unrestricted horizon $M_d$ | Unrestricted horizon $M_d$ |
| $h = 1/d$ | Horizon $0$ by a stopped long-only trade | No admissible market at any positive horizon |
| $h < 1/d$ | Infeasible | Infeasible |

At every $0 < S < M_d$, the infimum of both expectations among markets without relative arbitrage is $1/d$, and neither infimum is attained. The proof uses the martingale characterization of Larsson and Ruf and does not require the proposed formula in Question 2. For the follow-up extension that bounds the pricing kernel $0 < dQ/dP \le K$ and connects this discontinuity to Expected Shortfall, see [../bounded-pricing-kernels/](../bounded-pricing-kernels/).

## Other restrictions

The paper also treats the linear occupation-measure test (Theorem 1), hard Herfindahl concentration bands (Theorem 2), individual weight caps and reciprocal caps (Theorems 3 and 9), net one-way movement (Theorem 7), covariance restrictions and eigenvalue ceilings (Theorems 4 and 10), and the closure of attainable physical expectations (Theorem 5).

## Verification

- Lean 4 formalization: [../lean/RelativeArbitrage/Q4.lean](../lean/RelativeArbitrage/Q4.lean) (builds with `lake build`, zero `sorry`, 23 theorems: 8 for hard restrictions, 10 for the Theorem 6 discontinuity and expected-maximum proof, and 5 for the bounded-kernel and peak-concentration follow-up; the 15 new items are audited in [../lean/ledger/STATUS.md](../lean/ledger/STATUS.md)).
- Numerical checks: run `python q4-observable-restrictions/verify.py` from the repository root.
- Explanation: piece-by-piece study walkthrough in `explanation.md`.
