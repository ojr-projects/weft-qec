"""Figure 4 — Reproducible circuit-forbidden triples and temporal hotspots, beside the failed cross-basis hypothesis.

  a  Where the findings sit on the distance-7 chip: frozen top-10 circuit-forbidden triples, hotspot stabilizers
     (0, 26 confirmed; 13, 14 descriptive) and the post-hoc outlier sites (frozen_dev_manifest_v05.json;
     motif indices from the AUDIT 3 log, E48).
  b  Replication of the frozen top-10 triples in all 18 held-out distance-7 runs (val_dev_audit2_sidecar.json,
     vault_final_audit3_sidecar.json).
  c  Three-round temporal hotspot G2 per final-test run against the 48-test threshold chi2.isf(0.05/48, 1) = 10.752.
  d  Pre-registered cross-basis (X vs Z) agreement of three-body weights across all validation and final-test rounds:
     8 motif classes, Pearson within-geometry r (the pre-registered quantity), plus the naive connected cumulant and
     Spearman rank correlation for the failing class (val_dev_audit2_results.json, vault_final_audit3_results.json).
  e  Post-hoc anatomy of the failure: X vs Z weights at 210 cycles, and agreement with single outlier motifs removed.
  g  Shot-block bootstrap variance inflation, 50 and 70 cycles (r2_r4_r5_r7_upgrades_results.json: R5); the p-hat
     intervals beside b are R3 of the same file.
  f  Circuit-forbidden (Class II) cross-basis agreement: this estimator vs the naive connected cumulant.

[T12-S18](a),(b),(d): H2 failed (3/4 validation, 4/5 final test); the localisation is post hoc; threshold 10.752;
stabilizers 13 and 14 descriptive. The decoder-prior comparison carries no claim and is not drawn.
Deterministic; reads only committed JSONs. Run:  python scripts/plot_fig4.py
"""
from __future__ import annotations

import numpy as np
from matplotlib.colors import LogNorm
from matplotlib.lines import Line2D
from matplotlib.patches import Circle

import figdata as fd
import figstyle as fs
from figstyle import ANNOT_PT, C, SMALL_PT, TICK_PT

INK, MUTED = C["ink"], C["muted"]

# ======================================================================= data
MAN = fd.man()
XY = fd.xy(fd.D7)
MOT = fd.spec(fd.D7)["motifs"]
T10 = MAN["h4_frozen"]["class2_top10_indices"]
assert MAN["h4_frozen"]["class2_top10_signs_dev"] == [1] * 10
CRIT3 = fd.vf()["results"]["d7_order3"]["crit_g2"]
assert CRIT3 == fd.vd()["results"]["d7_order3"]["crit_g2"] == 16.85

RUNS_V = list(fd.vds()["order3_per_motif"][fd.D7].keys())
RUNS_T = list(fd.vfs()["order3_per_motif"][fd.D7].keys())
assert len(RUNS_V) == 8 and len(RUNS_T) == 10


def t10_arrays(src, runs):
    rr = src["order3_per_motif"][fd.D7]
    g = np.array([np.asarray(rr[r]["strat_1s_w0"]["g2"])[T10] for r in runs]).T
    w = np.array([np.asarray(rr[r]["strat_1s_w0"]["w_hat"])[T10] for r in runs]).T
    return g, w


GV, WV = t10_arrays(fd.vds(), RUNS_V)
GT, WT = t10_arrays(fd.vfs(), RUNS_T)
G10 = np.hstack([GV, GT])
assert (G10 >= CRIT3).all() and (np.hstack([WV, WT]) > 0).all()
assert round(GT.min(), 1) == 281.5

HG = fd.hotspot_g2()
HOT = [(0, True), (26, True), (13, False), (14, False)]
HOT_A4 = {k: sum(r["A4_sig_48"] for r in fd.vf()["results"]["h4_class2_and_hotspots"]["persistent_hotspots"][str(k)]["runs"].values())
          for k, _ in HOT}

ROUNDS = fd.VAL_ROUNDS + fd.TEST_ROUNDS


