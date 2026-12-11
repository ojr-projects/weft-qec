"""Figure 6 — Out-of-sample logical decoding on the ten held-out distance-7 Willow runs.

  a  Overall logical error rate of all nine decoding models (500,000 shots), beside Google's archived decoder output.
  b  Logical error rate by basis and memory depth for the pairwise models, the best model and Google's archived output.
  c  Change in logical errors caused by adding hyperedges, per run, against the matched pairwise model.
  d  Shots fixed and shots broken by each addition (the two discordant counts of the paired McNemar test).

Every number is read from results/r6_decoding_validation_results.json (literals asserted in
figdata.assert_decoding_literals()). Deterministic. Run:  python scripts/plot_fig6_decoding.py
"""
from __future__ import annotations

import numpy as np
from matplotlib.colors import LinearSegmentedColormap, TwoSlopeNorm
from matplotlib.lines import Line2D

import figdata as fd
import figstyle as fs
from figstyle import AX_LABEL_PT, C, SMALL_PT, TICK_PT

INK, MUTED = C["ink"], C["muted"]
D = fd.dec()
RUNS = D["runs"]
OV = D["overall_summary"]["arms"]
BS = D["basis_summary"]
DEPTH = [170, 190, 210, 230, 250]
KEYS = [f"{b}/r{r}" for b in "XZ" for r in DEPTH]
assert set(KEYS) == set(RUNS)

REF, RL, GOOG = "#7F8C99", "#B07D2B", "#B8002E"
LIGHT = C["method_l"]
# (key, label, colour, matched pairwise model)
ARMS = [
    ("base_si1000", "reference circuit model", REF, None),
    ("base_rl", "Google's learned model", RL, None),
    ("rl_plus_weft_o3_o4_a4", "   + three- and four-body (this work)", LIGHT, "base_rl"),
    ("rl_plus_weft_o4_a4", "   + four-body only (this work)", C["method"], "base_rl"),
    ("base_pij", "relearned pairwise model", INK, None),
    ("pij_plus_loose_o3_o4_a4", "   + three- and four-body (no test)", "#A9B3BC", "base_pij"),
    ("pij_plus_arms_o3_o4_a4", "   + three- and four-body (Arms et al.)", C["arms"], "base_pij"),
    ("pij_plus_weft_o3_o4_a4", "   + three- and four-body (this work)", LIGHT, "base_pij"),
    ("pij_plus_weft_o4_a4", "   + four-body only (this work)", C["method"], "base_pij"),
]
assert {a[0] for a in ARMS} == set(OV)


def err(k, runs=KEYS):
    return sum(RUNS[r]["arms"][k]["errors"] for r in runs)


def ler(k, runs=KEYS):
    return err(k, runs) / (50000 * len(runs))


def goog(runs=KEYS, which="google_rl_ler"):
    return float(np.mean([RUNS[r]["google_reference_check"][which] for r in runs]))


def pair(k, base, runs=KEYS):
    """(fixed, broken, net) summed over runs against a matched pairwise model."""
    v = [RUNS[r]["arms"][k][f"vs_{base}"] for r in runs]
    f, b, n = (sum(x[q] for x in v) for q in ("fixed", "broken", "net_delta_errors"))
    assert b - f == n == err(k, runs) - err(base, runs)
    return f, b, n


XK, ZK = KEYS[:5], KEYS[5:]
AUG = [a for a in ARMS if a[3]]
WK = "pij_plus_weft_o4_a4"
assert pair(WK, "base_pij")[2] == -340
assert pair(WK, "base_pij", XK)[2] == -173 and pair(WK, "base_pij", ZK)[2] == -167
assert [pair(k, "base_pij", XK)[2] for k in ("pij_plus_weft_o3_o4_a4", "pij_plus_arms_o3_o4_a4", "pij_plus_loose_o3_o4_a4")] == \
    [-373, -410, -378]
Z3 = [pair(k, "base_pij", ZK)[2] for k in ("pij_plus_weft_o3_o4_a4", "pij_plus_arms_o3_o4_a4", "pij_plus_loose_o3_o4_a4")]
assert (min(Z3), max(Z3)) == (250, 275)
NT = {k: float(np.mean([RUNS[r]["arms"][k]["mean_tmpls_added"] for r in KEYS])) for k, *_ in AUG}
assert round(NT[WK]) == 36
BEST = min(OV, key=lambda k: err(k))
assert BEST == WK
assert goog() < ler(WK) and goog(XK) < min(ler(k, XK) for k in OV) and goog(ZK) < min(ler(k, ZK) for k in OV)
assert (round(goog(), 4), round(ler(WK), 4)) == (0.2889, 0.2939)
AGR = [RUNS[r]["google_reference_check"]["pm_rl_agreement"] for r in KEYS]
assert (round(100 * min(AGR)), round(100 * max(AGR))) == (77, 84)

OVERVIEW = ("Does knowing about these faults help a decoder? Whatever a model learns, it learns from half the shots of a "
            "held-out distance-7 run and is scored on the other half, then the halves are swapped (10 runs, 500,000 shots, one "
            "correlated matching decoder throughout). The logical error rate is the share of shots decoded wrongly.")
