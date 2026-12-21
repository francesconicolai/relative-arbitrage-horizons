# Assumption Records

## Q2-Direct-Containment: Local Containment Inequality

- **Source:** `q2-simplex-dimensions/q2-result.md`, Section 4, Theorem 2, Step 2 (lines 151-162)
- **Lean:** `RelativeArbitrage.Q2.direct_ball_local_containment` (`lean/RelativeArbitrage/Q2.lean`)
- **Mode:** `verify`

| Source | Lean | Status | Reason |
| :--- | :--- | :--- | :--- |
| -- | `(r P q : Rat)` | `Lean-only` | Exact rational scalar representation matching `Q2.lean`; formalizes the leading algebraic inequality over `q = 1 - n · u` without the asymptotic `o(\|u - n\|^2)` remainder |
| "choose a ball radius $r$ satisfying $P < r < c P$" and "The first inequality ($r > P$) guarantees local containment" (Section 4, Step 2) | `(hPr : P < r)` | `as printed` | Explicitly stated strict inequality in Step 2 |
| "$u \in \mathbb{S}(E)$", "$n \in \mathbb{S}(E)$", and "$1 - n \cdot u$" (Section 4, Step 2) | `(hq : 0 ≤ q)` | `as printed` | Unit vectors on the sphere satisfy `n · u ≤ 1`, so `q = 1 - n · u ≥ 0` |
| "$r - (r - P)(1 - n \cdot u) + o(\|u - n\|^2) \le r$" (Section 4, Step 2) | `r - (r - P) * q ≤ r` | `as printed` | Leading algebraic local containment inequality printed in Step 2 |

## Q2-Direct-Speed: Enclosing-Ball Squared-Radius Growth Rate

- **Source:** `q2-simplex-dimensions/q2-result.md`, Section 4, Theorem 2, Step 2 (lines 137, 151-167)
- **Lean:** `RelativeArbitrage.Q2.direct_ball_speed_lt_one` (`lean/RelativeArbitrage/Q2.lean`)
- **Mode:** `verify`

| Source | Lean | Status | Reason |
| :--- | :--- | :--- | :--- |
| -- | `(P c r : Rat)` | `Lean-only` | Exact rational scalar representation matching `Q2.lean` |
| "Set $P = P(n, t_{\ast}) > 0$" (Section 4, Step 2) | `(hP : 0 < P)` | `as printed` | Explicitly stated positivity of `P` |
| "Fix $c > 1$" (Section 4, Step 2) | `(hc : 1 < c)` | `as printed` | Explicitly stated parameter condition `c > 1` |
| "choose a ball radius $r$ satisfying $P < r < c P$" (Section 4, Step 2) | `(hPr : P < r)` | `as printed` | Lower inequality in the printed range `P < r < c P` |
| "choose a ball radius $r$ satisfying $P < r < c P$" and "the second inequality ($r < cP$)" (Section 4, Step 2) | `(hrcP : r < c * P)` | `as printed` | Upper inequality in the printed range `P < r < c P` |
| "$\partial_s B(s_{\ast}, n) = 2r(-1/(2P))(-1/c) = r/(cP) < 1$" (Section 4, Step 2) | `2 * r * (-(1 / (2 * P))) * (-(1 / c)) = r / (c * P) ∧ r / (c * P) < 1` | `as printed` | Matches both the algebraic simplification and strict upper bound `< 1` printed in Step 2 |

## Q2-Direct-Contradiction: Localized Optional-Sampling Contradiction

- **Source:** `q2-simplex-dimensions/q2-result.md`, Section 4, Theorem 2, Step 2 (lines 169-189)
- **Lean:** `RelativeArbitrage.Q2.direct_ball_optional_sampling_contradiction` (`lean/RelativeArbitrage/Q2.lean`)
- **Mode:** `verify`

| Source | Lean | Status | Reason |
| :--- | :--- | :--- | :--- |
| -- | `(a h delta D eps : Rat)` | `Lean-only` | Exact rational scalar representation matching `Q2.lean` |
| "Pick $a \in (r/(cP), 1)$" (Section 4, Step 2) | `(ha : a < 1)` | `as printed` | Upper endpoint of the printed interval for `a` |
| "Fix small $\delta, h > 0$" (Section 4, Step 2) | `(hh : 0 < h)` | `as printed` | Explicitly stated positivity of `h` |
| "Fix small $\delta, h > 0$" (Section 4, Step 2) | `(hdelta : 0 < delta)` | `as printed` | Explicitly stated positivity of `delta` |
| "$\tau_j = \inf\{s \ge s_j : \|X_s - x_{\ast}\| \ge \delta\} \wedge (s_j + h)$" and "$D_j = \mathbb{E}_j[\tau_j - s_j]$" (Section 4, Step 2) | `(hD : 0 ≤ D)` | `as printed` | Nonnegativity of `D_j` from `\tau_j ≥ s_j` |
| "$(1 - a) D_j \le r^2 - \mathbb{E}_j\|X_{s_j} - z\|^2 + a\|s_j - s_{\ast}\| \to 0 \quad (j \to \infty)$" (Section 4, Step 2) | `(heps : eps < (1 - a) / (1 / h + 4 / (delta * delta)))` | `as printed` | Finite-index instantiation of the limit `→ 0` below the positive threshold `(1 - a) / (1/h + 4/delta^2)` |
| "$(1 - a) D_j \le r^2 - \mathbb{E}_j\|X_{s_j} - z\|^2 + a\|s_j - s_{\ast}\|$" (Section 4, Step 2) | `(hupper : (1 - a) * D ≤ eps)` | `as printed` | Optional-sampling upper bound with right-hand side denoted `eps` |
| "$1 \le (1/h + 4/\delta^2) D_j$" (Section 4, Step 2) | `(hlower : 1 ≤ (1 / h + 4 / (delta * delta)) * D)` | `as printed` | Markov lower bound printed in Step 2 |
| "a contradiction" (Section 4, Step 2) | `False` | `as printed` | Matches the printed contradiction concluding Step 2 |


