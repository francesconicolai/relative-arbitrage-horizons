/-!
# Question 4: Core Algebraic and Discrete Formalization

Machine-checked proofs in pure Lean 4 (exact rationals `Rat` for arithmetic,
an arbitrary linear order for the conditional cutoff argument) of the
algebraic and discrete engines behind Question 4 (Draft F: Observable
restrictions and sharp relative arbitrage horizons) and its extensions:

1. `theorem1_long_only_scaling`: Strict positivity of holdings `θ_i > 0` in
   Theorem 1 eq. (3) for `0 < λ < 1 / (1 + B + 2 Hmax)`.
2. `herfindahl_value_identity` and `herfindahl_holdings_nonneg`: Exact wealth
   and long-only nonnegativity for the Herfindahl concentration rule (Theorem 2).
3. `theorem3_support_expansion`: Exact algebraic expansion of Theorem 3's
   weight-ceiling bound to `Md - 4 δ^2 (Md - B^2)`.
4. `reciprocal_cap_radius_and_angle`: Centered squared radius `1/k - 1/d` and
   nearest-neighbor cosine `1 - d / (k (d - k))` for `K_{1/k}` (Section 7).
5. `eigenvalue_bound_optimization` and `eigenvalue_bound_strict`: Exact
   minimization of `u^2 + (1 - c u)^2 Md` to `Md / (1 + c^2 Md) < Md` (Theorem 10).
6. `finite_rebalancing_telescope`: Exact discrete squared-distance telescoping
   identity of Section 13 eq. (5).
7. Theorem 6 (expected concentration): arbitrary finite weight lists,
   finite-support expectation at the floor, endpoint gain, splice and clock
   bounds, equivalent-mixture estimate, and conditional cutoff dichotomy.
8. Bounded pricing kernels extension: necessary horizon bound, mixture bound,
   expected-shortfall gain lower bound, and squared Young's inequality step.
9. Peak concentration extension: Schur-complement positivity equivalence on
   the three-stock simplex.
-/

namespace RelativeArbitrage.Q4

/-! ### Theorem 1: Long-only scaling of separating polynomial trading rule -/

/-- If `0 < lam`, `-B ≤ G`, `-2 * Hmax ≤ tilt`, and `lam * (1 + B + 2 * Hmax) < 1`,
    then `θ = (1 + lam * G) + lam * tilt > 0`. -/
theorem theorem1_long_only_scaling
    (lam G B tilt Hmax : Rat)
    (hlam : 0 < lam)
    (hG : -B ≤ G)
    (htilt : -2 * Hmax ≤ tilt)
    (hscale : lam * (1 + B + 2 * Hmax) < 1) :
    0 < (1 + lam * G) + lam * tilt := by
  have h1 : 0 ≤ lam * (G + B) := Rat.mul_nonneg (by grind) (by grind)
  have h2 : 0 ≤ lam * (tilt + 2 * Hmax) := Rat.mul_nonneg (by grind) (by grind)
  grind

/-! ### Theorem 2: Herfindahl concentration budget rule -/

/-- Exact value identity `∑ θ_i μ_i = 1 + A + H0 - H(μ)` on `Δ_3`. -/
theorem herfindahl_value_identity (μ1 μ2 μ3 A H0 : Rat) (hsum : μ1 + μ2 + μ3 = 1) :
    let H := μ1 * μ1 + μ2 * μ2 + μ3 * μ3
    let θ1 := 1 + A + H0 + H - 2 * μ1
    let θ2 := 1 + A + H0 + H - 2 * μ2
    let θ3 := 1 + A + H0 + H - 2 * μ3
    θ1 * μ1 + θ2 * μ2 + θ3 * μ3 = 1 + A + H0 - H := by
  grind

