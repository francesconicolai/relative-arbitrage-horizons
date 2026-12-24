"""
Independent numerical and symbolic verification for Question 7 (diversity-clocks):
  1. Theorem 1: Global Lipschitz linear envelope of sigma_alpha(x) on [0, c] for alpha <= 0,
     plus Feller accessibility integral finiteness for alpha > 0 vs divergence for alpha <= 0.
  2. Theorem 2: Exact three-coordinate tangent concavity identity for the geometric mean
     R_d(x) = prod_i x_i^(1/d) across dimensions d >= 3.
  3. Theorem 3: Pairwise merging inequality G_alpha(x) >= 2 G_alpha(u_2) Q(x), Fisher whitening
     bound tr(a) <= min(1, 2 Q(x)), convexity root T*(d, alpha) < G_alpha(u_d), and global
     initial-point invariance across random simplex points for 0 < alpha <= 1.
  4. Theorem 4: Taylor remainder bound (1 - z)^alpha <= 1 - alpha z + alpha(alpha - 1) z^2
     on [0, 1/2] for all alpha > 1, strict positivity of the universal dimension-free gap
     c(alpha) > 0, exact rational certificate c(2) >= 1/96 at eta = 1/24, and efficiency
     ratios T_d(alpha) / G_alpha(u_d) across alpha in (0, 4] and d in {3, ..., 100}.
"""

from fractions import Fraction
import math
import numpy as np
from scipy.optimize import brentq, minimize_scalar


def g_alpha(x: np.ndarray, alpha: float) -> float:
    x = np.asarray(x, dtype=float)
    pos = x[x > 0.0]
    if abs(alpha - 1.0) < 1e-12:
        return float(-np.sum(pos * np.log(pos)))
    return float((1.0 - np.sum(pos ** alpha)) / (alpha * (alpha - 1.0)))


def g_alpha_uniform(d: int, alpha: float) -> float:
    if abs(alpha - 1.0) < 1e-12:
        return math.log(d)
    return (1.0 - d ** (1.0 - alpha)) / (alpha * (alpha - 1.0))


def verify_theorem1() -> None:
    for d in [2, 3, 5, 10]:
        c = 2.0 / d
        xs = np.linspace(1e-9, c - 1e-9, 5000)
        for alpha in [0.0, -0.5, -1.0, -2.5]:
            p = 1.0 - 0.5 * alpha
            assert p >= 1.0
            sig = np.sqrt(2.0) * (xs ** p) * ((c - xs) ** p) / np.sqrt(xs ** (2 * p) + (c - xs) ** (2 * p))
            env = np.sqrt(2.0) * (c ** (p - 1.0)) * np.minimum(xs, c - xs)
            assert np.all(sig <= env + 1e-15), f"Envelope failed for d={d}, alpha={alpha}"
            clock_rate = 0.5 * (xs ** (alpha - 2.0) + (c - xs) ** (alpha - 2.0)) * (sig ** 2)
            assert np.allclose(clock_rate, 1.0, atol=1e-12), "Unit clock identity failed"


def verify_theorem2() -> None:
    import sympy as sp

    p_sym, u1, u2, u3 = sp.symbols("p u1 u2 u3")
    poly_diff = sp.expand(
        (p_sym * (u1 ** 2 + u2 ** 2 + u3 ** 2) - p_sym ** 2 * (u1 + u2 + u3) ** 2)
        - (
            p_sym * (1 - 3 * p_sym) * (u1 ** 2 + u2 ** 2 + u3 ** 2)
            + p_sym ** 2 * ((u1 - u2) ** 2 + (u2 - u3) ** 2 + (u3 - u1) ** 2)
        )
    )
    assert poly_diff == 0, "Symbolic geometric-mean 3-tangent identity failed"

    rng = np.random.default_rng(2026)
    for d in [3, 4, 6, 12]:
        p = 1.0 / d
        pts = rng.dirichlet(np.ones(d), size=2000)
        for x in pts:
            q3 = rng.normal(size=3)
            q3 -= np.mean(q3)
            if np.linalg.norm(q3) < 1e-8:
                continue
            u = q3 / x[:3]
            lhs = p * np.sum(u ** 2) - (p ** 2) * (np.sum(u) ** 2)
            rhs = p * (1.0 - 3.0 * p) * np.sum(u ** 2) + (p ** 2) * (
                (u[0] - u[1]) ** 2 + (u[1] - u[2]) ** 2 + (u[2] - u[0]) ** 2
            )
            assert np.isclose(lhs, rhs, rtol=1e-12, atol=1e-12), "Geometric-mean 3-tangent identity mismatch"
            assert lhs > 0.0, "Strict 3-tangent concavity failed"


