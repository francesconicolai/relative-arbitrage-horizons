/-!
# Itkin (2026, Remark 4.3): Core Algebraic and Discrete Formalization

Machine-checked proofs in pure Lean 4 (over exact rationals `Rat`) of the
algebraic and discrete engines behind *Rank portfolios with endogenous price
impact*:

1. `two_asset_clipping_optimality`: `p = clip(-B/L, 0, 1)` minimizes `v * (B + L * p)`
   over `v ∈ [0, 1]` (Section 2, eq. (2.2)).
2. `pair_sum_trace_identity`: Two-asset orthogonal-projector pair-sum formula (3.4).
3. `discrete_linear_book_identity`: Forward implication from discrete rebalancing (6.1)
   to linear-book block execution `(q - q⁻)ᵀ (Y⁻ + D(q - q⁻)/2) = 0`.
4. `round_trip_M_squared_identity`: Exact expansion `M^2 = C^2 + 4d(U - C) + R^2 - (R + dθ)^2`
   (Theorem 6.1).
5. `martingale_financing_drag`: At exit (`θ = 0`), `U_end = C` implies
   `C (V_end - 1) = -d (V_end - 1)^2 ≤ 0` (Section 6.2).
6. `cash_settlement_identity`: Frozen-book cash settlement `qᵀ Y - (d/2) ‖q‖^2 = U - 3d/2`
   for `n = 3` (Section 7).
7. `ou_financing_identity`: Financing identity `qᵀ X + (d/2) ‖q - 1‖^2 = C + A + vᵀ R + ‖v‖^2/(2p)`
   in Theorem 7.1 (`n = 3`).
8. `free_set_slope_in_bounds`: `-α ≤ (α L - (1 - α) H) / F ≤ 1 - α` in Proposition 7.2.
-/

namespace RelativeArbitrage.RankImpact

/-- Clip `x` to `[0, 1]`. -/
def clip01 (x : Rat) : Rat :=
  if x < 0 then 0 else if 1 < x then 1 else x

/-! ### Section 2: Two-asset clipping optimality -/

/-- For `L > 0`, `p = clip01 (-B / L)` minimizes `v * (B + L * p)` over `v ∈ [0, 1]`. -/
theorem two_asset_clipping_optimality (B L v : Rat)
    (hL : 0 < L) (hv0 : 0 ≤ v) (hv1 : v ≤ 1) :
    let p := clip01 (-B / L)
    let g := B + L * p
    (0 ≤ p ∧ p ≤ 1) ∧ p * g ≤ v * g := by
  dsimp only [clip01]
  by_cases h1 : -B / L < 0
  · simp only [h1, ↓reduceIte]
    have hBpos : 0 < B := by
      by_cases hb : 0 < B
      · exact hb
      · have hLne : L ≠ 0 := by grind
        have hcancel : (-B / L) * L = -B := by grind
        have hneg : 0 < (-(-B / L)) * L := Rat.mul_pos (by grind) hL
        grind
    have hmul : 0 ≤ v * B := Rat.mul_nonneg hv0 (by grind)
    grind
  · simp only [h1, ↓reduceIte]
    by_cases h2 : 1 < -B / L
    · simp only [h2, ↓reduceIte]
      have hBL : B + L < 0 := by
        have hpos : 0 < (-B / L - 1) * L := Rat.mul_pos (by grind) hL
        have hLne : L ≠ 0 := by grind
        have hcancel : (-B / L - 1) * L = -B - L := by grind
        grind
      have hmul : 0 ≤ (1 - v) * (-(B + L)) := Rat.mul_nonneg (by grind) (by grind)
      grind
    · simp only [h2, ↓reduceIte]
      have hLne : L ≠ 0 := by grind
      have hg0 : B + L * (-B / L) = 0 := by grind
      rw [hg0]
      grind

/-! ### Section 3: Two-asset orthogonal-projector pair-sum formula (3.4) -/

