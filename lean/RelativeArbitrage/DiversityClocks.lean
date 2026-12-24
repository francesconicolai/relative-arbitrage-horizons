/-!
# Question 7: Power Volatility Clocks and Diversity Portfolio Efficiency

Machine-checked proofs in pure Lean 4 (over exact rationals `Rat`, zero external
dependencies) of the eight deterministic algebraic, geometric, and finite-stopping
cores behind Question 7 (`diversity-clocks/diversity-result.md`, Theorems 1-4):

1. `alpha0_sigma_linear_envelope`: Nonnegativity and linear-envelope bound
   `2 x^2 y^2 ≤ 2 x^2 (x^2 + y^2)` underlying `σ_0(x)^2 ≤ 2 x^2` in Theorem 1.
2. `level_set_tangent_sum_and_orthogonality`: Zero-sum and gradient-orthogonality
   of the three-coordinate skew-gradient `b(x)` in Theorem 2.
3. `geom_mean_three_tangent_concavity`: Exact sum-of-squares decomposition of
   `-D^2 R_d(x)[q, q] / R_d(x)` on three active coordinates in Theorem 2.
4. `geom_mean_three_tangent_strict`: Strict positivity of
   `-D^2 R_d(x)[q, q] / R_d(x)` for every nonzero three-coordinate tangent vector
   whenever `0 < p ≤ 1/3` (`d ≥ 3`) in Theorem 2.
5. `popoviciu_finite_variance_bound`: Discrete Popoviciu variance bound
   `Var_x(z) ≤ (zmax - zmin)^2 / 4 ≤ (zmax^2 + zmin^2) / 2` for arbitrary
   finite support in Theorem 3.
6. `optional_sampling_linear_cancellation`: Exact cancellation of the leading
   `η_0 / (α - 1)` diversity term under stopped martingale expectation in Theorem 4.
7. `markov_stopping_contradiction`: Incompatibility of the optional-sampling
   upper bound `D ≤ r_* / 2` and the Markov lower bound `(1 - pHit) r_0 ≤ D`
   when `pHit ≤ 1/2` and `r_* < r_0` in Theorem 4.
8. `herfindahl_universal_gap_certificate`: Exact rational certificate at
   `α = 2, η = 1/24` yielding `c(2) ≥ 1/96 > 0` in Theorem 4.
-/

namespace RelativeArbitrage.DiversityClocks

private theorem sq_nonneg (x : Rat) : 0 <= x * x := by
  by_cases h : 0 <= x
  · exact Rat.mul_nonneg h h
  · have hn : 0 <= -x := by grind
    have hm := Rat.mul_nonneg hn hn
    grind

private theorem sq_eq_zero (x : Rat) (h : x * x = 0) : x = 0 := by
  by_cases hx : x = 0
  · exact hx
  · by_cases hpos : 0 < x
    · have := Rat.mul_pos hpos hpos
      grind
    · have hneg : 0 < -x := by grind
      have := Rat.mul_pos hneg hneg
      grind

/-! ### Theorem 1: Linear volatility envelope at `α = 0` -/

/-- Algebraic core of `σ_0(x)^2 = 2 x^2 (c - x)^2 / (x^2 + (c - x)^2) ≤ 2 x^2`:
    cleared of denominators, `0 ≤ 2 x^2 y^2 ≤ 2 x^2 (x^2 + y^2)`. -/
theorem alpha0_sigma_linear_envelope (x y : Rat) :
    And (0 <= 2 * (x * x) * (y * y))
        (2 * (x * x) * (y * y) <= 2 * (x * x) * (x * x + y * y)) := by
  have hx2 : 0 <= x * x := sq_nonneg x
  have hy2 : 0 <= y * y := sq_nonneg y
  have hxy : 0 <= (x * x) * (y * y) := Rat.mul_nonneg hx2 hy2
  have hxx : 0 <= (x * x) * (x * x) := Rat.mul_nonneg hx2 hx2
  grind

/-! ### Theorem 2: Three-coordinate skew-gradient and geometric-mean concavity -/

/-- The three-coordinate skew-gradient `b = (g3 - g2, g1 - g3, g2 - g1)` sums to
    zero (tangent to the simplex slice) and is orthogonal to `(g1, g2, g3)`. -/
theorem level_set_tangent_sum_and_orthogonality (g1 g2 g3 : Rat) :
    let b1 := g3 - g2
    let b2 := g1 - g3
    let b3 := g2 - g1
    And (b1 + b2 + b3 = 0) (g1 * b1 + g2 * b2 + g3 * b3 = 0) := by
  grind

/-- Exact sum-of-squares decomposition of `-D^2 R_d(x)[q, q] / R_d(x)` on a
    three-coordinate slice with `u_i = q_i / x_i` and `p = 1 / d`. -/
theorem geom_mean_three_tangent_concavity (p u1 u2 u3 : Rat) :
    p * (u1 * u1 + u2 * u2 + u3 * u3) -
      (p * p) * ((u1 + u2 + u3) * (u1 + u2 + u3)) =
    p * (1 - 3 * p) * (u1 * u1 + u2 * u2 + u3 * u3) +
      (p * p) * ((u1 - u2) * (u1 - u2) + (u2 - u3) * (u2 - u3) +
        (u3 - u1) * (u3 - u1)) := by
  grind

