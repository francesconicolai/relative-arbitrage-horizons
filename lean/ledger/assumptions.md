# Assumption Records

## Q2-Direct-Containment: Local Containment Inequality

- **Source:** `q2-simplex-dimensions/q2-result.md`, Section 4, Theorem 2, Step 2 (lines 151-162)
- **Lean:** `RelativeArbitrage.Q2.direct_ball_local_containment` (`lean/RelativeArbitrage/Q2.lean`)
- **Mode:** `verify`

| Source | Lean | Status | Reason |
| :--- | :--- | :--- | :--- |
| -- | `(r P q : Rat)` | `Lean-only` | Exact rational scalar representation matching `Q2.lean`; formalizes the leading algebraic inequality over `q = 1 - n Â· u` without the asymptotic `o(\|u - n\|^2)` remainder |
| "choose a ball radius $r$ satisfying $P < r < c P$" and "The first inequality ($r > P$) guarantees local containment" (Section 4, Step 2) | `(hPr : P < r)` | `as printed` | Explicitly stated strict inequality in Step 2 |
| "$u \in \mathbb{S}(E)$", "$n \in \mathbb{S}(E)$", and "$1 - n \cdot u$" (Section 4, Step 2) | `(hq : 0 â‰¤ q)` | `as printed` | Unit vectors on the sphere satisfy `n Â· u â‰¤ 1`, so `q = 1 - n Â· u â‰¥ 0` |
| "$r - (r - P)(1 - n \cdot u) + o(\|u - n\|^2) \le r$" (Section 4, Step 2) | `r - (r - P) * q â‰¤ r` | `as printed` | Leading algebraic local containment inequality printed in Step 2 |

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
| "$\partial_s B(s_{\ast}, n) = 2r(-1/(2P))(-1/c) = r/(cP) < 1$" (Section 4, Step 2) | `2 * r * (-(1 / (2 * P))) * (-(1 / c)) = r / (c * P) âˆ§ r / (c * P) < 1` | `as printed` | Matches both the algebraic simplification and strict upper bound `< 1` printed in Step 2 |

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
| "$\tau_j = \inf\{s \ge s_j : \|X_s - x_{\ast}\| \ge \delta\} \wedge (s_j + h)$" and "$D_j = \mathbb{E}_j[\tau_j - s_j]$" (Section 4, Step 2) | `(hD : 0 â‰¤ D)` | `as printed` | Nonnegativity of `D_j` from `\tau_j â‰¥ s_j` |
| "$(1 - a) D_j \le r^2 - \mathbb{E}_j\|X_{s_j} - z\|^2 + a\|s_j - s_{\ast}\| \to 0 \quad (j \to \infty)$" (Section 4, Step 2) | `(heps : eps < (1 - a) / (1 / h + 4 / (delta * delta)))` | `as printed` | Finite-index instantiation of the limit `â†’ 0` below the positive threshold `(1 - a) / (1/h + 4/delta^2)` |
| "$(1 - a) D_j \le r^2 - \mathbb{E}_j\|X_{s_j} - z\|^2 + a\|s_j - s_{\ast}\|$" (Section 4, Step 2) | `(hupper : (1 - a) * D â‰¤ eps)` | `as printed` | Optional-sampling upper bound with right-hand side denoted `eps` |
| "$1 \le (1/h + 4/\delta^2) D_j$" (Section 4, Step 2) | `(hlower : 1 â‰¤ (1 / h + 4 / (delta * delta)) * D)` | `as printed` | Markov lower bound printed in Step 2 |
| "a contradiction" (Section 4, Step 2) | `False` | `as printed` | Matches the printed contradiction concluding Step 2 |



## Q4-Thm6-Centering: Herfindahl Centering Identity

- **Source:** `q4-observable-restrictions/q4-result.md`, Section 5, Theorem 6, Proof part 1 (lines 93, 139-143)
- **Lean:** `RelativeArbitrage.Q4.herfindahl_centering` (`lean/RelativeArbitrage/Q4.lean`)
- **Mode:** `verify`

| Source | Lean | Status | Reason |
| :--- | :--- | :--- | :--- |
| -- | `(u : Rat) (xs : List Rat)` | `Lean-only` | Exact rational scalar and finite list representation matching `Q4.lean`; `sqDist 0 xs` encodes `H(x)` |
| "Market weights $\mu$ are continuous simplex-valued semimartingales" (Section 5, line 93) | `(hm : totalWeight xs = 1)` | `as printed` | Simplex weights sum to one |
| "Let $d \ge 3$, $u = (1/d, \ldots, 1/d)$" (Section 5, line 93) | `(hu : uniformMass u xs = 1)` | `as printed` | Expresses `d * u = 1` for a list of length `d` without coercions |
| "$H(x) - 1/d = \|x - u\|^2$" (Section 5, Theorem 6, line 142) | `sqDist 0 xs = u + sqDist u xs` | `as printed` | Rearranged form of the printed centering identity |

## Q4-Thm6-SqDistZero: Squared Distance Nonnegativity and Equality

- **Source:** `q4-observable-restrictions/q4-result.md`, Section 5, Theorem 6, Proof part 1 (lines 142-145)
- **Lean:** `RelativeArbitrage.Q4.sqDist_zero_iff` (`lean/RelativeArbitrage/Q4.lean`)
- **Mode:** `verify`

| Source | Lean | Status | Reason |
| :--- | :--- | :--- | :--- |
| -- | `(u : Rat) (xs : List Rat)` | `Lean-only` | Exact rational scalar and finite list representation matching `Q4.lean` |
| "$\|x - u\|^2 \ge 0$" and "forces $Y_{\alpha S} = u$" (Section 5, Theorem 6, lines 142, 145) | `And (0 <= sqDist u xs) (Iff (sqDist u xs = 0) (allUniform u xs))` | `as printed` | Nonnegativity of squared distance and equality iff every coordinate equals `u` |

## Q4-Thm6-HerfMin: Herfindahl Minimum at Uniform Weights

- **Source:** `q4-observable-restrictions/q4-result.md`, Section 5, Theorem 6, Proof part 1 (lines 93, 139-145)
- **Lean:** `RelativeArbitrage.Q4.herfindahl_minimum` (`lean/RelativeArbitrage/Q4.lean`)
- **Mode:** `verify`

| Source | Lean | Status | Reason |
| :--- | :--- | :--- | :--- |
| -- | `(u : Rat) (xs : List Rat)` | `Lean-only` | Exact rational scalar and finite list representation matching `Q4.lean` |
| "On the simplex" (Section 5, Theorem 6, line 139) | `(hm : totalWeight xs = 1)` | `as printed` | Simplex weights sum to one |
| "$u = (1/d, \ldots, 1/d)$" (Section 5, line 93) | `(hu : uniformMass u xs = 1)` | `as printed` | Expresses `d * u = 1` for a list of length `d` |
| "$H(x) - 1/d = \|x - u\|^2 \ge 0$" and "forces $Y_{\alpha S} = u$" (Section 5, Theorem 6, lines 142-145) | `And (u <= sqDist 0 xs) (Iff (sqDist 0 xs = u) (allUniform u xs))` | `as printed` | Herfindahl index is at least `1/d` with equality iff all entries equal `1/d` |

## Q4-Thm6-FloorExp: Finite-Support Expectation at the Floor

- **Source:** `q4-observable-restrictions/q4-result.md`, Section 5, Theorem 6, Proof part 1 (lines 142-145) and Section 6 (line 238)
- **Lean:** `RelativeArbitrage.Q4.finite_expectation_at_floor` (`lean/RelativeArbitrage/Q4.lean`)
- **Mode:** `verify`

| Source | Lean | Status | Reason |
| :--- | :--- | :--- | :--- |
| -- | `(u : Rat) (xs : List (Prod Rat Rat))` | `Lean-only` | Finite-support rational distribution represented as `(probability, value)` pairs; discrete counterpart of the expectation in Section 5 |
| "$\mathbb E_P[D_S]$" (Section 5, Theorem 6, line 145) | `(hmass : totalWeight (xs.map Prod.fst) = 1)` | `as printed` | Probability masses sum to one |
| "$H(x) - 1/d = \|x - u\|^2 \ge 0$" (Section 5, Theorem 6, line 142) | `(hb : forall a, Membership.mem xs a -> And (0 <= a.1) (u <= a.2))` | `as printed` | Nonnegative probabilities and pointwise lower bound `u = 1/d` |
| "$\mathbb E_P[D_S] \le 1/d$" (Section 5, Theorem 6, line 145) | `(hcap : weightedMean xs <= u)` | `as printed` | Expectation cap at the floor `u = 1/d` |
| "$\mathbb E_P[D_S] \le 1/d$ forces $Y_{\alpha S} = u$ almost surely" (Section 5, Theorem 6, line 145) | `And (weightedMean xs = u) (forall a, Membership.mem xs a -> 0 < a.1 -> a.2 = u)` | `as printed` | Expectation equals `u` and every positive-mass atom attains `u` |

## Q4-Thm6-StopGain: Endpoint Arbitrage Gain Lower Bound

- **Source:** `q4-observable-restrictions/q4-result.md`, Section 5, Theorem 6, Proof part 1 (lines 99, 142-149)
- **Lean:** `RelativeArbitrage.Q4.herfindahl_stop_gain` (`lean/RelativeArbitrage/Q4.lean`)
- **Mode:** `verify`

| Source | Lean | Status | Reason |
| :--- | :--- | :--- | :--- |
| -- | `(u alpha S H0 Hobs : Rat)` | `Lean-only` | Exact rational scalar representation matching `Q4.lean` |
| "Fix $0 < \alpha < 1$" (Section 5, line 99) | `(ha : 0 < alpha)` | `as printed` | Positivity of observation fraction `\alpha` |
| "For every $S > 0$" (Section 5, Theorem 6, line 145) | `(hS : 0 < S)` | `as printed` | Positivity of horizon `S` |
| "$H(x) - 1/d = \|x - u\|^2 \ge 0$" (Section 5, Theorem 6, line 142) | `(h0 : u <= H0)` | `as printed` | Initial concentration satisfies `H(\mu_0) \ge 1/d` |
| "forces $Y_{\alpha S} = u$ almost surely" (Section 5, Theorem 6, line 145) | `(hobs : Hobs = u)` | `as printed` | Observed concentration equals `1/d` |
| "$V_T = V_\tau = 1 + \alpha S + H(\mu_0) - 1/d \ge 1 + \alpha S > 1$" (Section 5, Theorem 6, line 148) | `And (1 < 1 + alpha * S) (1 + alpha * S <= 1 + alpha * S + H0 - Hobs)` | `as printed` | Matches the printed strict arbitrage gain bound |

## Q4-Thm6-SpliceCoord: Spliced Continuation Coordinate Margin

- **Source:** `q4-observable-restrictions/q4-result.md`, Section 5, Theorem 6, Proof part 2 (lines 167-186)
- **Lean:** `RelativeArbitrage.Q4.splice_coordinate_floor` (`lean/RelativeArbitrage/Q4.lean`)
- **Mode:** `verify`

| Source | Lean | Status | Reason |
| :--- | :--- | :--- | :--- |
| -- | `(u r c z x : Rat)` | `Lean-only` | Exact rational scalar representation matching `Q4.lean` (`z = u + e_i B_{s \wedge \sigma}`, `x = X_{q_s, i}`) |
| "Choose $\sqrt{S/L} < c < 1$" (Section 5, Theorem 6, line 167) | `(hc : 0 < c)` | `as printed` | Positivity of `c` implied by `0 < \sqrt{S/L} < c` |
| "$r = \frac{1}{2}\min\{(1-c)/d, \varepsilon\}$, $b = (1-c)/d - r > 0$" (Section 5, Theorem 6, lines 171-172) | `(hr : r < (1 - c) * u)` | `as printed` | Radius bound ensuring positive margin `b > 0` |
| "$\sigma = S \wedge \inf\{t \ge 0 : \|B_t\| \ge r\}$" and "$\|e_i\| \le 1$" (Section 5, Theorem 6, lines 181, 186) | `(hz : u - r <= z)` | `as printed` | Stopped Brownian coordinate stays at least `1/d - r` |
| "$X_i \ge 0$" (Section 5, Theorem 6, line 186) | `(hx : 0 <= x)` | `as printed` | Nonnegativity of simplex martingale coordinates |
| "$b = (1-c)/d - r > 0$" and "$Y_i(s) \ge 1/d - r - c/d = b$" (Section 5, Theorem 6, lines 172, 186) | `And (0 < (1 - c) * u - r) ((1 - c) * u - r <= z + c * (x - u))` | `as printed` | Matches positivity of `b` and the coordinate floor |

## Q4-Thm6-SpliceClock: Spliced Continuation Clock and Lifetime

- **Source:** `q4-observable-restrictions/q4-result.md`, Section 5, Theorem 6, Proof part 2 (lines 167, 178-194)
- **Lean:** `RelativeArbitrage.Q4.splice_clock` (`lean/RelativeArbitrage/Q4.lean`)
- **Mode:** `verify`

| Source | Lean | Status | Reason |
| :--- | :--- | :--- | :--- |
| -- | `(c L S sigma s : Rat)` | `Lean-only` | Exact rational scalar representation matching `Q4.lean` |
| "Choose $\sqrt{S/L} < c < 1$" (Section 5, Theorem 6, line 167) | `(hc : 0 < c)` | `as printed` | Positivity of `c` implied by `0 < \sqrt{S/L} < c` |
| "Choose $\sqrt{S/L} < c < 1$" (Section 5, Theorem 6, line 167) | `(hL : S < c * c * L)` | `as printed` | Squared rational form of `\sqrt{S/L} < c` |
| "$\sigma = S \wedge \inf\{t \ge 0 : \|B_t\| \ge r\}$" (Section 5, Theorem 6, line 181) | `(h0 : 0 <= sigma)` | `as printed` | Stopping time satisfies `\sigma \ge 0` |
| "$q_s = (s - \sigma)^+ / c^2$" and "Afterwards" (Section 5, Theorem 6, lines 182, 186) | `(h1 : sigma <= s)` | `as printed` | Post-switch regime `s \ge \sigma` |
| "for $0 \le s \le S$" (Section 5, Theorem 6, line 178) | `(h2 : s <= S)` | `as printed` | Clock time bounded by `S` |
| "$q_s \le S/c^2 < L$" and "$\sum_i [Y_i]_s = s \wedge \sigma + c^2 q_s = s$" (Section 5, Theorem 6, lines 186, 193) | `And (0 <= D) (And (D < L) (sigma + c * c * D = s))` | `as printed` | Matches `0 \le q_s < L` and the exact trace identity `s` |

## Q4-Thm6-SlackParams: Strict Slack Parameter Choice

- **Source:** `q4-observable-restrictions/q4-result.md`, Section 5, Theorem 6, Proof part 2 (lines 93, 165-176)
- **Lean:** `RelativeArbitrage.Q4.strict_slack_parameters` (`lean/RelativeArbitrage/Q4.lean`)
- **Mode:** `verify`

| Source | Lean | Status | Reason |
| :--- | :--- | :--- | :--- |
| -- | `(u h R : Rat)` | `Lean-only` | Exact rational scalar representation matching `Q4.lean` (`u = 1/d`, `R = (1-c)/d`) |
| "Let $d \ge 3$, $u = (1/d, \ldots, 1/d)$" (Section 5, line 93) | `(hu : 0 <= u)` | `as printed` | Nonnegativity of `u = 1/d` |
| "$h > 1/d$" (Section 5, Theorem 6, line 165) | `(hh : u < h)` | `as printed` | Cap strictly exceeds the uniform floor |
| "$\varepsilon = (\min(h, 1) - 1/d) / 4$" (Section 5, Theorem 6, line 170) | `(h1 : h <= 1)` | `as printed` | Effective cap `\min(h, 1) \le 1` in the parameter formula |
| "$(1-c)/d > 0$" (Section 5, Theorem 6, lines 167, 171) | `(hR : 0 < R)` | `as printed` | Positive radius ceiling `R = (1-c)/d` |
| "$0 < r < \varepsilon < 1$" and "$1/d + r^2 + \varepsilon(1 - 1/d) < h$" (Section 5, Theorem 6, lines 171, 175-176) | `Exists fun r : Rat => Exists fun eps : Rat => And (0 < r) (And (r < R) (And (0 < eps) (And (eps < 1) (u + r * r + eps * (1 - u) < h))))` | `as printed` | Existence of rational `r, \varepsilon` satisfying every strict slack bound consumed by `splice_coordinate_floor` and `mixture_strict_cap` (omits the unused intermediate inequality `r < \varepsilon` from line 175) |

## Q4-Thm6-MixtureCap: Equivalent-Mixture Strict Concentration Cap

- **Source:** `q4-observable-restrictions/q4-result.md`, Section 5, Theorem 6, Proof part 3 (lines 175-176, 205-221)
- **Lean:** `RelativeArbitrage.Q4.mixture_strict_cap` (`lean/RelativeArbitrage/Q4.lean`)
- **Mode:** `verify`

| Source | Lean | Status | Reason |
| :--- | :--- | :--- | :--- |
| -- | `(u h r eps onEvent overall : Rat)` | `Lean-only` | Exact rational scalar representation matching `Q4.lean` (`onEvent = \mathbb E_Q[R_S \| E]`, `overall = \mathbb E_Q[R_S]`) |
| "$0 < r < \varepsilon < 1$" (Section 5, Theorem 6, line 175) | `(hr : 0 < r)` | `as printed` | Positivity of `r` |
| "$0 < r < \varepsilon < 1$" (Section 5, Theorem 6, line 175) | `(he : 0 < eps)` | `as printed` | Positivity of mixing weight `\varepsilon` |
| "$0 < r < \varepsilon < 1$" (Section 5, Theorem 6, line 175) | `(he1 : eps < 1)` | `as printed` | Upper bound `\varepsilon < 1` |
| "On $E$, ... $R_S \le 1/d + r^2$" (Section 5, Theorem 6, line 205) | `(hsmall : onEvent <= u + r * r)` | `as printed` | Conditional expectation bound on `E` |
| "On all paths $R_S \le 1$" (Section 5, Theorem 6, line 205) | `(hmax : overall <= 1)` | `as printed` | Unconditional expectation bound on the simplex |
| "$1/d + r^2 + \varepsilon(1 - 1/d) < h$" (Section 5, Theorem 6, line 176) | `(hbudget : u + r * r + eps * (1 - u) < h)` | `as printed` | Parameter slack budget from part 2 |
| "$(1 - \varepsilon)\mathbb E_Q[R_S \| E] + \varepsilon \mathbb E_Q[R_S] \le 1/d + r^2 + \varepsilon(1 - 1/d) < h$" (Section 5, Theorem 6, lines 217-219) | `And (m <= u + r * r + eps * (1 - u)) (m < h)` | `as printed` | Matches the printed mixture bound and strict cap `< h` |

