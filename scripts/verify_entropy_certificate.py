"""SymPy and numerical checks for Draft E (Entropy horizons, Sections 9, 10, 16)."""

import math
import sympy as sp


def bisect_root(f, lo: float, hi: float) -> float:
    for _ in range(100):
        mid = (lo + hi) / 2
        if f(mid) < 0:
            lo = mid
        else:
            hi = mid
    return (lo + hi) / 2


def check_section_9_roots() -> None:
    r1 = bisect_root(lambda t: t + math.log(2) * math.exp(1 / 3 - 2 * t) - math.log(3), 0.5, 1.1)
    r2 = bisect_root(
        lambda t: t + (16 / 81) * math.log(2) * math.exp(2 - 2 * t) - math.log(3), 0.5, 1.1
    )
    assert 0.955510799 < r1 < 0.955510800, r1
    assert 0.946113878 < r2 < 0.946113879, r2
    print(f"[OK] Section 9 d=3 roots: general={r1:.12f}, sharper={r2:.12f}")


def check_section_10_certificate() -> None:
    x, y, z, a, b, c, t = sp.symbols("x y z a b c t")
    e = x * y + y * z + z * x
    p = x * y * z
    ell = 1 + 12 * e
    prof = p * ell

    qx = x * (y - z) * (ell + 12 * y * z)
    qy = y * (z - x) * (ell + 12 * z * x)
    qz = z * (x - y) * (ell + 12 * x * y)

    assert sp.simplify(qx + qy + qz) == 0
    assert (
        sp.simplify(sp.diff(prof, x) * qx + sp.diff(prof, y) * qy + sp.diff(prof, z) * qz) == 0
    )

    d_expr = sp.simplify(qx ** 2 / x + qy ** 2 / y + qz ** 2 / z)
    h_mat = sp.hessian(prof, (x, y, z))
    q_vec = sp.Matrix([qx, qy, qz])
    n_expr = sp.simplify(-(q_vec.T * h_mat * q_vec)[0] / p)

    e_s, p_s = sp.symbols("e_s p_s")
    d_poly = (
        144 * e_s ** 3
        - 3600 * e_s ** 2 * p_s
        + 24 * e_s ** 2
        + 360 * e_s * p_s
        + e_s
        + 432 * p_s ** 2
        + 39 * p_s
    )
    n_poly = (
        -34560 * e_s ** 4
        + 4896 * e_s ** 3
        + 51840 * e_s ** 2 * p_s
        + 1440 * e_s ** 2
        - 103680 * e_s * p_s ** 2
        - 6048 * e_s * p_s
        + 90 * e_s
        - 4320 * p_s ** 2
        - 864 * p_s
        + 2
    )

    sub_z = {z: 1 - x - y}
    assert sp.simplify(d_expr.subs(sub_z) - d_poly.subs({e_s: e, p_s: p}).subs(sub_z)) == 0
    assert sp.simplify(n_expr.subs(sub_z) - n_poly.subs({e_s: e, p_s: p}).subs(sub_z)) == 0

    ell_s = 1 + 12 * e_s
    c_poly = (
        (ell_s * sp.diff(n_poly, e_s) - 12 * p_s * sp.diff(n_poly, p_s)) * d_poly
        - n_poly * (12 * d_poly + ell_s * sp.diff(d_poly, e_s) - 12 * p_s * sp.diff(d_poly, p_s))
    )

    x0, y0, z0 = a + b + c, b + c, c
    s_sym = a + 2 * b + 3 * c
    e_num = x0 * y0 + y0 * z0 + z0 * x0
    p_num = x0 * y0 * z0
    hom = 0
    for (i, j), coeff in sp.Poly(c_poly, e_s, p_s).terms():
        hom += coeff * (e_num ** i) * (p_num ** j) * (s_sym ** (15 - 2 * i - 3 * j))
    hom_poly = sp.Poly(sp.expand(hom), a, b, c)
    coeffs = [int(v) for v in hom_poly.coeffs()]
    assert len(coeffs) == 133, len(coeffs)
    assert max(coeffs) == -2, max(coeffs)
    assert any(mon[0] == 0 for mon in hom_poly.monoms())
    assert any(mon[1] == 0 for mon in hom_poly.monoms())

    et = 2 * t - 3 * t ** 2
    pt = t ** 2 * (1 - 2 * t)
    ft = pt * (1 + 12 * et)
    ratio_t = sp.simplify(
        ft * n_poly.subs({e_s: et, p_s: pt}) / ((1 + 12 * et) * d_poly.subs({e_s: et, p_s: pt}))
    )
    r_claimed = sp.simplify(ft * (1 / t + 12 * t / (1 + 24 * t - 36 * t ** 2)))
    assert sp.simplify(ratio_t - r_claimed) == 0

    integrand_claimed = 2 * (1 - 3 * t) * (1 + 36 * t - 60 * t ** 2) / (
        (1 - 2 * t) * (1 + 24 * t - 24 * t ** 2)
    )
    assert sp.simplify(sp.diff(ft, t) / r_claimed - integrand_claimed) == 0

    # Composite Simpson quadrature
    n_steps = 100000
    dt = (1 / 3) / n_steps
    f_num = sp.lambdify(t, integrand_claimed, "math")
    acc = f_num(0.0) + f_num(1 / 3)
    for idx in range(1, n_steps):
        acc += (4 if idx % 2 == 1 else 2) * f_num(idx * dt)
    val = acc * dt / 3
    assert 0.541522668 < val < 0.541522670, val
    print(f"[OK] Section 10: 133 negative coeffs (max=-2), integral={val:.12f}")


if __name__ == "__main__":
    check_section_9_roots()
    check_section_10_certificate()
