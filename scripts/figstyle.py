"""Shared Nature-style figure toolkit for WEFT-QEC manuscript figures (Mode C, M2).

Adapted from weft-repair/scripts/figstyle.py. Layout is specified in millimetres from
the top-left corner of the canvas so composites can use free (non-grid) arrangements.
Every figure ends with a baked-in plain-language legend rendered below the panels at
the same font size as the axis labels (docs/MANUSCRIPT_PROTOCOL.md §1.3).

Typography: sans-serif (Arial, falling back to Liberation Sans / DejaVu Sans), 5-7 pt
text, 8 pt bold lowercase panel letters, no background gridlines.

Semantic colour (bound across Figures 1-4; colour-blind safe, Wong 2011 based):
  METHOD   stratified profile likelihood-ratio test (this work)   deep purple
  POOLW    pooled delta-method Wald                                amber
  FINEW    fine-stratified delta-method Wald                       vermilion
  OTHER    other failing baselines                                 slate grey
  SUPP     circuit-supported motifs (expected Y-error structure)   teal-green
  FORB     circuit-forbidden motifs (not in the circuit model)     blue
  CTRL     distant controls / null                                 grey
  HOT      single-stabilizer temporal hotspots                     magenta-pink
"""
from __future__ import annotations

import json
import os
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402
from matplotlib import font_manager  # noqa: E402
from matplotlib.patches import FancyArrowPatch, FancyBboxPatch  # noqa: E402

ROOT = Path(__file__).resolve().parents[1]
FIG_DIR = ROOT / "figures"

MM = 1 / 25.4
FIG_W_MM = 180.0

AX_LABEL_PT = 6.5  # axis labels == legend text size (protocol rule)
TICK_PT = 5.8
ANNOT_PT = 5.6
SMALL_PT = 5.2
TITLE_PT = 6.8
PANEL_PT = 8.0

_FONT_CANDIDATES = [
    "/mnt/c/Windows/Fonts/arial.ttf",
    "/mnt/c/Windows/Fonts/arialbd.ttf",
    "/mnt/c/Windows/Fonts/ariali.ttf",
    "/mnt/c/Windows/Fonts/arialbi.ttf",
    "/usr/share/fonts/truetype/msttcorefonts/Arial.ttf",
    "/Library/Fonts/Arial.ttf",
]


def _register_fonts() -> str:
    for p in _FONT_CANDIDATES:
        if os.path.exists(p):
            font_manager.fontManager.addfont(p)
    names = {f.name for f in font_manager.fontManager.ttflist}
    for fam in ("Arial", "Liberation Sans", "Helvetica", "DejaVu Sans"):
        if fam in names:
            return fam
    return "DejaVu Sans"


FONT = _register_fonts()

plt.rcParams.update(
    {
        "font.family": "sans-serif",
        "font.sans-serif": [FONT, "DejaVu Sans"],
        "mathtext.fontset": "custom",
        "mathtext.rm": FONT,
        "mathtext.it": f"{FONT}:italic",
        "mathtext.bf": f"{FONT}:bold",
        "font.size": AX_LABEL_PT,
        "axes.labelsize": AX_LABEL_PT,
        "axes.titlesize": TITLE_PT,
        "xtick.labelsize": TICK_PT,
        "ytick.labelsize": TICK_PT,
        "legend.fontsize": ANNOT_PT,
        "axes.linewidth": 0.5,
        "xtick.major.width": 0.5,
        "ytick.major.width": 0.5,
        "xtick.major.size": 2.2,
        "ytick.major.size": 2.2,
        "xtick.minor.width": 0.4,
        "ytick.minor.width": 0.4,
        "xtick.minor.size": 1.3,
        "ytick.minor.size": 1.3,
        "xtick.major.pad": 1.5,
        "ytick.major.pad": 1.5,
        "axes.labelpad": 2.0,
        "axes.spines.top": False,
        "axes.spines.right": False,
        "axes.grid": False,
        "lines.linewidth": 0.9,
        "patch.linewidth": 0.5,
        "pdf.fonttype": 42,
        "ps.fonttype": 42,
        "svg.fonttype": "none",
        "savefig.dpi": 600,
        "figure.dpi": 150,
        "svg.hashsalt": "weft-qec",
    }
)