/-- Nonnegativity of each holding `θ_1 = A + H0 + (μ1 - 1)^2 + μ2^2 + μ3^2 ≥ 0`. -/
theorem herfindahl_holdings_nonneg (μ1 μ2 μ3 A H0 : Rat) (hA : 0 ≤ A) (hH0 : 0 ≤ H0) :
    let H := μ1 * μ1 + μ2 * μ2 + μ3 * μ3
    0 ≤ 1 + A + H0 + H - 2 * μ1 := by
  have hs1 : 0 ≤ (μ1 - 1) * (μ1 - 1) := by
    by_cases h : 0 ≤ μ1 - 1
    · exact Rat.mul_nonneg h h
    · have hn : 0 ≤ -(μ1 - 1) := by grind
      have hm := Rat.mul_nonneg hn hn
      grind
  have hs2 : 0 ≤ μ2 * μ2 := by
    by_cases h : 0 ≤ μ2
    · exact Rat.mul_nonneg h h
    · have hn : 0 ≤ -μ2 := by grind
      have hm := Rat.mul_nonneg hn hn
      grind
  have hs3 : 0 ≤ μ3 * μ3 := by
    by_cases h : 0 ≤ μ3
    · exact Rat.mul_nonneg h h
    · have hn : 0 ≤ -μ3 := by grind
      have hm := Rat.mul_nonneg hn hn
      grind
  grind

/-! ### Theorem 3 & Section 7: Weight ceilings and reciprocal caps -/

/-- Exact algebraic expansion in Theorem 3 (Draft F, p. 7):
    With `C = (1 - 2δ) R`, `e = 2δ B`, `B = R cb`, `Md = R^2 sb cb / b`, `B2 = R^2 cb^2`,
    we have `e^2 + 2 e C (sb / b) + C^2 (sb cb / b) = Md - 4 δ^2 (Md - B2)`. -/
theorem theorem3_support_expansion (R δ sb cb b : Rat) (_hb : b ≠ 0) :
    let B := R * cb
    let B2 := B * B
    let Md := R * R * sb * cb / b
    let C := (1 - 2 * δ) * R
    let e := 2 * δ * B
    e * e + 2 * e * C * (sb / b) + C * C * (sb * cb / b) =
      Md - 4 * δ * δ * (Md - B2) := by
  grind

/-- Centered squared radius and nearest-neighbor cosine for the reciprocal-cap
    polytope `K_{1/k}` (Draft F, Section 7). -/
theorem reciprocal_cap_radius_and_angle (d k : Rat)
    (hd : d ≠ 0) (hk : k ≠ 0) (hdk : d - k ≠ 0) :
    let Rk2 : Rat := k * (1 / k - 1 / d) ^ 2 + (d - k) * (1 / d) ^ 2
    let inner : Rat := (k - 1) / (k * k) - 1 / d
    Rk2 = 1 / k - 1 / d ∧ inner / Rk2 = 1 - d / (k * (d - k)) := by
  have h1 : k * (1 / k - 1 / d) ^ 2 + (d - k) * (1 / d) ^ 2 = 1 / k - 1 / d := by grind
  have hRk2ne : 1 / k - 1 / d ≠ 0 := by
    intro hzero
    have : d - k = 0 := by grind
    exact hdk this
  constructor
  · exact h1
  · rw [h1]
    grind

/-! ### Theorem 10: Quantitative eigenvalue-ceiling optimization -/

/-- At `u = c * Md / (1 + c^2 * Md)`, `u^2 + (1 - c * u)^2 * Md = Md / (1 + c^2 * Md)`. -/
theorem eigenvalue_bound_optimization (c Md : Rat) (hden : 1 + c * c * Md ≠ 0) :
    let u := c * Md / (1 + c * c * Md)
    u * u + (1 - c * u) * (1 - c * u) * Md = Md / (1 + c * c * Md) := by
  grind

/-- Strict reduction `Md / (1 + c^2 * Md) < Md` for `c > 0` and `Md > 0`. -/
theorem eigenvalue_bound_strict (c Md : Rat) (hc : 0 < c) (hMd : 0 < Md) :
    Md / (1 + c * c * Md) < Md := by
  have hc2 : 0 < c * c := Rat.mul_pos hc hc
  have hc2M : 0 < c * c * Md := Rat.mul_pos hc2 hMd
  have hden : 0 < 1 + c * c * Md := by grind
  have hnum : 0 < c * c * Md * Md := Rat.mul_pos hc2M hMd
  by_cases h : Md / (1 + c * c * Md) < Md
  · exact h
  · have hmul : 0 ≤ (Md / (1 + c * c * Md) - Md) * (1 + c * c * Md) :=
      Rat.mul_nonneg (by grind) (by grind)
    have hdenne : 1 + c * c * Md ≠ 0 := by grind
    have hcancel : (Md / (1 + c * c * Md) - Md) * (1 + c * c * Md) = -(c * c * Md * Md) := by grind
    grind

