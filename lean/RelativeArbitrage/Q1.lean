/-!
# Question 1: Core Algebraic and Pathwise Formalization

Machine-checked proofs in pure Lean 4 (over exact rationals `Rat`) of the
finite-dimensional algebraic and discrete pathwise engines behind Question 1
(Larsson and Ruf 2021, Section 6; Drafts A, B, and C):

1. Self-financing holdings in planar triangle coordinates (`self_financing_value`,
   `self_financing_increment`).
2. Long-only holdings from spatial concavity (`long_only_from_concavity`).
3. Guaranteed terminal gain lower bound (`guaranteed_gain_lower_bound`).
4. Vovk adjacent-grid squared-displacement difference identity (`vovk_diff_increment`).
5. Vovk square-identity telescoping hedge (`vovk_square_telescope`,
   `vovk_hedge_nonneg`, `vovk_hedge_payoff`).
6. Static quadratic portfolio gain at a vertex (`quadratic_gain_at_vertex`,
   `quadratic_tie_at_two_thirds`, `quadratic_loss_below_two_thirds`).
-/

namespace RelativeArbitrage.Q1

/-- A 2D planar vector with exact rational coordinates. -/
structure Vec2 where
  x : Rat
  y : Rat
  deriving DecidableEq, Repr

def Vec2.add (a b : Vec2) : Vec2 := ⟨a.x + b.x, a.y + b.y⟩
def Vec2.sub (a b : Vec2) : Vec2 := ⟨a.x - b.x, a.y - b.y⟩
def Vec2.smul (c : Rat) (a : Vec2) : Vec2 := ⟨c * a.x, c * a.y⟩
def Vec2.dot (a b : Vec2) : Rat := a.x * b.x + a.y * b.y
def Vec2.normSq (a : Vec2) : Rat := a.x * a.x + a.y * a.y

/-- 1. Self-financing value identity:
    If `μ1 + μ2 + μ3 = 1` and `X = μ1 v1 + μ2 v2 + μ3 v3`, then the holdings
    `θ_i = V + h · (v_i - X)` satisfy `θ1 μ1 + θ2 μ2 + θ3 μ3 = V`. -/
theorem self_financing_value
    (V μ1 μ2 μ3 : Rat) (h v1 v2 v3 : Vec2)
    (hsum : μ1 + μ2 + μ3 = 1) :
    let X : Vec2 :=
      ⟨μ1 * v1.x + μ2 * v2.x + μ3 * v3.x,
       μ1 * v1.y + μ2 * v2.y + μ3 * v3.y⟩
    let θ1 := V + Vec2.dot h (Vec2.sub v1 X)
    let θ2 := V + Vec2.dot h (Vec2.sub v2 X)
    let θ3 := V + Vec2.dot h (Vec2.sub v3 X)
    θ1 * μ1 + θ2 * μ2 + θ3 * μ3 = V := by
  dsimp only [Vec2.dot, Vec2.sub]
  grind

/-- 2. Self-financing increment identity:
    If `dμ1 + dμ2 + dμ3 = 0`, then the holdings `θ_i = V + h · (v_i - X)` satisfy
    `θ1 dμ1 + θ2 dμ2 + θ3 dμ3 = h · (dμ1 v1 + dμ2 v2 + dμ3 v3)`. -/
theorem self_financing_increment
    (V dμ1 dμ2 dμ3 : Rat) (h X v1 v2 v3 : Vec2)
    (hdsum : dμ1 + dμ2 + dμ3 = 0) :
    let dX : Vec2 :=
      ⟨dμ1 * v1.x + dμ2 * v2.x + dμ3 * v3.x,
       dμ1 * v1.y + dμ2 * v2.y + dμ3 * v3.y⟩
    let θ1 := V + Vec2.dot h (Vec2.sub v1 X)
    let θ2 := V + Vec2.dot h (Vec2.sub v2 X)
    let θ3 := V + Vec2.dot h (Vec2.sub v3 X)
    θ1 * dμ1 + θ2 * dμ2 + θ3 * dμ3 = Vec2.dot h dX := by
  dsimp only [Vec2.dot, Vec2.sub]
  grind

/-- 3. Long-only holdings from spatial concavity:
    If `V = F_X + Γ`, `Γ ≥ 0`, `F_vi > 0`, and concavity gives
    `F_vi ≤ F_X + h · (v_i - X)`, then `θ_i = V + h · (v_i - X) > 0`. -/
theorem long_only_from_concavity
    (V F_X F_vi Γ tilt : Rat)
    (hV : V = F_X + Γ)
    (hΓ : 0 ≤ Γ)
    (hFpos : 0 < F_vi)
    (hconc : F_vi ≤ F_X + tilt) :
    0 < V + tilt := by
  grind

/-- 4. Guaranteed terminal gain lower bound (Theorem 1):
    If `V_T = F_T + Γ_T`, `V_0 = F_0`, `Γ_T ≥ 0`, `F_0 ≤ 1 - eM`, `F_T ≥ 1 - ecT`,
    and `ecT < eM`, then `V_T - V_0 ≥ eM - ecT > 0`. -/