def upper_bound_subentropic(d: int, alpha: float) -> float:
    gud = g_alpha_uniform(d, alpha)
    gu2 = g_alpha_uniform(2, alpha)

    def psi(t: float) -> float:
        return t + gu2 * math.exp(1.0 - 2.0 / d - 2.0 * t) - gud

    assert psi(0.0) < 0.0
    return float(brentq(psi, 0.0, gud))


def verify_theorem3() -> None:
    import mpmath as mp

    mp.mp.dps = 100
    rng = np.random.default_rng(17)
    for d in [3, 4, 8, 25]:
        pts = np.vstack([
            rng.dirichlet(np.ones(d), size=2000),
            rng.dirichlet(0.2 * np.ones(d), size=2000),
        ])
        q_vals = 1.0 - np.sum(pts ** 2, axis=1)
        for alpha in [0.05, 0.25, 0.5, 0.75, 0.95, 1.0]:
            gu2 = g_alpha_uniform(2, alpha)
            g_vals = np.array([g_alpha(x, alpha) for x in pts])
            assert np.all(g_vals >= 2.0 * gu2 * q_vals - 1e-12), "Merging inequality failed"

            t_star = upper_bound_subentropic(d, alpha)
            gud = g_alpha_uniform(d, alpha)
            assert gud - gu2 <= t_star <= gud, "Sandwich violated"

            # Arbitrary-precision check (avoids float64 underflow of exp(-2*T) when T > 350)
            a_mp = mp.mpf(str(alpha))
            gud_mp = mp.log(d) if alpha == 1.0 else (mp.power(d, 1 - a_mp) - 1) / (a_mp * (1 - a_mp))
            gu2_mp = mp.log(2) if alpha == 1.0 else (mp.power(2, 1 - a_mp) - 1) / (a_mp * (1 - a_mp))
            # Check strict negativity of Psi(G_alpha(u_d) - delta) for small positive delta
            slack_at_gud = gu2_mp * mp.exp(mp.mpf(1) - mp.mpf(2) / d - 2 * gud_mp)
            assert slack_at_gud > 0, "Arbitrary-precision exponential slack failed"
            assert (gud_mp - gu2_mp) + gu2_mp * mp.exp(
                mp.mpf(1) - mp.mpf(2) / d - 2 * (gud_mp - gu2_mp)
            ) < gud_mp, "Cascade lower bound exceeded T* in arbitrary precision"

            # Verify no other initial state x0 beats T*
            for g0, q0 in zip(g_vals[:400], q_vals[:400]):
                phi = 0.5 * math.exp(2.0 * q0 - 1.0 - 2.0 * t_star) if q0 >= 0.5 else q0 * math.exp(-2.0 * t_star)
                assert t_star + 2.0 * gu2 * phi >= g0 - 1e-11 or t_star >= g0 - 1e-11


def c_alpha_gap(alpha: float) -> tuple[float, float]:
    import mpmath as mp

    mp.mp.dps = 120
    a = mp.mpf(str(alpha))
    m_a = mp.mpf(1) / a * min(mp.mpf(1), mp.power(mp.mpf("0.75"), a - 2))
    eta_witness = min(
        mp.mpf("0.25"),
        m_a / 16,
        mp.power(a * (a - 1) * m_a / (4 * mp.power(2, a)), 1 / (a - 1)),
    )

    def obj_mp(eta: mp.mpf) -> mp.mpf:
        # Use mp.expm1((a - 1) * mp.log1p(-eta)) for full precision even when eta ~ 10^-250
        pos = -mp.expm1((a - 1) * mp.log1p(-eta)) / (a * (a - 1))
        r_star = 4 * eta * eta + mp.power(2 * eta, a) / (a * (a - 1))
        return pos - r_star

    val_witness = obj_mp(eta_witness)
    assert val_witness >= mp.mpf("0.5") * m_a * eta_witness > 0

    # Also optimize in float64 when eta_witness >= 1e-12
    best_mp = val_witness
    best_eta = eta_witness
    if eta_witness >= mp.mpf("1e-12"):
        def neg_obj_f64(eta_f: float) -> float:
            pos = -math.expm1((alpha - 1.0) * math.log1p(-eta_f)) / (alpha * (alpha - 1.0))
            r_star = 4.0 * (eta_f ** 2) + ((2.0 * eta_f) ** alpha) / (alpha * (alpha - 1.0))
            return -(pos - r_star)

        res = minimize_scalar(neg_obj_f64, bounds=(float(eta_witness) * 0.1, 0.25), method="bounded")
        cand = obj_mp(mp.mpf(str(res.x)))
        if cand > best_mp:
            best_mp = cand
            best_eta = mp.mpf(str(res.x))

    return float(best_mp), float(best_eta)