/-! ### Section 13: Finite-rebalancing discrete squared-distance telescope -/

/-- Discrete active gain `-2 ∑ (x_k - c)(x_{k+1} - x_k)` along a path. -/
def quadGain (c : Rat) : Rat → List Rat → Rat
  | _, [] => 0
  | x0, x1 :: rest => -2 * (x0 - c) * (x1 - x0) + quadGain c x1 rest

/-- Realized sum of squared increments `∑ (x_{k+1} - x_k)^2`. -/
def quadSumSq : Rat → List Rat → Rat
  | _, [] => 0
  | x0, x1 :: rest => (x1 - x0) * (x1 - x0) + quadSumSq x1 rest

/-- Terminal value of a path starting at `x0`. -/
def pathLast : Rat → List Rat → Rat
  | x0, [] => x0
  | _, x1 :: rest => pathLast x1 rest

/-- Exact pathwise trading identity (Draft F, Section 13 eq. (5)):
    `-2 ∑ (x_k - c) Δx_k = ∑ (Δx_k)^2 + (x_0 - c)^2 - (x_N - c)^2`. -/
theorem finite_rebalancing_telescope (c x0 : Rat) (xs : List Rat) :
    quadGain c x0 xs =
      quadSumSq x0 xs + (x0 - c) * (x0 - c) -
        (pathLast x0 xs - c) * (pathLast x0 xs - c) := by
  induction xs generalizing x0 with
  | nil =>
    simp [quadGain, quadSumSq, pathLast]
    grind
  | cons x1 rest ih =>
    simp only [quadGain, quadSumSq, pathLast]
    rw [ih x1]
    grind

/-! ### Theorem 6: Expected concentration (one observation and running maximum)

The scalar `u` is `1 / d`. A list has `d` entries, so `uniformMass u xs = 1`
expresses `d * u = 1` without coercions. The Herfindahl index is `sqDist 0 xs`.
-/

def totalWeight : List Rat -> Rat
  | [] => 0
  | x :: xs => x + totalWeight xs

def uniformMass (u : Rat) : List Rat -> Rat
  | [] => 0
  | _ :: xs => u + uniformMass u xs

def sqDist (u : Rat) : List Rat -> Rat
  | [] => 0
  | x :: xs => (x - u) * (x - u) + sqDist u xs

def allUniform (u : Rat) : List Rat -> Prop
  | [] => True
  | x :: xs => And (x = u) (allUniform u xs)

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

private theorem sqDist_expand (u : Rat) (xs : List Rat) :
    sqDist u xs = sqDist 0 xs - 2 * u * totalWeight xs + u * uniformMass u xs := by
  induction xs with
  | nil =>
    simp [sqDist, totalWeight, uniformMass]
    grind
  | cons x rest ih =>
    simp only [sqDist, totalWeight, uniformMass]
    rw [ih]
    grind

/-- Sum of squares about the uniform point, in any finite dimension. -/
theorem herfindahl_centering (u : Rat) (xs : List Rat)
    (hm : totalWeight xs = 1) (hu : uniformMass u xs = 1) :
    sqDist 0 xs = u + sqDist u xs := by
  have hexp := sqDist_expand u xs
  grind

/-- A squared distance vanishes exactly when every entry equals `u`. -/
theorem sqDist_zero_iff (u : Rat) (xs : List Rat) :
    And (0 <= sqDist u xs) (Iff (sqDist u xs = 0) (allUniform u xs)) := by
  induction xs with
  | nil =>
    simp [sqDist, allUniform]
  | cons x rest ih =>
    rcases ih with ⟨hnn, hiff⟩
    have hsq : 0 <= (x - u) * (x - u) := sq_nonneg (x - u)
    refine ⟨by simp only [sqDist]; grind, ?_⟩
    simp only [sqDist, allUniform]
    constructor
    · intro hzero
      have h1 : (x - u) * (x - u) = 0 := by grind
      have h2 : sqDist u rest = 0 := by grind
      have hxu : x - u = 0 := sq_eq_zero (x - u) h1
      exact ⟨by grind, hiff.mp h2⟩
    · rintro ⟨hxu, hrest⟩
      have h2 : sqDist u rest = 0 := hiff.mpr hrest
      grind

