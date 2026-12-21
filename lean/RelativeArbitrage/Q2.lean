/-!
# Question 2: Core Algebraic and Geometric Formalization

Machine-checked proofs in pure Lean 4 (over exact rationals `Rat`) of the
algebraic and geometric engines behind BOTH results of Question 2
(Overview p. 4; Draft D; Draft F Sections 16-20):

## Theorem 1 (Independent elementary bounds for d ≥ 4, PDE-free)
1. `elem_bound_hessian_strict`: Exact rational check of the tangent Hessian bound
   `-2 * (203/200) + (132/50) * ((203/179)^2 * (4/5)^8 * (1/5)^2 + 2^(-10)) < -2`.
2. `elem_bound_strictly_better_than_quad`: For `d ≥ 4`, the polynomial upper bound
   strictly beats `1 - 1/d` (proved via `u ≤ 1` and `v ≥ 1 - 4^(-11)`).
3. `elem_bound_d4_enclosure`: Exact rational check for `d = 4` that `W(u_4) < 0.7412501`.

## Theorem 2 (Exact simplex formula M_d = √(1 - 2/d) / arccos(-1/(d-1)))
4. `simplex_numerator_identity`: For `d ≠ 0` and `d ≠ 1`,
   `R^4 * (1 - cosα^2) = 1 - 2/d` where `R^2 = 1 - 1/d` and `cosα = -1/(d-1)`.
5. `shared_ray_tangent_balance`: If `sumOther = -ai` and `(d - 1) * cosα = -1`,
   then `sumOther - (d - 1) * cosα * ai = 0`.
6. `nonneg_sum_zero_all_zero`: If a list of nonnegative rationals sums to `0`,
   every element is `0` (so tangent balance forces `Dφ · q_ij = 0` for every `j`).
7. `curvature_tso_bound`: Exact algebraic step in Tso's curvature estimate:
   `Q = k / (h - a)` and `k'' ≤ Q(1/k - h)` imply `Q_t ≤ Q^2 (1 - a k / 2)`.
8. `supersolution_tangent_hessian`: Exact cancellation in Draft D Section 8:
   `P > 0` and `P - H/2 ≤ (P - H)/2 - (1/4) P q` imply `q ≤ -2`.
9. `supersolution_center_hessian`: At the center, `S + (1/2) q r^2 ≤ S - r^2`
   for `r ≠ 0` implies `q ≤ -2`.
-/

namespace RelativeArbitrage.Q2

/-! ### Theorem 1: Independent elementary bounds (PDE-free) -/

/-- Exact rational arithmetic for the tangent Hessian bound on `W(x)` (Overview p. 4). -/
theorem elem_bound_hessian_strict :
    let a : Rat := 203 / 200
    let sumBound : Rat :=
      (203 / 179 : Rat) ^ 2 * (4 / 5 : Rat) ^ 8 * (1 / 5 : Rat) ^ 2 + (1 / 1024 : Rat)
    sumBound < 961 / 100000 ∧ -2 * a + (132 / 50 : Rat) * sumBound < -2 := by
  grind

/-- Strict improvement over the quadratic bound `1 - 1/d` for every `d ≥ 4`:
    Given `u = 1 - 1/d ≤ 1` and `v = 1 - d^(-11) ≥ 1 - 4^(-11)`,
    `(203/200) * u - (1/50) * v < u`. -/
theorem elem_bound_strictly_better_than_quad
    (u v : Rat)
    (hu : u ≤ 1)
    (hv : 1 - (1 / 4 : Rat) ^ 11 ≤ v) :
    (203 / 200 : Rat) * u - (1 / 50 : Rat) * v < u := by
  grind

/-- Exact rational upper enclosure at `d = 4`: `W(u_4) < 0.7412501`. -/
theorem elem_bound_d4_enclosure :
    (203 / 200 : Rat) * (3 / 4 : Rat) - (1 / 50 : Rat) * (1 - (1 / 4 : Rat) ^ 11) <
      (7412501 / 10000000 : Rat) := by
  grind

/-! ### Theorem 2: Exact simplex geometry, Tso bound, and viscosity cancellations -/

/-- Exact algebraic identity behind `R^2 sin α = √(1 - 2/d)`:
    With `R2 = 1 - 1/d` and `cosα = -1/(d - 1)`, we have
    `R2^2 * (1 - cosα^2) = 1 - 2/d` for all `d ≠ 0, d ≠ 1`. -/
theorem simplex_numerator_identity (d : Rat) (hd0 : d ≠ 0) (hd1 : d - 1 ≠ 0) :
    let R2 : Rat := 1 - 1 / d
    let cosA : Rat := -(1 / (d - 1))
    R2 * R2 * (1 - cosA * cosA) = 1 - 2 / d := by
  grind