LEGEND = [
    ("a)",
     "Overall logical error rate, lower is better. The large gain comes from simply re-estimating the ordinary one- and "
     "two-detector fault rates from the data (0.3077 to 0.2946). Adding the 36 four-detector faults this work confirms "
     "gives a small further gain (0.2939), the best of the nine models. Red line: Google's own archived decoder output for the "
     "same shots, which beats all nine; see b."),
    ("b)",
     "The same by memory basis and number of cycles. Google's output (red) was published with the data; given the same "
     "learned error model, our decoder reproduces only 77–84% of its answers, for reasons we have not found. The nine models "
     "are a fair comparison with one another, but none improves on the published decoding overall."),
    ("c)",
     "Extra (red) or avoided (blue) logical errors when hyperedges are added to a pairwise model, in each run of 50,000 "
     "shots. Four-detector faults alone help in 9 of 10 runs on the relearned model (340 fewer errors, "
     "p = 0.0002) and hurt in none on Google's learned model (267 fewer). Adding three-detector faults as well "
     "harms every Z-basis run, whichever test selects them, and on the relearned model helps every X-basis run."),
    ("d)",
     "Why the net gains are small: each addition changes the outcome of 7,000–30,000 of the 500,000 shots, fixing some (left) and "
     "breaking nearly as many (right). Far right: the net, and p from a paired (McNemar) test, not corrected for the six "
     "comparisons; no model was singled out in advance."),
]
c = fs.Canvas(panel_h_mm=137, legend=LEGEND, overview=OVERVIEW,
              title="Fig. 6 | Relearned pairwise rates, plus a few confirmed four-detector faults, lower logical error "
                    "on held-out runs.")

# ---------------------------------------------------------------- (a) overall logical error rate
c.label("a", 1, 1, "Overall logical error rate, nine models")
A = c.ax(50, 10, 42, 52)
n = len(ARMS)
for i, (k, lab, col, base) in enumerate(ARMS):
    y = n - 1 - i
    v = ler(k)
    if base:
        A.plot([ler(base), v], [y, y], color=C["faint"], lw=0.8, zorder=1)
    A.plot(v, y, "o", ms=5.0 if k == BEST else 4.0, mfc=col, mec="white", mew=0.4, zorder=3)
    A.text(max(v, ler(base) if base else v) + 0.0006, y, f"{v:.4f}", fontsize=SMALL_PT, va="center", ha="left", color=INK,
           fontweight="bold" if k == BEST else "normal")
    c.text(3 if base is None else 5.5, 10 + (n - 0.4 - y) / (n + 0.2) * 52, lab.strip(), fontsize=SMALL_PT + 0.3, va="center",
           fontweight="bold" if k == BEST or base is None else "normal", color=C["method"] if k == BEST else INK)
A.axvline(goog(), color=GOOG, lw=0.9, ls="--", zorder=0)
A.text(goog() + 0.0005, n - 0.75, f"Google's archived decoder {goog():.4f}", color=GOOG, fontsize=SMALL_PT, va="bottom", ha="left")
A.set_ylim(-0.6, n - 0.4)
A.set_yticks([])
A.spines["left"].set_visible(False)
A.set_xlim(0.2875, 0.3105)
A.set_xticks([0.29, 0.30, 0.31])
A.set_xticklabels(["0.29", "0.30", "0.31"])
A.set_xlabel("logical error rate (500,000 shots)")

# ---------------------------------------------------------------- (b) by basis and depth
c.label("b", 98, 1, "By basis and memory depth")
for j, (b, kk) in enumerate((("X", XK), ("Z", ZK))):
    B = c.ax(109 + j * 37, 12, 30, 50)
    for k, col, lw, z in (("base_si1000", REF, 1.0, 2), ("base_rl", RL, 1.0, 2), ("base_pij", INK, 1.0, 3), (WK, C["method"], 1.4, 4)):
        B.plot(DEPTH, [ler(k, [r]) for r in kk], "o-", color=col, lw=lw, ms=3.0, mec="white", mew=0.3, zorder=z)
    B.plot(DEPTH, [goog([r]) for r in kk], "s--", color=GOOG, lw=0.9, ms=2.8, mec="white", mew=0.3, zorder=3)
    B.set_xticks(DEPTH)
    B.set_xlim(163, 257)
    B.set_ylim(0.225, 0.342)
    B.set_title(f"{b} basis", fontsize=AX_LABEL_PT, pad=2)
    B.set_xlabel("cycles")
    if j == 0:
        B.set_ylabel("logical error rate")
c.fig.legend([Line2D([], [], color=x, lw=1.2, ls=l, marker=m, ms=3, mec="white") for x, l, m in
              ((REF, "-", "o"), (RL, "-", "o"), (INK, "-", "o"), (C["method"], "-", "o"), (GOOG, "--", "s"))],
             ["reference circuit model", "Google's learned model", "relearned pairwise", "relearned + four-body (this work)",
              "Google's archived decoder output"], loc="upper left",
             bbox_to_anchor=(c.fx(104), c.fy(68)), ncol=2, frameon=False, fontsize=SMALL_PT, handlelength=1.8, columnspacing=0.9)