/-- The minimum over all weight lists of the specified dimension is `u`. -/
theorem herfindahl_minimum (u : Rat) (xs : List Rat)
    (hm : totalWeight xs = 1) (hu : uniformMass u xs = 1) :
    And (u <= sqDist 0 xs) (Iff (sqDist 0 xs = u) (allUniform u xs)) := by
  have hc := herfindahl_centering u xs hm hu
  rcases sqDist_zero_iff u xs with ⟨hnn, hiff⟩
  refine ⟨by grind, ?_⟩
  constructor
  · intro h
    exact hiff.mp (by grind)
  · intro hall
    have h0 := hiff.mpr hall
    grind

/-- Finite law represented by pairs `(probability, statistic)`. -/
def weightedMean : List (Prod Rat Rat) -> Rat
  | [] => 0
  | a :: xs => a.1 * a.2 + weightedMean xs

private theorem weightedMean_ge_floor (u : Rat) (xs : List (Prod Rat Rat))
    (hb : forall a, Membership.mem xs a -> And (0 <= a.1) (u <= a.2)) :
    And (u * totalWeight (xs.map Prod.fst) <= weightedMean xs)
        (weightedMean xs = u * totalWeight (xs.map Prod.fst) ->
          forall a, Membership.mem xs a -> 0 < a.1 -> a.2 = u) := by
  induction xs with
  | nil =>
    refine ⟨by simp [totalWeight, weightedMean], ?_⟩
    intro _ a hmem
    cases hmem
  | cons p rest ih =>
    have hp : And (0 <= p.1) (u <= p.2) := hb p List.mem_cons_self
    have hrest : forall a, Membership.mem rest a -> And (0 <= a.1) (u <= a.2) :=
      fun a ha => hb a (List.mem_cons_of_mem p ha)
    rcases ih hrest with ⟨hle, heq⟩
    have hstep : 0 <= p.1 * (p.2 - u) := Rat.mul_nonneg hp.1 (by grind)
    refine ⟨by simp only [List.map, totalWeight, weightedMean]; grind, ?_⟩
    intro htot a hmem hpos
    simp only [List.map, totalWeight, weightedMean] at htot
    have hp_eq : p.1 * p.2 = u * p.1 := by grind
    have hrest_eq : weightedMean rest = u * totalWeight (rest.map Prod.fst) := by grind
    rcases List.mem_cons.mp hmem with rfl | hmem_rest
    · have hne : a.1 ≠ 0 := by grind
      grind
    · exact heq hrest_eq a hmem_rest hpos

/-- If the expectation is at most the pointwise lower bound `u`, the
    statistic equals `u` on every atom with strictly positive mass. -/
theorem finite_expectation_at_floor (u : Rat) (xs : List (Prod Rat Rat))
    (hmass : totalWeight (xs.map Prod.fst) = 1)
    (hb : forall a, Membership.mem xs a -> And (0 <= a.1) (u <= a.2))
    (hcap : weightedMean xs <= u) :
    And (weightedMean xs = u) (forall a, Membership.mem xs a -> 0 < a.1 -> a.2 = u) := by
  rcases weightedMean_ge_floor u xs hb with ⟨hle, heq⟩
  have hmean : weightedMean xs = u := by grind
  exact ⟨hmean, heq (by grind)⟩

/-- Once concentration equals `u`, even a nonuniform start yields a gain
    of at least `alpha * S` at the observation. -/
theorem herfindahl_stop_gain (u alpha S H0 Hobs : Rat)
    (ha : 0 < alpha) (hS : 0 < S) (h0 : u <= H0) (hobs : Hobs = u) :
    And (1 < 1 + alpha * S) (1 + alpha * S <= 1 + alpha * S + H0 - Hobs) := by
  have hpos : 0 < alpha * S := Rat.mul_pos ha hS
  grind

/-- Each coordinate of the continuation is bounded away from zero. -/
theorem splice_coordinate_floor (u r c z x : Rat)
    (hc : 0 < c) (hr : r < (1 - c) * u) (hz : u - r <= z) (hx : 0 <= x) :
    And (0 < (1 - c) * u - r) ((1 - c) * u - r <= z + c * (x - u)) := by
  have hcx : 0 <= c * x := Rat.mul_nonneg (by grind) hx
  grind

/-- After the switch, the independent path is sampled inside its lifetime
    and the sum of the two trace contributions is exactly `s`. -/