## Q4-Thm6-Dichotomy: Conditional Cap-Horizon Dichotomy

- **Source:** `q4-observable-restrictions/q4-result.md`, Section 5, Theorem 6 (lines 111, 125-136, 225) and Section 6 (line 241)
- **Lean:** `RelativeArbitrage.Q4.cap_horizon_dichotomy` (`lean/RelativeArbitrage/Q4.lean`)
- **Mode:** `verify`

| Source | Lean | Status | Reason |
| :--- | :--- | :--- | :--- |
| -- | `{A : Type} [OfNat A 0] [LE A] [LT A] [Std.IsLinearOrder A] [Std.LawfulOrderLT A] [DecidableLT A]` | `Lean-only` | Abstract linear order typeclass packaging so the cutoff argument holds without assuming `M_d` is rational |
| "$M_d = \max_x v(x)$" (Section 5, line 111) | `(hM : 0 <= M)` | `as printed` | Nonnegativity of the unrestricted horizon `M_d` |
| "Adding a constraint cannot increase the unrestricted supremum $M_d$" (Section 5, Theorem 6, line 225) | `(upper : forall S b, 0 < S -> attain S b -> S <= M)` | `as printed` | Unrestricted horizon upper bound on feasible `S` |
| "is never attained" and "At $h = 1/d$ ..." (Section 5, Theorem 6, line 135) | `(strict : forall S b, 0 < S -> attain S b -> u < b)` | `as printed` | Every no-arbitrage witness at `S > 0` has expectation strictly above `u = 1/d` |
| "For each $0 < S < M_d$ the infimum of either expectation over markets without relative arbitrage is $1/d$" (Section 5, Theorem 6, line 135) | `(infimum : forall S, 0 < S -> S < M -> forall a, (forall b, attain S b -> a <= b) -> a <= u)` | `as printed` | Infimum of attainable expectations equals `u` for every `0 < S < M` |
| "$M_D(h) = M_R(h) = 0$ ($h = 1/d$), $M_d$ ($h > 1/d$); makes no assertion of attainment at $S = M_d$" (Section 5, Theorem 6, lines 128-135) | `IsCutoff (fun S => Exists fun b => And (attain S b) (b <= h)) (if u < h then M else 0)` | `as printed` | Conditional dichotomy giving cutoff `M` when `u < h` and `0` when `h <= u` |

## Q4-BK-Necessary: Bounded Pricing Kernel Necessary Horizon Bound

- **Source:** Bounded pricing kernels and sharp relative performance horizons, Section 1, p. 2
- **Lean:** `RelativeArbitrage.Q4.bounded_kernel_necessary_bound` (`lean/RelativeArbitrage/Q4.lean`)
- **Mode:** `verify`

| Source | Lean | Status | Reason |
| :--- | :--- | :--- | :--- |
| -- | `(K alpha S EQ EP h m : Rat)` | `Lean-only` | Exact rational scalar representation matching `Q4.lean` |
| "$K \ge 1$" (Section 1, p. 2) | `(hK : 1 <= K)` | `as printed` | Pricing kernel upper bound `K \ge 1` |
| "$\alpha S \le E_Q$" (Section 1, p. 2) | `(h1 : alpha * S <= EQ)` | `as printed` | Lower bound on `Q`-expectation from the clock |
| "$E_Q \le K E_P$" (Section 1, p. 2) | `(h2 : EQ <= K * EP)` | `as printed` | Bounded pricing kernel inequality `dQ/dP \le K` |
| "$E_P \le h - m$" (Section 1, p. 2) | `(h3 : EP <= h - m)` | `as printed` | Physical expectation cap above floor `m` |
| "$\alpha S \le K(h - m)$" (Section 1, p. 2) | `alpha * S <= K * (h - m)` | `as printed` | Matches the printed necessary horizon bound |

## Q4-BK-Mixture: Bounded Pricing Kernel Mixture Upper Bound

- **Source:** Bounded pricing kernels and sharp relative performance horizons, Section 1, p. 2
- **Lean:** `RelativeArbitrage.Q4.bounded_kernel_mixture_bound` (`lean/RelativeArbitrage/Q4.lean`)
- **Mode:** `verify`

| Source | Lean | Status | Reason |
| :--- | :--- | :--- | :--- |
| -- | `(K alpha S EQ EN r : Rat)` | `Lean-only` | Exact rational scalar representation matching `Q4.lean` |
| "$K \ge 1$" (Section 1, p. 2) | `(hK : 1 <= K)` | `as printed` | Pricing kernel upper bound `K \ge 1` ensuring `0 < 1/K \le 1` |
| "$E_Q \le \alpha S$" (Section 1, p. 2) | `(hQ : EQ <= alpha * S)` | `as printed` | Upper bound on `Q`-component expectation |
| "$E_N \le r^2$" (Section 1, p. 2) | `(hN : EN <= r * r)` | `as printed` | Upper bound on complementary mixture expectation |
| "$(1/K) E_Q + (1 - 1/K) E_N \le (\alpha S)/K + (1 - 1/K) r^2$" (Section 1, p. 2) | `(1 / K) * EQ + (1 - 1 / K) * EN <= (alpha * S) / K + (1 - 1 / K) * (r * r)` | `as printed` | Matches the printed mixture upper bound |

## Q4-BK-ESGain: Bounded Pricing Kernel Expected-Shortfall Gain Lower Bound

- **Source:** Bounded pricing kernels and sharp relative performance horizons, Section 5, p. 6
- **Lean:** `RelativeArbitrage.Q4.bounded_kernel_es_gain_lower` (`lean/RelativeArbitrage/Q4.lean`)
- **Mode:** `verify`

| Source | Lean | Status | Reason |
| :--- | :--- | :--- | :--- |
| -- | `(alpha S F0 EZD B : Rat)` | `Lean-only` | Exact rational scalar representation matching `Q4.lean` |
| "$0 \le F_0$" (Section 5, p. 6) | `(hF0 : 0 <= F0)` | `as printed` | Nonnegativity of initial term `F_0` |
| "$E[Z D] \le B$" (Section 5, p. 6) | `(hB : EZD <= B)` | `as printed` | Upper bound `B` on the weighted shortfall expectation |
| "$\alpha S - B \le \alpha S + F_0 - E[Z D]$" (Section 5, p. 6) | `alpha * S - B <= alpha * S + F0 - EZD` | `as printed` | Matches the printed expected-shortfall gain lower bound |

## Q4-BK-YoungStep: Bounded Pricing Kernel Young's Inequality Step

- **Source:** Bounded pricing kernels and sharp relative performance horizons, Section 4, p. 5
- **Lean:** `RelativeArbitrage.Q4.bounded_kernel_young_step` (`lean/RelativeArbitrage/Q4.lean`)
- **Mode:** `verify`

| Source | Lean | Status | Reason |
| :--- | :--- | :--- | :--- |
| -- | `(delta a : Rat)` | `Lean-only` | Exact rational scalar representation matching `Q4.lean`; the squared form holds unconditionally for all `delta a : Rat` without requiring `0 <= delta` |
| "$4\sqrt{3}\delta^{3/2}\|a\| \le 2\delta \|a\|^2 + 6\delta^2$" (Section 4, p. 5) | `48 * delta ^ 3 * a ^ 2 <= (2 * delta * a ^ 2 + 6 * delta ^ 2) ^ 2` | `as printed` | Exact squared rational form of the printed Young's inequality step |

## Q4-Peak-Schur: Peak Concentration Schur-Complement Equivalence

- **Source:** Expected peak concentration in the three-stock simplex (`Peak_Concentration.pdf`), Section 2, eqs. (1)-(2), p. 3
- **Lean:** `RelativeArbitrage.Q4.peak_schur_complement_iff` (`lean/RelativeArbitrage/Q4.lean`)
- **Mode:** `verify`

| Source | Lean | Status | Reason |
| :--- | :--- | :--- | :--- |
| -- | `(j jth p py : Rat)` | `Lean-only` | Exact rational scalar representation matching `Q4.lean` |
| "$D := j_\theta^2 - 2j > 0$" (Section 2, eqs. (1)-(2), p. 3) | `(hD : 0 < jth * jth - 2 * j)` | `as printed` | Positivity of the leading minor `D` |
| "$D(4(p_y + p^2) - 2j) - (2 j_\theta p)^2 > 0 \iff p_y > j/2 + (2j/D) p^2$" (Section 2, eqs. (1)-(2), p. 3) | `Iff (0 < D * (4 * (py + p * p) - 2 * j) - (2 * jth * p) * (2 * jth * p)) (j / 2 + (2 * j / D) * (p * p) < py)` | `as printed` | Matches the printed Schur-complement positivity equivalence |

# Assumption Records (Q1)

## Q1-SF-Value: Self-Financing Value Identity

- **Source:** `q1-trading-rule/q1-result.md`, Section 1 (line 7) and Section 3 (lines 43-58)
- **Lean:** `RelativeArbitrage.Q1.self_financing_value` (`lean/RelativeArbitrage/Q1.lean`)
- **Mode:** `verify`

| Source | Lean | Status | Reason |
| :--- | :--- | :--- | :--- |
| -- | `(V Î¼1 Î¼2 Î¼3 : Rat) (h v1 v2 v3 : Vec2)` | `Lean-only` | Exact rational scalar and 2D planar vector (`Vec2`) representation matching `Q1.lean`; formalizes the algebraic identity at a single point in time without continuous-time semimartingale structure |
| "$\Delta_3 = \{x \in [0, 1]^3 : x_1 + x_2 + x_3 = 1\}$" (Section 1, line 7) and "$\sum_i \mu_i v_i = X$" (Section 3, line 58) | `(hsum : Î¼1 + Î¼2 + Î¼3 = 1)` | `as printed` | Market weights sum to one on the simplex; nonnegativity is not needed for this algebraic identity |
| "the share holdings $\theta_i(t) = V_t + h_t \cdot (v_i - X_t)$ ($i = 1, 2, 3$) satisfy $\theta_t \cdot \mu_t = V_t$" (Section 3, lines 52-58) | `Î¸1 * Î¼1 + Î¸2 * Î¼2 + Î¸3 * Î¼3 = V` | `as printed` | Matches the printed value identity with `X = Î¼1 v1 + Î¼2 v2 + Î¼3 v3` and `Î¸_i = V + h Â· (v_i - X)` |

## Q1-SF-Increment: Self-Financing Increment Identity

- **Source:** `q1-trading-rule/q1-result.md`, Section 3 (lines 52-58)
- **Lean:** `RelativeArbitrage.Q1.self_financing_increment` (`lean/RelativeArbitrage/Q1.lean`)
- **Mode:** `verify`

| Source | Lean | Status | Reason |
| :--- | :--- | :--- | :--- |
| -- | `(V dÎ¼1 dÎ¼2 dÎ¼3 : Rat) (h X v1 v2 v3 : Vec2)` | `Lean-only` | Exact rational scalar and 2D planar vector (`Vec2`) representation matching `Q1.lean`; formalizes the algebraic linear-increment core without continuous-time stochastic differentials |
| "$\sum_i d\mu_i = 0$" (Section 3, line 58) | `(hdsum : dÎ¼1 + dÎ¼2 + dÎ¼3 = 0)` | `as printed` | Explicitly stated zero-sum increment condition for simplex weights |
| "the share holdings $\theta_i(t) = V_t + h_t \cdot (v_i - X_t)$ ($i = 1, 2, 3$) satisfy ... $\theta_t \cdot d\mu_t = h_t \cdot dX_t = dV_t$" (Section 3, lines 52-58) | `Î¸1 * dÎ¼1 + Î¸2 * dÎ¼2 + Î¸3 * dÎ¼3 = Vec2.dot h dX` | `as printed` | Matches the printed self-financing increment identity with `dX = dÎ¼1 v1 + dÎ¼2 v2 + dÎ¼3 v3` |

## Q1-P1-LongOnly: Long-Only Holdings from Spatial Concavity

- **Source:** `q1-trading-rule/q1-result.md`, Section 4, Theorem 1, Proof outline Step 2 (lines 75-92)
- **Lean:** `RelativeArbitrage.Q1.long_only_from_concavity` (`lean/RelativeArbitrage/Q1.lean`)
- **Mode:** `verify`

| Source | Lean | Status | Reason |
| :--- | :--- | :--- | :--- |
| -- | `(V F_X F_vi Î“ tilt : Rat)` | `Lean-only` | Exact rational scalar representation matching `Q1.lean`; abstracts the directional derivative term $D_x F(A_t, X_t) \cdot (v_i - X_t)$ as scalar `tilt` |
| "$V_t = F(A_t, X_t) + \Gamma_t$" (Section 4, Step 2, line 89) | `(hV : V = F_X + Î“)` | `as printed` | Printed wealth decomposition in Proof 1 Step 2 |
| "the compensator $d\Gamma_t = -F_a(A_t, X_t)\,dA_t - \frac{1}{2} D_x^2 F(A_t, X_t) : d[X]_t \ge 0$, $\Gamma_0 = 0$, is nondecreasing" (Section 4, Step 2, lines 83-89) | `(hÎ“ : 0 â‰¤ Î“)` | `as printed` | Nondecreasing compensator starting at zero satisfies $\Gamma_t \ge 0$ |
| "$F(a, x) = 1 - \exp(-\lambda(u(x) + ca)) \in (0, 1)$" and "$F(A_t, v_i) > 0$" (Section 4, Step 2, lines 75-89) | `(hFpos : 0 < F_vi)` | `as printed` | Explicitly stated strict positivity of $F$ at every vertex $v_i$ |
| "$F(a, \cdot)$ is strictly concave in $x$" and "Spatial concavity gives long-only holdings $\theta_i(t) \ge \Gamma_t + F(A_t, v_i) > 0$" (Section 4, Step 2, lines 83, 89) | `(hconc : F_vi â‰¤ F_X + tilt)` | `as printed` | First-order spatial concavity inequality $F(A_t, v_i) \le F(A_t, X_t) + D_x F(A_t, X_t) \cdot (v_i - X_t)$ |
| "long-only holdings $\theta_i(t) \ge \Gamma_t + F(A_t, v_i) > 0$" (Section 4, Step 2, line 89) | `0 < V + tilt` | `as printed` | Matches the printed strict positivity of holdings $\theta_i(t) = V_t + D_x F(A_t, X_t) \cdot (v_i - X_t) > 0$ |

## Q1-P1-GainBound: Guaranteed Terminal Gain Lower Bound (Proof 1)

- **Source:** `q1-trading-rule/q1-result.md`, Section 4, Theorem 1, Proof outline Steps 1-2 (lines 65-95)
- **Lean:** `RelativeArbitrage.Q1.guaranteed_gain_lower_bound` (`lean/RelativeArbitrage/Q1.lean`)
- **Mode:** `verify`

| Source | Lean | Status | Reason |
| :--- | :--- | :--- | :--- |
| -- | `(V0 VT F0 FT Î“T eM ecT : Rat)` | `Lean-only` | Exact rational scalar representation matching `Q1.lean`; abstracts $e^{-\lambda M}$ as `eM` and $e^{-\lambda cT}$ as `ecT` without transcendental `Real.exp` |
| "$\Gamma_0 = 0$", "$V_t = F(A_t, X_t) + \Gamma_t$", and "$V_0 = F(0, X_0)$" (Section 4, Step 2, lines 86, 89, 95) | `(hV0 : V0 = F0)` | `as printed` | Initial wealth equals $F(0, X_0)$ |
| "$V_t = F(A_t, X_t) + \Gamma_t$" (Section 4, Step 2, line 89) | `(hVT : VT = FT + Î“T)` | `as printed` | Terminal wealth decomposition in Step 2 |
| "the compensator $d\Gamma_t \ge 0$, $\Gamma_0 = 0$, is nondecreasing" (Section 4, Step 2, lines 83-89) | `(hÎ“ : 0 â‰¤ Î“T)` | `as printed` | Nonnegativity of $\Gamma_T$ |
| "$\max_K u = M$" and "$F(a, x) = 1 - \exp(-\lambda(u(x) + ca))$" (Section 4, Steps 1-2, lines 69, 77) | `(hF0 : F0 â‰¤ 1 - eM)` | `as printed` | At $a = 0$, $u(X_0) \le M$ gives $F(0, X_0) \le 1 - e^{-\lambda M}$ |
| "$0 < \min_K u$" and "Because $A_t \ge T$ for all $t \ge T$" (Section 4, Steps 1-2, lines 69, 89) | `(hFT : 1 - ecT â‰¤ FT)` | `as printed` | At $t \ge T$, $u(X_t) > 0$ and $A_t \ge T$ give $F(A_t, X_t) \ge 1 - e^{-\lambda cT}$ |
| "$M = r^2 T_{\ast} < cT$" and "$\lambda > 0$" (Section 4, Steps 1-2, lines 67, 71, 92) | `(hgap : ecT < eM)` | `as printed` | Monotonicity of $\exp(-\lambda \cdot)$ on $M < cT$ gives $e^{-\lambda cT} < e^{-\lambda M}$ |
| "$V_t - V_0 \ge F(A_t, X_t) - F(0, X_0) \ge e^{-\lambda M} - e^{-\lambda cT} > 0$" (Section 4, Step 2, line 92) | `eM - ecT â‰¤ VT - V0 âˆ§ 0 < VT - V0` | `as printed` | Matches both the deterministic lower bound and strict positivity printed in Step 2 |

