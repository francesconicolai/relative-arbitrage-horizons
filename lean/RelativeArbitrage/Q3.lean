/-!
# Question 3: Core Algebraic, Geometric, and Polynomial Formalization

Machine-checked proofs in pure Lean 4 (over exact rationals `Rat`) of the
algebraic and polynomial engines behind Question 3 (Draft E: Entropy horizons
and geometric flows):

1. `splitting_game_cancellation`: Exact cancellation of `G_n` at an equal-value
   split in the Section 6 supersolution proof.
2. `fisher_rao_correction_sum_zero`: The Fisher-Rao Levi-Civita correction
   coefficients `q_i^2 / x_i - x_i g` sum to zero on `Δ_3` (Section 8).
3. `section10_tangent_sum_zero`: `q_x + q_y + q_z = 0` for the level-set tangent
   of `F = xyz(1 + 12(xy + yz + zx))`.
4. `section10_tangent_orthogonal_grad`: `DF · q = 0`.
5. `section10_D_identity`: Exact polynomial identity for `D = g_x[q, q]` on `x + y + z = 1`.
6. `section10_branch_ratio_identity`: Exact simplification of `F_t N / (L D)` to
   `R(F_t) = F_t (1/t + 12t / (1 + 24t - 36t^2))` on the maximizing branch.
7. `section10_integrand_identity`: Exact simplification of `F_t' / R(F_t)` to the
   displayed rational integrand in Section 10.
8. `section16_normalization_bounds`: Exact interval bounds `|q_1| ≤ 1/2` and
   `|q_2| ≤ 8/11` on `[0, 1/3]` (Section 16).
9. `large_d_near_ray_schur` and `large_d_away_from_ray_bound`: The two decisive
   Hessian inequalities in the Section 12 large-`d` barrier proof.
-/

namespace RelativeArbitrage.Q3

/-! ### Section 6: Exact G_n cancellation in the splitting-game supersolution step -/

/-- At an equal-value split `GnP + psiP = GnM + psiM` with step size
    `hn = GnX - (GnP + GnM) / 2`, approximate minimality cancels `Gn` identically
    and yields `psiX ≥ (psiP + psiM) / 2 - err`. -/
theorem splitting_game_cancellation
    (UnX UnP GnX GnP GnM psiX psiP psiM hn err : Rat)
    (hstep : hn = GnX - (GnP + GnM) / 2)
    (heq : GnP + psiP = GnM + psiM)
    (hgame : hn + UnP ≤ UnX)
    (hmin : UnX - (GnX + psiX) - err ≤ UnP - (GnP + psiP)) :
    (psiP + psiM) / 2 - err ≤ psiX := by
  grind

/-! ### Section 8: Fisher-Rao Levi-Civita correction coefficients sum to zero -/

/-- On `x1 + x2 + x3 = 1` with positive weights, the Fisher-Rao correction
    coefficients `q_i^2 / x_i - x_i g` (where `g = ∑ q_i^2 / x_i`) sum to zero. -/
theorem fisher_rao_correction_sum_zero
    (x1 x2 x3 q1 q2 q3 : Rat)
    (hsum : x1 + x2 + x3 = 1)
    (_hx1 : x1 ≠ 0) (_hx2 : x2 ≠ 0) (_hx3 : x3 ≠ 0) :
    let g : Rat := q1 * q1 / x1 + q2 * q2 / x2 + q3 * q3 / x3
    (q1 * q1 / x1 - x1 * g) + (q2 * q2 / x2 - x2 * g) + (q3 * q3 / x3 - x3 * g) = 0 := by
  grind

/-! ### Section 10: Three-asset lower-bound polynomial identities -/

def D_poly (e p : Rat) : Rat :=
  144 * e ^ 3 - 3600 * e ^ 2 * p + 24 * e ^ 2 + 360 * e * p + e + 432 * p ^ 2 + 39 * p

def N_poly (e p : Rat) : Rat :=
  -34560 * e ^ 4 + 4896 * e ^ 3 + 51840 * e ^ 2 * p + 1440 * e ^ 2
  - 103680 * e * p ^ 2 - 6048 * e * p + 90 * e - 4320 * p ^ 2 - 864 * p + 2

/-- Tangent vector components sum to zero: `q_x + q_y + q_z = 0`. -/
theorem section10_tangent_sum_zero (x y z : Rat) :
    let e := x * y + y * z + z * x
    let L := 1 + 12 * e
    let qx := x * (y - z) * (L + 12 * y * z)
    let qy := y * (z - x) * (L + 12 * z * x)
    let qz := z * (x - y) * (L + 12 * x * y)
    qx + qy + qz = 0 := by
  grind

