"""Shared Nature-style figure toolkit for WEFT-QEC manuscript figures (Mode C, M2).

Adapted from weft-repair/scripts/figstyle.py. Layout is specified in millimetres from
the top-left corner of the canvas so composites can use free (non-grid) arrangements.
Every figure ends with a baked-in plain-language legend rendered below the panels at
the same font size as the axis labels, in the weft-phase house geometry of
docs/MANUSCRIPT_PROTOCOL.md §§2.3.4 and 2.4.1 (balanced line breaking, §2.4.3).

Typography: sans-serif (Arial, falling back to Liberation Sans / DejaVu Sans), 5-7 pt
text, 8 pt bold lowercase panel letters, no background gridlines.

Semantic colour (bound across Figures 1-6; colour-blind safe, Wong 2011 based):
  METHOD   stratified profile likelihood-ratio test (this work)   deep purple
  POOLW    pooled delta-method Wald                                amber
  FINEW    fine-stratified delta-method Wald                       vermilion
  ARMS     published moment-inversion z-test (Arms et al.)         sky blue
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
    "arms": "#56B4E9",         # published moment-inversion z-test (Arms et al. Alg. 4)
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


# ---------------------------------------------------------------- legend typesetting
# docs/MANUSCRIPT_PROTOCOL.md §2.3.4 + §2.4.1/§2.4.3 (weft-phase geometry): #BDBDBD hairline 0.45 pt with 5 mm
# side margins ~2 mm above the title; axis-label-size sans serif with line_h = 1.25; bold "Fig. N | Title." line,
# 0.25 lh gap, optional plain overview, 0.30 lh gap, then one paragraph per panel opening with a bold "a)" label and
# a true hanging indent (ind = width(label + "  "), shared across the legend so the gutter is one vertical line).
# Lines are broken by a balanced dynamic-programming (Knuth-Plass style) wrapper, not greedily.
LEG_MARGIN_MM = 5.0
LEG_LINE_H = 1.25
LEG_GAP_TITLE = 0.25
LEG_GAP_ITEM = 0.30
HAIRLINE_PT = 0.45
_WIDTH_SAFETY = 1.015  # Agg hinting at 450 dpi renders ~1.3% wider than true metrics (PDF); never overrun

_OPS = {"×", "=", "≤", "≥", "<", ">", "±", "→", "÷", "≈", "~", "vs", "of"}
_GLUE_NEXT = {"Fig.", "Figs", "Figure", "Methods", "Extended", "Data", "p", "r", "n"}
_UNITS = {"mm", "pt", "bp", "%", "ms", "µs", "cycles", "cycles:", "cycles,", "cycles)", "runs", "runs;", "shots"}
_GLUE_NUM = {"distance", "stabilizer", "Stabilizer", "stabilizers", "Stabilizers", "round", "threshold", "median"}


def _num(t: str) -> bool:
    t = t.strip("()[],;:.")
    return bool(t) and (t[0].isdigit() or t[0] in "−-~≈<>≤≥") and any(ch.isdigit() for ch in t)


def atomic_tokens(text: str) -> list[str]:
    """Split on spaces, but keep numeric/unit/operator expressions unbreakable.

    '2.1 × 10⁻⁵', 'p ≤ 0.001', 'G² = 20', 'r ≥ 0.90', '0.003894 vs 0.000360' (numeric 'vs' only), 'Fig. 2e',
    '12 mm' stay on one line. 'of' glues only between two numbers ('3 of 4').
    """
    raw = [t for t in text.split(" ") if t]
    out: list[str] = []
    glue = False
    for i, t in enumerate(raw):
        prev = out[-1] if out else None
        nxt = raw[i + 1] if i + 1 < len(raw) else None
        is_op = t in _OPS and t not in ("vs", "of")
        is_numword = t in ("vs", "of") and prev is not None and _num(prev.split(" ")[-1]) and nxt is not None and _num(nxt)
        if out and (glue or is_op or is_numword or (t in _UNITS and _num(prev.split(" ")[-1]))
                    or (_num(t) and prev.split(" ")[-1] in _GLUE_NUM)):
            out[-1] = prev + " " + t
        else:
            out.append(t)
        glue = is_op or is_numword or t in _GLUE_NEXT
    return out


def balanced_wrap(tokens: list[str], widths: list[float], space: float, avail: float) -> list[list[str]]:
    """Minimum-raggedness line breaking with runt penalties on the final line (§2.4.3)."""
    n = len(tokens)
    if n == 0:
        return [[]]
    INF = float("inf")
    best = [INF] * (n + 1)
    brk = [n] * (n + 1)
    best[n] = 0.0
    for i in range(n - 1, -1, -1):
        w = -space
        for j in range(i + 1, n + 1):
            w += space + widths[j - 1]
            if w > avail and j > i + 1:
                break
            if j == n:
                cost = 0.0
                if i > 0:  # a multi-line paragraph: penalise a runt last line
                    if w < 0.25 * avail:
                        cost += 1e4 + 1e4 * (0.25 - w / avail)
                    if (j - i) <= 2 and len(" ".join(tokens[i:j])) < 14:
                        cost += 1e4
            else:
                cost = 1e3 * ((avail - max(w, 0.0)) / avail) ** 2
            cost += 5.0  # mild per-line cost: never trade an extra line for evenness
            if cost + best[j] < best[i]:
                best[i], brk[i] = cost + best[j], j
    lines, i = [], 0
    while i < n:
        lines.append(tokens[i:brk[i]])
        i = brk[i]
    return lines


class Canvas:
    """A figure laid out in mm from the top-left corner, plus a baked-in legend block.

    legend: [("a)", text), ("b)", text), ...] — one paragraph per panel; overview: optional 1-2 plain sentences.
    title: the full bold first line, e.g. "Fig. 2 | Headline sentence."
    """

    def __init__(self, panel_h_mm: float, legend: list[tuple[str, str]], title: str, overview: str | None = None,
                 width_mm: float = FIG_W_MM, legend_gap_mm: float = 3.0, margin_mm: float = 4.0):
        assert title.startswith(("Fig. ", "Extended Data Fig. ", "Repository Process Diagram")) and " | " in title and title.endswith("."), title
        for lab, body in legend:
            assert lab.endswith(")") and len(lab) <= 6 and not body.startswith(" "), lab
        self.w = width_mm
        self.margin = margin_mm
        self.panel_h = panel_h_mm
        self.legend = legend
        self.overview = overview
        self.title = title
        self.lh = AX_LABEL_PT * LEG_LINE_H / 72 * 25.4
        self.line_h = self.lh
        self._wcache: dict = {}
        self.legend_top = panel_h_mm + legend_gap_mm
        self.legend_blocks = self._layout_legend()
        self.legend_h = self._legend_bottom - self.legend_top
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
        """True advance width in mm (exact for the PDF); the safety factor covers Agg hinting in the PNG."""
        key = (s, bold)
        if key not in self._wcache:
            from matplotlib.font_manager import FontProperties
            from matplotlib.textpath import text_to_path

            fp = FontProperties(family=FONT, size=AX_LABEL_PT, weight="bold" if bold else "normal")
            w_pt = text_to_path.get_text_width_height_descent(s, fp, ismath=False)[0] if s else 0.0
            self._wcache[key] = w_pt / 72 * 25.4 * _WIDTH_SAFETY
        return self._wcache[key]

    def _wrap(self, text, avail, bold=False):
        toks = atomic_tokens(text)
        widths = [self._measure(t, bold) for t in toks]
        space = self._measure("a b", bold) - self._measure("ab", bold)
        return [" ".join(line) for line in balanced_wrap(toks, widths, space, avail)]

    def _layout_legend(self):
        """Return [(x_mm, y_mm, text, bold)] and set self._legend_bottom."""
        x0, full = LEG_MARGIN_MM, self.w - 2 * LEG_MARGIN_MM
        ind = max((self._measure(lab + "  ", bold=True) for lab, _ in self.legend), default=0.0)
        blocks, y = [], self.legend_top
        for ln in self._wrap(self.title, full, bold=True):
            blocks.append((x0, y, ln, True))
            y += self.lh
        y += LEG_GAP_TITLE * self.lh
        if self.overview:
            for ln in self._wrap(self.overview, full):
                blocks.append((x0, y, ln, False))
                y += self.lh
            y += LEG_GAP_ITEM * self.lh
        for k, (lab, body) in enumerate(self.legend):
            if k:
                y += LEG_GAP_ITEM * self.lh
            blocks.append((x0, y, lab, True))
            for ln in self._wrap(body, full - ind):
                blocks.append((x0 + ind, y, ln, False))
                y += self.lh
        self._legend_bottom = y + 0.4
        self.legend_ind = ind
        return blocks

    def _draw_legend(self):
        y_rule = self.legend_top - 2.0
        self.fig.add_artist(plt.Line2D([self.fx(LEG_MARGIN_MM), self.fx(self.w - LEG_MARGIN_MM)], [self.fy(y_rule)] * 2,
                                       color="#BDBDBD", lw=HAIRLINE_PT, solid_capstyle="butt"))
        for x, y, txt, bold in self.legend_blocks:
            self.fig.text(self.fx(x), self.fy(y), txt, fontsize=AX_LABEL_PT, fontweight="bold" if bold else "normal",
                          va="top", ha="left")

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
