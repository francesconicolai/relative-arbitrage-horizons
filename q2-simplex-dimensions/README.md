# Question 2: Higher-Dimensional Simplex Horizons

## Question

What are quantitative bounds (or the exact value) for the critical relative arbitrage horizon $M_d$ on the $d$-asset simplex for $d \ge 4$?

## Proposed result (Overview p. 4, Draft D, Draft F Sections 16-20)

1. **Independent elementary bounds ($d \ge 4$):** Using the polynomial test $W(x) = \frac{203}{200}(1 - \sum_i x_i^2) - \frac{1}{50}(1 - \sum_i x_i^{12})$ yields a strict improvement over the classical quadratic bound $1 - 1/d$ in every dimension $d \ge 4$, placing $M_4 \in [0.2756644, 0.7412501]$ without using geometric PDEs.
2. **Proposed exact formula ($d \ge 3$):** Evolving a single smooth support profile on the half-sector $[0, b]$ with $2b = \alpha = \arccos(-1/(d-1))$ produces matching viscosity subsolution and supersolution barriers, giving

$$M_d = R^2 \frac{\sin \alpha}{\alpha} = \frac{\sqrt{1 - 2/d}}{\arccos(-1/(d-1))}.$$

This recovers $M_3 = \sqrt{3}/(2\pi)$, evaluates to $M_4 = 0.3700902757112868\dots$, and increases strictly to $\lim_{d \to \infty} M_d = 2/\pi$. Because both proofs share the same geometric profile construction, this equality is the claim most in need of external review by a geometric PDE specialist.

## Contents

- Place Draft D PDF here.
- [verify.py](verify.py): Independently verifies the $d \ge 4$ elementary bound, the 15-digit $T_d$ table (Draft D, p. 10), and the $O(d^{-3})$ asymptotic expansion (Draft D, p. 9). Run with `python q2-simplex-dimensions/verify.py`.
- Lean 4 target: [../lean/](../lean/) (`SimplexGeometry.lean` for the $W(x)$ bound and balanced-polytope tangent identities).
- Explanation: add piece-by-piece walkthrough notes in `explanation.md`.
