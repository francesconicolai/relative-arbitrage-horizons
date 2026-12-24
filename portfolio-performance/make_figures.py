"""
Generate four publication-quality figures for Question 9 (portfolio-performance/):
  1. figures/fig1_top500_cumulative_wealth.{pdf,png}
  2. figures/fig2_decades_active_returns.{pdf,png}
  3. figures/fig3_low_drift_decomposition.{pdf,png}
  4. figures/fig4_random_periods_and_costs.{pdf,png}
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


def main():
    rw = pd.read_csv(RES_DIR / "top500_rel_wealth_monthly.csv", parse_dates=["date"])
    dec = pd.read_csv(RES_DIR / "top500_decades.csv")
    ld = pd.read_csv(RES_DIR / "low_drift_annual.csv")
    rper = pd.read_csv(RES_DIR / "random_periods_perf.csv")
    summ = pd.read_csv(RES_DIR / "portfolio_summary.csv")

    pf.use_style("full", grid=True)
    C = pf.PALETTE

    # Consistent strategy colors across all figures:
    #   Mult_EW (R_d):          purple
    #   Mult_Div50 (alpha=0.5): blue
    #   Mult_Entropy (alpha=1): green
    #   Add_Herf (alpha=2):     vermillion

    # =========================================================================
    # FIGURE 1: Cumulative relative wealth V_t in Top 500 (1964-2024)
    # =========================================================================
    fig, ax = pf.figure("full")
    pf.ref_line(ax, y=1.0)
    pf.shade_periods(ax, [(pd.Timestamp("2013-01-01"), pd.Timestamp("2024-12-31"))])
    ax.text(pd.Timestamp("2019-01-01"), 2.38, "Mega-cap\nconcentration", fontsize=7.5, color=pf.REF_COLOR, ha="center", va="top")

    specs = [
        ("V_Mult_EW", r"Equal-weight ($R_{500}$)", C["purple"], "-"),
        ("V_Mult_Div50", r"Diversity ($\alpha = 0.50$)", C["blue"], (0, (5, 2))),
        ("V_Mult_Entropy", r"Entropy ($\alpha = 1$)", C["green"], (0, (5, 1.5, 1, 1.5))),
        ("V_Add_Herf", r"Additive Herf. ($\alpha = 2$)", C["vermillion"], (0, (1, 1.5))),
    ]
    for col, lab, color, ls in specs:
        ax.plot(rw["date"], rw[col], color=color, linestyle=ls, linewidth=1.2, label=lab)

    ax.set_yscale("log")
    ticks = [0.9, 1.0, 1.2, 1.5, 2.0, 2.5]
    ax.set_yticks(ticks)
    ax.set_yticklabels([f"{t:.1f}" for t in ticks])
    ax.yaxis.set_minor_locator(mpl.ticker.NullLocator())
    ax.set_ylim(0.92, 2.65)
    ax.set_xlim(pd.Timestamp("1963-06-01"), pd.Timestamp("2038-06-01"))
    ax.set_xlabel("Calendar year")
    ax.set_ylabel(r"Cumulative relative wealth $V_t$ (log scale)")

    offsets = {
        r"Equal-weight ($R_{500}$)": 0,
        r"Diversity ($\alpha = 0.50$)": 0,
        r"Entropy ($\alpha = 1$)": 3,
        r"Additive Herf. ($\alpha = 2$)": -4,
    }
    for ln in ax.get_lines():
        lab = ln.get_label()
        if lab in offsets:
            xd, yd = ln.get_xdata(), ln.get_ydata()
            ax.annotate(
                lab, (xd[-1], yd[-1]), xytext=(5, offsets[lab]), textcoords="offset points",
                va="center", ha="left", color=ln.get_color(), fontsize=8,
            )

    pf.save_fig(fig, FIG_DIR / "fig1_top500_cumulative_wealth")
    plt.close(fig)

    # =========================================================================
    # FIGURE 2: Active CAGR (%) by decade in Top 500
    # =========================================================================
    fig, ax = pf.figure("full")
    decs = ["1964-1972", "1973-1982", "1983-1992", "1993-2002", "2003-2012", "2013-2024"]
    x = np.arange(len(decs))
    w = 0.25
    piv = dec.pivot(index="decade", columns="strategy", values="act_cagr").loc[decs]

    ax.bar(x - w, piv["Mult_Entropy"], width=w, color=C["green"], label=r"Entropy ($\alpha = 1$)")
    ax.bar(x, piv["Mult_Div50"], width=w, color=C["blue"], label=r"Diversity ($\alpha = 0.50$)")
    ax.bar(x + w, piv["Mult_EW"], width=w, color=C["purple"], label=r"Equal-weight ($R_{500}$)")
    pf.ref_line(ax, y=0.0)

    ax.set_xticks(x)
    ax.set_xticklabels(decs, fontsize=8)
    ax.set_ylim(-2.2, 3.4)
    ax.set_ylabel("Annualized active CAGR vs. Top 500 (%)")
    ax.set_xlabel("Historical subperiod")
    ax.legend(loc="upper left", ncol=3, fontsize=8)

    pf.save_fig(fig, FIG_DIR / "fig2_decades_active_returns")
    plt.close(fig)

    # =========================================================================
    # FIGURE 3: Fernholz Master Formula decomposition across d = 30 groups
    # =========================================================================
    fig, ax = pf.figure("full")
    grp_order = [
        ("Grp_LowDrift_BetaMom30", "Low-drift (beta+mom)"),
        ("Grp_Sec_Financials30", "Financials (Top 30)"),
        ("Grp_Sec_Utilities30", "Utilities (Top 30)"),
        ("Grp_EqualSizeBand30", "Equal-size band (101-130)"),
        ("Grp_Top30", "Baseline Top 30"),
        ("Grp_HighBetaDisp30", "High beta dispersion"),
        ("Grp_Sec_Tech30", "Tech (Top 30)"),
        ("Grp_BetaMatched_HighIdio30", "Beta-matched high idio vol"),
    ]
    labels, reb_vals, drift_vals, net_vals = [], [], [], []
    for gkey, glabel in grp_order:
        sub = ld[ld["group"] == gkey]
        labels.append(glabel)
        r_v = sub["reb_Div50"].mean() * 100.0
        d_v = sub["drift_Div50"].mean() * 100.0
        reb_vals.append(r_v)
        drift_vals.append(d_v)
        net_vals.append(r_v + d_v)

    y_pos = np.arange(len(labels))[::-1]
    ax.barh(y_pos, reb_vals, height=0.55, color=C["blue"], alpha=0.82, label="Rebalancing clock (+)")
    ax.barh(y_pos, drift_vals, height=0.55, color=C["vermillion"], alpha=0.72, label="Diversity drift (-)")
    ax.scatter(net_vals, y_pos, color=C["ink"], marker="D", s=34, zorder=5, label="Net log active return")
    pf.ref_line(ax, x=0.0)

    ax.set_yticks(y_pos)
    ax.set_yticklabels(labels, fontsize=8)
    ax.set_xlim(-3.3, 3.3)
    ax.set_ylim(-0.6, len(labels) - 0.1)
    ax.set_xlabel(r"Annualized $\log V_T$ decomposition for Diversity ($\alpha = 0.50$) (% / yr)")
    ax.legend(loc="upper center", bbox_to_anchor=(0.5, 1.11), ncol=3, fontsize=7.6)

    pf.save_fig(fig, FIG_DIR / "fig3_low_drift_decomposition")
    plt.close(fig)

    # =========================================================================
    # FIGURE 4: Two-panel random multi-year win rates (A) and TC/rebalancing (B)
    # =========================================================================
    fig, (ax1, ax2) = pf.figure("full", nrows=1, ncols=2, figsize=(6.5, 3.6))

    # Panel A: Outperformance win rate P(V_L > 1) vs window length L
    Ls = [1, 3, 5, 10]
    pf.ref_line(ax1, y=50.0)
    for s_col, lab, col, ls, mk in [
        ("V_Add_Herf", r"Add. Herf. ($\alpha=2$)", C["vermillion"], (0, (1, 1.5)), "o"),
        ("V_Mult_Entropy", r"Entropy ($\alpha=1$)", C["green"], (0, (5, 1.5, 1, 1.5)), "s"),
        ("V_Mult_Div50", r"Diversity ($\alpha=0.5$)", C["blue"], (0, (5, 2)), "^"),
        ("V_Mult_EW", r"Equal-wt. ($R_{500}$)", C["purple"], "-", "D"),
    ]:
        wins = [100.0 * np.mean(rper[rper["L_yrs"] == L][s_col] > 1.0) for L in Ls]
        ax1.plot(Ls, wins, color=col, linestyle=ls, marker=mk, markersize=3.5, label=lab)

    ax1.set_xticks(Ls)
    ax1.set_xticklabels([f"{L}y" for L in Ls])
    ax1.set_ylim(45, 88)
    ax1.set_xlabel("Random window length $L$")
    ax1.set_ylabel(r"Outperformance rate $P(V_L > 1)$ (%)")
    ax1.set_title("A. Random Top-500 periods ($B = 200$)", fontsize=9, fontweight="bold", loc="left")
    ax1.legend(loc="lower right", fontsize=7.2)

    # Panel B: Daily vs Monthly active CAGR net of 0, 5, 25 bps (Top 500)
    tcs = [0.0, 5.0, 25.0]
    for strat, freq, lab, col, ls, mk in [
        ("Mult_EW", "daily", "EW daily (1.55x TO)", C["purple"], "-", "D"),
        ("Mult_Div50", "daily", "Div-0.5 daily (0.73x TO)", C["blue"], "-", "^"),
        ("Mult_EW", "monthly", "EW monthly (0.32x TO)", C["purple"], (0, (5, 2)), "o"),
        ("Mult_Div50", "monthly", "Div-0.5 monthly (0.15x TO)", C["blue"], (0, (5, 2)), "s"),
    ]:
        sub = summ[(summ["universe"] == "Top500") & (summ["strategy"] == strat) & (summ["freq"] == freq)]
        vals = [float(sub[sub["tc_bps"] == tc]["act_cagr"].iloc[0]) for tc in tcs]
        ax2.plot(tcs, vals, color=col, linestyle=ls, marker=mk, markersize=3.5, label=lab)

    pf.ref_line(ax2, y=0.0)
    ax2.set_xticks(tcs)
    ax2.set_xticklabels(["0 bps", "5 bps", "25 bps"])
    ax2.set_ylim(-0.05, 1.18)
    ax2.set_xlabel("One-way transaction cost")
    ax2.set_ylabel("Net active CAGR vs. Top 500 (%)")
    ax2.set_title("B. Rebalancing frequency & costs", fontsize=9, fontweight="bold", loc="left")
    ax2.legend(loc="upper right", fontsize=7.0)

    pf.save_fig(fig, FIG_DIR / "fig4_random_periods_and_costs")
    plt.close(fig)
    print("All four Question 9 figures saved to:", FIG_DIR)


if __name__ == "__main__":
    main()
