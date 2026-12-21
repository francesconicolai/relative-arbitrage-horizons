/-!
# Question 1: Core Algebraic and Pathwise Formalization

Machine-checked proofs in pure Lean 4 (over exact rationals `Rat`) of the
finite-dimensional algebraic and discrete pathwise engines behind Question 1
(Larsson and Ruf 2021, Section 6; Drafts A, B, and C), covering BOTH proofs
of Theorem 1 plus the sharpness of Theorem 2:

## Shared self-financing geometry
1. `self_financing_value`, `self_financing_increment`: planar holdings identities.

## Proof 1 (Curve-shortening arrival time + exponential generator)
2. `long_only_from_concavity`: spatial concavity implies positive holdings.
3. `guaranteed_gain_lower_bound`: terminal gain lower bound `eM - ecT > 0`.
4. `vovk_diff_increment`, `vovk_square_telescope`, `vovk_hedge_payoff`:
   discrete pathwise Vovk square-identity hedge on adjacent grids.

## Proof 2 (Brownian exit times on binary trees, Draft B Section 9)
5. `exit_midpoint_convexity`: `p(x+h) + p(x-h) ≥ 2 c p(x)` (`c ≥ 1`) implies midpoint convexity.
6. `exit_second_diff_lower_bound`: `cosh(√(2a) h) ≥ 1 + a h^2` gives `(p(x+h) - 2p(x) + p(x-h))/h^2 ≥ 2 a p(x)`.
7. `exit_tree_compensator_nonneg`: `D^2 p_ε ≥ 2 a p_ε I` implies nonnegative compensator for `1 - (1/2) e^{-aA} p_ε`.
8. `exit_tree_long_only`: convexity and `p_ε ≤ 1`, `e^{-aA} ≤ 1` imply holdings `≥ 1/2 > 0`.
9. `exit_tree_gain_lower_bound`: `δ e^{-aS} ≤ p_ε ≤ 1` implies `V_T - V_0 ≥ (δ e^{-aS} - e^{-aT})/2 > 0`.

## Theorem 2 (Sharpness of T = 2/3 for static quadratic generation)
10. `quadratic_gain_at_vertex`, `quadratic_tie_at_two_thirds`, `quadratic_loss_below_two_thirds`.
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

/-! ### Shared self-financing geometry -/

/-- Self-financing value identity:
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

/-- Self-financing increment identity:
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

/-! ### Proof 1: Curve-shortening arrival time + exponential generator -/

/-- Long-only holdings from spatial concavity:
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

/-- Guaranteed terminal gain lower bound (Proof 1 of Theorem 1):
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

/-- Vovk adjacent-grid difference identity (Draft C, Section 9):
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

/-- Exact Vovk square-identity telescoping formula:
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

/-- Nonnegativity and payoff guarantee of the Vovk square-identity hedge:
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

/-! ### Proof 2: Brownian exit times on binary trees (Draft B, Section 9) -/

/-- Midpoint convexity from the binary-tree exit inequality:
    Since `cosh(√(2a) h) ≥ 1`, `pPlus + pMinus ≥ 2 c pMid` with `c ≥ 1` and
    `pMid ≥ 0` implies `pMid ≤ (pPlus + pMinus) / 2`. -/
theorem exit_midpoint_convexity
    (pMid pPlus pMinus c : Rat)
    (hp : 0 ≤ pMid)
    (hc : 1 ≤ c)
    (htree : 2 * c * pMid ≤ pPlus + pMinus) :
    2 * pMid ≤ pPlus + pMinus := by
  have hmul : 0 ≤ (c - 1) * pMid := Rat.mul_nonneg (by grind) hp
  grind

/-- Centered second-difference lower bound from `cosh(√(2a) h) ≥ 1 + a h^2`:
    If `pPlus + pMinus ≥ 2 (1 + a h^2) pMid`, then
    `pPlus - 2 pMid + pMinus ≥ 2 a h^2 pMid` (so dividing by `h^2` gives `≥ 2 a pMid`). -/