# ---------------------------------------------------------------- (c) per-run change heatmap
c.label("c", 1, 78, "Change in logical errors per run (blue: fewer)")
ORDER = [("base_pij", "pij_plus_weft_o4_a4"), ("base_rl", "rl_plus_weft_o4_a4"), ("base_pij", "pij_plus_weft_o3_o4_a4"),
         ("base_pij", "pij_plus_arms_o3_o4_a4"), ("base_pij", "pij_plus_loose_o3_o4_a4"), ("base_rl", "rl_plus_weft_o3_o4_a4")]
ROWLAB = {"pij_plus_weft_o4_a4": ("four-body only (this work)", "relearned"), "rl_plus_weft_o4_a4": ("four-body only (this work)", "Google's"),
          "pij_plus_weft_o3_o4_a4": ("three + four-body (this work)", "relearned"),
          "pij_plus_arms_o3_o4_a4": ("three + four-body (Arms et al.)", "relearned"),
          "pij_plus_loose_o3_o4_a4": ("three + four-body (no test)", "relearned"),
          "rl_plus_weft_o3_o4_a4": ("three + four-body (this work)", "Google's")}
M = np.array([[pair(k, base, [r])[2] for r in KEYS] for base, k in ORDER])
assert (M[0] < 0).sum() == 9 and (M[1] <= 0).all() and (M[2:, 5:] > 0).all()
cmap = LinearSegmentedColormap.from_list("d", ["#1F6FB2", "#FFFFFF", "#C8443A"])
H = c.ax(45, 88, 74, 40)
H.imshow(M, aspect="auto", cmap=cmap, norm=TwoSlopeNorm(0, -150, 150), interpolation="nearest")
for i in range(6):
    for j in range(10):
        H.text(j, i, f"{M[i, j]:+d}".replace("-", "−") if M[i, j] else "0", ha="center", va="center", fontsize=SMALL_PT - 0.2,
               color="white" if abs(M[i, j]) > 95 else INK)
    lab, base = ROWLAB[ORDER[i][1]]
    yy = 88 + (i + 0.5) * 40 / 6
    c.text(44, yy - 1.1, "+ " + lab, fontsize=SMALL_PT + 0.1, ha="right", va="center", color=C["method"] if i < 2 else INK,
           fontweight="bold" if i < 2 else "normal")
    c.text(44, yy + 1.2, f"on {base} model" + f"; {NT[ORDER[i][1]]:.0f} added", fontsize=SMALL_PT - 0.4, ha="right", va="center", color=MUTED)
H.axvline(4.5, color="white", lw=2.0)
H.axhline(1.5, color="white", lw=2.0)
H.set_xticks(range(10))
H.set_xticklabels(DEPTH * 2, fontsize=TICK_PT - 0.3)
H.set_yticks([])
H.tick_params(length=0)
for sp in H.spines.values():
    sp.set_visible(False)
H.set_xlabel("cycles", labelpad=1)
for x, b in ((2, "X basis"), (7, "Z basis")):
    H.text(x, -0.62, b, ha="center", va="bottom", fontsize=AX_LABEL_PT)

# ---------------------------------------------------------------- (d) fixed vs broken
c.label("d", 123, 78, "Shots fixed and broken")
F = c.ax(125, 88, 33, 40)
mx = 0
for i, (base, k) in enumerate(ORDER):
    f, b, net = pair(k, base)
    p = OV[k][f"vs_{base}"]["p_mcnemar"]
    mx = max(mx, f, b)
    F.barh(i, -f, color="#1F6FB2", height=0.6, lw=0)
    F.barh(i, b, color="#C8443A", height=0.6, lw=0)
    sm = f < 8000
    F.text(-f - 300 if sm else -f / 2, i, f"{f:,}", ha="right" if sm else "center", va="center", fontsize=SMALL_PT - 0.4, color=INK if sm else "white")
    F.text(b + 300 if sm else b / 2, i, f"{b:,}", ha="left" if sm else "center", va="center", fontsize=SMALL_PT - 0.4, color=INK if sm else "white")
    ps = f"p = {p:.4f}" if 1e-4 <= p < 0.01 else (f"p = {p:.2f}" if p >= 0.01 else "p < 0.0001")
    F.text(1.04, i, f"net {net:+,d}".replace("-", "−") + f"\n{ps}", transform=F.get_yaxis_transform(), fontsize=SMALL_PT, va="center",
           ha="left", fontweight="bold" if i < 2 else "normal", color=C["method"] if i < 2 else INK)
F.axvline(0, color=INK, lw=0.6)
F.set_ylim(5.5, -0.5)
F.set_xlim(-mx * 1.05, mx * 1.05)
F.set_yticks([])
F.spines["left"].set_visible(False)
tk = 10000 if mx > 5000 else 2000
F.set_xticks([-tk, 0, tk])
F.set_xticklabels([f"{tk:,}", "0", f"{tk:,}"])
F.set_xlabel("← fixed     shots     broken →", labelpad=1)

c.save("fig6_decoding_validation")