def cb_series(patch_key, cls, field):
    out = []
    for r in ROUNDS:
        src = fd.vd() if r in fd.VAL_ROUNDS else fd.vf()
        out.append(src["results"][patch_key]["cross_basis"][r][cls][field])
    return np.array(out)


CLASSES = [("d7_order3", "B1_ClassI"), ("d7_order3", "B2_ClassI"), ("d7_order3", "B1_ClassII"), ("d7_order3", "B2_ClassII"),
           ("d5_order3", "B1_ClassI"), ("d5_order3", "B2_ClassI"), ("d5_order3", "B1_ClassII"), ("d5_order3", "B2_ClassII")]
FAIL = cb_series("d7_order3", "B1_ClassI", "weft_within_geom_r")
assert [r for r, v in zip(ROUNDS, FAIL) if v < 0.9] == ["r90", "r130", "r150", "r190", "r210", "r230", "r250"]
SPEAR = cb_series("d7_order3", "B1_ClassI", "weft_spearman_rho")
assert round(SPEAR[4:].min(), 4) == 0.8681 and round(SPEAR[4:].max(), 4) == 0.98

# post-hoc sensitivity (E48 in the AUDIT 3 log)
B1I = np.array([i for i, m in enumerate(MOT) if m["family"] == "B1_spatial_t0" and m["class_label"] == "ClassI"])
SC = fd.vfs()["order3_per_motif"][fd.D7]


def xz(r):
    return (np.asarray(SC[f"X/{r}"]["strat_1s_w0"]["w_hat"])[B1I], np.asarray(SC[f"Z/{r}"]["strat_1s_w0"]["w_hat"])[B1I])


SENS = []
for r, m in [("r190", 668), ("r210", 594), ("r230", 594)]:
    X, Z = xz(r)
    k = B1I != m
    SENS.append((r, m, np.corrcoef(X, Z)[0, 1], np.corrcoef(X[k], Z[k])[0, 1]))
assert [round(s[3], 3) for s in SENS] == [0.893, 0.974, 0.988]
X250, Z250 = xz("r250")
R250 = np.corrcoef(X250, Z250)[0, 1]
assert [n[0] for n in MOT[594]["nodes"]] == [27, 33, 34] and [n[0] for n in MOT[668]["nodes"]] == [40, 44, 46]
CLUSTER = [28, 34, 35, 38]

CII_W = cb_series("d7_order3", "B1_ClassII", "weft_raw_pearson_r")
CII_K = cb_series("d7_order3", "B1_ClassII", "naive_k3_pearson_r")
CI_W = cb_series("d7_order3", "B1_ClassI", "weft_raw_pearson_r")
CI_K = cb_series("d7_order3", "B1_ClassI", "naive_k3_pearson_r")

# ======================================================================= legend
OVERVIEW = ("What replicates and what does not, on distance-7 runs unless stated. Two findings hold on held-out data "
            "(a–c); the X/Z stability of circuit-supported three-body weights does not (d, e).")