## Q1-Vovk-Diff: Vovk Adjacent-Grid Difference Identity

- **Source:** `q1-trading-rule/q1-result.md`, Section 7 (line 191); `lean/RelativeArbitrage/Q1.lean` docstring citing Draft C, Section 9
- **Lean:** `RelativeArbitrage.Q1.vovk_diff_increment` (`lean/RelativeArbitrage/Q1.lean`)
- **Mode:** `verify`

| Source | Lean | Status | Reason |
| :--- | :--- | :--- | :--- |
| -- | `(am am1 X X' : Vec2)` | `Lean-only` | Exact rational 2D planar vector (`Vec2`) representation matching `Q1.lean`; formalizes the finite-step algebraic identity for adjacent grid anchors |
| "Vovk's discrete pathwise hedge (`vovk_diff_increment`, `vovk_square_telescope`, `vovk_hedge_payoff`)" (Section 7, line 191; Draft C, Section 9) | `(Vec2.normSq (Vec2.sub X' am1) - Vec2.normSq (Vec2.sub X' am)) - (Vec2.normSq (Vec2.sub X am1) - Vec2.normSq (Vec2.sub X am)) = Vec2.dot (Vec2.smul 2 (Vec2.sub am am1)) (Vec2.sub X' X)` | `as printed` | Unconditional algebraic identity $D(X') - D(X) = 2(a_m - a_{m1}) \cdot (X' - X)$ for $D(X) = \|X - a_{m1}\|^2 - \|X - a_m\|^2$; named in Section 7 of `q1-result.md` and sourced to Draft C Section 9 (explicit formula not printed verbatim in `q1-result.md` Section 4 Step 3) |

## Q1-Vovk-Telescope: Vovk Square-Identity Telescoping Formula

- **Source:** `q1-trading-rule/q1-result.md`, Section 7 (line 191); `lean/RelativeArbitrage/Q1.lean` docstring citing Draft C, Section 9
- **Lean:** `RelativeArbitrage.Q1.vovk_square_telescope` (`lean/RelativeArbitrage/Q1.lean`)
- **Mode:** `verify`

| Source | Lean | Status | Reason |
| :--- | :--- | :--- | :--- |
| -- | `(d0 : Rat) (ds : List Rat)` | `Lean-only` | Exact rational scalar and finite list representation matching `Q1.lean`; discrete-time counterpart of continuous-time quadratic-variation telescoping |
| "Vovk's discrete pathwise hedge (`vovk_diff_increment`, `vovk_square_telescope`, `vovk_hedge_payoff`)" (Section 7, line 191; Draft C, Section 9) | `vovkGain d0 ds = (lastVal d0 ds) * (lastVal d0 ds) - d0 * d0 - vovkQuadVar d0 ds` | `as printed` | Unconditional telescoping identity $2 \sum D_k \Delta D_k = D_N^2 - D_0^2 - \sum (\Delta D_k)^2$; named in Section 7 of `q1-result.md` and sourced to Draft C Section 9 (explicit formula not printed verbatim in `q1-result.md` Section 4 Step 3) |

## Q1-Vovk-Payoff: Vovk Square-Identity Hedge Payoff Guarantee

- **Source:** `q1-trading-rule/q1-result.md`, Section 7 (line 191); `lean/RelativeArbitrage/Q1.lean` docstring citing Draft C, Section 9
- **Lean:** `RelativeArbitrage.Q1.vovk_hedge_payoff` (`lean/RelativeArbitrage/Q1.lean`)
- **Mode:** `verify`

| Source | Lean | Status | Reason |
| :--- | :--- | :--- | :--- |
| -- | `(C : Rat) (ds : List Rat)` | `Lean-only` | Exact rational scalar and finite list representation matching `Q1.lean`; discrete pathwise hedge starting from `d0 = 0` |
| "Vovk's discrete pathwise hedge (`vovk_diff_increment`, `vovk_square_telescope`, `vovk_hedge_payoff`)" (Section 7, line 191; Draft C, Section 9) | `(hC : vovkQuadVar 0 ds â‰¤ C)` | `as printed` | Capital sufficiency condition $C \ge \sum (\Delta D_k)^2$ of the discrete Vovk square-identity hedge referenced in Section 7 and sourced to Draft C Section 9 (not printed verbatim in `q1-result.md` Section 4 Step 3) |
| "Vovk's discrete pathwise hedge (`vovk_diff_increment`, `vovk_square_telescope`, `vovk_hedge_payoff`)" (Section 7, line 191; Draft C, Section 9) | `dN * dN â‰¤ C + vovkGain 0 ds âˆ§ 0 â‰¤ C + vovkGain 0 ds` | `as printed` | Payoff lower bound $C + 2\sum D_k \Delta D_k \ge D_N^2 \ge 0$ for `dN := lastVal 0 ds` referenced in Section 7 and sourced to Draft C Section 9 |

## Q1-P2-MidpointConvex: Midpoint Convexity from Binary-Tree Exit Inequality

- **Source:** `q1-trading-rule/q1-result.md`, Section 4, Theorem 1, Proof 2, Steps 1-2 (lines 109-128)
- **Lean:** `RelativeArbitrage.Q1.exit_midpoint_convexity` (`lean/RelativeArbitrage/Q1.lean`)
- **Mode:** `verify`

| Source | Lean | Status | Reason |
| :--- | :--- | :--- | :--- |
| -- | `(pMid pPlus pMinus c : Rat)` | `Lean-only` | Exact rational scalar representation matching `Q1.lean`; abstracts $\cosh(\sqrt{2a}\,h)$ as scalar `c` without transcendental `Real.cosh` |
| "$p(x) = \inf \mathbb{E}_x[e^{-a\tau}]$" and "$\delta e^{-aS} \le p(x) \le 1$ ($x \in K'$)" with $\delta > 0$ (Section 4, Proof 2, Steps 1-2, lines 109, 113-117) | `(hp : 0 â‰¤ pMid)` | `as printed` | Nonnegativity of $p(x)$ implied by $\delta e^{-aS} \le p(x)$ |
| "Since $\cosh(\sqrt{2a}\,h) \ge 1 + a h^2$" with $a > 0$ (Section 4, Proof 2, Step 2, lines 113, 125) | `(hc : 1 â‰¤ c)` | `as printed` | Lower bound $\cosh(\sqrt{2a}\,h) \ge 1$ |
| "$p(x + he) + p(x - he) \ge 2\cosh(\sqrt{2a}\,h)\,p(x)$" (Section 4, Proof 2, Step 2, line 122) | `(htree : 2 * c * pMid â‰¤ pPlus + pMinus)` | `as printed` | Printed binary-tree concatenation inequality |
| "this simultaneously proves that $p$ is midpoint convex" (Section 4, Proof 2, Step 2, line 125) | `2 * pMid â‰¤ pPlus + pMinus` | `as printed` | Cleared-denominator form of midpoint convexity $p(x) \le (p(x + he) + p(x - he)) / 2$ |

## Q1-P2-SecondDiff: Centered Second-Difference Lower Bound

- **Source:** `q1-trading-rule/q1-result.md`, Section 4, Theorem 1, Proof 2, Step 2 (lines 122-128)
- **Lean:** `RelativeArbitrage.Q1.exit_second_diff_lower_bound` (`lean/RelativeArbitrage/Q1.lean`)
- **Mode:** `verify`

| Source | Lean | Status | Reason |
| :--- | :--- | :--- | :--- |
| -- | `(pMid pPlus pMinus a h : Rat)` | `Lean-only` | Exact rational scalar representation matching `Q1.lean`; clears the denominator $h^2$ so no $h \ne 0$ hypothesis is needed, and takes $\cosh(\sqrt{2a}\,h) \ge 1 + a h^2$ as substituted |
| "$p(x + he) + p(x - he) \ge 2\cosh(\sqrt{2a}\,h)\,p(x)$. Since $\cosh(\sqrt{2a}\,h) \ge 1 + a h^2$" (Section 4, Proof 2, Step 2, lines 122-125) | `(htree : 2 * (1 + a * (h * h)) * pMid â‰¤ pPlus + pMinus)` | `as printed` | Binary-tree inequality combined with the printed lower bound $\cosh(\sqrt{2a}\,h) \ge 1 + a h^2$ |
| "satisfies the centered second-difference bound $\frac{p(x + he) - 2p(x) + p(x - he)}{h^2} \ge 2a\,p(x)$" (Section 4, Proof 2, Step 2, lines 125-128) | `2 * a * (h * h) * pMid â‰¤ pPlus - 2 * pMid + pMinus` | `as printed` | Cleared-denominator form of the printed centered second-difference lower bound |

## Q1-P2-Compensator: Nonnegative Compensator for Exit-Tree Generator

- **Source:** `q1-trading-rule/q1-result.md`, Section 4, Theorem 1, Proof 2, Step 3 (lines 131-140)
- **Lean:** `RelativeArbitrage.Q1.exit_tree_compensator_nonneg` (`lean/RelativeArbitrage/Q1.lean`)
- **Mode:** `verify`

| Source | Lean | Status | Reason |
| :--- | :--- | :--- | :--- |
| -- | `(a eA pEps H : Rat)` | `Lean-only` | Exact rational scalar representation matching `Q1.lean`; abstracts $e^{-aA}$ as `eA` and the trace contraction $D^2 p_\varepsilon : C_t$ (with $C_t \succeq 0$, $\mathrm{tr} C_t = 1$) as scalar `H` |
| "$F(A, x) = 1 - \frac{1}{2} e^{-aA} p_\varepsilon(x)$" (Section 4, Proof 2, Step 3, line 135) | `(heA : 0 < eA)` | `as printed` | Strict positivity of the exponential factor $e^{-aA} > 0$ |
| "$D^2 p_\varepsilon \succeq 2a p_\varepsilon I$ on $K$" (Section 4, Proof 2, Step 3, line 131) | `(hHess : 2 * a * pEps â‰¤ H)` | `as printed` | Scalar contraction of the printed Hessian lower bound against any unit-trace positive semidefinite matrix |
| "gives $F_A I + \frac{1}{2} D_x^2 F = \frac{1}{4} e^{-aA}(2a p_\varepsilon I - D^2 p_\varepsilon) \preceq 0$ (nonnegative compensator $\Gamma$)" (Section 4, Proof 2, Step 3, line 138; with $d\Gamma_t = -F_a\,dA_t - \frac{1}{2} D_x^2 F : d[X]_t \ge 0$ in Step 2, line 86) | `0 â‰¤ -FA - (1 / 2 : Rat) * D2F` | `as printed` | Matches the printed nonnegativity of the compensator density with `FA = (1/2) a eA pEps` and `D2F = -(1/2) eA H` |

## Q1-P2-LongOnly: Long-Only Holdings for Exit-Tree Generator

- **Source:** `q1-trading-rule/q1-result.md`, Section 3 (line 55) and Section 4, Theorem 1, Proof 2, Steps 2-3 (lines 113, 125-140)
- **Lean:** `RelativeArbitrage.Q1.exit_tree_long_only` (`lean/RelativeArbitrage/Q1.lean`)
- **Mode:** `verify`

| Source | Lean | Status | Reason |
| :--- | :--- | :--- | :--- |
| -- | `(eA pX pVi dpTilt Î“ : Rat)` | `Lean-only` | Exact rational scalar representation matching `Q1.lean`; abstracts $e^{-aA}$ as `eA` and the directional derivative $Dp_\varepsilon(X) \cdot (v_i - X)$ as `dpTilt` |
| "$F(A, x) = 1 - \frac{1}{2} e^{-aA} p_\varepsilon(x)$" (Section 4, Proof 2, Step 3, line 135) | `(heA0 : 0 â‰¤ eA)` | `as printed` | Nonnegativity of $e^{-aA}$ |
| "$a > 0$" (Section 4, Proof 2, Step 2, line 113) and "$A_t = \sum_{i=1}^3 [\mu_i]_t \ge t$" (Section 1, line 11) | `(heA1 : eA â‰¤ 1)` | `as printed` | Since $a > 0$ and $A_t \ge 0$, $e^{-aA_t} \le 1$ |
| "preserving $\delta e^{-aS} \le p_\varepsilon \le 1$" (Section 4, Proof 2, Step 3, line 131) | `(hpVi : pVi â‰¤ 1)` | `as printed` | Upper bound $p_\varepsilon(v_i) \le 1$ on $K$ |
| "(nonnegative compensator $\Gamma$)" (Section 4, Proof 2, Step 3, line 138) | `(hÎ“ : 0 â‰¤ Î“)` | `as printed` | Nonnegativity of $\Gamma$ |
| "$p$ is midpoint convex (hence continuous and convex on the interior of $K'$)" and "$D^2 p_\varepsilon \succeq 2a p_\varepsilon I$ on $K$" (Section 4, Proof 2, Steps 2-3, lines 125, 131) | `(hconv : pX + dpTilt â‰¤ pVi)` | `as printed` | First-order convexity inequality $p_\varepsilon(X) + Dp_\varepsilon(X) \cdot (v_i - X) \le p_\varepsilon(v_i)$ |
| "long-only holdings $\theta_i \ge 1/2 > 0$" (Section 4, Proof 2, Step 3, line 138) | `(1 / 2 : Rat) â‰¤ F_X + Î“ + tilt` | `as printed` | Matches the printed lower bound $\theta_i \ge 1/2$ with `F_X = 1 - (1/2) eA pX` and `tilt = -(1/2) eA dpTilt` |

## Q1-P2-GainBound: Guaranteed Terminal Gain Lower Bound (Proof 2)

- **Source:** `q1-trading-rule/q1-result.md`, Section 4, Theorem 1, Proof 2, Step 3 (lines 131-144)
- **Lean:** `RelativeArbitrage.Q1.exit_tree_gain_lower_bound` (`lean/RelativeArbitrage/Q1.lean`)
- **Mode:** `verify`

| Source | Lean | Status | Reason |
| :--- | :--- | :--- | :--- |
| -- | `(p0 pT Î“T Î´eS eT : Rat)` | `Lean-only` | Exact rational scalar representation matching `Q1.lean`; abstracts $\delta e^{-aS}$ as `Î´eS` and $e^{-a A_T}$ (at most $e^{-aT}$ since $A_T \ge T$) as `eT` without transcendental `Real.exp` |
| "preserving $\delta e^{-aS} \le p_\varepsilon \le 1$" (Section 4, Proof 2, Step 3, line 131) | `(hp0 : Î´eS â‰¤ p0)` | `as printed` | Lower bound on $p_\varepsilon(X_0)$ |
| "preserving $\delta e^{-aS} \le p_\varepsilon \le 1$" (Section 4, Proof 2, Step 3, line 131) | `(hpT : pT â‰¤ 1)` | `as printed` | Upper bound on $p_\varepsilon(X_T)$ |
| "$F(A, x) = 1 - \frac{1}{2} e^{-aA} p_\varepsilon(x)$" (Section 4, Proof 2, Step 3, line 135) | `(heT : 0 â‰¤ eT)` | `as printed` | Nonnegativity of $e^{-aA_T}$ |
| "(nonnegative compensator $\Gamma$)" (Section 4, Proof 2, Step 3, line 138) | `(hÎ“ : 0 â‰¤ Î“T)` | `as printed` | Nonnegativity of $\Gamma_T$ |
| "Choosing $a > \log(1/\delta)/(T - S)$" (Section 4, Proof 2, Step 3, line 131) | `(hgap : eT < Î´eS)` | `as printed` | Equivalent to $e^{-aT} < \delta e^{-aS}$ (and hence $e^{-aA_T} \le e^{-aT} < \delta e^{-aS}$) |
| "and guaranteed terminal gain $V_T - V_0 \ge \frac{1}{2}(\delta e^{-aS} - e^{-aT}) > 0$" (Section 4, Proof 2, Step 3, lines 138-141) | `(Î´eS - eT) / 2 â‰¤ VT - V0 âˆ§ 0 < VT - V0` | `as printed` | Matches both the deterministic gain lower bound and strict positivity with `V0 = 1 - (1/2) p0` and `VT = 1 - (1/2) eT pT + Î“T` |

## Q1-Thm2-QuadGain: Static Quadratic Portfolio Gain at a Vertex

- **Source:** `q1-trading-rule/q1-result.md`, Section 3 (line 49) and Section 5, Theorem 2, Proof sketch items 1 and 4 (lines 161, 165)
- **Lean:** `RelativeArbitrage.Q1.quadratic_gain_at_vertex` (`lean/RelativeArbitrage/Q1.lean`)
- **Mode:** `verify`

| Source | Lean | Status | Reason |
| :--- | :--- | :--- | :--- |
| -- | `(k T : Rat)` | `Lean-only` | Exact rational scalar representation matching `Q1.lean`; formalizes the algebraic gain formula for the static quadratic generator $k Q(x) = k(R^2 - \|x\|^2)$ without stochastic integration |
| "squared circumradius $R^2 = \|v_i\|^2 = 2/3$. The quadratic function becomes $Q(x) = R^2 - \|x\|^2$" (Section 3, line 49), "Start at $X_0 = 0$" (Section 5, item 1, line 161), and "linear transfer to a vertex $v_1$ at $T$ ... On this market, the additive gain of $-2kX$ is $k(T - R^2)$" (Section 5, item 4, line 165) | `k * (QT - Q0 + T) = k * (T - 2 / 3)` | `as printed` | Matches the printed terminal gain formula $k(Q(X_T) - Q(X_0) + A_T) = k(T - 2/3)$ with `R2 = 2/3`, `Q0 = R2 - 0`, and `QT = R2 - R2` |

## Q1-Thm2-QuadTie: Static Quadratic Portfolio Tie at T = 2/3