/-- Shared-ray tangent balance (Draft D, Section 6):
    If `sumOther = -ai` (from `∑ a_j = 0`) and `(d - 1) * cosα = -1`, then the sum
    of the `d - 1` incoming tangent numerators `sumOther - (d - 1) * cosα * ai` is `0`. -/
theorem shared_ray_tangent_balance (ai sumOther dm1 cosA : Rat)
    (hsum : sumOther = -ai)
    (hcos : dm1 * cosA = -1) :
    sumOther - dm1 * cosA * ai = 0 := by
  grind

/-- Sum of a list of rationals. -/
def listSum : List Rat → Rat
  | [] => 0
  | x :: xs => x + listSum xs

/-- If every element of a list of rationals is nonnegative and their sum is `0`,
    then every element is `0` (forces `Dφ · q_ij = 0` at a shared ray). -/
theorem nonneg_sum_zero_all_zero :
    ∀ (xs : List Rat), (∀ x ∈ xs, 0 ≤ x) → listSum xs = 0 → ∀ x ∈ xs, x = 0
  | [], _, _, x, hx => by cases hx
  | a :: rest, hnn, hsum, x, hx => by
    have ha : 0 ≤ a := hnn a (by simp)
    have hrest_nn : ∀ y ∈ rest, 0 ≤ y := fun y hy => hnn y (by simp [hy])
    have hrest_sum_nn : 0 ≤ listSum rest := by
      clear hsum hx ha hnn a x
      induction rest with
      | nil => simp [listSum]
      | cons b bs ih =>
        have hb : 0 ≤ b := hrest_nn b (by simp)
        have hbs : 0 ≤ listSum bs := ih (fun y hy => hrest_nn y (by simp [hy]))
        simp only [listSum]
        grind
    simp only [listSum] at hsum
    have ha0 : a = 0 := by grind
    have hrest0 : listSum rest = 0 := by grind
    rcases List.mem_cons.mp hx with rfl | hmem
    · exact ha0
    · exact nonneg_sum_zero_all_zero rest hrest_nn hrest0 x hmem

/-- Exact algebraic step in Tso's curvature bound (Draft D, Section 4):
    With `k = Q * (h - a)`, `Q ≥ 0`, `k > 0`, and `k'' ≤ Q * (1/k - h)`,
    we have `(1/2) * k * Q * (k'' + k) + (1/2) * Q^2 ≤ Q^2 * (1 - a * k / 2)`. -/
theorem curvature_tso_bound (Q k h a kpp : Rat)
    (hQ : 0 ≤ Q)
    (hk : 0 < k)
    (hdef : k = Q * (h - a))
    (hmax : kpp ≤ Q * (1 / k - h)) :
    (1 / 2 : Rat) * k * Q * (kpp + k) + (1 / 2 : Rat) * Q * Q ≤
      Q * Q * (1 - a * k / 2) := by
  have hne : k ≠ 0 := by grind
  have hkk : k * (1 / k) = 1 := by grind
  have hid :
      Q * Q * (1 - a * k / 2) - ((1 / 2 : Rat) * k * Q * (kpp + k) + (1 / 2 : Rat) * Q * Q) =
        (1 / 2 : Rat) * (k * Q * (Q * (1 / k - h) - kpp)) := by
    grind
  have hkQ : 0 ≤ k * Q := Rat.mul_nonneg (by grind) hQ
  have hmul : 0 ≤ k * Q * (Q * (1 / k - h) - kpp) := Rat.mul_nonneg hkQ (by grind)
  grind

/-- Exact quadratic-coefficient cancellation in the supersolution test (Draft D, Section 8):
    For `P > 0`, `P - H/2 ≤ (P - H)/2 - (1/4) P q` implies `q ≤ -2`. -/
theorem supersolution_tangent_hessian (P H q : Rat)
    (hP : 0 < P)
    (hineq : P - H / 2 ≤ (P - H) / 2 - (1 / 4 : Rat) * P * q) :
    q ≤ -2 := by
  by_cases h : q ≤ -2
  · exact h
  · have hpos : 0 < P * (q + 2) := Rat.mul_pos hP (by grind)
    grind

/-- Center Hessian bound (Draft D, Section 8):
    If `S + (1/2) q r^2 ≤ S - r^2` for `r ≠ 0`, then `q ≤ -2`. -/
theorem supersolution_center_hessian (S q r : Rat)
    (hr : r ≠ 0)
    (hineq : S + (1 / 2 : Rat) * q * (r * r) ≤ S - r * r) :
    q ≤ -2 := by
  have hr2 : 0 < r * r := by
    by_cases h : 0 < r
    · exact Rat.mul_pos h h
    · have hneg : 0 < -r := by grind
      have hmul : 0 < (-r) * (-r) := Rat.mul_pos hneg hneg
      grind
  by_cases h : q ≤ -2
  · exact h
  · have hpos : 0 < (r * r) * (q + 2) := Rat.mul_pos hr2 (by grind)
    grind

end RelativeArbitrage.Q2
