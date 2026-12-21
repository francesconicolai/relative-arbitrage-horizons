# Question 3: Shannon Entropy Horizons and Geometric Flows

## Question

What is the critical relative arbitrage horizon $T_d$ when cumulative quadratic variation is replaced by the Shannon entropy clock $A_t^H = \frac{1}{2}\sum_i \int_0^t \frac{1_{\{\mu_i > 0\}}}{\mu_i}\,d[\mu_i]_s \ge t$ (Larsson and Ruf 2021, Definition 6.1)?

## Proposed result (Draft E)

1. **Facewise PDE and finite-test characterization:** The critical horizon $T_d = v_H(u_d)$ is the unique continuous viscosity solution of a facewise curvature equation whose denominator is the categorical Fisher-Rao metric $g_x[q, q] = \sum_{i \in I} q_i^2 / x_i$ while the numerator uses the affine Hessian in probability coordinates. A deterministic binary splitting game converges to $v_H$ across all face transitions, and rational polynomial approximations $P_n$ give a convergent sequence of finite algebraic tests $N_n / n \to T_d$.
2. **Three-asset bounds:** A subsolution built from level sets of $F = xyz(1 + 12(xy + yz + zx))$ (certified by 133 negative monomial coefficients) and an improved residual-dispersion ODE tighten the classical interval $[\log(3/2), \log 3] \approx [0.4055, 1.0986]$ to $0.541522668 < T_3 < 0.946113879$.
3. **Large-dimension asymptotics:** As $d \to \infty$,

$$\frac{2\log 2 / e + o(1)}{\log d} \le \log d - T_d = O\!\left(\frac{(\log\log d)^2}{\log d}\right).$$

Note that Larsson and Ruf equation (1.1) omits the factor $1/2$ in the clock, which doubles the corresponding numerical horizon to $2T_d$.

## Contents

- Place Draft E PDF here.
- [verify.py](verify.py): Uses SymPy to verify Section 9 $d = 3$ roots and all Section 10 polynomial identities, including all 133 negative coefficients of $s^{15}C$ and the lower-bound integral. Run with `python q3-entropy-horizons/verify.py`.
- Lean 4 target: [../lean/](../lean/) (`EntropyCertificate.lean` for the polynomial identities and 133-coefficient negativity check).
- Explanation: add piece-by-piece walkthrough notes in `explanation.md`.
