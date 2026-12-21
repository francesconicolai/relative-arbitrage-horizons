"""Independent numerical checks for Larsson-Ruf Q1-Q4 and the drawdown note."""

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


def check_draft_f_examples() -> None:
    # Four-name reciprocal cap K_{1/2}
    a2 = math.acos(1 - 4 / (2 * 2))
    m_half = (0.5 - 0.25) * math.sin(a2) / a2
    assert abs(m_half - 1 / (2 * math.pi)) < 1e-15

    # Synthetic cosine ledger (Draft F, p. 15)
    xs = [
        [0.2 + 0.032 * math.cos(2 * math.pi * i / 5 + 2 * math.pi * k / 3) for i in range(5)]
        for k in range(61)
    ]
    h_vals = [sum(x * x for x in row) for row in xs]
    d_val = sum(sum((xs[k][i] - xs[k - 1][i]) ** 2 for i in range(5)) for k in range(1, 61))
    l_val = sum(
        math.sqrt(sum((xs[k][i] - xs[k - 1][i]) ** 2 for i in range(5))) for k in range(1, 61)
    )
    assert abs(min(h_vals) - 0.20256) < 1e-12 and abs(max(h_vals) - 0.20256) < 1e-12
    assert abs(d_val - 0.4608) < 1e-12
    assert abs(l_val - 5.258137) < 1e-6
    print("[OK] Draft F: K_{1/2} cap and synthetic cosine ledger")


def check_drawdown_table() -> None:
    h_peak, x, delta, alpha = 100.0, 0.60, 0.05, 0.95
    loss_u, gain_u = 1 - abs(x), 1 + abs(x)
    expected = {
        100: (6.110, 12.500, 2.604),
        99: (6.049, 10.000, 2.578),
        98: (5.625, 7.500, 2.552),
        97: (3.750, 5.000, 2.526),
        96: (1.875, 2.500, 2.500),
        95: (0.000, 0.000, 0.000),
    }
    for v, (e_sig, e_marks, e_peaks) in expected.items():
        kmax = min(2 * (v - alpha * h_peak) / (1 - x ** 2), 2 * delta * v / (1 - delta * x ** 2))
        sig = round(abs(x) * kmax, 3)
        marks = round((v - alpha * h_peak) / loss_u, 3)
        peaks = round(min((v - alpha * h_peak) / loss_u, delta * v / (loss_u + alpha * gain_u)), 3)
        assert (sig, marks, peaks) == (e_sig, e_marks, e_peaks), (v, sig, marks, peaks)
    print("[OK] Portfolio Risk p. 6: $100M account table")


if __name__ == "__main__":
    check_independent_d4_bound()
    check_simplex_table_and_asymptotics()
    check_draft_f_examples()
    check_drawdown_table()