LEGEND = [
    ("a)",
     "The chip with the findings placed on it. Blue triangles: the 10 strongest circuit-forbidden three-detector "
     "motifs, chosen on development data and then frozen (small open circle = the detector one round later). Pink: "
     "stabilizers with a persistent three-round self-correlation (filled = confirmed, dashed = descriptive only). Grey "
     "dashed outlines: sites singled out after the fact to explain the failure in d (post hoc, not a result)."),
    ("b)",
     "Test statistic of each frozen motif in every held-out run. All 180 cells exceed the Bonferroni threshold (16.85) "
     "with the same sign as in development; the smallest held-out test value is 281.5. Right, what that means physically: the "
     "fault probability of each triple (dot: median over the 10 test runs; thick bar: 95% interval of a typical "
     "single run; thin bar: range over runs). The reference circuit model gives all ten exactly zero."),
    ("c)",
     "Three-round hotspot statistic per held-out test run against the 48-test threshold 10.752. Stabilizer 0 passes 10/10 "
     "runs; stabilizer 26 passes 9/10 (missing at Z, 170 cycles: 9.95); their median fault probabilities are 0.000375 and 0.000219. Stabilizers 13 and 14 are shown for context "
     "only."),
    ("d)",
     "Test that X- and Z-basis experiments give the same three-body weights (agreement r ≥ 0.90, dashed line). It "
     "fails for circuit-supported spatial triples on distance 7 (thick teal): 3 of 4 validation rounds, then 4 of 5 "
     "test rounds. Individual weights shift between acquisitions, although their rank order is stable (dotted, "
     "Spearman) and the naive cumulant fails the same way (dashed). Other classes, and distance 5, mostly stay high."),
    ("e)",
     "Post hoc only: at 210 cycles a single motif (highlighted) drives the disagreement; removing one motif raises r "
     "to 0.893, 0.974 and 0.988 at 190, 210 and 230 cycles, but this does not work at 250, where a cluster of stabilizers (28, 34, 35, 38; also seen in "
     "validation) is involved."),
    ("f)",
     "For circuit-forbidden triples this estimator keeps X/Z agreement near 0.95 while the naive connected cumulant "
     "falls to 0.70–0.81 at 210–250 cycles."),
    ("g)",
     "How much wider the real uncertainty is than the test assumes, from resampling blocks of whole shots on two development "
     "runs (1 = no extra spread; tick = median, bar = middle half, cross = largest). For the top-10 triples (dots) the "
     "median is 1.45 and 1.27; all ten stay significant after correction. The largest values (triple 3 at 50 cycles, triple 10 at 70) "
     "do not repeat in the other run, so they are transient. The 20 circuit-supported triples sampled are worse (median about 2, up to 25): their G² overstates the evidence."),
]

c = fs.Canvas(panel_h_mm=172, legend=LEGEND, overview=OVERVIEW,
              title="Fig. 4 | Circuit-forbidden triples and hotspots replicate on held-out data; cross-basis "
                    "stability of circuit-supported weights does not.")

# ---------------------------------------------------------------- (a) lattice
c.label("a", 1, 1, "Findings on the chip")
L = c.ax(2, 8, 50, 50)
T = fd.stab_types(fd.D7)
for k, (x, y) in enumerate(XY):
    fs.plaquette(L, x, y, fc="#F4F4F4" if T[k] == "X" else "#E6E6E6", ec="white", lw=0.5, z=1)
for k, conf in HOT:
    x, y = XY[k]
    fs.plaquette(L, x, y, fc=C["hot"] if conf else "white", ec=C["hot"], lw=0.9, z=3)
    L.text(x, y, str(k), ha="center", va="center", fontsize=SMALL_PT - 0.6, color="white" if conf else C["hot"],
           fontweight="bold", zorder=9,
           bbox=dict(boxstyle="circle,pad=0.12", fc=C["hot"] if conf else "white", ec="none"))
    if not conf:
        L.patches[-1].set_linestyle((0, (2, 1)))
for k in set(CLUSTER) | {27, 33, 34, 40, 44, 46}:
    x, y = XY[k]
    fs.plaquette(L, x, y, fc="none", ec=C["posthoc"], lw=0.7, z=5, r=0.82)
    L.patches[-1].set_linestyle((0, (1.5, 1)))
for i in T10:
    nodes = MOT[i]["nodes"]
    pts = np.array([XY[s] for s, _ in nodes])
    L.fill(pts[:, 0], pts[:, 1], fc=C["forb"], ec=C["forb"], alpha=0.25, lw=0.0, zorder=6)
    L.plot(np.r_[pts[:, 0], pts[0, 0]], np.r_[pts[:, 1], pts[0, 1]], color=C["forb"], lw=0.9, zorder=6)
    for (s, t), (x, y) in zip(nodes, pts):
        L.add_patch(Circle((x, y), 0.22, fc="white" if t else C["forb"], ec=C["forb"], lw=0.6, zorder=7))
fs.lattice_axes(L, XY)
c.text(4, 56.5, "grey dashed: post hoc sites (not a result)", fontsize=SMALL_PT - 0.3, color=C["posthoc"])