theorem splice_clock (c L S sigma s : Rat)
    (hc : 0 < c) (hL : S < c * c * L)
    (h0 : 0 <= sigma) (h1 : sigma <= s) (h2 : s <= S) :
    let D := (s - sigma) / (c * c)
    And (0 <= D) (And (D < L) (sigma + c * c * D = s)) := by
  have hc2 : 0 < c * c := Rat.mul_pos hc hc
  have hc2ne : c * c ≠ 0 := by grind
  have hsum : sigma + c * c * ((s - sigma) / (c * c)) = s := by grind
  have hDnn : 0 <= (s - sigma) / (c * c) := by
    by_cases h : 0 <= (s - sigma) / (c * c)
    · exact h
    · have hneg : 0 < -((s - sigma) / (c * c)) := by grind
      have hmul := Rat.mul_pos hc2 hneg
      grind
  have hDL : (s - sigma) / (c * c) < L := by
    by_cases h : (s - sigma) / (c * c) < L
    · exact h
    · have hge : 0 <= (s - sigma) / (c * c) - L := by grind
      have hmul := Rat.mul_nonneg (by grind : 0 <= c * c) hge
      grind
  exact ⟨hDnn, hDL, hsum⟩

/-- Given any positive radius bound `R` and cap in `(u, 1]`, choose a radius
    and a strictly positive mixing probability with room to spare. -/
theorem strict_slack_parameters (u h R : Rat)
    (hu : 0 <= u) (hh : u < h) (h1 : h <= 1) (hR : 0 < R) :
    Exists fun r : Rat => Exists fun eps : Rat =>
      And (0 < r) (And (r < R) (And (0 < eps) (And (eps < 1)
        (u + r * r + eps * (1 - u) < h)))) := by
  let d : Rat := h - u
  let eps : Rat := d / 3
  let r : Rat := if R / 2 <= d / 3 then R / 2 else d / 3
  refine ⟨r, eps, ?_, ?_, ?_, ?_, ?_⟩
  · by_cases hcmp : R / 2 <= d / 3 <;> simp only [r, hcmp, ↓reduceIte] <;> grind
  · by_cases hcmp : R / 2 <= d / 3 <;> simp only [r, hcmp, ↓reduceIte] <;> grind
  · grind
  · grind
  · have hr_pos : 0 < r := by
      by_cases hcmp : R / 2 <= d / 3 <;> simp only [r, hcmp, ↓reduceIte] <;> grind
    have hr_le : r <= d / 3 := by
      by_cases hcmp : R / 2 <= d / 3 <;> simp only [r, hcmp, ↓reduceIte] <;> grind
    have hrr1 : 0 <= (d / 3 - r) * r := Rat.mul_nonneg (by grind) (by grind)
    have hrr2 : 0 <= (d / 3) * (1 / 3 - r) := Rat.mul_nonneg (by grind) (by grind)
    have hepsu : 0 <= eps * u := Rat.mul_nonneg (by grind) hu
    grind

/-- The conditional mean on the small-ball event is at most `u + r^2`.
    The unconditioned mean is at most one. Bound the mean under the mixture. -/
theorem mixture_strict_cap (u h r eps onEvent overall : Rat)
    (hr : 0 < r) (he : 0 < eps) (he1 : eps < 1)
    (hsmall : onEvent <= u + r * r) (hmax : overall <= 1)
    (hbudget : u + r * r + eps * (1 - u) < h) :
    let m := (1 - eps) * onEvent + eps * overall
    And (m <= u + r * r + eps * (1 - u)) (m < h) := by
  have h1 : 0 <= (1 - eps) * (u + r * r - onEvent) := Rat.mul_nonneg (by grind) (by grind)
  have h2 : 0 <= eps * (1 - overall) := Rat.mul_nonneg (by grind) (by grind)
  have hr2 : 0 < r * r := Rat.mul_pos hr hr
  have h3 : 0 < eps * (r * r) := Rat.mul_pos he hr2
  grind

section Cutoff

variable {A : Type} [OfNat A 0] [LE A] [LT A]

/-- No assertion is required at the cutoff. -/
def IsCutoff (feasible : A -> Prop) (M : A) : Prop :=
  And (0 <= M)
    (And (forall S : A, 0 < S -> feasible S -> S <= M)
         (forall S : A, 0 < S -> S < M -> feasible S))