- **Source:** `q1-trading-rule/q1-result.md`, Section 5, Theorem 2, Proof sketch item 4 (line 165)
- **Lean:** `RelativeArbitrage.Q1.quadratic_tie_at_two_thirds` (`lean/RelativeArbitrage/Q1.lean`)
- **Mode:** `verify`

| Source | Lean | Status | Reason |
| :--- | :--- | :--- | :--- |
| -- | `(k : Rat)` | `Lean-only` | Exact rational scalar representation matching `Q1.lean`; evaluates the vertex gain formula at $T = 2/3$ |
| "**Tie market at $T = 2/3$.** ... On this market, the additive gain of $-2kX$ is $k(T - R^2) = 0$" (Section 5, item 4, line 165) | `k * ((R2 - R2) - (R2 - 0) + (2 / 3)) = 0` | `as printed` | Matches the printed zero terminal gain at $T = R^2 = 2/3$ |

## Q1-Thm2-QuadLoss: Static Quadratic Portfolio Strict Loss Below T = 2/3

- **Source:** `q1-trading-rule/q1-result.md`, Section 5, Theorem 2 (lines 149-155) and Proof sketch item 4 (line 165)
- **Lean:** `RelativeArbitrage.Q1.quadratic_loss_below_two_thirds` (`lean/RelativeArbitrage/Q1.lean`)
- **Mode:** `verify`

| Source | Lean | Status | Reason |
| :--- | :--- | :--- | :--- |
| -- | `(k T : Rat)` | `Lean-only` | Exact rational scalar representation matching `Q1.lean` |
| "$k \ge 0$, $k(R^2 - T) = 0$" (Section 5, Theorem 2, line 153) | `(hk : 0 < k)` | `as printed` | Positive quadratic-generator weight $k > 0$ ruled out when $T < 2/3$ |
| "Fix $0 < T \le R^2 = 2/3$" and "$k(R^2 - T) = 0$" (Section 5, Theorem 2, lines 149, 153) | `(hT : T < 2 / 3)` | `as printed` | Strict sub-threshold horizon $T < R^2 = 2/3$ |
| "satisfies $\int_0^T h(t, X_t) \cdot dX_t \ge 0$ almost surely ... $k(R^2 - T) = 0$" (Section 5, Theorem 2, lines 149-153) and "On this market, the additive gain of $-2kX$ is $k(T - R^2)$" (Section 5, item 4, line 165) | `k * ((R2 - R2) - (R2 - 0) + T) < 0` | `as printed` | Shows that any $k > 0$ incurs strictly negative terminal gain $k(T - 2/3) < 0$ on the vertex market for $T < 2/3$ |

## Q2-Elem-Hessian: Elementary Bound Tangent Hessian Strict Inequality

- **Source:** `q2-simplex-dimensions/q2-result.md`, Section 3, Theorem 1, Proof (lines 53-70)
- **Lean:** `RelativeArbitrage.Q2.elem_bound_hessian_strict` (`lean/RelativeArbitrage/Q2.lean`)
- **Mode:** `verify`

| Source | Lean | Status | Reason |
| :--- | :--- | :--- | :--- |
| -- | `let a : Rat := 203 / 200; let sumBound : Rat := (203 / 179 : Rat) ^ 2 * (4 / 5 : Rat) ^ 8 * (1 / 5 : Rat) ^ 2 + (1 / 1024 : Rat)` | `Lean-only` | Exact rational arithmetic representation (`Rat`) with `2^{-10} = 1/1024` and `0.00961 = 961/100000`; formalizes the numerical inequalities for `sumBound` and `-2 * a + (132 / 50) * sumBound < -2`, while the calculus derivations (`b_i` bounds, orthogonality bound on `\|q_1\|`, and maximization of `t^8 (1 - t)^2` at `t = 4/5`) remain outside Lean |
| "Set $a = 203/200$", "$\left(\frac{203}{179}\right)^2 \left(\frac{4}{5}\right)^8 \left(\frac{1}{5}\right)^2 + 2^{-10} < 0.00961$", and "$D^2 W(x)[q, q] = -2a + \frac{132}{50} \sum_{i=1}^d x_i^{10} q_i^2 \le -\frac{406}{200} + \frac{132}{50}(0.00961) < -2$" (Section 3, Theorem 1, Proof, lines 53-70) | `sumBound < 961 / 100000 âˆ§ -2 * a + (132 / 50 : Rat) * sumBound < -2` | `as printed` | Matches the printed upper bound `< 0.00961` on the sum bound and the strict tangent Hessian inequality `< -2` (evaluated directly at `sumBound` rather than via the rounded intermediate `0.00961`) |

## Q2-Elem-BetterQuad: Elementary Bound Strictly Beats Quadratic Bound

- **Source:** `q2-simplex-dimensions/q2-result.md`, Section 3, Theorem 1 (lines 36-42)
- **Lean:** `RelativeArbitrage.Q2.elem_bound_strictly_better_than_quad` (`lean/RelativeArbitrage/Q2.lean`)
- **Mode:** `verify`

| Source | Lean | Status | Reason |
| :--- | :--- | :--- | :--- |
| -- | `(u v : Rat)` | `Lean-only` | Exact rational scalar representation matching `Q2.lean`; `u` stands for `1 - 1/d` and `v` stands for `1 - d^{-11}`, abstracting `d >= 4` to its implied rational bounds on `u` and `v` |
| "For every $d \ge 4$" and "$1 - \frac{1}{d}$" (Section 3, Theorem 1, lines 36-42) | `(hu : u â‰¤ 1)` | `as printed` | Implied by `u = 1 - 1/d` for `d >= 4` |
| "For every $d \ge 4$" and "$1 - d^{-11}$" (Section 3, Theorem 1, lines 36-42) | `(hv : 1 - (1 / 4 : Rat) ^ 11 â‰¤ v)` | `as printed` | Implied by `v = 1 - d^{-11}` and `d >= 4`, which gives `d^{-11} <= 4^{-11}` |
| "$\frac{203}{200}\left(1 - \frac{1}{d}\right) - \frac{1}{50}\left(1 - d^{-11}\right) < 1 - \frac{1}{d}$" (Section 3, Theorem 1, line 40) | `(203 / 200 : Rat) * u - (1 / 50 : Rat) * v < u` | `as printed` | Matches the strict improvement over the quadratic bound printed in Theorem 1 |

## Q2-Elem-D4Enclosure: Elementary Upper Enclosure at Dimension Four

- **Source:** `q2-simplex-dimensions/q2-result.md`, Section 3, Theorem 1 (lines 38-44)
- **Lean:** `RelativeArbitrage.Q2.elem_bound_d4_enclosure` (`lean/RelativeArbitrage/Q2.lean`)
- **Mode:** `verify`

| Source | Lean | Status | Reason |
| :--- | :--- | :--- | :--- |
| -- | `Rat` arithmetic with `d = 4` | `Lean-only` | Exact rational arithmetic representation instantiating `1 - 1/4 = 3/4`, `4^{-11} = (1/4)^11`, and `0.7412501 = 7412501/10000000`; formalizes only the upper enclosure of `W(u_4)`, while the lower bound `0.2756644 <= M_3 <= M_4` is outside this declaration |
| "$\frac{203}{200}\left(1 - \frac{1}{d}\right) - \frac{1}{50}\left(1 - d^{-11}\right)$" and "For $d = 4$, this gives $M_4 \in [0.2756644, 0.7412501]$" (Section 3, Theorem 1, lines 40-44) | `(203 / 200 : Rat) * (3 / 4 : Rat) - (1 / 50 : Rat) * (1 - (1 / 4 : Rat) ^ 11) < (7412501 / 10000000 : Rat)` | `as printed` | Matches the printed upper endpoint `0.7412501` of the `d = 4` elementary bound in Theorem 1 |

## Q2-Simplex-Numerator: Exact Simplex Numerator Identity

- **Source:** `q2-simplex-dimensions/q2-result.md`, Section 2 (lines 24-27) and Section 4, Theorem 2 (lines 75-87)
- **Lean:** `RelativeArbitrage.Q2.simplex_numerator_identity` (`lean/RelativeArbitrage/Q2.lean`)
- **Mode:** `verify`

| Source | Lean | Status | Reason |
| :--- | :--- | :--- | :--- |
| -- | `(d : Rat)` | `Lean-only` | Exact rational scalar representation for the dimension `d`; formalizes the squared identity `(R^2 sin \alpha)^2 = R^4 (1 - cos^2 \alpha) = 1 - 2/d` over `Rat` to avoid real square roots and trigonometric functions |
| "For every $d \ge 3$" (Section 4, Theorem 2, line 83; Section 2, line 25) | `(hd0 : d â‰  0)` | `as printed` | Implied by `d >= 3` in Theorem 2 |
| "For every $d \ge 3$" (Section 4, Theorem 2, line 83; Section 2, line 25) | `(hd1 : d - 1 â‰  0)` | `as printed` | Implied by `d >= 3` in Theorem 2 |
| "$B_d := R^2 \frac{\sin \alpha}{\alpha} = \frac{\sqrt{1 - 2/d}}{\arccos(-1/(d-1))}$", "$R^2 = 1 - 1/d$", and "$\alpha = \arccos(-1/(d-1))$" (Section 2, lines 25-27; Section 4, lines 76, 86) | `let R2 : Rat := 1 - 1 / d; let cosA : Rat := -(1 / (d - 1)); R2 * R2 * (1 - cosA * cosA) = 1 - 2 / d` | `as printed` | Matches the squared numerator identity `(R^2 \sin\alpha)^2 = 1 - 2/d` with `R^2 = 1 - 1/d` and `\cos\alpha = -1/(d-1)` in Theorem 2 |

## Q2-SharedRay-Balance: Shared-Ray Incoming Tangent Balance

- **Source:** `q2-simplex-dimensions/q2-result.md`, Section 4 (line 76) and Step 4, Route A (lines 197-199)
- **Lean:** `RelativeArbitrage.Q2.shared_ray_tangent_balance` (`lean/RelativeArbitrage/Q2.lean`)
- **Mode:** `verify`

| Source | Lean | Status | Reason |
| :--- | :--- | :--- | :--- |
| -- | `(ai sumOther dm1 cosA : Rat)` | `Lean-only` | Exact rational scalar coordinate representation matching `Q2.lean`; encodes a single coordinate (or linear functional `D\phi \cdot`) of the numerator `\sum_{j \ne i} (a_j - \cos\alpha \, a_i)`, omitting the common nonzero factor `1/\sin\alpha` |
| "vertices $v_i = e_i - u_d$, radius $R = \|v_i\| = \sqrt{1 - 1/d}$, unit vertex rays $a_i = v_i / R$" (Section 4, line 76) | `(hsum : sumOther = -ai)` | `as printed` | Centered simplex unit rays satisfy `\sum_{j=1}^d a_j = 0`, so `\sum_{j \ne i} a_j = -a_i` |
| "mutual angle $\alpha = 2b = \arccos(-1/(d-1))$" (Section 4, line 76) | `(hcos : dm1 * cosA = -1)` | `as printed` | Follows directly from `\cos\alpha = -1/(d - 1)`, with `dm1` representing `d - 1` |
| "the $d - 1$ incoming tangent directions $q_{ij} = (a_j - \cos\alpha\,a_i)/\sin\alpha$ satisfy $\sum_{j \ne i} q_{ij} = 0$" (Section 4, Step 4, Route A, line 198) | `sumOther - dm1 * cosA * ai = 0` | `as printed` | Matches the numerator identity behind `\sum_{j \ne i} q_{ij} = 0` printed in Step 4, Route A |

## Q2-NonnegSum-Zero: Nonnegative List Summing to Zero Is Identically Zero

- **Source:** `q2-simplex-dimensions/q2-result.md`, Section 4, Step 4, Route A (lines 197-199)
- **Lean:** `RelativeArbitrage.Q2.nonneg_sum_zero_all_zero` (`lean/RelativeArbitrage/Q2.lean`)
- **Mode:** `verify`

| Source | Lean | Status | Reason |
| :--- | :--- | :--- | :--- |
| -- | `(xs : List Rat)` | `Lean-only` | Exact rational finite list representation matching `Q2.lean`, encoding the finite family `{D\phi \cdot q_{ij}}_{j \ne i}` via `listSum` |
| "forcing $D\phi \cdot q_{ij} = 0$ ... for any upper test $\phi$" (Section 4, Step 4, Route A, line 198) | `(âˆ€ x âˆˆ xs, 0 â‰¤ x)` | `as printed` | Invoked by the upper-test contact condition along each incoming arc at a shared ray, which gives `D\phi \cdot q_{ij} >= 0` for each `j \ne i` |
| "satisfy $\sum_{j \ne i} q_{ij} = 0$" (Section 4, Step 4, Route A, line 198) | `listSum xs = 0` | `as printed` | Follows by linearity of `D\phi` from `\sum_{j \ne i} q_{ij} = 0` |
| "forcing $D\phi \cdot q_{ij} = 0$" (Section 4, Step 4, Route A, line 198) | `âˆ€ x âˆˆ xs, x = 0` | `as printed` | Matches the conclusion that every incoming directional derivative `D\phi \cdot q_{ij}` vanishes |

## Q2-Tso-Curvature: Algebraic Step in Tso's Curvature Bound

- **Source:** `q2-simplex-dimensions/q2-result.md`, Section 4, Theorem 2, Step 1 (lines 106-119)
- **Lean:** `RelativeArbitrage.Q2.curvature_tso_bound` (`lean/RelativeArbitrage/Q2.lean`)
- **Mode:** `verify`

| Source | Lean | Status | Reason |
| :--- | :--- | :--- | :--- |
| -- | `(Q k h a kpp : Rat)` | `Lean-only` | Exact rational scalar representation matching `Q2.lean`; formalizes the algebraic step at a spatial maximum of `Q = k/(h-a)`, taking the PDE identity `Q_t = (1/2) k Q (k'' + k) + (1/2) Q^2` and the spatial maximum inequality `k'' <= Q(1/k - h)` as algebraic inputs |
| "$h(\theta, t) \ge 2a$", "$2a = (\cos b)\sqrt{S_\varepsilon - \tau} > 0$", "$Q = k / (h - a)$", and "$\min k(\cdot, t) \ge \min k(\cdot, 0) > 0$" (Section 4, Step 1, lines 117-119) | `(hQ : 0 â‰¤ Q)` | `as printed` | Since `k > 0` and `h - a >= a > 0`, `Q = k / (h - a) > 0 >= 0` |
| "$\min k(\cdot, t) \ge \min k(\cdot, 0) > 0$" (Section 4, Step 1, line 118) | `(hk : 0 < k)` | `as printed` | Explicitly stated strict positivity of curvature `k` |
| "$Q = k / (h - a)$" (Section 4, Step 1, line 118) | `(hdef : k = Q * (h - a))` | `as printed` | Rearranged definition of `Q = k / (h - a)` (valid since `h - a > 0`) |
| "At any spatial maximum of $Q = k / (h - a)$" and "$\rho = h + h'',\; k = 1/\rho$" (Section 4, Step 1, lines 107, 118) | `(hmax : kpp â‰¤ Q * (1 / k - h))` | `as printed` | Second-derivative spatial maximum condition `Q' = 0`, `Q'' <= 0` for `k = Q(h - a)` with `h - a > 0` and `h'' = 1/k - h` |
| "Tso's trick gives $Q_t \le Q^2(1 - ak/2)$" with "$h_t = -k/2,\; k_t = \frac{1}{2} k^2(k'' + k)$" (Section 4, Step 1, lines 107, 118) | `(1 / 2 : Rat) * k * Q * (kpp + k) + (1 / 2 : Rat) * Q * Q â‰¤ Q * Q * (1 - a * k / 2)` | `as printed` | Matches the printed inequality `Q_t <= Q^2 (1 - a k / 2)` after substituting `Q_t = (1/2) k Q (k'' + k) + (1/2) Q^2` |

## Q2-Super-Tangent: Supersolution Tangent Hessian Cancellation

- **Source:** `q2-simplex-dimensions/q2-result.md`, Section 4, Theorem 2, Step 3 (lines 191-193; `P > 0` from Step 1 lines 96, 104 and Step 2 line 151)
- **Lean:** `RelativeArbitrage.Q2.supersolution_tangent_hessian` (`lean/RelativeArbitrage/Q2.lean`)
- **Mode:** `verify`

| Source | Lean | Status | Reason |
| :--- | :--- | :--- | :--- |
| -- | `(P H q : Rat)` | `Lean-only` | Exact rational scalar representation matching `Q2.lean`, with `q` denoting `D^2\phi[e, e]` |
| "positive nondecreasing density $\rho_\varepsilon^0$", "$P(n, t) = \rho(\psi(n), t)$", and "$P = P(n, t_{\ast}) > 0$" (Section 4, Step 1 lines 96, 104; Step 2 lines 123, 151) | `(hP : 0 < P)` | `as printed` | Positivity of the curvature radius `P = \rho(\psi(n), t) > 0` |
| "gives $P - H/2 \le \frac{1}{2}(P - H) - \frac{1}{4} P D^2\phi[e, e]$" (Section 4, Step 3, line 192) | `(hineq : P - H / 2 â‰¤ (P - H) / 2 - (1 / 4 : Rat) * P * q)` | `as printed` | Explicitly printed second-order inequality in Step 3 |
| "hence $D^2\phi[e, e] \le -2$ for every $e \perp n$" (Section 4, Step 3, line 192) | `q â‰¤ -2` | `as printed` | Matches the printed tangent Hessian bound in Step 3 |

## Q2-Super-Center: Supersolution Center Hessian Bound

- **Source:** `q2-simplex-dimensions/q2-result.md`, Section 4, Theorem 2, Step 3 (lines 193-194)
- **Lean:** `RelativeArbitrage.Q2.supersolution_center_hessian` (`lean/RelativeArbitrage/Q2.lean`)
- **Mode:** `verify`

