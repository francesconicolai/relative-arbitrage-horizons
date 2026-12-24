"""House style for paper figures (matplotlib). Mirrors paperfig.R.

Usage:
    import paperfig as pf
    pf.use_style("full")                 # or "half", "slide", "tall"
    fig, ax = pf.figure("full")
    ...
    pf.save_fig(fig, "figures/event_study_rents")   # writes .pdf and .png
"""
from __future__ import annotations

from pathlib import Path

import matplotlib as mpl
import matplotlib.pyplot as plt
import numpy as np

# ---- spec (keep in sync with references/style-spec.md and paperfig.R) ----
SIZES = {  # width, height (inches), base font (pt)
    "full": (6.5, 4.0, 9),
    "half": (3.15, 2.4, 8),
    "slide": (4.8, 3.0, 11),
    "tall": (6.5, 6.0, 9),
}
PALETTE = {  # Okabe-Ito (colour-blind safe); ink replaces pure black
    "ink": "#1A1A1A",
    "blue": "#0072B2",
    "vermillion": "#D55E00",
    "green": "#009E73",
    "orange": "#E69F00",
    "purple": "#CC79A7",
}
COLORS = list(PALETTE.values())
LINESTYLES = ["-", (0, (5, 2)), (0, (1, 1.5)), (0, (5, 1.5, 1, 1.5)), (0, (9, 3)), (0, (3, 1, 1, 1, 1, 1))]
CONTEXT_COLOR = "#BDBDBD"  # grey for non-focus series
CONTEXT_PT = 0.8
DIVERGING = ("#0072B2", "#F7F7F7", "#D55E00")  # negative, zero, positive
AXIS_COLOR = "#333333"
GRID_COLOR = "#E5E5E5"
REF_COLOR = "#7F7F7F"
SHADE_COLOR = "#EDEDED"
LINE_PT = 1.2
THIN_PT = 0.6
BAND_ALPHA = 0.18

_current = {"target": "full"}


def use_style(target: str = "full", serif: bool = False, grid: bool = False) -> None:
    """Set rcParams for the given size target."""
    w, h, base = SIZES[target]
    _current["target"] = target
    family = (["Times New Roman", "CMU Serif", "DejaVu Serif"] if serif
              else ["Arial", "Helvetica", "DejaVu Sans"])
    mpl.rcParams.update({
        "figure.figsize": (w, h),
        "figure.facecolor": "white",
        "savefig.facecolor": "white",
        "figure.dpi": 100,
        "font.family": "serif" if serif else "sans-serif",
        ("font.serif" if serif else "font.sans-serif"): family,
        "font.size": base,
        "axes.labelsize": base,
        "axes.titlesize": base,
        "axes.titleweight": "bold",
        "axes.titlelocation": "left",
        "xtick.labelsize": base - 1,
        "ytick.labelsize": base - 1,
        "legend.fontsize": base - 1,
        "legend.frameon": False,
        "axes.spines.top": False,
        "axes.spines.right": False,
        "axes.edgecolor": AXIS_COLOR,
        "axes.linewidth": THIN_PT,
        "axes.labelcolor": AXIS_COLOR,
        "xtick.color": AXIS_COLOR,
        "ytick.color": AXIS_COLOR,
        "xtick.major.width": THIN_PT,
        "ytick.major.width": THIN_PT,
        "xtick.major.size": 3,
        "ytick.major.size": 3,
        "xtick.direction": "out",
        "ytick.direction": "out",
        "axes.grid": grid,
        "axes.grid.axis": "y",
        "grid.color": GRID_COLOR,
        "grid.linewidth": 0.4,
        "axes.axisbelow": True,
        "lines.linewidth": LINE_PT,
        "lines.markersize": 3.0,
        "legend.handlelength": 2.2,
        "legend.labelspacing": 0.3,
        "axes.prop_cycle": mpl.cycler(color=COLORS, linestyle=LINESTYLES),
        "axes.xmargin": 0.02,
        "figure.constrained_layout.use": True,
        "axes.formatter.useoffset": False,      # no "+1e3" offsets
        "axes.formatter.limits": (-7, 12),      # no scientific notation
        "axes.unicode_minus": True,
        "pdf.fonttype": 42,  # embed TrueType fonts
        "ps.fonttype": 42,
        "svg.fonttype": "none",
        "savefig.dpi": 300,
    })


def figure(target: str | None = None, nrows: int = 1, ncols: int = 1, **kw):
    """Create a figure at the target's exact size. Returns (fig, ax or array of axes)."""
    target = target or _current["target"]
    w, h, _ = SIZES[target]
    kw.setdefault("figsize", (w, h))
    fig, axes = plt.subplots(nrows, ncols, **kw)
    for ax in np.atleast_1d(axes).ravel():
        pretty_ticks(ax)
    return fig, axes