theorem exit_second_diff_lower_bound
    (pMid pPlus pMinus a h : Rat)
    (htree : 2 * (1 + a * (h * h)) * pMid ≤ pPlus + pMinus) :
    2 * a * (h * h) * pMid ≤ pPlus - 2 * pMid + pMinus := by
  grind

/-- Nonnegative compensator for `F(A, x) = 1 - (1/2) e^{-aA} p_ε(x)`:
    With `eA = e^{-aA} > 0`, `F_A = (1/2) a eA p_ε`, and spatial second derivative
    `D2F = -(1/2) eA H` where `H ≥ 2 a p_ε`, the drift `-F_A - (1/2) D2F` is nonnegative. -/
theorem exit_tree_compensator_nonneg
    (a eA pEps H : Rat)
    (heA : 0 < eA)
    (hHess : 2 * a * pEps ≤ H) :
    let FA := (1 / 2 : Rat) * a * eA * pEps
    let D2F := -((1 / 2 : Rat) * eA * H)
    0 ≤ -FA - (1 / 2 : Rat) * D2F := by
  have hmul : 0 ≤ eA * (H - 2 * a * pEps) := Rat.mul_nonneg (by grind) (by grind)
  grind

/-- Long-only holdings for `F(A, x) = 1 - (1/2) e^{-aA} p_ε(x)`:
    If `p_ε` is convex (`p_vi ≥ p_X + dpTilt`), `0 ≤ eA ≤ 1`, `p_vi ≤ 1`, and `Γ ≥ 0`,
    then `θ_i = (1 - (1/2) eA p_X) + Γ - (1/2) eA dpTilt ≥ 1/2 > 0`. -/
theorem exit_tree_long_only
    (eA pX pVi dpTilt Γ : Rat)
    (heA0 : 0 ≤ eA)
    (heA1 : eA ≤ 1)
    (hpVi : pVi ≤ 1)
    (hΓ : 0 ≤ Γ)
    (hconv : pX + dpTilt ≤ pVi) :
    let F_X := 1 - (1 / 2 : Rat) * eA * pX
    let tilt := -((1 / 2 : Rat) * eA * dpTilt)
    (1 / 2 : Rat) ≤ F_X + Γ + tilt := by
  have h1 : 0 ≤ eA * (pVi - pX - dpTilt) := Rat.mul_nonneg heA0 (by grind)
  have h2 : 0 ≤ eA * (1 - pVi) := Rat.mul_nonneg heA0 (by grind)
  grind

/-- Guaranteed terminal gain lower bound (Proof 2 of Theorem 1):
    For `F(A, x) = 1 - (1/2) e^{-aA} p_ε(x)` with `δ e^{-aS} ≤ p_ε(x) ≤ 1`,
    `V_0 = 1 - (1/2) p_ε(X_0)`, `V_T = 1 - (1/2) e^{-aT} p_ε(X_T) + Γ_T`, `Γ_T ≥ 0`,
    and `e^{-aT} < δ e^{-aS}`, we have `V_T - V_0 ≥ (δ e^{-aS} - e^{-aT}) / 2 > 0`. -/
theorem exit_tree_gain_lower_bound
    (p0 pT ΓT δeS eT : Rat)
    (hp0 : δeS ≤ p0)
    (hpT : pT ≤ 1)
    (heT : 0 ≤ eT)
    (hΓ : 0 ≤ ΓT)
    (hgap : eT < δeS) :
    let V0 := 1 - (1 / 2 : Rat) * p0
    let VT := 1 - (1 / 2 : Rat) * eT * pT + ΓT
    (δeS - eT) / 2 ≤ VT - V0 ∧ 0 < VT - V0 := by
  have h1 : 0 ≤ eT * (1 - pT) := Rat.mul_nonneg heT (by grind)
  grind

/-! ### Theorem 2: Sharpness of T = 2/3 for static quadratic generation -/

/-- Static quadratic portfolio gain at a vertex (Theorem 2 sharpness):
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
  have hmul : 0 < k * (2 / 3 - T) := Rat.mul_pos hk (by grind)
  grind

end RelativeArbitrage.Q1
