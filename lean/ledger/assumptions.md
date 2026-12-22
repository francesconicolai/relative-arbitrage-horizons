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
