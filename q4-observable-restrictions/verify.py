"""Independent numerical checks for Question 4 (Draft F, Sections 7, 12, 15)."""

import math


def check_reciprocal_cap() -> None:
    a2 = math.acos(1 - 4 / (2 * 2))
    m_half = (0.5 - 0.25) * math.sin(a2) / a2
    assert abs(m_half - 1 / (2 * math.pi)) < 1e-15
    print(f"[OK] Draft F Sec. 7: d=4, k=2 cap M(K_1/2) = {m_half:.12f}")


def check_three_asset_movement() -> None:
    expected = [(0.20, 0.240), (1 / 3, 2 / 3), (0.48, 1 - 3 * (2 / 3 - 0.48) ** 2)]
    for cap, target in expected:
        ratio = 6 * cap ** 2 if cap <= 1 / 3 else 1 - 3 * (2 / 3 - cap) ** 2
        assert abs(ratio - target) < 1e-12, (cap, ratio, target)
    print("[OK] Draft F Sec. 12: three-asset net-movement ratios")


def check_synthetic_cosine_path() -> None:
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
    print("[OK] Draft F Sec. 15: synthetic cosine check (H=0.20256, D=0.4608, L=5.258137)")


if __name__ == "__main__":
    check_reciprocal_cap()
    check_three_asset_movement()
    check_synthetic_cosine_path()