/-- Exact two-asset pair-sum identity in eq. (3.4):
    `v1^2/D1 + v2^2/D2 - (v1/D1 + v2/D2)^2 / (1/D1 + 1/D2) = (v1 - v2)^2 / (D1 D2 (1/D1 + 1/D2))`. -/
theorem pair_sum_trace_identity (D1 D2 v1 v2 : Rat)
    (hD1 : D1 ≠ 0) (hD2 : D2 ≠ 0) (hsum : 1 / D1 + 1 / D2 ≠ 0) :
    v1 * v1 / D1 + v2 * v2 / D2 -
      (v1 / D1 + v2 / D2) * (v1 / D1 + v2 / D2) / (1 / D1 + 1 / D2) =
      ((v1 - v2) * (v1 - v2) / (D1 * D2)) / (1 / D1 + 1 / D2) := by
  grind

/-! ### Section 6.1: Exact discrete linear-book block execution (6.1) -/

/-- Expanding `F(c, X, b) = (q⁻)ᵀ X + (1/2) ‖q⁻ - b‖_D^2` gives exact linear-book
    execution `(q - q⁻)ᵀ (Y⁻ + D(q - q⁻)/2) = 0` (for 2 assets, general `D1, D2`). -/
theorem discrete_linear_book_identity
    (X1 X2 b1 b2 D1 D2 q1 q2 qm1 qm2 : Rat)
    (hEq : q1 * X1 + q2 * X2 + (1 / 2 : Rat) * (D1 * (q1 - b1) ^ 2 + D2 * (q2 - b2) ^ 2) =
           qm1 * X1 + qm2 * X2 + (1 / 2 : Rat) * (D1 * (qm1 - b1) ^ 2 + D2 * (qm2 - b2) ^ 2)) :
    let Ym1 := X1 + D1 * (qm1 - b1)
    let Ym2 := X2 + D2 * (qm2 - b2)
    (q1 - qm1) * (Ym1 + (1 / 2 : Rat) * D1 * (q1 - qm1)) +
    (q2 - qm2) * (Ym2 + (1 / 2 : Rat) * D2 * (q2 - qm2)) = 0 := by
  grind

/-! ### Section 6.2: Two-stock round-trip M^2 identity and martingale drag -/

/-- Exact quadratic expansion in Theorem 6.1:
    `M^2 = C^2 + 4 d (U - C) + R^2 - (R + d θ)^2`. -/
theorem round_trip_M_squared_identity (C R d q1 q2 : Rat) :
    let X1 := (C + R) / 2
    let X2 := (C - R) / 2
    let qbar := (q1 + q2) / 2
    let θ := q1 - q2
    let U := q1 * X1 + q2 * X2 + (d / 2) * ((q1 - 1) ^ 2 + (q2 - 1) ^ 2)
    let M := C + 2 * d * (qbar - 1)
    M * M = C * C + 4 * d * (U - C) + R * R - (R + d * θ) * (R + d * θ) := by
  grind

/-- At exit (`q1 = q2 = Vend`), `U_end - C = C (Vend - 1) + d (Vend - 1)^2`, so
    `U_end = C` with `d ≥ 0` implies `C (Vend - 1) ≤ 0`. -/
theorem martingale_financing_drag (C d Vend : Rat)
    (hd : 0 ≤ d)
    (hU : C * Vend + d * (Vend - 1) * (Vend - 1) = C) :
    C * (Vend - 1) = -d * (Vend - 1) * (Vend - 1) ∧ C * (Vend - 1) ≤ 0 := by
  have hsq : 0 ≤ (Vend - 1) * (Vend - 1) := by
    by_cases h : 0 ≤ Vend - 1
    · exact Rat.mul_nonneg h h
    · have hn : 0 ≤ -(Vend - 1) := by grind
      have hm := Rat.mul_nonneg hn hn
      grind
  have hmul : 0 ≤ d * ((Vend - 1) * (Vend - 1)) := Rat.mul_nonneg hd hsq
  grind

/-! ### Section 7: Cash settlement, OU financing, and free-set slope bounds -/

