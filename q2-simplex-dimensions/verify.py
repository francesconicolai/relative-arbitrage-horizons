"""Independent numerical checks for Question 2 (Overview p. 4 and Draft D pp. 9-10)."""

import math


def check_independent_d4_bound() -> None:
    a = 203 / 200
    val = (203 / 179) ** 2 * (4 / 5) ** 8 * (1 / 5) ** 2 + 2 ** (-10)
    hess = -2 * a + (132 / 50) * 0.00961
    assert val < 0.00961, f"Expected < 0.00961, got {val}"
    assert hess < -2.0, f"Expected < -2, got {hess}"
    d = 4
    m3 = math.sqrt(3) / (2 * math.pi)
    w_u4 = a * (1 - 1 / d) - (1 / 50) * (1 - d ** (-11))
    print(f"[OK] Overview p. 4 (d=4): [{m3:.7f}, {w_u4:.7f}]")


def td(d: int) -> float:
    return math.sqrt(1 - 2 / d) / math.acos(-1 / (d - 1))


def check_simplex_table_and_asymptotics() -> None:
    expected = {
        3: (0.275664447710896, 0.275664447710897),
        4: (0.370090275711286, 0.370090275711287),
        5: (0.424791125323185, 0.424791125323186),
        6: (0.460736745709523, 0.460736745709524),
        8: (0.505223281404067, 0.505223281404068),
        10: (0.531720668180373, 0.531720668180374),
        20: (0.584361693904420, 0.584361693904421),
        50: (0.615756824947681, 0.615756824947682),
        100: (0.626194606690637, 0.626194606690638),
        1000: (0.635577807473438, 0.635577807473439),
    }
    for d, (lo, hi) in expected.items():
        v = td(d)
        assert lo <= v <= hi, f"d={d}: {v} not in [{lo}, {hi}]"
    lim = 2 / math.pi
    assert 0.636619772367581 <= lim <= 0.636619772367582

    a_pi = 2 / math.pi
    for d in (100, 1000, 10000):
        approx = a_pi - a_pi * (1 + a_pi) / d + a_pi * (a_pi ** 2 - 0.5) / (d ** 2)
        err_scaled = (td(d) - approx) * (d ** 3)
        assert abs(err_scaled + 0.0895) < 0.005, f"Unexpected O(d^-3) coeff: {err_scaled}"
    print("[OK] Draft D pp. 9-10: 15-digit T_d table and asymptotics")


if __name__ == "__main__":
    check_independent_d4_bound()
    check_simplex_table_and_asymptotics()