| Source | Lean | Status | Reason |
| :--- | :--- | :--- | :--- |
| -- | `(S q r : Rat)` | `Lean-only` | Exact rational scalar representation matching `Q2.lean`, with `S = S_\varepsilon` and `q = D^2\phi(0)[e, e]`; formalizes the leading second-order Taylor inequality without the `o(r^2)` remainder |
| "$W_\varepsilon(re) \le S_\varepsilon - r^2$" (Section 4, Step 3, line 194) | `(hr : r â‰  0)` | `as printed` | Nonzero displacement `r` along the unit vector `e` outside all open caps |
| "where $W_\varepsilon(re) \le S_\varepsilon - r^2$" for a lower test $\phi$ touching $W_\varepsilon$ at $x = 0$ (Section 4, Step 3, lines 191-194) | `(hineq : S + (1 / 2 : Rat) * q * (r * r) â‰¤ S - r * r)` | `as printed` | Leading second-order Taylor inequality from `\phi(re) <= W_\varepsilon(re) <= S_\varepsilon - r^2` at `x = 0` |
| "forces $\lambda_2(D^2\phi(0)) \le -2$" (Section 4, Step 3, line 194) | `q â‰¤ -2` | `as printed` | Matches the directional bound `D^2\phi(0)[e, e] <= -2` on every two-plane that forces `\lambda_2(D^2\phi(0)) <= -2` |

# Assumption Records (Q3)

## Q3-Sec6-SplitCancel: Splitting-Game `G_n` Cancellation

- **Source:** `q3-entropy-horizons/q3-result.md`, Section 3, Proof outline, item 3 (line 56) and Section 5, item 1 (line 100)
- **Lean:** `RelativeArbitrage.Q3.splitting_game_cancellation` (`lean/RelativeArbitrage/Q3.lean`)
- **Mode:** `verify`

| Source | Lean | Status | Reason |
| :--- | :--- | :--- | :--- |
| -- | `(UnX UnP GnX GnP GnM psiX psiP psiM hn err : Rat)` | `Lean-only` | Exact rational scalar representation matching `Q3.lean`; formalizes the algebraic cancellation step with an explicit scalar `err` without the `U_n` convergence or the asymptotic `o(\|z_n\|^2)` bound on `err` |
| "choose $z$ with $x \pm z \in \Delta_d$ and $G(x) - \frac{1}{2}(G(x+z) + G(x-z)) = h$" (Section 3, item 3) | `(hstep : hn = GnX - (GnP + GnM) / 2)` | `as printed` | Splitting-game step-size equation applied to `G_n`, `x_n`, `z_n`, `h_n` |
| "picking an equal-value split $(G_n + \psi)(x_n + z_n) = (G_n + \psi)(x_n - z_n)$" (Section 3, item 3) | `(heq : GnP + psiP = GnM + psiM)` | `as printed` | Explicitly stated equal-value split condition |
| "Let $U_h^G(x)$ be $h$ times the maximum depth of a complete binary tree of legal moves" (Section 3, item 3) | `(hgame : hn + UnP â‰¤ UnX)` | `as printed` | Dynamic-programming inequality for the binary splitting game value along the opponent's chosen branch |
| "For the lower limit $w(x) = \liminf U_n(y)$ ... At an interior lower contact $\phi$ of $w$, setting $\psi = \phi - G$" (Section 3, item 3) | `(hmin : UnX - (GnX + psiX) - err â‰¤ UnP - (GnP + psiP))` | `as printed` | Approximate minimality of `U_n - (G_n + \psi)` at the lower contact point `x_n` up to error `err` |
| "cancels $G_n$ identically and gives $\psi(x_n) \ge \frac{1}{2}(\psi(x_n + z_n) + \psi(x_n - z_n)) - o(\|z_n\|^2)$" (Section 3, item 3) | `(psiP + psiM) / 2 - err â‰¤ psiX` | `as printed` | Matches the printed post-cancellation inequality for `\psi` with `err` representing `o(\|z_n\|^2)` |

## Q3-Sec8-FRCorrection: Fisher-Rao Levi-Civita Correction Sum Zero

- **Source:** `q3-entropy-horizons/q3-result.md`, Section 1 (line 7), Section 3, Proof outline, item 5 (lines 58-64), and Section 5, item 2 (line 101)
- **Lean:** `RelativeArbitrage.Q3.fisher_rao_correction_sum_zero` (`lean/RelativeArbitrage/Q3.lean`)
- **Mode:** `verify`

| Source | Lean | Status | Reason |
| :--- | :--- | :--- | :--- |
| -- | `(x1 x2 x3 q1 q2 q3 : Rat)` | `Lean-only` | Exact rational scalar representation matching `Q3.lean`; specializes the general-`d` identity in Section 3, item 5 to `d = 3` (`\Delta_3`), matching Section 5, item 2 |
| "$\Delta_d = \{x \ge 0 : \sum_{i=1}^d x_i = 1\}$" (Section 1) and "on $\Delta_3$" (Section 5, item 2) | `(hsum : x1 + x2 + x3 = 1)` | `as printed` | Simplex weights on `\Delta_3` sum to one |
| "$g_x[q, q] = \sum_{i \in I} q_i^2 / x_i$" and "$I = \{i : x_i > 0\}$" (Section 2, item 1; Section 3) | `(_hx1 : x1 â‰  0) (_hx2 : x2 â‰  0) (_hx3 : x3 â‰  0)` | `as printed` | Nonzero interior coordinates on `\Delta_3` ensuring `q_i^2 / x_i` is well-defined |
| "$\frac{q_i^2}{x_i} - x_i g_x[q, q]$" and "The correction terms sum to zero" (Section 3, item 5; Section 5, item 2) | `let g : Rat := q1 * q1 / x1 + q2 * q2 / x2 + q3 * q3 / x3; (q1 * q1 / x1 - x1 * g) + (q2 * q2 / x2 - x2 * g) + (q3 * q3 / x3 - x3 * g) = 0` | `as printed` | Matches the printed zero-sum identity for the Levi-Civita correction coefficients on `\Delta_3` |

## Q3-Sec10-TangentSum: Level-Set Tangent Sum Zero

- **Source:** `q3-entropy-horizons/q3-result.md`, Section 4, Stronger three-asset lower bound (line 85) and Section 5, item 3 (line 102)
- **Lean:** `RelativeArbitrage.Q3.section10_tangent_sum_zero` (`lean/RelativeArbitrage/Q3.lean`)
- **Mode:** `verify`

| Source | Lean | Status | Reason |
| :--- | :--- | :--- | :--- |
| -- | `(x y z : Rat)` | `Lean-only` | Exact rational scalar representation matching `Q3.lean`; holds identically over all `x y z : Rat` without requiring simplex constraints |
| "$e = xy + yz + zx$, $p = xyz$, $L = 1 + 12e$ ... The tangent vector $q_x = x(y - z)(L + 12yz)$ (cyclically) satisfies $\sum q_i = DF \cdot q = 0$" (Section 4) | `qx + qy + qz = 0` | `as printed` | Matches the printed `\sum q_i = 0` identity with `e`, `L`, `qx`, `qy`, `qz` defined as printed |

## Q3-Sec10-TangentOrth: Level-Set Tangent Orthogonal to Gradient

- **Source:** `q3-entropy-horizons/q3-result.md`, Section 4, Stronger three-asset lower bound (line 85) and Section 5, item 3 (line 102)
- **Lean:** `RelativeArbitrage.Q3.section10_tangent_orthogonal_grad` (`lean/RelativeArbitrage/Q3.lean`)
- **Mode:** `verify`

| Source | Lean | Status | Reason |
| :--- | :--- | :--- | :--- |
| -- | `(x y z : Rat)` | `Lean-only` | Exact rational scalar representation matching `Q3.lean`; uses explicit algebraic partial derivatives `Fx, Fy, Fz` of `F = xyz(1 + 12(xy + yz + zx))` without real differentiation |
| "$F = pL$. The tangent vector $q_x = x(y - z)(L + 12yz)$ (cyclically) satisfies $\sum q_i = DF \cdot q = 0$" (Section 4) | `Fx * qx + Fy * qy + Fz * qz = 0` | `as printed` | Matches the printed `DF \cdot q = 0` orthogonality identity |

## Q3-Sec10-DIdentity: Fisher-Rao Norm Polynomial Identity for `D`

- **Source:** `q3-entropy-horizons/q3-result.md`, Section 1 (line 7), Section 4, Stronger three-asset lower bound (line 85), and Section 5, item 3 (line 102)
- **Lean:** `RelativeArbitrage.Q3.section10_D_identity` (`lean/RelativeArbitrage/Q3.lean`)
- **Mode:** `verify`

| Source | Lean | Status | Reason |
| :--- | :--- | :--- | :--- |
| -- | `(x y z : Rat)` | `Lean-only` | Exact rational scalar representation matching `Q3.lean`; writes `q_x^2 / x = x * rx^2` (since `q_x = x * rx`) to avoid division and supplies the explicit 7-term polynomial `D_poly e p` summarized in Section 4 |
| "$\Delta_d = \{x \ge 0 : \sum_{i=1}^d x_i = 1\}$" (Section 1) and "Write $(x, y, z)$ for the weights" (Section 4) | `(hsum : z = 1 - x - y)` | `as printed` | Algebraic equivalent of the simplex sum condition `x + y + z = 1` |
| "Setting $D = g_x[q, q]$ ... both $D$ and $N$ are explicit polynomials in $(e, p)$" (Section 4) | `x * rx * rx + y * ry * ry + z * rz * rz = D_poly e p` | `as printed` | Matches the printed polynomial identity for `D = g_x[q, q]` in `(e, p)` (explicit coefficients of `D_poly` are from the underlying Section 10 calculation summarized in Section 4) |

## Q3-Sec10-BranchRatio: Maximizing-Branch Ratio Identity

- **Source:** `q3-entropy-horizons/q3-result.md`, Section 4, Stronger three-asset lower bound (lines 85-90) and Section 5, item 3 (line 102)
- **Lean:** `RelativeArbitrage.Q3.section10_branch_ratio_identity` (`lean/RelativeArbitrage/Q3.lean`)
- **Mode:** `verify`

| Source | Lean | Status | Reason |
| :--- | :--- | :--- | :--- |
| -- | `(t : Rat)` | `Lean-only` | Exact rational scalar representation matching `Q3.lean`; formalizes the cleared-denominator polynomial identity over all `t : Rat` without requiring `t \in (0, 1/3)` or `t * L * D â‰  0`; scope boundary: `N_poly e p` is defined directly in `Q3.lean` rather than derived in Lean from `-D^2 F[q, q] / p` |
| "the ratio $-D^2 F[q, q]/g_x[q, q] = FN/(LD)$ ... along the smaller-root equal-weight branch $e = 2t - 3t^2$, $p = t^2(1 - 2t)$" (Section 4; Section 5, item 3) | `t * L * N_poly e p = L * D_poly e p * (1 + 24 * t - 24 * t * t)` | `as printed` | Cleared-denominator form of `N / (L D) = (1 + 24t - 24t^2) / (t L)` on the printed branch `e = 2t - 3t^2`, `p = t^2(1 - 2t)`, `L = 1 + 12e` |

## Q3-Sec10-Integrand: Maximizing-Branch Rational Integrand Identity

- **Source:** `q3-entropy-horizons/q3-result.md`, Section 4, Stronger three-asset lower bound (lines 85-90) and Section 5, item 3 (line 102)
- **Lean:** `RelativeArbitrage.Q3.section10_integrand_identity` (`lean/RelativeArbitrage/Q3.lean`)
- **Mode:** `verify`

| Source | Lean | Status | Reason |
| :--- | :--- | :--- | :--- |
| -- | `(t : Rat)` | `Lean-only` | Exact rational scalar representation matching `Q3.lean`; formalizes the cleared-denominator identity for `F_t' / R(F_t)` using the explicit polynomial derivative `dFt` over all `t : Rat`, without real differentiation, nonzero-denominator guards, or integration |
| "$T_3 \ge \int_0^{1/3} \frac{2(1 - 3t)(1 + 36t - 60t^2)}{(1 - 2t)(1 + 24t - 24t^2)}\,dt > 0.541522668$" (Section 4; Section 5, item 3) | `dFt * (1 - 2 * t) * (1 + 24 * t - 24 * t * t) = denomR * 2 * (1 - 3 * t) * (1 + 36 * t - 60 * t * t)` | `as printed` | Cleared-denominator verification that `F_t' / R(F_t)` simplifies to the displayed rational integrand |

## Q3-Sec16-NormBounds: Quadrature Normalization Interval Bounds

- **Source:** `q3-entropy-horizons/q3-result.md`, Section 4, Stronger three-asset lower bound (lines 85-90) and Section 5, item 3 (line 102)
- **Lean:** `RelativeArbitrage.Q3.section16_normalization_bounds` (`lean/RelativeArbitrage/Q3.lean`)
- **Mode:** `verify`

| Source | Lean | Status | Reason |
| :--- | :--- | :--- | :--- |
| -- | `(t : Rat)` | `Lean-only` | Exact rational scalar representation matching `Q3.lean`; verifies the exact interval enclosures for the quadrature normalizations `q1`, `q2` without performing the integral evaluation |
| "$t \in [0, 1/3]$" (Section 4) | `(ht0 : 0 â‰¤ t)` | `as printed` | Lower endpoint of the printed integration interval `[0, 1/3]` |
| "$t \in [0, 1/3]$" (Section 4) | `(ht1 : t â‰¤ 1 / 3)` | `as printed` | Upper endpoint of the printed integration interval `[0, 1/3]` |
| "section16_normalization_bounds" (Section 5, item 3) and denominator factors "$(1 - 2t)(1 + 24t - 24t^2)$" on "$t \in [0, 1/3]$" (Section 4) | `(-(1 / 2 : Rat) â‰¤ q1 âˆ§ q1 â‰¤ (1 / 2 : Rat)) âˆ§ (-(8 / 11 : Rat) â‰¤ q2 âˆ§ q2 â‰¤ (8 / 11 : Rat))` | `as printed` | Matches the Section 16 quadrature normalization bounds `\|q_1\| â‰¤ 1/2` and `\|q_2\| â‰¤ 8/11` cited in Section 5, item 3 (the summary `q3-result.md` does not print the formulas for `q1`, `q2` inline) |

## Q3-Sec12-NearRaySchur: Large-`d` Near-Ray Schur-Complement Inequality

- **Source:** `q3-entropy-horizons/q3-result.md`, Section 4, Large-$d$ asymptotics (line 95) and Section 5, item 4 (line 103)
- **Lean:** `RelativeArbitrage.Q3.large_d_near_ray_schur` (`lean/RelativeArbitrage/Q3.lean`)
- **Mode:** `verify`

| Source | Lean | Status | Reason |
| :--- | :--- | :--- | :--- |
| -- | `(ell : Rat)` | `Lean-only` | Exact rational scalar representation matching `Q3.lean`; formalizes the scalar Schur-complement inequality without deriving the Hessian of `\Phi` from the barrier definition |
| "near the rays (negative definite Hessian of $\Phi$ via Schur complement $18\ell - 176\ell^2 < 0$)" (Section 4) and "Large-$d$ barrier inequalities (Section 12): large_d_near_ray_schur" (Section 5, item 4) | `(hell : 1 â‰¤ ell)` | `as printed` | Near-ray regime condition invoked by "near the rays" in Section 4 (note: the summary `q3-result.md` does not print the numeric threshold `\ell â‰¥ 1` inline; it comes from Section 12 of the underlying Draft E) |
| "via Schur complement $18\ell - 176\ell^2 < 0$" (Section 4) | `18 * ell - 200 * (ell * ell) + 24 * (ell * ell) < 0` | `as printed` | Algebraically identical to `18\ell - 176\ell^2 < 0` (`-200 + 24 = -176`) |

## Q3-Sec12-AwayRayBound: Large-`d` Away-From-Ray Hessian Bound

- **Source:** `q3-entropy-horizons/q3-result.md`, Section 4, Large-$d$ asymptotics (line 95) and Section 5, item 4 (line 103)
- **Lean:** `RelativeArbitrage.Q3.large_d_away_from_ray_bound` (`lean/RelativeArbitrage/Q3.lean`)
- **Mode:** `verify`

| Source | Lean | Status | Reason |
| :--- | :--- | :--- | :--- |
| -- | `(constant Rat expression)` | `Lean-only` | Exact rational constant arithmetic matching `Q3.lean`; verifies the numeric inequality after substituting `\varepsilon B = 100` from `\varepsilon = 100/B`, without deriving `D^2\Phi[(1, t),(1, t)]/(fm) â‰¤ -1 + 8/(\varepsilon B) + 24/(\varepsilon B)^2` |
| "$\varepsilon = 100/B$" and "away from the rays ($D^2\Phi[(1, t),(1, t)]/(fm) \le -1 + 8/(\varepsilon B) + 24/(\varepsilon B)^2 < 0$)" (Section 4) | `(-1 : Rat) + (8 / 100 : Rat) + (24 / 10000 : Rat) < 0` | `as printed` | Matches the printed strict inequality `-1 + 8/(\varepsilon B) + 24/(\varepsilon B)^2 < 0` evaluated at `\varepsilon B = 100` |

## Q4-Thm1-Scaling: Long-Only Scaling of Separating Polynomial Trading Rule

- **Source:** `q4-observable-restrictions/q4-result.md`, Section 3, Theorem 1, Proof outline item 3 (line 51) and Section 6 (line 245)
- **Lean:** `RelativeArbitrage.Q4.theorem1_long_only_scaling` (`lean/RelativeArbitrage/Q4.lean`)
- **Mode:** `verify`