variable [Std.IsLinearOrder A] [Std.LawfulOrderLT A] [DecidableLT A]

/-- Conditional order argument for either statistic. Here `attain S b`
    means a no-arbitrage witness at `S` with physical expectation `b`.
    The paper proves the three hypotheses: `M` is an upper bound on
    horizons, every attained mean exceeds `u`, and the infimum is `u`
    at each positive `S` below `M`. The cutoff need not be rational. -/
theorem cap_horizon_dichotomy (attain : A -> A -> Prop) (M u h : A)
    (hM : 0 <= M)
    (upper : forall S b, 0 < S -> attain S b -> S <= M)
    (strict : forall S b, 0 < S -> attain S b -> u < b)
    (infimum : forall S, 0 < S -> S < M ->
      forall a, (forall b, attain S b -> a <= b) -> a <= u) :
    IsCutoff (fun S => Exists fun b => And (attain S b) (b <= h))
      (if u < h then M else 0) := by
  by_cases huh : u < h
  · simp only [huh, ↓reduceIte, IsCutoff]
    refine ⟨hM, ?_, ?_⟩
    · rintro S hS ⟨b, hatt, _⟩
      exact upper S b hS hatt
    · intro S hS hSM
      apply Classical.byContradiction
      intro hno
      have hlb : forall b, attain S b -> h <= b := by
        intro b hatt
        have hnotle : ¬ (b <= h) := fun hbh => hno ⟨b, hatt, hbh⟩
        rcases Std.IsLinearPreorder.le_total b h with hbh | hhb
        · exact absurd hbh hnotle
        · exact hhb
      have hhu : h <= u := infimum S hS hSM h hlb
      have hlt : u <= h ∧ ¬ (h <= u) := (Std.LawfulOrderLT.lt_iff u h).mp huh
      exact hlt.2 hhu
  · simp only [huh, ↓reduceIte, IsCutoff]
    refine ⟨Std.IsPreorder.le_refl 0, ?_, ?_⟩
    · rintro S hS ⟨b, hatt, hbh⟩
      have hub : u < b := strict S b hS hatt
      have hlt : u <= b ∧ ¬ (b <= u) := (Std.LawfulOrderLT.lt_iff u b).mp hub
      have huh_le : u <= h := Std.IsPreorder.le_trans u b h hlt.1 hbh
      have hnot_hu : ¬ (h <= u) := fun hhu => hlt.2 (Std.IsPreorder.le_trans b h u hbh hhu)
      exact absurd ((Std.LawfulOrderLT.lt_iff u h).mpr ⟨huh_le, hnot_hu⟩) huh
    · intro S hS hS0
      have h1 : 0 <= S ∧ ¬ (S <= 0) := (Std.LawfulOrderLT.lt_iff 0 S).mp hS
      have h2 : S <= 0 ∧ ¬ (0 <= S) := (Std.LawfulOrderLT.lt_iff S 0).mp hS0
      exact absurd h2.1 h1.2

end Cutoff

/-! ### Bounded pricing kernels extension -/

/-- Necessary horizon bound under a pricing kernel bounded by `K >= 1`:
    `alpha * S <= EQ <= K * EP <= K * (h - m)`. -/
theorem bounded_kernel_necessary_bound (K alpha S EQ EP h m : Rat)
    (hK : 1 <= K)
    (h1 : alpha * S <= EQ)
    (h2 : EQ <= K * EP)
    (h3 : EP <= h - m) :
    alpha * S <= K * (h - m) := by
  have h4 : 0 <= K * (h - m - EP) := Rat.mul_nonneg (by grind) (by grind)
  grind

/-- Mixture upper bound under a pricing kernel bounded by `K >= 1`:
    `(1 / K) * EQ + (1 - 1 / K) * EN <= (alpha * S) / K + (1 - 1 / K) * (r * r)`. -/
