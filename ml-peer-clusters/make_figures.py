"""
Generate three publication-quality figures for Question 10 (ml-peer-clusters/):
  1. figures/fig1_stratified_vs_pooled_wealth.{pdf,png}
  2. figures/fig2_ir_and_drawdown_comparison.{pdf,png}
  3. figures/fig3_single_cluster_ml_decomposition.{pdf,png}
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
    rw = pd.read_csv(RES_DIR / "stratified_rel_wealth_monthly.csv", parse_dates=["date"])
    st = pd.read_csv(RES_DIR / "stratified_summary.csv")
    ms = pd.read_csv(RES_DIR / "ml_clusters_summary.csv")
    am = pd.read_csv(RES_DIR / "ml_clusters_annual.csv")

    pf.use_style("full", grid=True)
    C = pf.PALETTE

    # =========================================================================
    # FIGURE 1: Cumulative relative wealth V_t: Pooled vs Ward Cluster-Stratified
    # =========================================================================
    fig, ax = pf.figure("full")
    pf.ref_line(ax, y=1.0)
    pf.shade_periods(ax, [(pd.Timestamp("2013-01-01"), pd.Timestamp("2024-12-31"))])
    ax.text(pd.Timestamp("2019-01-01"), 2.38, "Mega-cap\nconcentration", fontsize=7.5, color=pf.REF_COLOR, ha="center", va="top")

    specs = [
        ("V_Pooled_EW", "Pooled EW (MDD -22.3%)", C["purple"], (0, (5, 2)), 1.05),
        ("V_Strat_Ward_EW", "Ward-stratified EW (MDD -10.0%)", C["purple"], "-", 1.35),
        ("V_Pooled_Div50", "Pooled Div-0.5 (MDD -15.9%)", C["blue"], (0, (5, 2)), 1.05),
        ("V_Strat_Ward_Div50", "Ward-stratified Div-0.5 (MDD -4.4%)", C["blue"], "-", 1.35),
    ]
    for col, lab, color, ls, lw in specs:
        ax.plot(rw["date"], rw[col], color=color, linestyle=ls, linewidth=lw, label=lab)

    ax.set_yscale("log")
    ticks = [0.95, 1.0, 1.2, 1.5, 2.0, 2.5]
    ax.set_yticks(ticks)
    ax.set_yticklabels([f"{t:.2f}" if t < 1 else f"{t:.1f}" for t in ticks])
    ax.yaxis.set_minor_locator(mpl.ticker.NullLocator())
    ax.set_ylim(0.94, 2.60)
    ax.set_xlim(pd.Timestamp("1963-06-01"), pd.Timestamp("2044-06-01"))
    ax.set_xlabel("Calendar year")
    ax.set_ylabel(r"Cumulative relative wealth $V_t$ vs. Top 500 (log scale)")

    offsets = {
        "Pooled EW (MDD -22.3%)": 4,
        "Ward-stratified EW (MDD -10.0%)": -5,
        "Pooled Div-0.5 (MDD -15.9%)": 4,
        "Ward-stratified Div-0.5 (MDD -4.4%)": -5,
    }
    for ln in ax.get_lines():
        lab = ln.get_label()
        if lab in offsets:
            xd, yd = ln.get_xdata(), ln.get_ydata()
            ax.annotate(
                lab, (xd[-1], yd[-1]), xytext=(5, offsets[lab]), textcoords="offset points",
                va="center", ha="left", color=ln.get_color(), fontsize=7.6,
            )

    pf.save_fig(fig, FIG_DIR / "fig1_stratified_vs_pooled_wealth")
    plt.close(fig)

    # =========================================================================
    # FIGURE 2: Two-panel IR and Relative Max Drawdown comparison
    # =========================================================================
    fig, (ax1, ax2) = pf.figure("full", nrows=1, ncols=2, figsize=(6.5, 3.5))
    sub_f = st[(st["period"] == "1964-2024") & (st["freq"] == "daily") & (st["tc_bps"] == 0.0)].set_index("portfolio")

    cats = ["Pooled\nTop 500", "PCA-KMeans\nstratified", "Hier-Ward\nstratified"]
    x = np.arange(len(cats))
    w = 0.34

    ir_div = [sub_f.loc["Pooled_Div50", "ir"], sub_f.loc["Strat_PCAKM_Div50", "ir"], sub_f.loc["Strat_Ward_Div50", "ir"]]
    ir_ew = [sub_f.loc["Pooled_EW", "ir"], sub_f.loc["Strat_PCAKM_EW", "ir"], sub_f.loc["Strat_Ward_EW", "ir"]]

    ax1.bar(x - w / 2, ir_div, width=w, color=C["blue"], label=r"Diversity ($\alpha = 0.50$)")
    ax1.bar(x + w / 2, ir_ew, width=w, color=C["purple"], label=r"Equal-weight ($R_d$)")
    ax1.set_xticks(x)
    ax1.set_xticklabels(cats, fontsize=8)
    ax1.set_ylim(0, 0.50)
    ax1.set_ylabel("Information ratio vs. Top 500")
    ax1.set_title("A. Information ratio (higher is better)", fontsize=8.8, fontweight="bold", loc="left")
    ax1.legend(loc="upper left", fontsize=7.5)

    mdd_div = [-sub_f.loc["Pooled_Div50", "rel_mdd"], -sub_f.loc["Strat_PCAKM_Div50", "rel_mdd"], -sub_f.loc["Strat_Ward_Div50", "rel_mdd"]]
    mdd_ew = [-sub_f.loc["Pooled_EW", "rel_mdd"], -sub_f.loc["Strat_PCAKM_EW", "rel_mdd"], -sub_f.loc["Strat_Ward_EW", "rel_mdd"]]

    ax2.bar(x - w / 2, mdd_div, width=w, color=C["blue"], label=r"Diversity ($\alpha = 0.50$)")
    ax2.bar(x + w / 2, mdd_ew, width=w, color=C["purple"], label=r"Equal-weight ($R_d$)")
    ax2.set_xticks(x)
    ax2.set_xticklabels(cats, fontsize=8)
    ax2.set_ylim(0, 26)
    ax2.set_ylabel("Max relative drawdown magnitude (%)")
    ax2.set_title("B. Relative drawdown (lower is better)", fontsize=8.8, fontweight="bold", loc="left")

    pf.save_fig(fig, FIG_DIR / "fig2_ir_and_drawdown_comparison")
    plt.close(fig)

    # =========================================================================
    # FIGURE 3: Master Formula drift vs clock: Single ML cluster vs Full Partition
    # =========================================================================
    fig, ax = pf.figure("full")
    rows_f3 = [
        ("PCA-KMeans (all clusters avg)", am[am["method"] == "PCA_KMeans"]["all_avg_clock50"].mean() * 100, am[am["method"] == "PCA_KMeans"]["all_avg_drift50"].mean() * 100),
        ("Hier-Ward (all clusters avg)", am[am["method"] == "Hier_Ward"]["all_avg_clock50"].mean() * 100, am[am["method"] == "Hier_Ward"]["all_avg_drift50"].mean() * 100),
        ("GMM-Core (best cluster)", am[am["method"] == "GMM_Core"]["best_clock50"].mean() * 100, am[am["method"] == "GMM_Core"]["best_drift50"].mean() * 100),
        ("Spectral-Graph (best cluster)", am[am["method"] == "Spectral_Graph"]["best_clock50"].mean() * 100, am[am["method"] == "Spectral_Graph"]["best_drift50"].mean() * 100),
        ("Hier-Ward (best cluster)", am[am["method"] == "Hier_Ward"]["best_clock50"].mean() * 100, am[am["method"] == "Hier_Ward"]["best_drift50"].mean() * 100),
        ("PCA-KMeans (best cluster)", am[am["method"] == "PCA_KMeans"]["best_clock50"].mean() * 100, am[am["method"] == "PCA_KMeans"]["best_drift50"].mean() * 100),
    ]
    labels = [r[0] for r in rows_f3]
    clks = [r[1] for r in rows_f3]
    drifts = [r[2] for r in rows_f3]
    nets = [c + d for c, d in zip(clks, drifts)]

    y_pos = np.arange(len(labels))[::-1]
    ax.barh(y_pos, clks, height=0.55, color=C["blue"], alpha=0.82, label="Rebalancing clock (+)")
    ax.barh(y_pos, drifts, height=0.55, color=C["vermillion"], alpha=0.72, label="Diversity drift (-)")
    ax.scatter(nets, y_pos, color=C["ink"], marker="D", s=34, zorder=5, label="Net log active return")
    pf.ref_line(ax, x=0.0)

    ax.set_yticks(y_pos)
    ax.set_yticklabels(labels, fontsize=8)
    ax.set_xlim(-3.0, 3.0)
    ax.set_ylim(-0.6, len(labels) - 0.1)
    ax.set_xlabel(r"Annualized $\log V_T$ decomposition for Diversity ($\alpha = 0.50$) (% / yr)")
    ax.legend(loc="upper center", bbox_to_anchor=(0.5, 1.11), ncol=3, fontsize=7.6)

    pf.save_fig(fig, FIG_DIR / "fig3_single_cluster_ml_decomposition")
    plt.close(fig)
    print("Saved all 3 Question 10 figures to:", FIG_DIR)


if __name__ == "__main__":
    main()
