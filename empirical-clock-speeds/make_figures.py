"""
Generate the four publication-quality figures for Question 8:
  1. figures/fig1_clock_speed_by_alpha.{pdf,png}
  2. figures/fig2_dimension_scaling.{pdf,png}
  3. figures/fig3_historical_regimes.{pdf,png}
  4. figures/fig4_random_groups_and_periods.{pdf,png}

Reads summary CSVs produced by analyze_crsp.py in empirical-clock-speeds/results/.
Uses the paperfig.py house style (Okabe-Ito palette, direct labels, embedded fonts).
"""

from pathlib import Path
import numpy as np
import pandas as pd
import matplotlib as mpl
import matplotlib.pyplot as plt

import paperfig as pf

ROOT = Path(__file__).resolve().parent
RES_DIR = ROOT / "results"
FIG_DIR = ROOT / "figures"
FIG_DIR.mkdir(parents=True, exist_ok=True)

ALPHAS_PLOT = [0.25, 0.50, 0.75, 1.00, 1.25, 1.50, 2.00, 3.00]


def g_alpha_ud(d: int, alpha: float) -> float:
    if abs(alpha - 1.0) < 1e-12:
        return float(np.log(d))
    return float((1.0 - d ** (1.0 - alpha)) / (alpha * (alpha - 1.0)))


def q2_sharp_bound_half(d: int) -> float:
    return 0.5 * float(np.sqrt(1.0 - 2.0 / d) / np.arccos(-1.0 / (d - 1.0)))


def newey_west_se(x: np.ndarray, lags: int = 3) -> float:
    x = np.asarray(x, dtype=np.float64)
    x = x[np.isfinite(x)]
    n = len(x)
    xc = x - x.mean()
    var = np.dot(xc, xc) / n
    for k in range(1, min(lags, n - 1) + 1):
        w = 1.0 - k / (lags + 1.0)
        var += 2.0 * w * (np.dot(xc[k:], xc[:-k]) / n)
    return float(np.sqrt(max(var, 0.0) / n))


def set_plain_log_ticks(ax, ticks, axis="y"):
    if axis == "y":
        ax.set_yscale("log")
        ax.set_yticks(ticks)
        ax.set_yticklabels([f"{t:,.0f}" for t in ticks])
        ax.yaxis.set_minor_locator(mpl.ticker.NullLocator())
    else:
        ax.set_xscale("log")
        ax.set_xticks(ticks)
        ax.set_xticklabels([f"{t:,.0f}" for t in ticks])
        ax.xaxis.set_minor_locator(mpl.ticker.NullLocator())