theorem bounded_kernel_mixture_bound (K alpha S EQ EN r : Rat)
    (hK : 1 <= K)
    (hQ : EQ <= alpha * S)
    (hN : EN <= r * r) :
    (1 / K) * EQ + (1 - 1 / K) * EN <= (alpha * S) / K + (1 - 1 / K) * (r * r) := by
  have hKpos : 0 < K := by grind
  have hKne : K ≠ 0 := by grind
  have hinv_nn : 0 <= 1 / K := by
    by_cases h : 0 <= 1 / K
    · exact h
    · have hneg : 0 < -(1 / K) := by grind
      have hmul := Rat.mul_pos hKpos hneg
      have hcancel : K * (-(1 / K)) = -1 := by grind
      grind
  have hcomp_nn : 0 <= 1 - 1 / K := by
    by_cases h : 0 <= 1 - 1 / K
    · exact h
    · have hneg : 0 < -(1 - 1 / K) := by grind
      have hmul := Rat.mul_pos hKpos hneg
      have hcancel : K * (-(1 - 1 / K)) = 1 - K := by grind
      grind
  have h1 : 0 <= (1 / K) * (alpha * S - EQ) := Rat.mul_nonneg hinv_nn (by grind)
  have h2 : 0 <= (1 - 1 / K) * (r * r - EN) := Rat.mul_nonneg hcomp_nn (by grind)
  have hdiff :
      ((alpha * S) / K + (1 - 1 / K) * (r * r)) - ((1 / K) * EQ + (1 - 1 / K) * EN) =
        (1 / K) * (alpha * S - EQ) + (1 - 1 / K) * (r * r - EN) := by
    grind
  grind

/-- Expected-shortfall gain lower bound: given `0 <= F0` and `EZD <= B`,
    `alpha * S - B <= alpha * S + F0 - EZD`. -/
theorem bounded_kernel_es_gain_lower (alpha S F0 EZD B : Rat)
    (hF0 : 0 <= F0)
    (hB : EZD <= B) :
    alpha * S - B <= alpha * S + F0 - EZD := by
  grind

/-- Exact squared rational form of Young's inequality step
    `4 * sqrt(3) * delta^(3/2) * |a| <= 2 * delta * |a|^2 + 6 * delta^2`:
    `48 * delta ^ 3 * a ^ 2 <= (2 * delta * a ^ 2 + 6 * delta ^ 2) ^ 2`. -/
theorem bounded_kernel_young_step (delta a : Rat) :
    48 * delta ^ 3 * a ^ 2 <= (2 * delta * a ^ 2 + 6 * delta ^ 2) ^ 2 := by
  have hsq : 0 <= (2 * delta * a ^ 2 - 6 * delta ^ 2) * (2 * delta * a ^ 2 - 6 * delta ^ 2) :=
    sq_nonneg _
  have heq :
      (2 * delta * a ^ 2 + 6 * delta ^ 2) ^ 2 - 48 * delta ^ 3 * a ^ 2 =
        (2 * delta * a ^ 2 - 6 * delta ^ 2) * (2 * delta * a ^ 2 - 6 * delta ^ 2) := by
    grind
  grind

/-! ### Peak concentration extension (three-stock simplex) -/

/-- Schur-complement positivity equivalence on the three-stock simplex:
    for `D = jth^2 - 2 j > 0`, `D * (4 * (py + p^2) - 2 * j) - (2 * jth * p)^2 > 0`
    holds if and only if `py > j / 2 + (2 * j / D) * p^2`. -/
theorem peak_schur_complement_iff (j jth p py : Rat)
    (hD : 0 < jth * jth - 2 * j) :
    let D := jth * jth - 2 * j
    Iff (0 < D * (4 * (py + p * p) - 2 * j) - (2 * jth * p) * (2 * jth * p))
        (j / 2 + (2 * j / D) * (p * p) < py) := by
  let D := jth * jth - 2 * j
  have hDne : D ≠ 0 := by grind
  have h4D : 0 < 4 * D := by grind
  have hfac :
      D * (4 * (py + p * p) - 2 * j) - (2 * jth * p) * (2 * jth * p) =
        (4 * D) * (py - (j / 2 + (2 * j / D) * (p * p))) := by
    grind
  constructor
  · intro hlhs
    by_cases hrhs : j / 2 + (2 * j / D) * (p * p) < py
    · exact hrhs
    · have hle : 0 <= (j / 2 + (2 * j / D) * (p * p)) - py := by grind
      have hmul := Rat.mul_nonneg (by grind : 0 <= 4 * D) hle
      grind
  · intro hrhs
    have hmul := Rat.mul_pos h4D (by grind : 0 < py - (j / 2 + (2 * j / D) * (p * p)))
    grind

end RelativeArbitrage.Q4