/-- Frozen-book cash settlement identity for `n = 3` (`b = 1`, `Y_i = X_i + d(q_i - 1)`):
    `qᵀ Y - (d/2) ‖q‖^2 = U - 3d/2`. -/
theorem cash_settlement_identity (X1 X2 X3 q1 q2 q3 d : Rat) :
    let Y1 := X1 + d * (q1 - 1)
    let Y2 := X2 + d * (q2 - 1)
    let Y3 := X3 + d * (q3 - 1)
    let U := q1 * X1 + q2 * X2 + q3 * X3 + (d / 2) * ((q1 - 1) ^ 2 + (q2 - 1) ^ 2 + (q3 - 1) ^ 2)
    q1 * Y1 + q2 * Y2 + q3 * Y3 - (d / 2) * (q1 * q1 + q2 * q2 + q3 * q3) =
      U - (3 / 2 : Rat) * d := by
  grind

/-- OU financing identity in Theorem 7.1 for `n = 3`:
    With `q_i = 1 + s + v_i`, `∑ v_i = 0`, `X_i = C/3 + R_i`, `∑ R_i = 0`, and
    `C s + (3d/2) s^2 = A + ((pinv - d)/2) ‖v‖^2`, we have
    `qᵀ X + (d/2) ‖q - 1‖^2 = C + A + vᵀ R + (pinv/2) ‖v‖^2`. -/
theorem ou_financing_identity
    (C d s A pinv R1 R2 R3 v1 v2 v3 : Rat)
    (hR : R1 + R2 + R3 = 0)
    (hv : v1 + v2 + v3 = 0)
    (hs : C * s + (3 / 2 : Rat) * d * s * s =
            A + ((pinv - d) / 2) * (v1 * v1 + v2 * v2 + v3 * v3)) :
    let X1 := C / 3 + R1
    let X2 := C / 3 + R2
    let X3 := C / 3 + R3
    let q1 := 1 + s + v1
    let q2 := 1 + s + v2
    let q3 := 1 + s + v3
    q1 * X1 + q2 * X2 + q3 * X3 + (d / 2) * ((q1 - 1) ^ 2 + (q2 - 1) ^ 2 + (q3 - 1) ^ 2) =
      C + A + (v1 * R1 + v2 * R2 + v3 * R3) + (pinv / 2) * (v1 * v1 + v2 * v2 + v3 * v3) := by
  grind

/-- Free-set slope bound in Proposition 7.2:
    With `H + L + F = n`, `F > 0`, `n > 0`, `α = m / n`, `H ≤ m`, and `L ≤ n - m`,
    `h' = (α L - (1 - α) H) / F` satisfies `-α ≤ h' ≤ 1 - α`. -/
theorem free_set_slope_in_bounds (n m H L F : Rat)
    (hn : 0 < n) (hF : 0 < F)
    (hsum : H + L + F = n)
    (hH : H ≤ m) (hL : L ≤ n - m) :
    let α := m / n
    let dh := (α * L - (1 - α) * H) / F;
    (-α) ≤ dh ∧ dh ≤ 1 - α := by
  have hnne : n ≠ 0 := by grind
  have hFne : F ≠ 0 := by grind
  constructor
  · by_cases h : -(m / n) ≤ (m / n * L - (1 - m / n) * H) / F
    · exact h
    · have hneg : 0 < (-(m / n) - (m / n * L - (1 - m / n) * H) / F) * F :=
        Rat.mul_pos (by grind) hF
      have hcancel : (-(m / n) - (m / n * L - (1 - m / n) * H) / F) * F =
          (H - m) := by grind
      grind
  · by_cases h : (m / n * L - (1 - m / n) * H) / F ≤ 1 - m / n
    · exact h
    · have hpos : 0 < ((m / n * L - (1 - m / n) * H) / F - (1 - m / n)) * F :=
        Rat.mul_pos (by grind) hF
      have hcancel : ((m / n * L - (1 - m / n) * H) / F - (1 - m / n)) * F =
          L - (n - m) := by grind
      grind

end RelativeArbitrage.RankImpact