C = {
    "method": "#5E3C99",       # stratified profile LRT (this work)
    "method_l": "#B2ABD2",
    "poolw": "#E69F00",        # pooled delta-method Wald
    "finew": "#D55E00",        # fine-stratified delta-method Wald
    "other": "#7F8C99",        # other failing baselines
    "supp": "#009E73",         # circuit-supported
    "supp_l": "#9ED9C5",
    "forb": "#0072B2",         # circuit-forbidden
    "forb_l": "#A6CCE8",
    "ctrl": "#9A9A9A",
    "hot": "#CC79A7",
    "ink": "#222222",
    "muted": "#666666",
    "faint": "#BDBDBD",
    "band": "#EFEFEF",
    "pass": "#009E73",
    "fail": "#D55E00",
    "dev": "#C9C9C9",
    "val": "#7A7A7A",
    "test": "#1A1A1A",
    "posthoc": "#8C8C8C",
}


def load(rel: str):
    with open(ROOT / rel) as fh:
        return json.load(fh)


class Canvas:
    """A figure laid out in mm from the top-left corner, plus a legend block."""

    def __init__(self, panel_h_mm: float, legend: list[tuple[str, str]], title: str,
                 width_mm: float = FIG_W_MM, legend_gap_mm: float = 3.0, margin_mm: float = 4.0):
        self.w = width_mm
        self.margin = margin_mm
        self.panel_h = panel_h_mm
        self.legend = legend
        self.title = title
        self.line_h = AX_LABEL_PT * 1.32 / 72 * 25.4
        self.legend_lines = self._wrap_legend()
        self.legend_h = 1.0 + len(self.legend_lines) * self.line_h + 1.5
        self.legend_top = panel_h_mm + legend_gap_mm
        self.h = self.legend_top + self.legend_h + margin_mm * 0.6
        self.fig = plt.figure(figsize=(self.w * MM, self.h * MM))
        self._draw_legend()

    def fx(self, x_mm):
        return x_mm / self.w

    def fy(self, y_mm):
        return 1 - y_mm / self.h

    def ax(self, x, y, w, h, **kw):
        """Axes with top-left at (x, y) mm, size w x h mm."""
        return self.fig.add_axes([x / self.w, 1 - (y + h) / self.h, w / self.w, h / self.h], **kw)

    def blank(self, x, y, w, h):
        a = self.ax(x, y, w, h)
        a.set_xlim(0, w)
        a.set_ylim(h, 0)
        a.axis("off")
        return a

    def label(self, letter, x, y, subtitle=None):
        self.fig.text(self.fx(x), self.fy(y), letter, fontsize=PANEL_PT, fontweight="bold", va="top", ha="left")
        if subtitle:
            self.fig.text(self.fx(x + 3.6), self.fy(y + 0.45), subtitle, fontsize=TITLE_PT, style="italic",
                          va="top", ha="left", color=C["ink"])

    def text(self, x, y, s, **kw):
        kw.setdefault("fontsize", AX_LABEL_PT)
        kw.setdefault("va", "top")
        return self.fig.text(self.fx(x), self.fy(y), s, **kw)

    def _measure(self, s, bold=False):
        from matplotlib.font_manager import FontProperties
        from matplotlib.textpath import TextPath

        fp = FontProperties(family=FONT, size=AX_LABEL_PT, weight="bold" if bold else "normal")
        tp = TextPath((0, 0), s.replace("$", ""), prop=fp)
        bb = tp.get_extents()
        return (bb.x1 - bb.x0 if s.strip() else 0) / 72 * 25.4 + (0.6 if s.endswith(" ") else 0)

    def _wrap_legend(self):
        avail = self.w - 2 * self.margin
        out = [(self.title, "", True)]
        for lead, body in self.legend:
            words = body.split(" ")
            first, cur = True, ""
            lead_w = self._measure(lead + " ", bold=True) if lead else 0.0
            for wd in words:
                trial = (cur + " " + wd).strip()
                width = self._measure(trial) + (lead_w if first else 0.0)
                if width > avail and cur:
                    out.append((lead if first else "", cur, first))
                    first, cur = False, wd
                else:
                    cur = trial
            out.append((lead if first else "", cur, first))
        return out

    def _draw_legend(self):
        y, x0 = self.legend_top, self.margin
        self.fig.add_artist(plt.Line2D([self.fx(x0), self.fx(self.w - x0)], [self.fy(y - 1.2)] * 2,
                                       color=C["faint"], lw=0.5))
        for i, (lead, body, _first) in enumerate(self.legend_lines):
            yy = y + i * self.line_h
            off = 0.0
            if lead:
                self.fig.text(self.fx(x0), self.fy(yy), lead, fontsize=AX_LABEL_PT, fontweight="bold",
                              va="top", ha="left")
                off = self._measure(lead + " ", bold=True)
            if body:
                self.fig.text(self.fx(x0 + off), self.fy(yy), body, fontsize=AX_LABEL_PT, va="top", ha="left")

    def save(self, stem: str):
        FIG_DIR.mkdir(exist_ok=True)
        self.fig.savefig(FIG_DIR / f"{stem}.pdf", metadata={"Creator": f"weft-qec scripts/plot_{stem}.py",
                                                            "CreationDate": None, "ModDate": None})
        self.fig.savefig(FIG_DIR / f"{stem}.png", dpi=450, metadata={"Software": "matplotlib"})
        plt.close(self.fig)
        print(f"wrote figures/{stem}.pdf/.png  ({self.w:.0f} x {self.h:.0f} mm)")