/-- Strict three-coordinate tangential concavity of `R_d` for every `d ≥ 3`
    (`0 < p ≤ 1/3`): for positive weights `x1, x2, x3 > 0` and any nonzero
    tangent `(q1, q2, q3)` with `q1 + q2 + q3 = 0`, setting `u_i = q_i / x_i`
    yields `0 < p ∑ u_i^2 - p^2 (∑ u_i)^2`. -/
theorem geom_mean_three_tangent_strict
    (p x1 x2 x3 q1 q2 q3 : Rat)
    (hp0 : 0 < p)
    (hp3 : 3 * p <= 1)
    (hx1 : 0 < x1) (hx2 : 0 < x2) (hx3 : 0 < x3)
    (hqsum : q1 + q2 + q3 = 0)
    (hqnz : q1 ≠ 0 ∨ q2 ≠ 0 ∨ q3 ≠ 0) :
    let u1 := q1 / x1
    let u2 := q2 / x2
    let u3 := q3 / x3
    0 < p * (u1 * u1 + u2 * u2 + u3 * u3) -
      (p * p) * ((u1 + u2 + u3) * (u1 + u2 + u3)) := by
  dsimp only
  let u1 := q1 / x1
  let u2 := q2 / x2
  let u3 := q3 / x3
  have hid := geom_mean_three_tangent_concavity p u1 u2 u3
  have hu1_sq : 0 <= u1 * u1 := sq_nonneg u1
  have hu2_sq : 0 <= u2 * u2 := sq_nonneg u2
  have hu3_sq : 0 <= u3 * u3 := sq_nonneg u3
  have hp_13 : 0 <= p * (1 - 3 * p) := Rat.mul_nonneg (by grind) (by grind)
  have hterm1 : 0 <= p * (1 - 3 * p) * (u1 * u1 + u2 * u2 + u3 * u3) :=
    Rat.mul_nonneg hp_13 (by grind)
  have hd12 : 0 <= (u1 - u2) * (u1 - u2) := sq_nonneg (u1 - u2)
  have hd23 : 0 <= (u2 - u3) * (u2 - u3) := sq_nonneg (u2 - u3)
  have hd31 : 0 <= (u3 - u1) * (u3 - u1) := sq_nonneg (u3 - u1)
  have hS_ne :
      (u1 - u2) * (u1 - u2) + (u2 - u3) * (u2 - u3) + (u3 - u1) * (u3 - u1) ≠ 0 := by
    intro hS0
    have h12 : u1 - u2 = 0 := sq_eq_zero (u1 - u2) (by grind)
    have h23 : u2 - u3 = 0 := sq_eq_zero (u2 - u3) (by grind)
    have hq1 : q1 = u1 * x1 := by
      dsimp [u1]
      grind
    have hq2 : q2 = u2 * x2 := by
      dsimp [u2]
      grind
    have hq3 : q3 = u3 * x3 := by
      dsimp [u3]
      grind
    have hprod0 : u1 * (x1 + x2 + x3) = 0 := by grind
    have hu1_zero : u1 = 0 := by
      by_cases hu : u1 = 0
      · exact hu
      · by_cases hupos : 0 < u1
        · have := Rat.mul_pos hupos (show 0 < x1 + x2 + x3 by grind)
          grind
        · have huneg : 0 < -u1 := by grind
          have := Rat.mul_pos huneg (show 0 < x1 + x2 + x3 by grind)
          grind
    have hq10 : q1 = 0 := by grind
    have hq20 : q2 = 0 := by grind
    have hq30 : q3 = 0 := by grind
    rcases hqnz with h1 | h2 | h3
    · exact h1 hq10
    · exact h2 hq20
    · exact h3 hq30
  have hS_pos :
      0 < (u1 - u2) * (u1 - u2) + (u2 - u3) * (u2 - u3) + (u3 - u1) * (u3 - u1) := by
    grind
  have hp2_pos : 0 < p * p := Rat.mul_pos hp0 hp0
  have hterm2 :
      0 < (p * p) *
        ((u1 - u2) * (u1 - u2) + (u2 - u3) * (u2 - u3) + (u3 - u1) * (u3 - u1)) :=
    Rat.mul_pos hp2_pos hS_pos
  grind

/-! ### Theorem 3: Discrete Popoviciu variance bound in arbitrary finite dimension -/

def totalMass : List (Prod Rat Rat) -> Rat
  | [] => 0
  | a :: rest => a.1 + totalMass rest

def weightedMean : List (Prod Rat Rat) -> Rat
  | [] => 0
  | a :: rest => a.1 * a.2 + weightedMean rest

def weightedSecondMoment : List (Prod Rat Rat) -> Rat
  | [] => 0
  | a :: rest => a.1 * (a.2 * a.2) + weightedSecondMoment rest