# ---------------------------------------------------------------- (b) replication heatmap
c.label("b", 55, 1, "Top-10 circuit-forbidden triples in all 18 held-out runs, and how often they occur")
Hb = c.ax(70, 12, 78, 34)
im = Hb.imshow(G10, aspect="auto", cmap="Blues", norm=LogNorm(100, 5000), interpolation="nearest")
for i in range(10):
    for j in range(18):
        v = G10[i, j]
        Hb.text(j, i, f"{v:.0f}", ha="center", va="center", fontsize=SMALL_PT - 1.6,
                color="white" if v > 900 else INK)
Hb.axvline(7.5, color="white", lw=1.6)
Hb.set_xticks(range(18))
Hb.set_xticklabels([r.replace("/r", "\n") for r in RUNS_V + RUNS_T], fontsize=SMALL_PT - 1.1)
Hb.set_yticks(range(10))
Hb.set_yticklabels([f"triple {k + 1}" for k in range(10)], fontsize=SMALL_PT - 0.6)
Hb.tick_params(length=0, pad=1)
for sp in Hb.spines.values():
    sp.set_visible(False)
c.text(70 + 78 * 4 / 18, 9.2, "held-out validation", fontsize=SMALL_PT, ha="center", color=C["val"], fontweight="bold")
c.text(70 + 78 * 13 / 18, 9.2, "held-out test", fontsize=SMALL_PT, ha="center", color=C["test"], fontweight="bold")
c.text(70, 51.5, f"basis / cycles.  Cell = G² (all ≥ 16.85, same sign as development; smallest test value {GT.min():.1f})",
       fontsize=SMALL_PT - 0.2, color=INK)
EFF = {r["motif_idx"]: r for r in fd.up()["R3_effect_sizes"]["top10_forbidden"]}
assert set(EFF) == set(T10)
PH = c.ax(152, 12, 25, 34)
for i, m in enumerate(T10):
    e = EFF[m]
    PH.plot([e["p_min"], e["p_max"]], [i, i], color=C["forb_l"], lw=1.0, solid_capstyle="butt", zorder=2)
    PH.plot(e["p_med_ci95"], [i, i], color=C["forb"], lw=2.2, alpha=0.75, solid_capstyle="butt", zorder=3)
    PH.plot(e["p_med"], i, "o", ms=3.0, mfc=C["forb"], mec="white", mew=0.4, zorder=4)
PH.plot([0, 0], [-0.5, 9.5], color=INK, lw=0.9, zorder=3)
PH.text(0.00004, -0.75, "model: 0", fontsize=SMALL_PT - 0.5, va="bottom", ha="left")
PH.set_ylim(9.5, -0.5)
PH.set_xlim(0, 0.0019)
PH.set_xticks([0, 0.0005, 0.001, 0.0015])
PH.set_xticklabels(["0", "0.0005", "0.001", "0.0015"], fontsize=TICK_PT - 0.6)
PH.set_yticks([])
PH.spines["left"].set_visible(False)
PH.set_xlabel("fault probability", fontsize=SMALL_PT + 0.4)
cb = c.ax(122, 56, 26, 1.6)
import matplotlib as mpl  # noqa: E402

mpl.colorbar.ColorbarBase(cb, cmap=mpl.colormaps["Blues"], norm=LogNorm(100, 5000), orientation="horizontal")
cb.tick_params(labelsize=TICK_PT - 0.8, length=1)
cb.set_title("G²", fontsize=SMALL_PT, pad=1)

# ---------------------------------------------------------------- (c) hotspots
c.label("c", 1, 64, "Three-round hotspots, held-out test")
Hc = c.ax(11, 73, 46, 34)
xs = np.arange(10)
_end = sorted(((np.log10(HG[k][RUNS_T[-1]]), k) for k, _ in HOT))
LABY, _prev = {}, -9
for lv, k in _end:
    lv = max(lv, _prev + 0.2)
    LABY[k] = 10 ** lv
    _prev = lv
for k, conf in HOT:
    v = np.array([HG[k][r] for r in RUNS_T])
    Hc.plot(xs, v, color=C["hot"], lw=1.1 if conf else 0.6, ls="-" if conf else (0, (2, 1.5)), zorder=2,
            alpha=1 if conf else 0.75)
    Hc.plot(xs, v, "o", ms=3.0 if conf else 2.4, mfc=C["hot"] if conf else "white", mec=C["hot"], mew=0.6, zorder=3)
    n = int((v > fd.CRIT48).sum())
    Hc.text(9.3, LABY[k], f"{k}: {n}/10" + ("" if conf else " (descr.)"), fontsize=SMALL_PT - 0.4, va="center",
            color=C["hot"], fontweight="bold" if conf else "normal", clip_on=False)
