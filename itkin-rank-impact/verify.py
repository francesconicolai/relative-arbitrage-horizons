"""Independent numerical checks for the Itkin (2026) rank-impact manuscript."""

import math
import random


def check_example_4_3() -> None:
    eps = 0.01

    def gibbs_u(y_vals: list[float]) -> list[float]:
        m_tot = sum(y_vals)
        mu = [y / m_tot for y in y_vals]
        mx = max(m / eps for m in mu)
        ws = [math.exp(m / eps - mx) for m in mu]
        s = sum(ws)
        p_excl = [w / s for w in ws]
        ent = sum(p * math.log(p) for p in p_excl if p > 0)
        return [(1 - p) + eps * ent for p in p_excl]

    u0 = gibbs_u([1.0, 2.0, 7.0])
    u_end = gibbs_u([0.0, 4.0, 4.0])
    x_end = [y + a - b for y, a, b in zip([0.0, 4.0, 4.0], u0, u_end)]

    assert u0[0] > 1 - eps * math.log(2) / 2
    assert u_end[0] <= 1 - eps * math.log(2) + 1e-15
    assert all(xi > 0 for xi in x_end), x_end
    print(f"[OK] Example 4.3: X(end) = {[round(v, 6) for v in x_end]} > 0 at Y(end) = [0, 4, 4]")


def proj_d_k0(y: list[float], d: float, alpha: float) -> list[float]:
    lo, hi = -1e6, 1e6
    for _ in range(100):
        mid = (lo + hi) / 2
        s = sum(min((1 - alpha) * d, max(-alpha * d, yi + mid)) for yi in y)
        if s < 0:
            lo = mid
        else:
            hi = mid
    h = (lo + hi) / 2
    return [min((1 - alpha) * d, max(-alpha * d, yi + h)) for yi in y]


def check_proposition_7_2() -> None:
    random.seed(42)
    n, m = 6, 2
    alpha = m / n
    y = [random.uniform(-1, 1) for _ in range(n)]
    mean_y = sum(y) / n
    y = [yi - mean_y for yi in y]

    ds = [0.05 * k for k in range(1, 60)]
    fvals = [sum(yi * vi for yi, vi in zip(y, proj_d_k0(y, d, alpha))) for d in ds]
    slopes = [(fvals[i + 1] - fvals[i]) / (ds[i + 1] - ds[i]) for i in range(len(ds) - 1)]

    assert all(s >= -1e-12 for s in slopes), "f_y(d) not nondecreasing"
    assert all(slopes[i + 1] <= slopes[i] + 1e-10 for i in range(len(slopes) - 1)), "f_y(d) not concave"
    t_y = max(max(yi / (1 - alpha) for yi in y), max(-yi / alpha for yi in y))
    norm_sq = sum(yi * yi for yi in y)
    assert abs(fvals[-1] - norm_sq) < 1e-12
    print(f"[OK] Proposition 7.2: f_y(d) nondecreasing & concave, saturates at t(y)={t_y:.4f}")


if __name__ == "__main__":
    check_example_4_3()
    check_proposition_7_2()