def main():
    annual = pd.read_csv(RES_DIR / "annual_baskets.csv")
    rand_grp = pd.read_csv(RES_DIR / "random_groups.csv")
    rand_per = pd.read_csv(RES_DIR / "random_periods.csv")

    pf.use_style("full", grid=True)
    C = pf.PALETTE

    # Consistent concept colors across all 4 figures:
    #   alpha = 0.50 (Fernholz diversity-0.5): blue
    #   alpha = 1.00 (Shannon entropy, Q3):    green
    #   alpha = 2.00 (Raw QV, Q2):             vermillion
    #   R_d (Geometric mean):                  purple

    # =========================================================================
    # FIGURE 1: Years to static horizon vs alpha across market universes
    # =========================================================================
    fig, ax = pf.figure("full")
    univ_specs = [
        ("Top3", "Top 3", C["ink"], "-", "o"),
        ("Top10", "Top 10", C["orange"], (0, (5, 2)), "s"),
        ("Top500", "Top 500", C["blue"], "-", "^"),
        ("All", "All common (~4,621)", C["vermillion"], (0, (5, 1.5, 1, 1.5)), "D"),
    ]
    pf.ref_line(ax, x=1.0)
    ax.annotate(
        r"$\alpha = 1$ phase transition",
        xy=(1.0, 26000),
        xytext=(1.06, 26000),
        color=pf.REF_COLOR,
        fontsize=8,
        va="top",
        ha="left",
    )

    for bname, label, col, ls, mk in univ_specs:
        sub = annual[annual["basket"] == bname]
        ys = []
        for a in ALPHAS_PLOT:
            gud = np.mean([g_alpha_ud(int(d), a) for d in sub["d"]])
            rate = sub[f"A_{a}"].mean()
            ys.append(gud / rate)
        ax.plot(ALPHAS_PLOT, ys, color=col, linestyle=ls, marker=mk, markersize=3.5, label=label)

    set_plain_log_ticks(ax, [50, 100, 200, 500, 1000, 5000, 20000, 50000], axis="y")
    ax.set_ylim(35, 80000)
    ax.set_xlim(0.18, 3.65)
    ax.set_xticks([0.25, 0.50, 0.75, 1.00, 1.50, 2.00, 3.00])
    ax.set_xlabel(r"Power-clock exponent $\alpha$")
    ax.set_ylabel("Years to worst-case static horizon (log scale)")

    # Direct labels at x = 3.00 with clean vertical separation
    end_offsets = {"Top 3": 0, "Top 10": 0, "Top 500": -4, "All common (~4,621)": 4}
    for ln in ax.get_lines():
        lab = ln.get_label()
        if lab in end_offsets:
            xd, yd = ln.get_xdata(), ln.get_ydata()
            ax.annotate(
                lab,
                (xd[-1], yd[-1]),
                xytext=(5, end_offsets[lab]),
                textcoords="offset points",
                va="center",
                ha="left",
                color=ln.get_color(),
                fontsize=8,
            )

    pf.save_fig(fig, FIG_DIR / "fig1_clock_speed_by_alpha")
    plt.close(fig)

    # =========================================================================
    # FIGURE 2: Scaling with dimension d (log-log) with NW 95% bands
    # =========================================================================
    fig, ax = pf.figure("full")
    baskets_d = ["Top3", "Top5", "Top10", "Top25", "Top50", "Top100", "Top250", "Top500", "All"]
    ds = [annual[annual["basket"] == b]["d"].mean() for b in baskets_d]

    clock_specs = [
        ("A_2.0", 2.0, r"Raw QV ($\alpha = 2$)", C["vermillion"], "-", "o"),
        ("A_1.0", 1.0, r"Shannon entropy ($\alpha = 1$)", C["green"], (0, (5, 2)), "s"),
        ("A_0.5", 0.5, r"Diversity ($\alpha = 0.50$)", C["blue"], "-", "^"),
        ("R_tot", None, r"Geometric mean ($R_d$)", C["purple"], (0, (5, 1.5, 1, 1.5)), "D"),
    ]

    for col_name, a_val, label, col, ls, mk in clock_specs:
        yrs_m, lo, hi = [], [], []
        for b in baskets_d:
            sub = annual[annual["basket"] == b]
            num = (
                np.mean([g_alpha_ud(int(d), a_val) for d in sub["d"]])
                if a_val is not None
                else np.mean([1.0 / d for d in sub["d"]])
            )
            rate = sub[col_name].mean()
            se_rate = newey_west_se(sub[col_name].values, lags=3)
            y = num / rate
            se_y = y * (se_rate / rate)
            yrs_m.append(y)
            lo.append(max(1.0, y - 1.96 * se_y))
            hi.append(y + 1.96 * se_y)
        ax.plot(ds, yrs_m, color=col, linestyle=ls, marker=mk, markersize=3.5, label=label)
        pf.band(ax, ds, lo, hi, color=col, alpha=0.14)

    # Dashed Q2 sharp bound B_d / 2 at alpha = 2
    yrs_q2 = []
    for b in baskets_d:
        sub = annual[annual["basket"] == b]
        num = np.mean([q2_sharp_bound_half(int(d)) for d in sub["d"]])
        yrs_q2.append(num / sub["A_2.0"].mean())
    ax.plot(ds, yrs_q2, color=C["vermillion"], linestyle=(0, (1, 1.5)), linewidth=1.0, label=r"Q2 sharp bound ($B_d/2$)")

    set_plain_log_ticks(ax, [3, 10, 50, 100, 500, 5000], axis="x")
    set_plain_log_ticks(ax, [10, 25, 50, 100, 250, 500, 1000, 3000], axis="y")
    ax.set_xlim(2.5, 32000)
    ax.set_ylim(8, 5500)
    ax.set_xlabel("Number of stocks $d$ (log scale)")
    ax.set_ylabel("Years to worst-case horizon (log scale)")

    label_offsets_f2 = {
        r"Raw QV ($\alpha = 2$)": 4,
        r"Q2 sharp bound ($B_d/2$)": -4,
        r"Shannon entropy ($\alpha = 1$)": 0,
        r"Diversity ($\alpha = 0.50$)": 0,
        r"Geometric mean ($R_d$)": 0,
    }
    for ln in ax.get_lines():
        lab = ln.get_label()
        if lab in label_offsets_f2:
            xd, yd = ln.get_xdata(), ln.get_ydata()
            ax.annotate(
                lab,
                (xd[-1], yd[-1]),
                xytext=(5, label_offsets_f2[lab]),
                textcoords="offset points",
                va="center",
                ha="left",
                color=ln.get_color(),
                fontsize=8,
            )

    pf.save_fig(fig, FIG_DIR / "fig2_dimension_scaling")
    plt.close(fig)

    # =========================================================================
    # FIGURE 3: Historical time series (1963-2024), Top 500
    # =========================================================================
    fig, ax = pf.figure("full")
    sub500 = annual[annual["basket"] == "Top500"].sort_values("yr")
    yrs_x = sub500["yr"].values

    pf.shade_periods(ax, [(1973, 1974.8), (1987, 1987.9), (2000, 2002.8), (2008, 2009.5), (2020, 2020.9)])
    for x_ev, txt in [(1974, "1974"), (1987.4, "1987"), (2001.2, "Dot-com"), (2008.7, "GFC"), (2020.4, "COVID")]:
        ax.text(x_ev, 9500, txt, fontsize=7, color=pf.REF_COLOR, ha="center", va="top")

    ts_specs = [
        ("A_2.0", g_alpha_ud(500, 2.0), r"Raw QV ($\alpha = 2$)", C["vermillion"], "-"),
        ("A_1.0", g_alpha_ud(500, 1.0), r"Entropy ($\alpha = 1$)", C["green"], (0, (5, 2))),
        ("A_0.5", g_alpha_ud(500, 0.5), r"Diversity ($\alpha = 0.50$)", C["blue"], "-"),
        ("R_tot", 1.0 / 500.0, r"Geom. mean ($R_{500}$)", C["purple"], (0, (5, 1.5, 1, 1.5))),
    ]
    for col_name, num, label, col, ls in ts_specs:
        y = num / sub500[col_name].values
        ax.plot(yrs_x, y, color=col, linestyle=ls, linewidth=1.15, label=label)

    set_plain_log_ticks(ax, [10, 25, 50, 100, 250, 500, 1000, 3000, 10000], axis="y")
    ax.set_xlim(1962, 2036)
    ax.set_ylim(8, 12000)
    ax.set_xlabel("Calendar year")
    ax.set_ylabel("Implied years to worst-case horizon (log scale)")

    for ln in ax.get_lines():
        lab = ln.get_label()
        if lab and not lab.startswith("_"):
            xd, yd = ln.get_xdata(), ln.get_ydata()
            ax.annotate(
                lab,
                (xd[-1], yd[-1]),
                xytext=(4, 0),
                textcoords="offset points",
                va="center",
                ha="left",
                color=ln.get_color(),
                fontsize=8,
            )

    pf.save_fig(fig, FIG_DIR / "fig3_historical_regimes")
    plt.close(fig)

    # =========================================================================
    # FIGURE 4: Two-panel random stock groups (A) and random multi-year periods (B)
    # =========================================================================
    fig, (ax1, ax2) = pf.figure("full", nrows=1, ncols=2, figsize=(6.5, 3.6))

    # Panel A: Random stock groups (Top 500 pool, M = 200 per d) + Small-cap alpha=0.50
    ds_r = [3, 10, 30, 50, 100]
    for a_val, label, col, ls, mk in [
        (2.0, r"$\alpha = 2$ (Top 500)", C["vermillion"], "-", "o"),
        (1.0, r"$\alpha = 1$ (Top 500)", C["green"], (0, (5, 2)), "s"),
        (0.5, r"$\alpha = 0.50$ (Top 500)", C["blue"], "-", "^"),
    ]:
        med, q25, q75 = [], [], []
        for d_sz in ds_r:
            sub = rand_grp[(rand_grp["design"] == "Top500") & (rand_grp["d"] == d_sz)]
            vals = g_alpha_ud(d_sz, a_val) / sub[f"A_{a_val}"].values
            med.append(np.median(vals))
            q25.append(np.percentile(vals, 25))
            q75.append(np.percentile(vals, 75))
        ax1.plot(ds_r, med, color=col, linestyle=ls, marker=mk, markersize=3.2, label=label)
        pf.band(ax1, ds_r, q25, q75, color=col, alpha=0.14)

    # Small-cap random groups alpha = 0.50
    med_s, q25_s, q75_s = [], [], []
    for d_sz in ds_r:
        sub = rand_grp[(rand_grp["design"] == "Small_501_1500") & (rand_grp["d"] == d_sz)]
        vals = g_alpha_ud(d_sz, 0.5) / sub["A_0.5"].values
        med_s.append(np.median(vals))
        q25_s.append(np.percentile(vals, 25))
        q75_s.append(np.percentile(vals, 75))
    ax1.plot(ds_r, med_s, color=C["orange"], linestyle=(0, (5, 1.5, 1, 1.5)), marker="D", markersize=3.0, label=r"$\alpha = 0.50$ (Small)")
    pf.band(ax1, ds_r, q25_s, q75_s, color=C["orange"], alpha=0.14)

    set_plain_log_ticks(ax1, [3, 10, 30, 100], axis="x")
    set_plain_log_ticks(ax1, [25, 50, 100, 250, 500, 1000], axis="y")
    ax1.set_xlim(2.5, 120)
    ax1.set_ylim(20, 1400)
    ax1.set_xlabel("Random basket size $d$ (log scale)")
    ax1.set_ylabel("Years to horizon (median, IQR)")
    ax1.set_title("A. Random stock groups ($M = 200$)", fontsize=9, fontweight="bold", loc="left")
    ax1.legend(loc="upper left", fontsize=7.2)

    # Panel B: Random multi-year windows (Top 500, B = 250 per L)
    Ls = [1, 3, 5, 10]
    x_pos = np.arange(len(Ls))
    offsets = [-0.22, 0.0, 0.22]
    for off, a_val, label, col, mk in [
        (-0.22, 0.5, r"$\alpha = 0.50$", C["blue"], "^"),
        (0.0, 1.0, r"$\alpha = 1.00$", C["green"], "s"),
        (0.22, 2.0, r"$\alpha = 2.00$", C["vermillion"], "o"),
    ]:
        meds, p05s, p25s, p75s, p95s = [], [], [], [], []
        for L in Ls:
            sub = rand_per[(rand_per["basket"] == "Top500") & (rand_per["L_yrs"] == L)]
            vals = g_alpha_ud(500, a_val) / (sub[f"A_{a_val}"].values / L)
            meds.append(np.median(vals))
            p05s.append(np.percentile(vals, 5))
            p25s.append(np.percentile(vals, 25))
            p75s.append(np.percentile(vals, 75))
            p95s.append(np.percentile(vals, 95))
        xp = x_pos + off
        # 5-95% thin whisker, 25-75% thick bar, median marker
        for xi, l5, l25, m, u75, u95 in zip(xp, p05s, p25s, meds, p75s, p95s):
            ax2.plot([xi, xi], [l5, u95], color=col, linestyle="-", linewidth=0.8, alpha=0.6)
            ax2.plot([xi, xi], [l25, u75], color=col, linestyle="-", linewidth=2.8, alpha=0.9)
        ax2.plot(xp, meds, color=col, linestyle="None", marker=mk, markersize=4.5, markeredgecolor="white", markeredgewidth=0.5, label=label)

    set_plain_log_ticks(ax2, [50, 100, 250, 500, 1000, 3000, 8000], axis="y")
    ax2.set_xticks(x_pos)
    ax2.set_xticklabels([f"{L}y" for L in Ls])
    ax2.set_ylim(50, 9000)
    ax2.set_xlabel("Random window length $L$")
    ax2.set_ylabel("Years to horizon (med, IQR, 5-95%)")
    ax2.set_title("B. Random periods, Top 500 ($B = 250$)", fontsize=9, fontweight="bold", loc="left")
    ax2.legend(loc="center right", fontsize=7.2)

    pf.save_fig(fig, FIG_DIR / "fig4_random_groups_and_periods")
    plt.close(fig)

    # =========================================================================
    # DIAGNOSTIC CHECKS FOR PAPER PROSE (Module 6 decomposition & OLS drivers)
    # =========================================================================
    print("Figures saved successfully to:", FIG_DIR)
    print("\n=== MODULE 6: HOMOGENEOUS BENCHMARK DECOMPOSITION (1963-2024) ===")
    for b in ["Top10", "Top50", "Top500", "All"]:
        sub = annual[annual["basket"] == b]
        cw_v = sub["cw_var"].mean()
        ew_v = sub["ew_var"].mean()
        d_avg = sub["d"].mean()
        print(f"{b:6s} (d={d_avg:6.1f}, cw_var={cw_v:.4f}, ew_var={ew_v:.4f}):")
        for a in [0.25, 0.50, 1.00, 2.00]:
            gud = np.mean([g_alpha_ud(int(d), a) for d in sub["d"]])
            emp_yrs = gud / sub[f"A_{a}"].mean()
            hom_rate_cw = 0.5 * (d_avg ** (1.0 - a)) * cw_v
            hom_yrs_cw = gud / hom_rate_cw
            print(f"  a={a:.2f}: empirical={emp_yrs:7.1f}y | homogeneous(cw_var)={hom_yrs_cw:7.1f}y | ratio emp/hom={emp_yrs/hom_yrs_cw:.2f}")

    print("\n=== CROSS-SECTIONAL DRIVERS ACROSS RANDOM 50-STOCK GROUPS (Top500, M=200) ===")
    sub50 = rand_grp[(rand_grp["design"] == "Top500") & (rand_grp["d"] == 50)].copy()
    for a in [0.50, 1.00, 2.00]:
        y = np.log(g_alpha_ud(50, a) / sub50[f"A_{a}"].values)
        X = np.column_stack([np.ones(len(sub50)), np.log(sub50["H0"].values), np.log(sub50["cw_var"].values)])
        beta, _, _, _ = np.linalg.lstsq(X, y, rcond=None)
        yhat = X @ beta
        r2 = 1.0 - np.sum((y - yhat) ** 2) / np.sum((y - y.mean()) ** 2)
        print(f"  a={a:.2f}: log(yrs) = {beta[0]:+.2f} {beta[1]:+.2f}*log(H0) {beta[2]:+.2f}*log(cw_var), R^2 = {r2:.3f}")


if __name__ == "__main__":
    main()