def pretty_ticks(ax, n: int = 6):
    """About n ticks on 1-2-5 steps, like R's pretty() used by ggplot2."""
    for axis in (ax.xaxis, ax.yaxis):
        axis.set_major_locator(mpl.ticker.MaxNLocator(nbins=n, steps=[1, 2, 2.5, 3, 5, 10]))


def ref_line(ax, x=None, y=None):
    """Thin gray dashed reference line (zero line or event date)."""
    style = dict(color=REF_COLOR, linewidth=THIN_PT, linestyle=(0, (4, 2)), zorder=1)
    if x is not None:
        ax.axvline(x, **style)
    if y is not None:
        ax.axhline(y, **style)


def band(ax, x, lo, hi, color, alpha: float = BAND_ALPHA):
    """Confidence band without edges."""
    ax.fill_between(x, lo, hi, color=color, alpha=alpha, linewidth=0, zorder=1)


def shade_periods(ax, periods):
    """Light gray spans behind data, e.g. recessions. periods = [(start, end), ...]."""
    for a, b in periods:
        ax.axvspan(a, b, color=SHADE_COLOR, linewidth=0, zorder=0)


def label_lines(ax, pad: float = 0.01):
    """Replace a legend with labels at the right end of each labelled line."""
    x0, x1 = ax.get_xlim()
    dx = (x1 - x0) * pad
    for ln in ax.get_lines():
        lab = ln.get_label()
        if not lab or lab.startswith("_"):
            continue
        xd, yd = np.asarray(ln.get_xdata()), np.asarray(ln.get_ydata(), dtype=float)
        if xd.size == 0:
            continue
        ax.annotate(lab, (xd[-1], yd[-1]), xytext=(4, 0), textcoords="offset points",
                    va="center", ha="left", color=ln.get_color(),
                    fontsize=mpl.rcParams["legend.fontsize"], annotation_clip=False)
    ax.set_xlim(x0, x1 + dx)
    leg = ax.get_legend()
    if leg:
        leg.remove()


def highlight(ax, keep):
    """Grey out every labelled line not in `keep` (labels). Focus lines stay on top."""
    keep = set([keep] if isinstance(keep, str) else keep)
    for ln in ax.get_lines():
        lab = ln.get_label()
        if lab.startswith("_") and lab != "_context":
            continue
        if lab in keep:
            ln.set_zorder(3)
        else:
            ln.set(color=CONTEXT_COLOR, linewidth=CONTEXT_PT, linestyle="-", zorder=2,
                   label="_context")


def log_scale(ax, axis: str = "y", fmt: str = "{:,.0f}", subs=(1, 2, 5)):
    """Log axis with plain tick labels on 1-2-5 steps (e.g. 1, 2, 5, 10, 20)."""
    a = ax.yaxis if axis == "y" else ax.xaxis
    (ax.set_yscale if axis == "y" else ax.set_xscale)("log")
    a.set_major_locator(mpl.ticker.LogLocator(base=10, subs=subs))
    a.set_minor_locator(mpl.ticker.NullLocator())
    a.set_major_formatter(mpl.ticker.FuncFormatter(lambda v, _: fmt.format(v)))


def fmt_axis(ax, axis: str = "y", kind: str = "comma", digits: int = 0, scale: float = 1.0):
    """Tick labels: 'comma' (12,500), 'percent' (5%), 'bp' (25 bp), 'dollar' ($1,200).
    `scale` multiplies values first, e.g. scale=100 for decimals shown as %."""
    f = {
        "comma": lambda v: f"{v * scale:,.{digits}f}",
        "percent": lambda v: f"{v * scale:,.{digits}f}%",
        "bp": lambda v: f"{v * scale:,.{digits}f} bp",
        "dollar": lambda v: f"${v * scale:,.{digits}f}",
    }[kind]
    a = ax.yaxis if axis == "y" else ax.xaxis
    a.set_major_formatter(mpl.ticker.FuncFormatter(lambda v, _: f(v).replace("-", "−")))


def annotate_event(ax, x, text: str, y: float = 0.98, ha: str = "right"):
    """Vertical reference line at x with a small grey label near the top."""
    ref_line(ax, x=x)
    ax.annotate(text, (x, y), xycoords=("data", "axes fraction"), xytext=(-3 if ha == "right" else 3, 0),
                textcoords="offset points", ha=ha, va="top", color=REF_COLOR,
                fontsize=mpl.rcParams["legend.fontsize"])


def panel_label(ax, text: str):
    """Bold left-aligned panel label, e.g. 'A. Rents'."""
    ax.set_title(text, loc="left", fontweight="bold")


def save_fig(fig, path, formats=("pdf", "png"), dpi: int = 300):
    """Save at the drawn size (no tight-bbox cropping). Returns list of paths."""
    path = Path(path)
    path.parent.mkdir(parents=True, exist_ok=True)
    stem = path.with_suffix("") if path.suffix.lower() in {".pdf", ".png", ".svg"} else path
    out = []
    for fmt in formats:
        p = stem.with_suffix("." + fmt)
        fig.savefig(p, dpi=dpi)
        out.append(p)
    return out