def box(ax, x, y, w, h, text="", fc="white", ec=C["ink"], lw=0.6, fs=ANNOT_PT, color=None, weight="normal",
        r=0.8, ha="center", style=None, zorder=2):
    p = FancyBboxPatch((x, y), w, h, boxstyle=f"round,pad=0,rounding_size={r}", fc=fc, ec=ec, lw=lw,
                       zorder=zorder, linestyle=style or "-")
    ax.add_patch(p)
    if text:
        tx = x + w / 2 if ha == "center" else x + 1.0
        ax.text(tx, y + h / 2, text, ha=ha, va="center", fontsize=fs, color=color or C["ink"], fontweight=weight,
                zorder=zorder + 1)
    return p


def arrow(ax, x0, y0, x1, y1, color=C["ink"], lw=0.7, style="-|>", ms=5, ls="-", cs="arc3", z=3):
    a = FancyArrowPatch((x0, y0), (x1, y1), arrowstyle=style, mutation_scale=ms, color=color, lw=lw, linestyle=ls,
                        connectionstyle=cs, zorder=z, shrinkA=0, shrinkB=0)
    ax.add_patch(a)
    return a


def despine(ax, left=True, bottom=True):
    ax.spines["left"].set_visible(left)
    ax.spines["bottom"].set_visible(bottom)


def minus(s: str) -> str:
    return s.replace("-", "−")


# ---- surface-code lattice -------------------------------------------------------------------
def plaquette(ax, x, y, fc="white", ec=C["faint"], lw=0.4, z=1, hatch=None, alpha=1.0, r=1.0):
    """A stabilizer drawn as its rotated-square plaquette (corners on the four data qubits)."""
    from matplotlib.patches import Polygon

    p = Polygon([(x - r, y), (x, y + r), (x + r, y), (x, y - r)], closed=True, fc=fc, ec=ec, lw=lw, zorder=z,
                hatch=hatch, alpha=alpha)
    ax.add_patch(p)
    return p


def lattice_axes(ax, xy, pad=1.3):
    ax.set_aspect("equal")
    ax.set_xlim(xy[:, 0].min() - pad, xy[:, 0].max() + pad)
    ax.set_ylim(xy[:, 1].min() - pad, xy[:, 1].max() + pad)
    ax.axis("off")