miss = HG[26]["Z/r170"]
Hc.annotate(f"{miss:.2f}", (1, miss), xytext=(1.6, 3.2), fontsize=SMALL_PT - 0.3, color=C["fail"],
            arrowprops=dict(arrowstyle="-", color=C["fail"], lw=0.5))
Hc.plot(1, miss, "o", ms=5, mfc="none", mec=C["fail"], mew=0.8, zorder=4)
Hc.axhline(fd.CRIT48, color=INK, lw=0.6, ls="--")
Hc.text(4.6, fd.CRIT48 * 1.12, f"48-test threshold {fd.CRIT48:.3f}", fontsize=SMALL_PT - 0.3, va="bottom")
Hc.set_yscale("log")
Hc.set_ylim(0.5, 4000)
Hc.set_xticks(xs)
Hc.set_xticklabels([r.replace("/r", "\n") for r in RUNS_T], fontsize=SMALL_PT - 0.9)
Hc.set_xlim(-0.4, 9.2)
Hc.set_ylabel("three-round test statistic G²")
c.text(11, 112.5, "basis / cycles", fontsize=SMALL_PT - 0.3, color=MUTED)

# ---------------------------------------------------------------- (d) H2 landscape
c.label("d", 78, 64, "Failed test: X vs Z agreement of three-body weights")
D = c.ax(88, 73, 58, 37)
xr = np.arange(len(ROUNDS))
D.axvspan(-0.5, 3.5, color=C["band"], zorder=0, lw=0)
for pk, cls in CLASSES:
    v = cb_series(pk, cls, "weft_within_geom_r")
    sup = cls.endswith("ClassI")
    if (pk, cls) == ("d7_order3", "B1_ClassI"):
        continue
    D.plot(xr, v, color=C["supp"] if sup else C["forb"], lw=0.6, alpha=0.55, ls="-" if pk == "d7_order3" else ":", zorder=1)
D.plot(xr, CI_K, color=C["supp"], lw=0.8, ls="--", zorder=2)
D.plot(xr, SPEAR, color=C["supp"], lw=0.9, ls=(0, (1, 1)), zorder=2)
D.plot(xr, FAIL, color=C["supp"], lw=2.0, zorder=3)
for x, v in zip(xr, FAIL):
    ok = v >= 0.9
    D.plot(x, v, "o", ms=3.6, mfc=C["supp"] if ok else "white", mec=C["supp"] if ok else C["fail"], mew=0.9, zorder=4)
    if not ok:
        D.text(x, v - 0.04, f"{v:.4f}", fontsize=SMALL_PT - 0.9, color=C["fail"], va="top", ha="center", zorder=5,
               bbox=dict(fc="white", ec="none", pad=0.2, alpha=0.85))
D.axhline(0.90, color=INK, lw=0.6, ls="--", zorder=1)
D.set_xticks(xr)
D.set_xticklabels([r[1:] for r in ROUNDS], fontsize=TICK_PT - 0.4)
D.set_xlabel("cycles (shaded = validation, 3/4 failed; white = test, 4/5 failed)", fontsize=SMALL_PT + 0.2)
D.set_ylim(0.38, 1.02)
D.set_ylabel("X vs Z agreement r")
D.set_xlim(-0.5, len(ROUNDS) - 0.5)
lh = [Line2D([], [], color=C["supp"], lw=2.0), Line2D([], [], color=C["supp"], lw=0.9, ls=(0, (1, 1))),
      Line2D([], [], color=C["supp"], lw=0.8, ls="--"), Line2D([], [], color=C["supp"], lw=0.6, alpha=0.6),
      Line2D([], [], color=C["forb"], lw=0.6, alpha=0.6), Line2D([], [], color=MUTED, lw=0.6, ls=":")]
