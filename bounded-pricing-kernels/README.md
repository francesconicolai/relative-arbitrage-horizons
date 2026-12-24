# Bounded Pricing Kernels, Expected Shortfall, and Peak Concentration

This folder develops a follow-up direction that grew directly out of the physical-expectation discontinuity in [Question 4](../q4-observable-restrictions/). When a physical cap $`\mathbb{E}_P[H(\mu_{\alpha T})] \le h`$ is imposed with $h > 1/d$, an unrestricted equivalent martingale measure can preserve the entire horizon $M_d$ by assigning arbitrarily large pricing density $Z = dQ/dP$ to rare high-concentration paths. Bounding the pricing kernel by $0 < dQ/dP \le K$ ($K \ge 1$) removes that discontinuity, yields sharp performance horizons, and connects stochastic portfolio theory to Expected Shortfall.

## Documents and code

- [bounded-pricing-kernels.pdf](bounded-pricing-kernels.pdf): 9-page research note deriving:
  - The exact single-observation horizon $L_D = \min\{M_d, K(h - 1/d)/\alpha\}$ (sharp via a small-ball mixture $P = K^{-1}Q + (1 - K^{-1})Q(\cdot \mid E_r)$).
  - The exact running-maximum horizon $L_R = \max\{S \in [0, M_d] : C_d(S) \le K(h - 1/d)\}$, where $`C_d(S) = \min_Q \mathbb{E}_Q[\max_{s \le S} H(\mu_s) - 1/d]`$, with $C_d(S) = S$ for $S \le 1/2 - 1/d$, strict nonlinearity $C_3(S) > S$ for $1/6 < S \le M_3$, an extended linear regime for $d \ge 4$, and a convergent finite-tree optimization formula $L_R = \lim_{n \to \infty} U_n$.
  - Non-commuting limits ($\lim_{h \downarrow 1/d}\lim_{K \to \infty} L = M_d$ versus $\lim_{K \to \infty}\lim_{h \downarrow 1/d} L = 0$) explaining the Q4 discontinuity.
  - Expected Shortfall trading duality: above the cutoff, a long-only strategy guarantees strictly positive average relative gain in the worst $1/K$ fraction of outcomes ($\mathcal{L}_K(G) > 0$).
- [peak-concentration-3stocks.pdf](peak-concentration-3stocks.pdf): 12-page research note on the three-stock peak cost $C_3(S)$, deriving:
  - The strict clipped-disk bound $C_3(S) \le S + (S - 1/6)\log\frac{B - 1/6}{S - 1/6} < B$ (where $B = \Lambda^{-1}(S)$).
  - A proposed exact logarithmic asymptotic at the onset of nonlinearity, $\lim_{q \downarrow 0} q\log(C_3(1/6 + q) - 1/6 - q) = -\mathcal{A}$ with $\mathcal{A} = \frac{\pi^2}{6}(3\sinh(1/3) - 1) \approx 0.03063142227\dots$, ruling out any power-series expansion at $S = 1/6$.
  - Endpoint rigidity at $M_3 = \sqrt{3}/(2\pi)$ reducing $C_3(M_3)$ to a one-dimensional angular diffusion along the Larsson-Ruf curve-shortening flow.
- [C3_Endpoint.cpp](C3_Endpoint.cpp): Self-contained C++17 numerical solver for the endpoint diffusion, estimating $C_3(M_3) \approx 0.34676$ (expected peak Herfindahl concentration $\approx 0.68009$).

## Running the C++ solver

```bash
g++ -O3 -std=c++17 bounded-pricing-kernels/C3_Endpoint.cpp -o c3_endpoint
./c3_endpoint 128 4000 128
./c3_endpoint 256 16000 256
./c3_endpoint 384 24000 384
```

## Verification and review status

- Lean 4 formalization: Five core algebraic steps (`bounded_kernel_necessary_bound`, `bounded_kernel_mixture_bound`, `bounded_kernel_es_gain_lower`, `bounded_kernel_young_step`, and `peak_schur_complement_iff`) are machine-checked in [../lean/RelativeArbitrage/Q4.lean](../lean/RelativeArbitrage/Q4.lean) and audited under the FormalEcon-Lean ledger in [../lean/ledger/STATUS.md](../lean/ledger/STATUS.md).
- Review status: Both PDFs are proposed mathematical derivations for independent review. In particular, the $d \ge 4$ extended linear regime and Expected Shortfall trading duality in `bounded-pricing-kernels.pdf`, and the two stochastic-control barriers for the exponential onset in `peak-concentration-3stocks.pdf`, warrant independent specialist scrutiny.