| Source | Lean | Status | Reason |
| :--- | :--- | :--- | :--- |
| -- | `(lam G B tilt Hmax : Rat)` | `Lean-only` | Exact rational scalar representation matching `Q4.lean`; `tilt` represents a single coordinate `h_{t,i} - h_t \cdot \mu_t` and `Hmax` represents `\|h\|_\infty`. Formalizes the pointwise algebraic step for holding positivity without Ito's formula, boundedness of `G_t`, `V_t > 0`, or `V_T >= 1 + \lambda \delta > 1` |
| "$0 < \lambda < 1/(1 + B + 2\|h\|_\infty)$" (Section 3, line 51) | `(hlam : 0 < lam)` | `as printed` | Lower inequality in the printed range for `\lambda` |
| "$\|G_t\| \le B = 2\|p\|_\infty + S\|\mathcal{L} p\|_\infty$" (Section 3, line 51) | `(hG : -B â‰¤ G)` | `as printed` | Lower bound implied by `\|G_t\| \le B` |
| "$\theta_t = V_t \mathbf{1} + \lambda(h_t - (h_t \cdot \mu_t)\mathbf{1})$" and "$\|h\|_\infty$" (Section 3, line 51) | `(htilt : -2 * Hmax â‰¤ tilt)` | `as printed` | For `\mu_t \in \Delta_d` and `\|h_t\|_\infty \le Hmax`, each coordinate of `h_t - (h_t \cdot \mu_t)\mathbf{1}` is at least `-2 * Hmax` |
| "$0 < \lambda < 1/(1 + B + 2\|h\|_\infty)$" (Section 3, line 51) | `(hscale : lam * (1 + B + 2 * Hmax) < 1)` | `as printed` | Cleared-denominator form of `\lambda < 1/(1 + B + 2\|h\|_\infty)` under `B, \|h\|_\infty \ge 0` |
| "the scaled wealth $V_t = 1 + \lambda G_t$ and holdings $\theta_t = V_t \mathbf{1} + \lambda(h_t - (h_t \cdot \mu_t)\mathbf{1})$ stay strictly positive" (Section 3, line 51; Section 6, line 245) | `0 < (1 + lam * G) + lam * tilt` | `as printed` | Matches strict positivity of each holding `\theta_i > 0` |

## Q4-Thm2-ValueId: Herfindahl Concentration Budget Value Identity

- **Source:** `q4-observable-restrictions/q4-result.md`, Section 4, Theorem 2 (lines 57-59), Section 5, Theorem 6 Proof part 1 (line 145), and Section 6 (line 246)
- **Lean:** `RelativeArbitrage.Q4.herfindahl_value_identity` (`lean/RelativeArbitrage/Q4.lean`)
- **Mode:** `verify`

| Source | Lean | Status | Reason |
| :--- | :--- | :--- | :--- |
| -- | `(Î¼1 Î¼2 Î¼3 A H0 : Rat)` | `Lean-only` | Exact rational scalar representation specialized to `d = 3` (Theorem 2 is stated for general `d >= 3`); `Î¸_i = 1 + A + H0 + H - 2 * Î¼_i` expands `A + H0 + \|\mu - e_i\|^2` |
| "on the $d$-asset simplex $\Delta_d$" (Section 1, line 7; Section 4, line 57) | `(hsum : Î¼1 + Î¼2 + Î¼3 = 1)` | `as printed` | Simplex weights on `\Delta_3` sum to one |
| "$V_t = 1 + A_t + H(\mu_0) - H(\mu_t)$" and "$\sum \theta_i \mu_i = V$" (Section 4, line 59; Section 6, line 246) | `Î¸1 * Î¼1 + Î¸2 * Î¼2 + Î¸3 * Î¼3 = 1 + A + H0 - H` | `as printed` | Matches the printed value identity `\sum \theta_i \mu_i = 1 + A_t + H(\mu_0) - H(\mu_t)` for `d = 3` |

## Q4-Thm2-HoldingsNonneg: Herfindahl Concentration Budget Holdings Nonnegativity

- **Source:** `q4-observable-restrictions/q4-result.md`, Section 4, Theorem 2 (lines 57-59), Section 5, Theorem 6 Proof part 1 (line 145), and Section 6 (line 246)
- **Lean:** `RelativeArbitrage.Q4.herfindahl_holdings_nonneg` (`lean/RelativeArbitrage/Q4.lean`)
- **Mode:** `verify`

| Source | Lean | Status | Reason |
| :--- | :--- | :--- | :--- |
| -- | `(Î¼1 Î¼2 Î¼3 A H0 : Rat)` | `Lean-only` | Exact rational scalar representation specialized to `d = 3` and coordinate `i = 1` (Theorem 2 is stated for general `d >= 3` and all coordinates, which are symmetric); `1 + A + H0 + H - 2 * Î¼1` expands `A + H0 + (\mu1 - 1)^2 + \mu2^2 + \mu3^2` |
| "$A_t = \sum_{i=1}^d [\mu_i]_t \ge \eta t$" (Section 1, line 7; Section 5, line 93) | `(hA : 0 â‰¤ A)` | `as printed` | Nonnegativity of the cumulative quadratic-variation clock `A_t` |
| "$H(x) = \sum_{i=1}^d x_i^2$" (Section 4, line 57) | `(hH0 : 0 â‰¤ H0)` | `as printed` | Nonnegativity of initial Herfindahl concentration `H(\mu_0)` |
| "nonnegative holdings $\theta_i(t) = A_t + H(\mu_0) + \|\mu_t - e_i\|^2 \ge 0$" (Section 4, line 59; Section 6, line 246) | `0 â‰¤ 1 + A + H0 + H - 2 * Î¼1` | `as printed` | Matches nonnegativity of holding `\theta_1` |

## Q4-Thm3-SupportExp: General Weight Cap Support Bound Expansion

- **Source:** `q4-observable-restrictions/q4-result.md`, Section 4, Theorem 3 and Theorem 9 (lines 64-70), and Section 6 (line 247)
- **Lean:** `RelativeArbitrage.Q4.theorem3_support_expansion` (`lean/RelativeArbitrage/Q4.lean`)
- **Mode:** `verify`

| Source | Lean | Status | Reason |
| :--- | :--- | :--- | :--- |
| -- | `(R Î´ sb cb b : Rat)` | `Lean-only` | Exact rational scalar representation matching `Q4.lean`, abstracting `\sin b` and `\cos b` as `sb` and `cb`. Formalizes the algebraic expansion of Theorem 9's bound without the trigonometric support inequality or the strict inequality `< M_d` |
| "minimum mutual angle $2b < \pi$" and "$(\sin b)/b$" (Section 4, line 64) | `(_hb : b â‰  0)` | `as printed` | Positive half-angle `b` appears in the denominator of the printed formula |
| "$M(K) \le e^2 + 2eC(\sin b)/b + C^2(\sin b \cos b)/b$", "support bound $(1 - 2\delta)R\cos\theta + 2\delta B$ (with $B = R\cos b$)", and "$M(K_m) \le M_d - 4\delta^2(M_d - B^2)$" (Section 4, lines 64-70; Section 6, line 247) | `e * e + 2 * e * C * (sb / b) + C * C * (sb * cb / b) = Md - 4 * Î´ * Î´ * (Md - B2)` | `as printed` | Matches the exact algebraic expansion to `M_d - 4\delta^2(M_d - B^2)` |

## Q4-Sec7-RecipCap: Reciprocal-Cap Polytope Radius and Nearest-Neighbor Cosine

- **Source:** `q4-observable-restrictions/q4-result.md`, Section 2 (line 19), Section 4 (line 72), and Section 6 (line 247)
- **Lean:** `RelativeArbitrage.Q4.reciprocal_cap_radius_and_angle` (`lean/RelativeArbitrage/Q4.lean`)
- **Mode:** `verify`

| Source | Lean | Status | Reason |
| :--- | :--- | :--- | :--- |
| -- | `(d k : Rat)` | `Lean-only` | Exact rational scalar representation matching `Q4.lean` (generalizing integers `1 <= k < d` to rationals with nonzero denominators); formalizes `R_k^2` and `\cos \alpha_k` without vertex enumeration, balanced tangents, or the resulting horizon `(1/k - 1/d)\sin(\alpha_k)/\alpha_k` |
| "$1 \le k < d$" (Section 4, line 72) | `(hd : d â‰  0)` | `as printed` | Follows from `1 \le k < d`, so `d > 0` |
| "$1 \le k < d$" (Section 4, line 72) | `(hk : k â‰  0)` | `as printed` | Follows from `1 \le k < d`, so `k \ge 1` |
| "$1 \le k < d$" (Section 4, line 72) | `(hdk : d - k â‰  0)` | `as printed` | Follows from `1 \le k < d`, so `d - k > 0` |
| "centered squared radius $R_k^2 = 1/k - 1/d$, nearest-neighbor angle $\cos\alpha_k = 1 - d/[k(d - k)]$" (Section 4, line 72; Section 6, line 247) | `Rk2 = 1 / k - 1 / d âˆ§ inner / Rk2 = 1 - d / (k * (d - k))` | `as printed` | Matches both printed formulas for `R_k^2` and `\cos\alpha_k` |

## Q4-Thm10-EigOpt: Eigenvalue-Ceiling Bound Optimization Identity

- **Source:** `q4-observable-restrictions/q4-result.md`, Section 5, Theorem 10 (lines 85-89), and Section 6 (line 248)
- **Lean:** `RelativeArbitrage.Q4.eigenvalue_bound_optimization` (`lean/RelativeArbitrage/Q4.lean`)
- **Mode:** `verify`

| Source | Lean | Status | Reason |
| :--- | :--- | :--- | :--- |
| -- | `(c Md : Rat)` | `Lean-only` | Exact rational scalar representation matching `Q4.lean`; evaluates `u^2 + (1 - c u)^2 M_d` at `u = c M_d / (1 + c^2 M_d)` without formalizing the orthogonal variance bound, fourth-moment distance bound, or optimality over `u` |
| "$M_d(\rho) \le M_d / (1 + c^2 M_d)$" (Section 5, Theorem 10, line 88) | `(hden : 1 + c * c * Md â‰  0)` | `as printed` | Nonzero denominator `1 + c^2 M_d > 0` implied by `c > 0` and `M_d > 0` in Theorem 10 |
| "$u^2 + (1 - cu)^2 M_d = M_d / (1 + c^2 M_d)$" (Section 6, line 248; Section 5, Theorem 10, line 88) | `u * u + (1 - c * u) * (1 - c * u) * Md = Md / (1 + c * c * Md)` | `as printed` | Matches the printed algebraic optimization identity for Theorem 10 |

## Q4-Thm10-EigStrict: Eigenvalue-Ceiling Strict Horizon Reduction

- **Source:** `q4-observable-restrictions/q4-result.md`, Section 2 (line 24), Section 5, Theorem 10 (lines 85-89), and Section 6 (line 248)
- **Lean:** `RelativeArbitrage.Q4.eigenvalue_bound_strict` (`lean/RelativeArbitrage/Q4.lean`)
- **Mode:** `verify`

| Source | Lean | Status | Reason |
| :--- | :--- | :--- | :--- |
| -- | `(c Md : Rat)` | `Lean-only` | Exact rational scalar representation matching `Q4.lean`; proves the strict inequality given `c > 0` and `M_d > 0` without deriving `c > 0` from `\rho < 1` or `M_d > 0` |
| "$\rho < 1$" and "$c = \frac{(1 - \rho)^{3/2}}{\sqrt{6(1 + 2\rho)}}\frac{B - \sqrt{1/3 - 1/d}}{R}$" (Section 5, Theorem 10, lines 85-89) | `(hc : 0 < c)` | `as printed` | Positivity of `c` for `\rho < 1` and `d \ge 3` (where `B = \sqrt{1/2 - 1/d} > \sqrt{1/3 - 1/d}`) |
| "unrestricted critical relative arbitrage horizon ... $M_d$" (Section 1, line 7; Section 5, line 88) | `(hMd : 0 < Md)` | `as printed` | Positivity of the unrestricted horizon `M_d` for `d \ge 3` |
| "$M_d / (1 + c^2 M_d) < M_d$" (Section 5, Theorem 10, line 88; Section 6, line 248) | `Md / (1 + c * c * Md) < Md` | `as printed` | Matches the printed strict horizon reduction |

## Q4-Sec13-Telescope: Finite-Rebalancing Discrete Squared-Distance Telescope

- **Source:** `q4-observable-restrictions/q4-result.md`, Section 6 (line 249), cross-referencing Draft F, Section 13 eq. (5)
- **Lean:** `RelativeArbitrage.Q4.finite_rebalancing_telescope` (`lean/RelativeArbitrage/Q4.lean`)
- **Mode:** `verify`

| Source | Lean | Status | Reason |
| :--- | :--- | :--- | :--- |
| -- | `(c x0 : Rat) (xs : List Rat)` | `Lean-only` | Exact rational scalar and finite-list path representation matching `Q4.lean`; `quadGain`, `quadSumSq`, and `pathLast` encode `-2 \sum (x_k - c)(x_{k+1} - x_k)`, `\sum (x_{k+1} - x_k)^2`, and `x_N` along a discrete path starting at `x0` |
| "Section 13 (finite rebalancing): `finite_rebalancing_telescope` (exact discrete squared-distance telescoping identity)" (Section 6, line 249; Draft F, Section 13 eq. (5)) | `quadGain c x0 xs = quadSumSq x0 xs + (x0 - c) * (x0 - c) - (pathLast x0 xs - c) * (pathLast x0 xs - c)` | `as printed` | Matches the discrete squared-distance telescoping identity referenced in Section 6 (verbatim equation is in Draft F, Section 13 eq. (5)) |

# Assumption Records (RankImpact)

## Q5-Clipping: Two-Asset Clipping Optimality

- **Source:** `itkin-rank-impact/itkin-result.md`, Section 1 (lines 13, 19), Section 3 (lines 38-40, 56), and Section 6 (line 84)
- **Lean:** `RelativeArbitrage.RankImpact.two_asset_clipping_optimality` (`lean/RelativeArbitrage/RankImpact.lean`)
- **Mode:** `verify`

| Source | Lean | Status | Reason |
| :--- | :--- | :--- | :--- |
| -- | `(B L v : Rat)` | `Lean-only` | Exact rational scalar representation matching `RankImpact.lean`; two-asset (`n = 2`, `m = 1`) algebraic specialization of the convex projection onto `K` with `p = clip01 (-B / L)` and `g = B + L * p` |
| "$D_i = a \lambda_i N_i^2 > 0$" (Section 1, line 13) | `(hL : 0 < L)` | `as printed` | In two assets `L = D_1 + D_2 > 0` from strictly positive impact slopes |
| "$K = \{u \in [0, 1]^n : \mathbf{1}^\top u = m\}$" (Section 1, line 19) | `(hv0 : 0 â‰¤ v)` | `as printed` | Lower bound of the feasible interval `[0, 1]` for the first coordinate `v` |
| "$K = \{u \in [0, 1]^n : \mathbf{1}^\top u = m\}$" (Section 1, line 19) | `(hv1 : v â‰¤ 1)` | `as printed` | Upper bound of the feasible interval `[0, 1]` for the first coordinate `v` |
| "The optimality condition is $y^\top(v - u) \ge 0$ for all $v \in K$ (so $u$ minimizes $v^\top y$ over $K$ at the *endogenous* observed weights)" and "$u = \mathrm{clip}((h - X_i)/D_i + b_i - c, 0, 1)$" (Section 3, lines 40, 56) | `let p := clip01 (-B / L); let g := B + L * p; (0 â‰¤ p âˆ§ p â‰¤ 1) âˆ§ p * g â‰¤ v * g` | `as printed` | Matches feasibility `p \in [0, 1]` and the one-way variational optimality inequality `p * g <= v * g` (i.e. `g * (v - p) >= 0`) from Section 3; note that Section 6 (line 84) informally calls this an "Exact equivalence" whereas the Lean theorem proves only sufficiency and not uniqueness/converse |

## Q5-PairSum: Two-Asset Orthogonal-Projector Pair-Sum Identity

- **Source:** `itkin-rank-impact/itkin-result.md`, Section 1 (line 13), Section 3, Theorem 3.1 (lines 48-51), and Section 6 (line 85)
- **Lean:** `RelativeArbitrage.RankImpact.pair_sum_trace_identity` (`lean/RelativeArbitrage/RankImpact.lean`)
- **Mode:** `verify`

| Source | Lean | Status | Reason |
| :--- | :--- | :--- | :--- |
| -- | `(D1 D2 v1 v2 : Rat)` | `Lean-only` | Exact rational scalar representation matching `RankImpact.lean`; two-asset (`\|A\| = 2`) algebraic specialization of the pair-sum growth formula in Theorem 3.1, stated for scalar increments `v1, v2` rather than semimartingale quadratic covariations `d[X_i - X_j]` |
| "$D_i = a \lambda_i N_i^2 > 0$" (Section 1, line 13) | `(hD1 : D1 â‰  0)` | `as printed` | Implied by strict positivity `D_1 > 0` (weakened to nonzero for the rational identity) |
| "$D_i = a \lambda_i N_i^2 > 0$" (Section 1, line 13) | `(hD2 : D2 â‰  0)` | `as printed` | Implied by strict positivity `D_2 > 0` (weakened to nonzero for the rational identity) |
| "$D_i = a \lambda_i N_i^2 > 0$" and "$\sum_{i \in A} D_i^{-1}$" (Section 1, line 13; Section 3, Theorem 3.1, line 50) | `(hsum : 1 / D1 + 1 / D2 â‰  0)` | `as printed` | Implied by `D_1, D_2 > 0` (weakened to nonzero for the rational identity) |
| "$2M\,d\Gamma = \frac{1}{\sum_{i \in A} D_i^{-1}} \sum_{\substack{i < j \\ i, j \in A}} \frac{d[X_i - X_j]}{D_i D_j}$" (Section 3, Theorem 3.1, line 50; Section 6, line 85) | `v1 * v1 / D1 + v2 * v2 / D2 - (v1 / D1 + v2 / D2) * (v1 / D1 + v2 / D2) / (1 / D1 + 1 / D2) = ((v1 - v2) * (v1 - v2) / (D1 * D2)) / (1 / D1 + 1 / D2)` | `as printed` | Matches the two-asset algebraic identity for the orthogonal-projector trace `\|\Pi_A (D^{-1/2} v)\|^2` |