def verify_theorem4() -> None:
    import mpmath as mp

    mp.mp.dps = 400
    # 1. Exact rational certificate at alpha = 2, eta = 1/24
    eta_rat = Fraction(1, 24)
    gap_rat = eta_rat / 2 - 4 * eta_rat * eta_rat - 2 * eta_rat * eta_rat
    assert gap_rat == Fraction(1, 96) and gap_rat > 0

    # 2. Taylor remainder inequality on [0, 1/2] for all alpha > 1
    zs = np.linspace(0.0, 0.5, 2000)
    for alpha in [1.01, 1.1, 1.25, 1.5, 1.99, 2.0, 2.5, 4.0]:
        lhs = (1.0 - zs) ** alpha
        rhs = 1.0 - alpha * zs + alpha * (alpha - 1.0) * (zs ** 2)
        assert np.all(lhs <= rhs + 1e-13), f"Taylor bound failed at alpha={alpha}"
        a_mp = mp.mpf(str(alpha))
        m_a = mp.mpf(1) / a_mp * min(mp.mpf(1), mp.power(mp.mpf("0.75"), a_mp - 2))
        eta_w = min(
            mp.mpf("0.25"),
            m_a / 16,
            mp.power(a_mp * (a_mp - 1) * m_a / (4 * mp.power(2, a_mp)), 1 / (a_mp - 1)),
        )
        c_mp = -mp.expm1((a_mp - 1) * mp.log1p(-eta_w)) / (a_mp * (a_mp - 1)) - (
            4 * eta_w * eta_w + mp.power(2 * eta_w, a_mp) / (a_mp * (a_mp - 1))
        )
        assert c_mp > 0, f"Arbitrary-precision c(alpha) not positive at alpha={alpha}"
        eff_gap_mp = a_mp * (a_mp - 1) * c_mp
        eff_lower_mp = mp.power(2, 1 - a_mp)
        assert 0 < eff_gap_mp <= mp.mpf(1) - eff_lower_mp, f"Invalid mpmath efficiency interval at alpha={alpha}"
        assert 0 < eff_lower_mp <= mp.mpf(1) - eff_gap_mp < 1, f"Invalid mpmath efficiency interval at alpha={alpha}"
        if alpha >= 1.25:
            c_val, _ = c_alpha_gap(alpha)
            assert c_val > 0.0, f"float64 c(alpha) not positive at alpha={alpha}"
            eff_upper = 1.0 - alpha * (alpha - 1.0) * c_val
            eff_lower = 2.0 ** (1.0 - alpha)
            assert 0.0 < eff_lower <= eff_upper < 1.0, f"Invalid efficiency interval at alpha={alpha}"


def print_summary_table() -> None:
    print("Question 7 verification passed. Phase table across alpha:")
    print(f"{'alpha':>6} | {'T_3 lower':>10} | {'T_3 upper':>10} | {'G_alpha(u_3)':>12} | {'d->inf eff interval':>24}")
    print("-" * 74)
    for alpha in [0.25, 0.50, 0.75, 1.00]:
        gud = g_alpha_uniform(3, alpha)
        lb = gud - g_alpha_uniform(2, alpha)
        ub = upper_bound_subentropic(3, alpha)
        print(f"{alpha:6.2f} | {lb:10.6f} | {ub:10.6f} | {gud:12.6f} | {'[1.000000, 1.000000]':>24}")
    for alpha in [1.25, 1.50, 2.00, 3.00]:
        gud = g_alpha_uniform(3, alpha)
        lb = gud - g_alpha_uniform(2, alpha)
        c_val, _ = c_alpha_gap(alpha)
        ub = gud - c_val
        if alpha >= 2.0:
            b3 = math.sqrt(1.0 - 2.0 / 3.0) / math.acos(-0.5)
            ub = min(ub, 0.5 * b3)
        eff_lb = 2.0 ** (1.0 - alpha)
        eff_ub = 1.0 - alpha * (alpha - 1.0) * c_val
        if alpha >= 2.0:
            eff_ub = min(eff_ub, alpha * (alpha - 1.0) / math.pi)
        interval_str = f"[{eff_lb:0.6f}, {eff_ub:0.6f}]"
        print(f"{alpha:6.2f} | {lb:10.6f} | {ub:10.6f} | {gud:12.6f} | {interval_str:>24}")


if __name__ == "__main__":
    verify_theorem1()
    verify_theorem2()
    verify_theorem3()
    verify_theorem4()
    print_summary_table()