/-- Tangent vector is orthogonal to `DF` for `F = xyz(1 + 12(xy + yz + zx))`. -/
theorem section10_tangent_orthogonal_grad (x y z : Rat) :
    let e := x * y + y * z + z * x
    let p := x * y * z
    let L := 1 + 12 * e
    let Fx := y * z * L + 12 * p * (y + z)
    let Fy := z * x * L + 12 * p * (z + x)
    let Fz := x * y * L + 12 * p * (x + y)
    let qx := x * (y - z) * (L + 12 * y * z)
    let qy := y * (z - x) * (L + 12 * z * x)
    let qz := z * (x - y) * (L + 12 * x * y)
    Fx * qx + Fy * qy + Fz * qz = 0 := by
  grind

/-- Exact polynomial identity for `D = q_x^2 / x + q_y^2 / y + q_z^2 / z` on `x + y + z = 1`.
    Since `q_x = x * r_x`, `q_x^2 / x = x * r_x^2`, avoiding division. -/
theorem section10_D_identity (x y z : Rat) (hsum : z = 1 - x - y) :
    let e := x * y + y * z + z * x
    let p := x * y * z
    let L := 1 + 12 * e
    let rx := (y - z) * (L + 12 * y * z)
    let ry := (z - x) * (L + 12 * z * x)
    let rz := (x - y) * (L + 12 * x * y)
    x * rx * rx + y * ry * ry + z * rz * rz = D_poly e p := by
  subst hsum
  dsimp only [D_poly]
  grind

/-- On the maximizing branch `e = 2t - 3t^2`, `p = t^2(1 - 2t)`, the ratio `N / (L D)`
    equals `(1 + 24t - 24t^2) / (t (1 + 24t - 36t^2))` (cleared of denominators). -/
theorem section10_branch_ratio_identity (t : Rat) :
    let e := 2 * t - 3 * t * t
    let p := t * t * (1 - 2 * t)
    let L := 1 + 12 * e
    t * L * N_poly e p = L * D_poly e p * (1 + 24 * t - 24 * t * t) := by
  dsimp only [D_poly, N_poly]
  grind

/-- Exact integrand identity on the maximizing branch:
    With `F_t = t^2(1 - 2t)(1 + 24t - 36t^2)` and
    `R(F_t) = F_t (1 + 24t - 24t^2) / (t (1 + 24t - 36t^2))`,
    the ratio `F_t' / R(F_t)` equals `2(1 - 3t)(1 + 36t - 60t^2) / ((1 - 2t)(1 + 24t - 24t^2))`
    (cleared of denominators). -/
theorem section10_integrand_identity (t : Rat) :
    let dFt :=
      (2 * t - 6 * t * t) * (1 + 24 * t - 36 * t * t) +
      (t * t - 2 * t * t * t) * (24 - 72 * t)
    let denomR := t * (1 - 2 * t) * (1 + 24 * t - 24 * t * t)
    dFt * (1 - 2 * t) * (1 + 24 * t - 24 * t * t) =
      denomR * 2 * (1 - 3 * t) * (1 + 36 * t - 60 * t * t) := by
  grind

/-! ### Section 16: Normalization bounds for exact quadrature -/

/-- On `0 ≤ t ≤ 1/3`, the normalized deviations satisfy
    `-1/2 ≤ 3t - 1/2 ≤ 1/2` and `-8/11 ≤ 1 - (3/11)(1 + 24t - 24t^2) ≤ 8/11`. -/
theorem section16_normalization_bounds (t : Rat) (ht0 : 0 ≤ t) (ht1 : t ≤ 1 / 3) :
    let q1 : Rat := 3 * t - 1 / 2
    let q2 : Rat := 1 - (3 / 11 : Rat) * (1 + 24 * t - 24 * t * t)
    (-(1 / 2 : Rat) ≤ q1 ∧ q1 ≤ (1 / 2 : Rat)) ∧
    (-(8 / 11 : Rat) ≤ q2 ∧ q2 ≤ (8 / 11 : Rat)) := by
  have hquad1 : 0 ≤ t * (1 - t) := Rat.mul_nonneg ht0 (by grind)
  have hquad2 : 0 ≤ (1 / 3 - t) * (2 / 3 - t) := Rat.mul_nonneg (by grind) (by grind)
  grind

/-! ### Section 12: Large-d barrier Hessian inequalities -/

/-- Near the rays (`ℓ ≥ 1`), the Schur-complement coefficient `18ℓ - 200ℓ^2 + 24ℓ^2` is strictly negative. -/
theorem large_d_near_ray_schur (ell : Rat) (hell : 1 ≤ ell) :
    18 * ell - 200 * (ell * ell) + 24 * (ell * ell) < 0 := by
  have hsq : ell ≤ ell * ell := by
    have hmul : 0 ≤ ell * (ell - 1) := Rat.mul_nonneg (by grind) (by grind)
    grind
  grind

/-- Away from the rays (`ε B = 100`), `-1 + 8/(εB) + 24/(εB)^2 < 0`. -/
theorem large_d_away_from_ray_bound :
    (-1 : Rat) + (8 / 100 : Rat) + (24 / 10000 : Rat) < 0 := by
  grind

end RelativeArbitrage.Q3