## Q5-DiscreteBook: Discrete Linear-Book Block Execution Identity

- **Source:** `itkin-rank-impact/itkin-result.md`, Section 1 (line 10), Section 3 (line 38), Section 5 (line 69), and Section 6 (line 86)
- **Lean:** `RelativeArbitrage.RankImpact.discrete_linear_book_identity` (`lean/RelativeArbitrage/RankImpact.lean`)
- **Mode:** `verify`

| Source | Lean | Status | Reason |
| :--- | :--- | :--- | :--- |
| -- | `(X1 X2 b1 b2 D1 D2 q1 q2 qm1 qm2 : Rat)` | `Lean-only` | Exact rational scalar representation matching `RankImpact.lean`; two-asset (`n = 2`) algebraic specialization of the `n`-asset discrete rebalancing identity in Section 5 (line 69), omitting the minimization in `F(c, X_i^*, b_i)` and local ucp convergence |
| "solving $F(c, X_i^{\ast}, b_i) = (q^-)^\top X_i^{\ast} + \frac{1}{2}\|q^- - b_i\|_D^2$" (Section 5, line 69; with $F$ from Section 3, line 38) | `(hEq : q1 * X1 + q2 * X2 + (1 / 2 : Rat) * (D1 * (q1 - b1) ^ 2 + D2 * (q2 - b2) ^ 2) = qm1 * X1 + qm2 * X2 + (1 / 2 : Rat) * (D1 * (qm1 - b1) ^ 2 + D2 * (qm2 - b2) ^ 2))` | `as printed` | Two-asset expansion of the discrete financing equation at `q = c\mathbf{1} + u` |
| "satisfies $(q - q^-)^\top(Y^- + \frac{1}{2}D(q - q^-)) = 0$ (exact linear-book block execution)" and "$Y = X + D(q - b)$" (Section 5, line 69; Section 1, line 10) | `let Ym1 := X1 + D1 * (qm1 - b1); let Ym2 := X2 + D2 * (qm2 - b2); (q1 - qm1) * (Ym1 + (1 / 2 : Rat) * D1 * (q1 - qm1)) + (q2 - qm2) * (Ym2 + (1 / 2 : Rat) * D2 * (q2 - qm2)) = 0` | `as printed` | Matches the one-way implication printed in Section 5 (line 69); note that Section 6 (line 86) and the module docstring describe this as an "Equivalence" whereas the Lean theorem proves only the forward direction `hEq -> ... = 0` |

## Q5-RoundTripM2: Two-Stock Round-Trip M-Squared Identity

- **Source:** `itkin-rank-impact/itkin-result.md`, Section 1 (lines 10, 13), Section 3 (line 34), Section 5, Theorem 6.1 (line 70), and Section 6 (line 87)
- **Lean:** `RelativeArbitrage.RankImpact.round_trip_M_squared_identity` (`lean/RelativeArbitrage/RankImpact.lean`)
- **Mode:** `verify`

| Source | Lean | Status | Reason |
| :--- | :--- | :--- | :--- |
| -- | `(C R d q1 q2 : Rat)` | `Lean-only` | Exact rational scalar representation matching `RankImpact.lean`; proves the algebraic identity for all rational inputs without requiring `C > 0` or `d > 0`, while the integral payoff formula `K_l` and saturation bound remain outside Lean |
| "In a symmetric two-stock permanent-impact market ($D = dI$, $d = a\ell$, $C$ constant, $l = dr_{\ast}$) that enters and exits at the market portfolio, $M^2 = C^2 + 4d(U - C) + R^2 - (R + d\theta)^2$ holds throughout" (Section 5, Theorem 6.1, line 70; with $U, Y, M$ from Section 1, lines 10, 13 and Section 3, line 34) | `let X1 := (C + R) / 2; let X2 := (C - R) / 2; let qbar := (q1 + q2) / 2; let Î¸ := q1 - q2; let U := q1 * X1 + q2 * X2 + (d / 2) * ((q1 - 1) ^ 2 + (q2 - 1) ^ 2); let M := C + 2 * d * (qbar - 1); M * M = C * C + 4 * d * (U - C) + R * R - (R + d * Î¸) * (R + d * Î¸)` | `as printed` | Exact algebraic match to the printed `M^2` expansion under `X_1 + X_2 = C`, `X_1 - X_2 = R`, `b = (1, 1)`, and `D = dI` |

## Q5-MartingaleDrag: Round-Trip Exit Martingale Financing Drag

- **Source:** `itkin-rank-impact/itkin-result.md`, Section 1 (line 13), Section 3 (line 34), Section 5 (lines 70, 76), and Section 6 (line 87)
- **Lean:** `RelativeArbitrage.RankImpact.martingale_financing_drag` (`lean/RelativeArbitrage/RankImpact.lean`)
- **Mode:** `verify`

| Source | Lean | Status | Reason |
| :--- | :--- | :--- | :--- |
| -- | `(C d Vend : Rat)` | `Lean-only` | Exact rational scalar representation matching `RankImpact.lean`; deterministic/pre-expectation algebraic step of the martingale drag identity in Section 5 (line 76) and Section 6 (line 87), cleared of division by `C` so `C > 0` is not needed |
| "$D = dI$" and "$D_i = a \lambda_i N_i^2 > 0$" (Section 5, line 70; Section 1, line 13) | `(hd : 0 â‰¤ d)` | `as printed` | Implied by `d > 0` (weakened to nonnegativity) |
| "$U = q^\top X + \frac{1}{2}\|q - b\|_D^2$", "$U_0 = C_0$", and market-portfolio exit (`q_1 = q_2 = V_{\mathrm{end}}`, `b = \mathbf{1}`) with bounded martingale `R` giving `U_{\mathrm{end}} = C` (Section 3, line 34; Section 5, lines 70, 76) | `(hU : C * Vend + d * (Vend - 1) * (Vend - 1) = C)` | `as printed` | Evaluates `U_{\mathrm{end}} = C` at exit `q_1 = q_2 = V_{\mathrm{end}}` under permanent impact `b = (1, 1)` |
| "$\mathbb{E}(V_{\mathrm{end}} - 1) = -(d/C)\mathbb{E}[(V_{\mathrm{end}} - 1)^2] \le 0$" and "exit drag $C(V_{\mathrm{end}} - 1) = -d(V_{\mathrm{end}} - 1)^2$" (Section 5, line 76; Section 6, line 87) | `C * (Vend - 1) = -d * (Vend - 1) * (Vend - 1) âˆ§ C * (Vend - 1) â‰¤ 0` | `as printed` | Matches the cleared-denominator exit drag identity and nonpositivity inequality |

## Q5-CashSettlement: Frozen-Book Cash Settlement Identity

- **Source:** `itkin-rank-impact/itkin-result.md`, Section 1 (line 10), Section 3 (line 34), and Section 6 (line 88)
- **Lean:** `RelativeArbitrage.RankImpact.cash_settlement_identity` (`lean/RelativeArbitrage/RankImpact.lean`)
- **Mode:** `verify`

| Source | Lean | Status | Reason |
| :--- | :--- | :--- | :--- |
| -- | `(X1 X2 X3 q1 q2 q3 d : Rat)` | `Lean-only` | Exact rational scalar representation matching `RankImpact.lean`; three-asset (`n = 3`) specialization of the Section 7 frozen-book cash-settlement identity (`D = dI`, `b = \mathbf{1}`) |
| "Section 7 cash-settlement identity" with "$Y = X + D(q - b)$" and "$U = q^\top X + \frac{1}{2}\|q - b\|_D^2$" (Section 6, line 88; Section 1, line 10; Section 3, line 34) | `let Y1 := X1 + d * (q1 - 1); let Y2 := X2 + d * (q2 - 1); let Y3 := X3 + d * (q3 - 1); let U := q1 * X1 + q2 * X2 + q3 * X3 + (d / 2) * ((q1 - 1) ^ 2 + (q2 - 1) ^ 2 + (q3 - 1) ^ 2); q1 * Y1 + q2 * Y2 + q3 * Y3 - (d / 2) * (q1 * q1 + q2 * q2 + q3 * q3) = U - (3 / 2 : Rat) * d` | `as printed` | Unconditional `n = 3` algebraic identity for frozen-book cash settlement `q^\top Y - (d/2)\|q\|^2 = U - (3/2)d`; note that `itkin-result.md` summarizes the manuscript and names this identity in Section 6 (line 88) without printing the expanded formula verbatim |

## Q5-OUFinancing: Three-Asset OU Financing Identity

- **Source:** `itkin-rank-impact/itkin-result.md`, Section 3 (line 34), Section 5, Theorem 7.1 (line 77), and Section 6 (line 88)
- **Lean:** `RelativeArbitrage.RankImpact.ou_financing_identity` (`lean/RelativeArbitrage/RankImpact.lean`)
- **Mode:** `verify`

| Source | Lean | Status | Reason |
| :--- | :--- | :--- | :--- |
| -- | `(C d s A pinv R1 R2 R3 v1 v2 v3 : Rat)` | `Lean-only` | Exact rational scalar representation matching `RankImpact.lean`; three-asset (`n = 3`) algebraic specialization of the financing identity in Theorem 7.1 (`pinv` denotes `1/p`, `s` denotes `c - 1`), while the OU SDE, stopping time, and optimality formula `p = \min\{\kappa/(\gamma\sigma^2), 1/d\}` remain outside Lean |
| "$dR = -\kappa R\,dt + \sigma\Pi\,dB$" (Section 5, Theorem 7.1, line 77) | `(hR : R1 + R2 + R3 = 0)` | `as printed` | Centered fundamental deviations `R_i = X_i - C/3` sum to zero under the zero-sum projector `\Pi` |
| "$v^{\ast} = \mathrm{proj}_{K_0}(-pR)$" (Section 5, Theorem 7.1, line 77) | `(hv : v1 + v2 + v3 = 0)` | `as printed` | Zero-sum active holdings `v \in K_0` satisfy `\sum_i v_i = 0` |
| "OU financing equation (Theorem 7.1)" (Section 6, line 88; Theorem 7.1 summary in Section 5, line 77) | `(hs : C * s + (3 / 2 : Rat) * d * s * s = A + ((pinv - d) / 2) * (v1 * v1 + v2 * v2 + v3 * v3))` | `as printed` | Three-asset scalar financing equation for `s = c - 1` referenced in Section 6 (line 88); `itkin-result.md` summarizes Theorem 7.1 without displaying this intermediate equation verbatim |
| "$U = q^\top X + \frac{1}{2}\|q - b\|_D^2$" and "OU financing equation (Theorem 7.1)" (Section 3, line 34; Section 6, line 88) | `let X1 := C / 3 + R1; let X2 := C / 3 + R2; let X3 := C / 3 + R3; let q1 := 1 + s + v1; let q2 := 1 + s + v2; let q3 := 1 + s + v3; q1 * X1 + q2 * X2 + q3 * X3 + (d / 2) * ((q1 - 1) ^ 2 + (q2 - 1) ^ 2 + (q3 - 1) ^ 2) = C + A + (v1 * R1 + v2 * R2 + v3 * R3) + (pinv / 2) * (v1 * v1 + v2 * v2 + v3 * v3)` | `as printed` | Exact `n = 3` expansion of `U = q^\top X + (d/2)\|q - \mathbf{1}\|^2` under the Theorem 7.1 financing equation |

## Q5-FreeSetSlope: Free-Set Slope Monotonicity Bounds

- **Source:** `itkin-rank-impact/itkin-result.md`, Section 1 (lines 16, 19), Section 5, Proposition 7.2 (line 77), and Section 6 (line 88)
- **Lean:** `RelativeArbitrage.RankImpact.free_set_slope_in_bounds` (`lean/RelativeArbitrage/RankImpact.lean`)
- **Mode:** `verify`

| Source | Lean | Status | Reason |
| :--- | :--- | :--- | :--- |
| -- | `(n m H L F : Rat)` | `Lean-only` | Exact rational scalar representation matching `RankImpact.lean`; models asset counts `n, m, H, L, F` as rational scalars rather than natural numbers, and proves the slope bound step of Proposition 7.2 while piecewise-affine concavity and saturation at `d_* = r / \min(\alpha, 1 - \alpha)` remain outside Lean |
| "$\sum_{i=1}^n$" (Section 1, line 16) | `(hn : 0 < n)` | `as printed` | Positive number of assets `n` |
| "free-set monotonicity $-\alpha \le h' \le 1 - \alpha$ (Proposition 7.2)" (Section 6, line 88) | `(hF : 0 < F)` | `as printed` | Nonempty free set `F > 0` where the slope `h' = (\alpha L - (1 - \alpha) H) / F` is defined; note that `itkin-result.md` Section 6 line 88 states "free-set monotonicity $-\alpha \le h' \le 1 - \alpha$ (Proposition 7.2)" without printing the expanded formula `h' = (\alpha L - (1 - \alpha) H) / F` verbatim |
| "free-set monotonicity $-\alpha \le h' \le 1 - \alpha$ (Proposition 7.2)" (Section 6, line 88) | `(hsum : H + L + F = n)` | `as printed` | Partition of the `n` assets into upper-clamped (`H`), lower-clamped (`L`), and free (`F`) subsets; note that `itkin-result.md` Section 6 line 88 states "free-set monotonicity $-\alpha \le h' \le 1 - \alpha$ (Proposition 7.2)" without printing the partition `H + L + F = n` verbatim |
| "$K = \{u \in [0, 1]^n : \mathbf{1}^\top u = m\}$" (Section 1, line 19) | `(hH : H â‰¤ m)` | `as printed` | At most `m` coordinates in `K` can be clamped at `1` |
| "$K = \{u \in [0, 1]^n : \mathbf{1}^\top u = m\}$" (Section 1, line 19) | `(hL : L â‰¤ n - m)` | `as printed` | At most `n - m` coordinates in `K` can be clamped at `0` |
| "free-set monotonicity $-\alpha \le h' \le 1 - \alpha$ (Proposition 7.2)" (Section 6, line 88) | `let Î± := m / n; let dh := (Î± * L - (1 - Î±) * H) / F; (-Î±) â‰¤ dh âˆ§ dh â‰¤ 1 - Î±` | `as printed` | Matches the printed free-set slope bounds `-\alpha <= h' <= 1 - \alpha` with `\alpha = m / n`; note that `itkin-result.md` Section 6 line 88 states "free-set monotonicity $-\alpha \le h' \le 1 - \alpha$ (Proposition 7.2)" without printing the expanded formula `h' = (\alpha L - (1 - \alpha) H) / F` or the partition `H + L + F = n` verbatim |

# Assumption Records: DiversityClocks (Question 7)

## Q7-Alpha0-Envelope: Linear Volatility Envelope at Alpha = 0

- **Source:** `diversity-clocks/diversity-result.md`, Section 3, Theorem 1 (Proof, Part 1) and Section 8 (item 1)
- **Lean:** `RelativeArbitrage.DiversityClocks.alpha0_sigma_linear_envelope` (`lean/RelativeArbitrage/DiversityClocks.lean`)
- **Mode:** `verify`

| Source | Lean | Status | Reason |
| :--- | :--- | :--- | :--- |
| -- | `(x y : Rat)` | `Lean-only` | Exact rational scalar representation matching `DiversityClocks.lean`; formalizes the denominator-cleared algebraic envelope at `alpha = 0` (`p = 1`, `y = c - x`) over all `x y : Rat` (giving weak nonnegativity `0 <= 2 x^2 y^2` rather than strict positivity on `(0, c)`, and omitting general real `p >= 1` and the SDE/Ito/Markov arguments) |
| "$\sigma_\alpha(x) := \frac{\sqrt{2}\, x^p (c - x)^p}{\sqrt{x^{2p} + (c - x)^{2p}}}$", "$0 < \sigma_\alpha(x) \le \sqrt{2}\, x^p \le \sqrt{2}\, c^{p - 1} x$" (Section 3, Theorem 1, Part 1), and "the algebraic envelope $2 x^2 y^2 \le 2 x^2 (x^2 + y^2)$ underlying the $\alpha = 0$ Lipschitz bound $\sigma_0(x)^2 \le 2x^2$" (Section 8, item 1) | `And (0 <= 2 * (x * x) * (y * y)) (2 * (x * x) * (y * y) <= 2 * (x * x) * (x * x + y * y))` | `as printed` | Matches the denominator-cleared nonnegativity and linear-envelope upper bound at `alpha = 0` |

## Q7-SkewGrad-Ortho: Three-Coordinate Skew-Gradient Zero-Sum and Orthogonality

- **Source:** `diversity-clocks/diversity-result.md`, Section 4, Theorem 2 (Proof, Part 1, Substep (b)) and Section 8 (item 2)
- **Lean:** `RelativeArbitrage.DiversityClocks.level_set_tangent_sum_and_orthogonality` (`lean/RelativeArbitrage/DiversityClocks.lean`)
- **Mode:** `verify`

| Source | Lean | Status | Reason |
| :--- | :--- | :--- | :--- |
| -- | `(g1 g2 g3 : Rat)` | `Lean-only` | Exact rational scalar representation matching `DiversityClocks.lean` for the three active partial derivatives `(\partial_{i_1} G(x), \partial_{i_2} G(x), \partial_{i_3} G(x))`; omits the `d - 3` frozen coordinates (where `b_m(x) = 0`), the `C^2` calculus, nonvanishing off `c_s`, and the SDE construction |
| "$b(x) := (\partial_{i_3} G(x) - \partial_{i_2} G(x))\,e_{i_1} + (\partial_{i_1} G(x) - \partial_{i_3} G(x))\,e_{i_2} + (\partial_{i_2} G(x) - \partial_{i_1} G(x))\,e_{i_3}$" and "Clearly $\sum_{m=1}^d b_m(x) = 0$ and $\nabla G(x) \cdot b(x) = 0$" (Section 4, Theorem 2, Part 1, Substep (b)) | `let b1 := g3 - g2; let b2 := g1 - g3; let b3 := g2 - g1; And (b1 + b2 + b3 = 0) (g1 * b1 + g2 * b2 + g3 * b3 = 0)` | `as printed` | Matches both the zero-sum simplex-tangency identity and the gradient-orthogonality identity printed in Substep (b) |