D.legend(lh, ["tested: distance-7 supported", "same, rank correlation", "same, naive cumulant",
              "other supported classes", "circuit-forbidden classes", "dotted thin: distance 5"],
         loc="upper left", bbox_to_anchor=(1.01, 1.02), frameon=False, fontsize=SMALL_PT - 0.6, handlelength=1.8,
         labelspacing=0.45)

# ---------------------------------------------------------------- (e) post-hoc anatomy
c.label("e", 1, 120, "Post hoc: where the disagreement comes from")
X, Z = xz("r210")
E = c.ax(12, 130, 30, 30)
m594 = B1I == 594
E.plot(X[~m594] * 1e3, Z[~m594] * 1e3, "o", ms=2.0, mfc=C["supp"], mec="none", alpha=0.7)
E.plot(X[m594] * 1e3, Z[m594] * 1e3, "o", ms=4.2, mfc="none", mec=C["posthoc"], mew=1.0)
lim = [min(X.min(), Z.min()) * 1e3 - 0.5, max(X.max(), Z.max()) * 1e3 + 0.5]
E.plot(lim, lim, color=C["faint"], lw=0.6, zorder=0)
E.set_xlim(lim)
E.set_ylim(lim)
E.set_xlabel(r"weight, X basis (×10$^{-3}$)", fontsize=SMALL_PT + 0.3)
E.set_ylabel(r"weight, Z basis (×10$^{-3}$)", fontsize=SMALL_PT + 0.3)
E.set_title("210 cycles, 120 supported triples", fontsize=SMALL_PT, pad=1.5)
E.annotate("one motif\n(stabilizers 27, 33, 34)", (X[m594][0] * 1e3, Z[m594][0] * 1e3), xytext=(0.28, 0.80),
           textcoords="axes fraction", fontsize=SMALL_PT - 0.6, color=C["posthoc"],
           bbox=dict(fc="white", ec="none", pad=0.2),
           arrowprops=dict(arrowstyle="-", color=C["posthoc"], lw=0.5))

S = c.ax(52, 132, 24, 26)
for i, (r, m, full, drop) in enumerate(SENS + [("r250", None, R250, None)]):
    y = 3 - i
    S.plot(full, y, "o", ms=3.2, mfc="white", mec=C["fail"], mew=0.8)
    if drop is not None:
        S.plot([full, drop], [y, y], color=C["posthoc"], lw=0.7)
        S.plot(drop, y, "o", ms=3.0, mfc=C["posthoc"], mec="white", mew=0.3)
        S.text(drop, y + 0.28, f"{drop:.3f}", fontsize=SMALL_PT - 1.0, color=C["posthoc"], ha="center",
               bbox=dict(fc="white", ec="none", pad=0.2))
    else:
        S.text(full + 0.05, y, "cluster, not\none motif", fontsize=SMALL_PT - 1.2, color=C["posthoc"], va="center")
    S.text(0.36, y, r[1:], fontsize=SMALL_PT - 0.4, va="center", ha="right")
S.axvline(0.9, color=INK, lw=0.5, ls="--")
S.set_xlim(0.4, 1.02)
S.set_ylim(-0.6, 3.8)
S.set_yticks([])
S.spines["left"].set_visible(False)
S.set_xlabel("r, all → minus one motif", fontsize=SMALL_PT + 0.1)

# ---------------------------------------------------------------- (f) class II vs naive cumulant
c.label("f", 86, 120, "Forbidden triples: vs naive cumulant")
F = c.ax(96, 131, 40, 29)
F.axvspan(-0.5, 3.5, color=C["band"], zorder=0, lw=0)
for x in xr:
    F.plot([x, x], [CII_K[x], CII_W[x]], color=C["faint"], lw=0.8, zorder=1)
F.plot(xr, CII_W, "o-", ms=3.2, color=C["forb"], mfc=C["forb"], mec="white", mew=0.3, lw=0.9, zorder=3)
F.plot(xr, CII_K, "o--", ms=2.8, color=C["other"], mfc="white", mec=C["other"], mew=0.7, lw=0.7, zorder=2)
for x in range(6, 9):
    F.text(x, CII_K[x] - 0.03, f"{CII_K[x]:.2f}", fontsize=SMALL_PT - 0.9, color=C["other"], ha="center", va="top")
    F.text(x, CII_W[x] + 0.02, f"{CII_W[x]:.2f}", fontsize=SMALL_PT - 0.9, color=C["forb"], ha="center", va="bottom")
