# Relative Arbitrage Horizons

## Philosophy

Training to run a sub-30:00 10k requires running intervals at 2:50/km. In my experience, you learn a topic much better once you try to push a boundary. The goal of this repository is to do the same with a subject that was slightly beyond my knowledge and see what we can learn by directly attacking open research problems.

The first topic I chose is stochastic portfolio theory, a field I was only partially familiar with and always wanted to understand at a deeper level. Rather than starting with a standard reference textbook (e.g., Fernholz 2002, *Stochastic Portfolio Theory*), I decided to start immediately from the research frontier. I follow four steps:

1. **Choose open problems** from the literature. I start from the four open questions in Larsson and Ruf (2021, Section 6), simply because they are clearly stated in a research paper.
2. **Generate and audit candidate proofs** with LLMs. This is probably the most important, yet least instructive, step. I see it as akin to running a regression in R after choosing the specification. The LLM can almost autonomously produce semi-convincing answers.
3. **Formalize the core results in Lean 4.** This is similar to the step above, in the sense that there is limited human contribution once the target is set.
4. **Walk through each result piece by piece** with an LLM. This is like interpreting the results of a regression. You work through the proofs, see which assumptions are essential and which are secondary, and learn the subject by tracing why each step is needed.

## The four questions of Larsson and Ruf (2021, Section 6)

Each question has its own subfolder holding the proposed result, Python verification (where applicable), links to Lean 4 formalization in `lean/`, and piece-by-piece explanations. All results below are proposed mathematical proofs from working drafts, subject to independent external peer review, with no claim of publication priority.

| Folder | Question | Proposed result |
| :--- | :--- | :--- |
| [q1-trading-rule/](q1-trading-rule/) | Universal trading rule in the gap $(T_*, 2/3]$ | A single long-only rule using cumulative quadratic variation $A_t$ works for every fixed $T > T_* = \sqrt{3}/(2\pi)$. No deterministic rule $h(t, X_t)$ works for $T \le 2/3$, and no single rule covers all $T > T_*$ simultaneously. |
| [q2-simplex-dimensions/](q2-simplex-dimensions/) | Critical horizon $M_d$ for $d \ge 4$ assets | Independent elementary bounds improving on $1 - 1/d$ in every dimension, plus a proposed exact formula $M_d = \sqrt{1 - 2/d}/\arccos(-1/(d-1))$ (giving $M_4 \approx 0.370090$ and $M_d \uparrow 2/\pi$). |
| [q3-entropy-horizons/](q3-entropy-horizons/) | Shannon entropy horizon $T_d$ | Unique continuous viscosity solution of a facewise Fisher-Rao curvature equation, convergent binary splitting game and finite polynomial tests, improved three-stock bounds $0.541522668 < T_3 < 0.946113879$, and large-$d$ gap $\log d - T_d = O((\log\log d)^2/\log d)$. |
| [q4-observable-restrictions/](q4-observable-restrictions/) | Observable restrictions shortening the horizon | Linear occupation-measure test with polynomial separation for compact state and convex characteristic restrictions, plus exact thresholds for Herfindahl bands, reciprocal weight caps, net movement caps, and covariance-dispersion phase boundaries. |

Shared Lean 4 formalizations for all four questions live in [lean/](lean/).

## License

Licensed under the **MIT + NO CLAUDE License (MITNC-1.0)** (`LicenseRef-MITNC-1.0`, see [LICENSE](LICENSE)).