## Q7-GeomMean-Concavity: Three-Coordinate Geometric-Mean Hessian Decomposition

- **Source:** `diversity-clocks/diversity-result.md`, Section 4, Theorem 2 (Proof, Part 2) and Section 8 (item 3)
- **Lean:** `RelativeArbitrage.DiversityClocks.geom_mean_three_tangent_concavity` (`lean/RelativeArbitrage/DiversityClocks.lean`)
- **Mode:** `verify`

| Source | Lean | Status | Reason |
| :--- | :--- | :--- | :--- |
| -- | `(p u1 u2 u3 : Rat)` | `Lean-only` | Exact rational scalar representation matching `DiversityClocks.lean`; formalizes the algebraic sum-of-squares identity directly for arbitrary rationals `p, u1, u2, u3` without deriving `-D^2 R_d(x)[q, q] / R_d(x) = p \sum u_i^2 - p^2 (\sum u_i)^2` from differentiation of `R_d` |
| "$p\sum_{i=1}^3 u_i^2 - p^2\left(\sum_{i=1}^3 u_i\right)^2 = p(1 - 3p)\sum_{i=1}^3 u_i^2 + p^2\bigl[(u_1 - u_2)^2 + (u_2 - u_3)^2 + (u_3 - u_1)^2\bigr]$" (Section 4, Theorem 2, Part 2) | `p * (u1 * u1 + u2 * u2 + u3 * u3) - (p * p) * ((u1 + u2 + u3) * (u1 + u2 + u3)) = p * (1 - 3 * p) * (u1 * u1 + u2 * u2 + u3 * u3) + (p * p) * ((u1 - u2) * (u1 - u2) + (u2 - u3) * (u2 - u3) + (u3 - u1) * (u3 - u1))` | `as printed` | Matches the exact polynomial sum-of-squares identity printed in Part 2 |

## Q7-GeomMean-Strict: Strict Three-Coordinate Tangential Concavity of Geometric Mean

- **Source:** `diversity-clocks/diversity-result.md`, Section 4, Theorem 2 (Proof, Part 2) and Section 8 (item 4)
- **Lean:** `RelativeArbitrage.DiversityClocks.geom_mean_three_tangent_strict` (`lean/RelativeArbitrage/DiversityClocks.lean`)
- **Mode:** `verify`

| Source | Lean | Status | Reason |
| :--- | :--- | :--- | :--- |
| -- | `(p x1 x2 x3 q1 q2 q3 : Rat)` | `Lean-only` | Exact rational scalar representation matching `DiversityClocks.lean`; allows any rational `p` in `(0, 1/3]` rather than restricting to `p = 1/d` for integer `d >= 3`, and omits the Hessian differentiation of `R_d` and the Stage 1 SDE hitting-time argument |
| "write $p = 1/d \in (0, 1/3]$" (Section 4, Theorem 2, Part 2) | `(hp0 : 0 < p)` | `as printed` | Lower endpoint of the printed range `p in (0, 1/3]` |
| "write $p = 1/d \in (0, 1/3]$" and "Because $1 - 3p = 1 - 3/d \ge 0$ for all $d \ge 3$" (Section 4, Theorem 2, Part 2) | `(hp3 : 3 * p <= 1)` | `as printed` | Upper endpoint of the printed range `p in (0, 1/3]` |
| "At any interior point $x \in \Delta_d^\circ$" (Section 4, Theorem 2, Part 2) and "$\Delta_d^\circ = \{x \in (0, 1)^d : \sum_{i=1}^d x_i = 1\}$" (Section 1) | `(hx1 : 0 < x1)` | `as printed` | Strict positivity of the first active weight on `\Delta_d^\circ` |
| "At any interior point $x \in \Delta_d^\circ$" (Section 4, Theorem 2, Part 2) and "$\Delta_d^\circ = \{x \in (0, 1)^d : \sum_{i=1}^d x_i = 1\}$" (Section 1) | `(hx2 : 0 < x2)` | `as printed` | Strict positivity of the second active weight on `\Delta_d^\circ` |
| "At any interior point $x \in \Delta_d^\circ$" (Section 4, Theorem 2, Part 2) and "$\Delta_d^\circ = \{x \in (0, 1)^d : \sum_{i=1}^d x_i = 1\}$" (Section 1) | `(hx3 : 0 < x3)` | `as printed` | Strict positivity of the third active weight on `\Delta_d^\circ` |
| "any three-coordinate tangent vector $q = (q_1, q_2, q_3, 0, \dots, 0) \ne 0$ with $q_1 + q_2 + q_3 = 0$" (Section 4, Theorem 2, Part 2) | `(hqsum : q1 + q2 + q3 = 0)` | `as printed` | Simplex tangency condition on the three active coordinates |
| "any three-coordinate tangent vector $q = (q_1, q_2, q_3, 0, \dots, 0) \ne 0$" (Section 4, Theorem 2, Part 2) | `(hqnz : q1 â‰  0 âˆ¨ q2 â‰  0 âˆ¨ q3 â‰  0)` | `as printed` | Nonzero condition on the three-coordinate tangent vector `q` |
| "setting $u_i = q_i / x_i$ ($i = 1, 2, 3$)", "$\frac{-D^2 R_d(x)[q, q]}{R_d(x)} = p\sum_{i=1}^3 u_i^2 - p^2\left(\sum_{i=1}^3 u_i\right)^2$", and "we have $-D^2 R_d(x)[q, q] > 0$ strictly for every nonzero three-coordinate tangent $q$ on $\Delta_d^\circ$" (Section 4, Theorem 2, Part 2) | `let u1 := q1 / x1; let u2 := q2 / x2; let u3 := q3 / x3; 0 < p * (u1 * u1 + u2 * u2 + u3 * u3) - (p * p) * ((u1 + u2 + u3) * (u1 + u2 + u3))` | `as printed` | Matches the printed strict positivity of `-D^2 R_d(x)[q, q] / R_d(x)` |

## Q7-Popoviciu-Var: Discrete Popoviciu Variance Bound

- **Source:** `diversity-clocks/diversity-result.md`, Section 5, Theorem 3 (Proof, Step 2) and Section 8 (item 5)
- **Lean:** `RelativeArbitrage.DiversityClocks.popoviciu_finite_variance_bound` (`lean/RelativeArbitrage/DiversityClocks.lean`)
- **Mode:** `verify`

| Source | Lean | Status | Reason |
| :--- | :--- | :--- | :--- |
| -- | `(zmin zmax : Rat) (xs : List (Prod Rat Rat))` | `Lean-only` | Exact rational scalar and finite weight-value list representation matching `DiversityClocks.lean`; represents a discrete probability distribution of arbitrary finite support rather than a fixed-length vector in `R^d`, and omits the unit-vector specialization `zmax^2 + zmin^2 <= 1` and the Fisher whitening eigenvalue step |
| "$\Delta_d = \{x \in [0, 1]^d : \sum_{i=1}^d x_i = 1\}$" (Section 1) and "$\mathrm{Var}_x(z_J)$" (Section 5, Theorem 3, Step 2) | `(hmass : totalMass xs = 1)` | `as printed` | Total probability mass equals `1` for `x in \Delta_d` |
| "$x \in [0, 1]^d$" (Section 1) and "via Popoviciu's inequality on $[\min_i z_i, \max_i z_i]$" (Section 5, Theorem 3, Step 2) | `(hb : forall a, Membership.mem xs a -> 0 <= a.1 âˆ§ zmin <= a.2 âˆ§ a.2 <= zmax)` | `as printed` | Nonnegative probability weights and support values bounded in `[zmin, zmax]` |
| "via Popoviciu's inequality on $[\min_i z_i, \max_i z_i]$ (length $\le \sqrt{2}$), by $\frac{1}{4}(\sqrt{2})^2 = \frac{1}{2}$" (Section 5, Theorem 3, Step 2) and "the discrete Popoviciu variance upper bound $\mathrm{Var}_x(z) \le \frac{1}{4}(z_{\max} - z_{\min})^2 \le \frac{1}{2}(z_{\max}^2 + z_{\min}^2)$" (Section 8, item 5) | `let m := weightedMean xs; let var := weightedSecondMoment xs - m * m; And (var <= (zmax - zmin) * (zmax - zmin) / 4) ((zmax - zmin) * (zmax - zmin) / 4 <= (zmax * zmax + zmin * zmin) / 2)` | `as printed` | Matches both the Popoviciu variance bound and the elementary upper bound `(zmax - zmin)^2 / 4 <= (zmax^2 + zmin^2) / 2` printed in Sections 5 and 8 |

## Q7-OptSamp-Cancel: Optional-Sampling Linear Term Cancellation

- **Source:** `diversity-clocks/diversity-result.md`, Section 6, Theorem 4 (Proof, Steps 1-3) and Section 8 (item 6)
- **Lean:** `RelativeArbitrage.DiversityClocks.optional_sampling_linear_cancellation` (`lean/RelativeArbitrage/DiversityClocks.lean`)
- **Mode:** `verify`

| Source | Lean | Status | Reason |
| :--- | :--- | :--- | :--- |
| -- | `(alpha eta0 Gtau EGsigma EZsigma EZ2 EZa capA : Rat)` | `Lean-only` | Exact rational scalar representation matching `DiversityClocks.lean`; abstracts `G_\alpha(X_\tau)`, the conditional expectations `E[G_\alpha(X_\sigma) \| F_\tau]`, `E[Z_\sigma \| F_\tau]`, `E[Z_\sigma^2 \| F_\tau]`, `E[Z_\sigma^\alpha / (\alpha(\alpha - 1)) \| F_\tau]`, and the factor `capA = (2\eta_0)^{\alpha - 1} / (\alpha(\alpha - 1))` as rational scalars without formalizing real powers, conditional expectations, or optional sampling |
| "Fix $\alpha > 1$" (Section 6, Theorem 4, Proof) | `(_halpha : 1 < alpha)` | `as printed` | Explicitly stated exponent condition `\alpha > 1` (ensuring `\alpha - 1 > 0`, though unused in the Lean `Rat` proof because total division cancels identically) |
| "$G_\alpha(X_\tau) \;\le\; \frac{1 - (1 - \eta_0)^\alpha}{\alpha(\alpha - 1)} \;\le\; \frac{\eta_0}{\alpha - 1}$" (Section 6, Theorem 4, Step 1) | `(htau : Gtau <= eta0 / (alpha - 1))` | `as printed` | Upper bound on `G_\alpha(X_\tau)` from Step 1 |
| "$G_\alpha(X_\sigma) \;\ge\; \frac{Z_\sigma}{\alpha - 1} - Z_\sigma^2 - \frac{Z_\sigma^\alpha}{\alpha(\alpha - 1)}$" (Section 6, Theorem 4, Step 2) and conditional expectation given `\mathcal{F}_\tau` (Step 3) | `(hsigma : EZsigma / (alpha - 1) - EZ2 - EZa <= EGsigma)` | `as printed` | Conditional-expectation form of the Step 2 lower bound on `G_\alpha(X_\sigma)` |
| "Because $Z_t$ is a bounded martingale, $\mathbb{E}[Z_\sigma \mid \mathcal{F}_\tau] = Z_\tau = \eta_0$ on $E$" (Section 6, Theorem 4, Step 3) | `(hmart : EZsigma = eta0)` | `as printed` | Optional-sampling martingale identity for `Z_\sigma` |
| "Using $0 \le Z_\sigma \le 2\eta_0$ to bound $Z_\sigma^2 \le (2\eta_0)Z_\sigma$ ... before taking conditional expectations" (Section 6, Theorem 4, Step 3) | `(hZ2 : EZ2 <= 2 * eta0 * EZsigma)` | `as printed` | Conditional-expectation quadratic bound on `Z_\sigma^2` |
| "and $Z_\sigma^\alpha \le (2\eta_0)^{\alpha - 1} Z_\sigma$ ($\alpha > 1$) before taking conditional expectations" (Section 6, Theorem 4, Step 3) | `(hZa : EZa <= capA * EZsigma)` | `as printed` | Conditional-expectation power bound on `Z_\sigma^\alpha / (\alpha(\alpha - 1))` with `capA = (2\eta_0)^{\alpha - 1} / (\alpha(\alpha - 1))` |
| "$G_\alpha(X_\tau) - \mathbb{E}[G_\alpha(X_\sigma) \mid \mathcal{F}_\tau] \;\le\; 2\eta_0^2 + \frac{2^{\alpha - 1}\eta_0^\alpha}{\alpha(\alpha - 1)}$" (Section 6, Theorem 4, Step 3) | `Gtau - EGsigma <= 2 * (eta0 * eta0) + capA * eta0` | `as printed` | Matches the printed upper bound after exact cancellation of `\eta_0 / (\alpha - 1)` |

## Q7-Markov-Contra: Markov Stopping-Time Duration Contradiction

- **Source:** `diversity-clocks/diversity-result.md`, Section 6, Theorem 4 (Proof, Step 3) and Section 8 (item 7)
- **Lean:** `RelativeArbitrage.DiversityClocks.markov_stopping_contradiction` (`lean/RelativeArbitrage/DiversityClocks.lean`)
- **Mode:** `verify`

| Source | Lean | Status | Reason |
| :--- | :--- | :--- | :--- |
| -- | `(D rStar r0 pHit : Rat)` | `Lean-only` | Exact rational scalar representation matching `DiversityClocks.lean`, abstracting `D = E[\sigma - \tau \| F_\tau]`, `rStar = r_*(\eta; \alpha)`, `r0 = r_0`, and `pHit = P(Z_\sigma >= 2\eta_0 \| F_\tau)` without formalizing conditional probability, Markov's inequality, or path continuity |
| "$r_{\ast}(\eta; \alpha) := 4\eta^2 + \frac{2^\alpha \eta^\alpha}{\alpha(\alpha - 1)}$" for "$\alpha > 1$" and "$\eta \in (0, 1/4]$" (Section 6, Theorem 4, Part 1) | `(hrStar : 0 < rStar)` | `as printed` | Strict positivity of `r_*(\eta; \alpha)` for `\alpha > 1` and `\eta > 0` |
| "Suppose for contradiction that there exists $r_0 \in \bigl(r_{\ast}(\eta; \alpha),\, T\bigr]$" (Section 6, Theorem 4, Proof) | `(hr0 : rStar < r0)` | `as printed` | Strict lower bound `r_0 > r_*(\eta; \alpha)` |
| "Markov's inequality give $\mathbb{P}(Z_\sigma \ge 2\eta_0 \mid \mathcal{F}_\tau) \le \frac{\mathbb{E}[Z_\sigma \mid \mathcal{F}_\tau]}{2\eta_0} = \frac{1}{2}$ on $E$" (Section 6, Theorem 4, Step 3) | `(hpHit : pHit <= 1 / 2)` | `as printed` | Markov upper bound `pHit <= 1/2` |
| "$\mathbb{E}[\sigma - \tau \mid \mathcal{F}_\tau] \dots \le \frac{1}{2}\,r_{\ast}(\eta; \alpha)$" (Section 6, Theorem 4, Step 3) | `(hupper : D <= rStar / 2)` | `as printed` | Optional-sampling upper bound on conditional expected duration `D` |
| "$\mathbb{E}[\sigma - \tau \mid \mathcal{F}_\tau] \;\ge\; r_0\,\mathbb{P}(Z_\sigma < 2\eta_0 \mid \mathcal{F}_\tau)$" (Section 6, Theorem 4, Step 3) | `(hlower : (1 - pHit) * r0 <= D)` | `as printed` | Survival-event lower bound on `D` using `P(Z_\sigma < 2\eta_0 \| F_\tau) = 1 - pHit` |
| "$\mathbb{E}[\sigma - \tau \mid \mathcal{F}_\tau] \;\ge\; \frac{1}{2}\,r_0 \;>\; \frac{1}{2}\,r_{\ast}(\eta; \alpha)$ on $E$, a contradiction" (Section 6, Theorem 4, Step 3) | `False` | `as printed` | Matches the printed contradiction |

## Q7-Herfindahl-Gap: Herfindahl Universal Gap Rational Certificate

- **Source:** `diversity-clocks/diversity-result.md`, Section 6, Theorem 4 (Part 1 and Proof, strict positivity of `c(\alpha)`) and Section 8 (item 8)
- **Lean:** `RelativeArbitrage.DiversityClocks.herfindahl_universal_gap_certificate` (`lean/RelativeArbitrage/DiversityClocks.lean`)
- **Mode:** `verify`

| Source | Lean | Status | Reason |
| :--- | :--- | :--- | :--- |
| -- | `let eta : Rat := 1 / 24; let rStar : Rat := 4 * (eta * eta) + (4 * (eta * eta)) / 2; let gap : Rat := (1 - (1 - eta)) / 2 - rStar` | `Lean-only` | Exact rational arithmetic specialization of `r_*(\eta; \alpha)` and the gap expression at `\alpha = 2, \eta = 1/24`; omits the general `\alpha > 1` witness `\eta_#(\alpha)` and the stochastic proof of `G_2(u_d) - T_d(2) >= c(2)` |
| "at $\alpha = 2$ and $\eta = 1/24$, $\frac{\eta}{2} - 4\eta^2 - 2\eta^2 = \frac{\eta}{2} - 6\eta^2 = \frac{1}{96} > 0$" (Section 6, Theorem 4, Proof) and "$\frac{1 - (1 - \eta)}{2} - 4\eta^2 - 2\eta^2 = \frac{1}{96} > 0$" (Section 8, item 8) | `gap = 1 / 96 âˆ§ (0 : Rat) < 1 / 96` | `as printed` | Matches both the exact rational value `1/96` and strict positivity `0 < 1/96` printed in Sections 6 and 8 |