theorem guaranteed_gain_lower_bound
    (V0 VT F0 FT ΓT eM ecT : Rat)
    (hV0 : V0 = F0)
    (hVT : VT = FT + ΓT)
    (hΓ : 0 ≤ ΓT)
    (hF0 : F0 ≤ 1 - eM)
    (hFT : 1 - ecT ≤ FT)
    (hgap : ecT < eM) :
    eM - ecT ≤ VT - V0 ∧ 0 < VT - V0 := by
  grind

/-- 5. Vovk adjacent-grid difference identity (Draft C, Section 9):
    For anchors `am, am1`, the difference `D(X) = |X - am1|^2 - |X - am|^2`
    has exact linear increment `D(X') - D(X) = 2 (am - am1) · (X' - X)`. -/
theorem vovk_diff_increment (am am1 X X' : Vec2) :
    (Vec2.normSq (Vec2.sub X' am1) - Vec2.normSq (Vec2.sub X' am)) -
    (Vec2.normSq (Vec2.sub X am1) - Vec2.normSq (Vec2.sub X am)) =
    Vec2.dot (Vec2.smul 2 (Vec2.sub am am1)) (Vec2.sub X' X) := by
  dsimp only [Vec2.normSq, Vec2.sub, Vec2.dot, Vec2.smul]
  grind

/-- Discrete trading gain `2 ∑ D_k (D_{k+1} - D_k)` along a sequence of differences. -/
def vovkGain : Rat → List Rat → Rat
  | _, [] => 0
  | d0, d1 :: rest => 2 * d0 * (d1 - d0) + vovkGain d1 rest

/-- Realized sum of squared increments `∑ (D_{k+1} - D_k)^2`. -/
def vovkQuadVar : Rat → List Rat → Rat
  | _, [] => 0
  | d0, d1 :: rest => (d1 - d0) * (d1 - d0) + vovkQuadVar d1 rest

/-- Terminal value of a sequence starting at `d0`. -/
def lastVal : Rat → List Rat → Rat
  | d0, [] => d0
  | _, d1 :: rest => lastVal d1 rest

/-- 6. Exact Vovk square-identity telescoping formula:
    `2 ∑ D_k ΔD_k = D_N^2 - D_0^2 - ∑ (ΔD_k)^2`. -/
theorem vovk_square_telescope (d0 : Rat) (ds : List Rat) :
    vovkGain d0 ds =
      (lastVal d0 ds) * (lastVal d0 ds) - d0 * d0 - vovkQuadVar d0 ds := by
  induction ds generalizing d0 with
  | nil =>
    simp [vovkGain, vovkQuadVar, lastVal]
    grind
  | cons d1 rest ih =>
    simp only [vovkGain, vovkQuadVar, lastVal]
    rw [ih d1]
    grind

/-- 7. Nonnegativity and payoff guarantee of the Vovk square-identity hedge:
    Starting from `D_0 = 0` with initial capital `C ≥ ∑ (ΔD_k)^2`,
    terminal wealth `C + vovkGain 0 ds` is at least `D_N^2 ≥ 0`. -/
theorem vovk_hedge_payoff (C : Rat) (ds : List Rat)
    (hC : vovkQuadVar 0 ds ≤ C) :
    let dN := lastVal 0 ds
    dN * dN ≤ C + vovkGain 0 ds ∧ 0 ≤ C + vovkGain 0 ds := by
  have htel := vovk_square_telescope 0 ds
  have hsq : 0 ≤ lastVal 0 ds * lastVal 0 ds := by
    by_cases h : 0 ≤ lastVal 0 ds
    · exact Rat.mul_nonneg h h
    · have hneg : 0 ≤ -lastVal 0 ds := by grind
      have hmul : 0 ≤ (-lastVal 0 ds) * (-lastVal 0 ds) := Rat.mul_nonneg hneg hneg
      grind
  grind

/-- 8. Static quadratic portfolio gain at a vertex (Theorem 2 sharpness):
    With `R^2 = 2/3` and `Q(x) = R^2 - |x|^2`, starting at `0` (`|X_0|^2 = 0`)
    and finishing at a vertex (`|X_T|^2 = 2/3`) with trace `A_T = T`, the gain
    `k (Q(X_T) - Q(X_0) + A_T)` equals `k (T - 2/3)`. -/
theorem quadratic_gain_at_vertex (k T : Rat) :
    let R2 : Rat := 2 / 3
    let Q0 : Rat := R2 - 0
    let QT : Rat := R2 - R2
    k * (QT - Q0 + T) = k * (T - 2 / 3) := by
  grind

/-- At `T = 2/3`, the quadratic portfolio ties the vertex market (zero gain). -/
theorem quadratic_tie_at_two_thirds (k : Rat) :
    let R2 : Rat := 2 / 3
    k * ((R2 - R2) - (R2 - 0) + (2 / 3)) = 0 := by
  grind

/-- For `T < 2/3` and `k > 0`, the quadratic portfolio strictly loses on the vertex market. -/
theorem quadratic_loss_below_two_thirds (k T : Rat) (hk : 0 < k) (hT : T < 2 / 3) :
    let R2 : Rat := 2 / 3
    k * ((R2 - R2) - (R2 - 0) + T) < 0 := by
  have hdiff : T - 2 / 3 < 0 := by grind
  have hmul : k * (T - 2 / 3) < k * 0 := by
    have : 0 < k * (2 / 3 - T) := Rat.mul_pos hk (by grind)
    grind
  grind

end RelativeArbitrage.Q1
