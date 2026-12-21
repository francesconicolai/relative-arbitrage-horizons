/-!
# Question 4: Core Algebraic and Discrete Formalization

Machine-checked proofs in pure Lean 4 (over exact rationals `Rat`) of the
algebraic and discrete engines behind Question 4 (Draft F: Observable
restrictions and sharp relative arbitrage horizons):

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

end RelativeArbitrage.Q4