private theorem secondMoment_le_chord
    (zmin zmax : Rat) (xs : List (Prod Rat Rat))
    (hb : forall a, Membership.mem xs a ->
      0 <= a.1 ∧ zmin <= a.2 ∧ a.2 <= zmax) :
    weightedSecondMoment xs <=
      (zmin + zmax) * weightedMean xs - (zmin * zmax) * totalMass xs := by
  induction xs with
  | nil =>
    simp [weightedSecondMoment, weightedMean, totalMass]
    grind
  | cons p rest ih =>
    have hp := hb p List.mem_cons_self
    have hrest : forall a, Membership.mem rest a ->
        0 <= a.1 ∧ zmin <= a.2 ∧ a.2 <= zmax :=
      fun a ha => hb a (List.mem_cons_of_mem p ha)
    have hih := ih hrest
    have hchord : 0 <= (zmax - p.2) * (p.2 - zmin) :=
      Rat.mul_nonneg (by grind) (by grind)
    have hw : 0 <= p.1 * ((zmax - p.2) * (p.2 - zmin)) :=
      Rat.mul_nonneg hp.1 hchord
    simp only [weightedSecondMoment, weightedMean, totalMass]
    grind

/-- For any finite probability distribution `xs` supported in `[zmin, zmax]`,
    its variance `E[Z^2] - (E[Z])^2` is bounded by `(zmax - zmin)^2 / 4`, which
    in turn is at most `(zmax^2 + zmin^2) / 2` (so at most `1 / 2` for any unit
    vector `|z| = 1` in Theorem 3's Fisher whitening step). -/
theorem popoviciu_finite_variance_bound
    (zmin zmax : Rat) (xs : List (Prod Rat Rat))
    (hmass : totalMass xs = 1)
    (hb : forall a, Membership.mem xs a ->
      0 <= a.1 ∧ zmin <= a.2 ∧ a.2 <= zmax) :
    let m := weightedMean xs
    let var := weightedSecondMoment xs - m * m
    And (var <= (zmax - zmin) * (zmax - zmin) / 4)
        ((zmax - zmin) * (zmax - zmin) / 4 <= (zmax * zmax + zmin * zmin) / 2) := by
  dsimp only
  let m := weightedMean xs
  have hchord := secondMoment_le_chord zmin zmax xs hb
  rw [hmass] at hchord
  have hcenter : 0 <= (2 * m - (zmin + zmax)) * (2 * m - (zmin + zmax)) :=
    sq_nonneg (2 * m - (zmin + zmax))
  have hsum_sq : 0 <= (zmax + zmin) * (zmax + zmin) := sq_nonneg (zmax + zmin)
  grind

/-! ### Theorem 4: Two-stopping-time linear cancellation, Markov contradiction, and rational gap -/

/-- Stopped martingale cancellation in Theorem 4 Step 3: when `E[Z_σ | F_τ] = η_0`,
    the linear terms `η_0 / (α - 1)` in `G_α(X_τ)` and `E[G_α(X_σ) | F_τ]` cancel
    identically, leaving `2 η_0^2 + capA * η_0`. -/
theorem optional_sampling_linear_cancellation
    (alpha eta0 Gtau EGsigma EZsigma EZ2 EZa capA : Rat)
    (_halpha : 1 < alpha)
    (htau : Gtau <= eta0 / (alpha - 1))
    (hsigma : EZsigma / (alpha - 1) - EZ2 - EZa <= EGsigma)
    (hmart : EZsigma = eta0)
    (hZ2 : EZ2 <= 2 * eta0 * EZsigma)
    (hZa : EZa <= capA * EZsigma) :
    Gtau - EGsigma <= 2 * (eta0 * eta0) + capA * eta0 := by
  subst hmart
  grind

/-- Contradiction between the optional-sampling duration upper bound `D ≤ r_* / 2`
    and the Markov survival duration lower bound `(1 - pHit) r_0 ≤ D` when
    `pHit ≤ 1 / 2` and `0 < r_* < r_0`. -/
theorem markov_stopping_contradiction
    (D rStar r0 pHit : Rat)
    (hrStar : 0 < rStar)
    (hr0 : rStar < r0)
    (hpHit : pHit <= 1 / 2)
    (hupper : D <= rStar / 2)
    (hlower : (1 - pHit) * r0 <= D) :
    False := by
  have hgap : 0 <= (1 / 2 - pHit) * r0 := Rat.mul_nonneg (by grind) (by grind)
  grind

/-- Exact rational certificate at `α = 2, η = 1 / 24`:
    `(1 - (1 - η)) / 2 - (4 η^2 + 4 η^2 / 2) = 1 / 96 > 0`, giving the PDE-free
    universal gap `G_2(u_d) - T_d(2) ≥ 1 / 96` for all `d ≥ 3`. -/
theorem herfindahl_universal_gap_certificate :
    let eta : Rat := 1 / 24
    let rStar : Rat := 4 * (eta * eta) + (4 * (eta * eta)) / 2
    let gap : Rat := (1 - (1 - eta)) / 2 - rStar
    gap = 1 / 96 ∧ (0 : Rat) < 1 / 96 := by
  grind

end RelativeArbitrage.DiversityClocks