F.axhline(0.9, color=INK, lw=0.5, ls="--", zorder=1)
F.set_xticks(xr)
F.set_xticklabels([r[1:] for r in ROUNDS], fontsize=TICK_PT - 0.4)
F.set_xlabel("cycles", fontsize=SMALL_PT + 0.2)
F.set_ylabel("X vs Z agreement r", fontsize=SMALL_PT + 0.4)
F.set_ylim(0.6, 1.04)
F.set_xlim(-0.5, len(ROUNDS) - 0.5)
F.legend([Line2D([], [], color=C["forb"], marker="o", ms=3, lw=0.9),
          Line2D([], [], color=C["other"], marker="o", mfc="white", ms=3, lw=0.7, ls="--")],
         ["this estimator", "naive connected cumulant"], loc="lower left", frameon=False, fontsize=SMALL_PT - 0.4)
assert [round(v, 2) for v in CII_W[6:]] == [0.95, 0.95, 0.95]
assert (round(CII_K[6:].min(), 2), round(CII_K[6:].max(), 2)) == (0.7, 0.81)

# ---------------------------------------------------------------- (g) shot-block bootstrap variance inflation
c.label("g", 139, 120, "Bootstrap variance inflation")
VIF = fd.up()["R5_local_null_and_bootstrap"]["shot_block_bootstrap_vif"]
V = c.ax(154, 131, 24, 29)
GRP = [("top10_forb", "top-10\nforbidden", C["forb"]), ("supp_b1_b2", "circuit-\nsupported", C["supp"]),
       ("a1_temporal", "same check,\n3 rounds", C["hot"]), ("c_ctrl", "distant\ncontrols", C["ctrl"])]
for i, (g, lab, col) in enumerate(GRP):
    y0 = 3 - i
    for run, dy in (("d7_X_r50", 0.18), ("d7_X_r70", -0.18)):
        s = VIF[run]["groups"][g]
        y = y0 + dy
        V.plot(s["iqr_vif"], [y, y], color=col, lw=3.0, alpha=0.45, solid_capstyle="butt", zorder=2)
        V.plot([s["median_vif"]] * 2, [y - 0.14, y + 0.14], color=INK, lw=1.0, zorder=4)
        if g == "top10_forb":
            vv = [(m["motif_idx"], m["vif"]) for m in VIF[run]["top10_motifs"]]
            V.plot([x for _, x in vv], [y] * len(vv), "o", ms=2.0, mfc=col, mec="white", mew=0.2, zorder=5)
            mi, mx_ = max(vv, key=lambda t: t[1])
            V.text(mx_ * 1.15, y, f"triple {T10.index(mi) + 1}", fontsize=SMALL_PT - 0.9, color=col, va="center")
        else:
            V.plot(s["max_vif"], y, "x", ms=2.6, color=col, mew=0.7, zorder=3)
    V.text(-0.04, y0, lab, transform=V.get_yaxis_transform(), ha="right", va="center", fontsize=SMALL_PT - 0.6,
           color=col if col != C["ctrl"] else MUTED, linespacing=0.95)
assert [T10.index(785) + 1, T10.index(908) + 1] == [3, 10]
V.axvline(1, color=MUTED, lw=0.5, ls=(0, (2, 2)), zorder=1)
V.set_xscale("log")
V.set_xlim(0.6, 40)
V.set_xticks([1, 3, 10, 30])
V.set_xticklabels(["1", "3", "10", "30"])
V.set_ylim(-0.6, 3.6)
V.set_yticks([])
V.spines["left"].set_visible(False)
V.set_xlabel("variance inflation (×)", fontsize=SMALL_PT + 0.4)
V.text(0.0, 1.02, "upper: 50 cycles; lower: 70", transform=V.transAxes, fontsize=SMALL_PT - 0.6, color=MUTED, va="bottom")

c.save("fig4_replication_and_failure")
