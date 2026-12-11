"""Figure 3 — Four-body / three-body attribution separates Y-error plaquettes from circuit-forbidden motifs.

  a  Geometry: the 25 interior data qubits on the distance-7 lattice and the 7 data qubits enclosing the
     frozen circuit-forbidden cross-round triples; the seven four-detector quads around one data qubit drawn
     from frozen_dev_manifest_v05.json (d7_quads), coloured by whether the circuit model gives them weight.
  b  Per-quad R_{4/3} = w1234 / w123_eff on the pre-named primary round (170 cycles), X and Z
     (vault_final_audit3_sidecar.json: r43_bootstrap_replicates; vault_final_audit3_results.json: r43_unified).
  c  D1 - B2 difference with shot-cluster bootstrap 95% CIs: development (50 cycles, manifest dev_r43_reference),
     validation holdout (90 cycles, val_dev_audit2_results.json) and the confirmatory final-test round (170 cycles).
  d  Share of three-body weight carried by the tested four-detector term, and the first-order algebra
     R_{4/3} = q + O(eps) (v05_willow_dev_unified.json: part3_ratio_algebra_only; algebra only, no mechanism claim).
     Right: physical fault probability of the same quads beside the reference circuit model
     (r2_r4_r5_r7_upgrades_results.json: R3_effect_sizes.h3_r170_order4).
  e  Four-body G2 landscape over all 275 quads x 10 final-test distance-7 runs (vault_final_audit3_sidecar.json).
  f  Quads with G2 >= 20 per family and run.

Scope per [T12-S18](d): H3 is one pre-named round (r170), 25 D1 vs 9 enclosing quads on 7 data qubits, with a
shot-cluster bootstrap. Order-4 hits with G2 < 20 are not counted as signal.
Deterministic; reads only committed JSONs. Run:  python scripts/plot_fig3.py
"""
from __future__ import annotations

import numpy as np
from matplotlib.lines import Line2D
from matplotlib.patches import Circle

import figdata as fd
import figstyle as fs
from figstyle import ANNOT_PT, C, SMALL_PT, TICK_PT

INK, MUTED = C["ink"], C["muted"]

# ======================================================================= data
MAN = fd.man()
Q = MAN["d7_quads"]
XY = fd.xy(fd.D7)
TYP = fd.stab_types(fd.D7)
H3F = MAN["h3_frozen"]
D1_DQ = sorted({tuple(Q[i]["data_xy"]) for i in H3F["d1_quad_indices"]})
B2_DQ = [tuple(x) for x in H3F["b2_distinct_data_qubits"]]
assert len(D1_DQ) == 25 and len(B2_DQ) == 7 and len(H3F["b2_unique_quad_indices"]) == 9

ICON_DQ = (5.0, 6.0)
ICON_ORDER = ["D1_diamond_t0", "D2_mixed_SI_gt0", "D2_mixed_SI_eq0", "D2_fwd_XZ_0011", "D2_fwd_ZX_0011"]
icons = sorted([q for q in Q if q.get("data_xy") and tuple(q["data_xy"]) == ICON_DQ],
               key=lambda q: (ICON_ORDER.index(q["family"]), q["idx"]))
assert [q["family"] for q in icons] == ["D1_diamond_t0", "D2_mixed_SI_gt0"] + ["D2_mixed_SI_eq0"] * 3 + \
    ["D2_fwd_XZ_0011", "D2_fwd_ZX_0011"]
SUPPORTED = {"D1_diamond_t0", "D2_mixed_SI_gt0"}
assert all((q["w4_si_ref"] > 0) == (q["family"] in SUPPORTED) for q in icons)

R43 = fd.vf()["results"]["r43_unified"]
BOOT = fd.vfs()["r43_bootstrap_replicates"]
RFULL = {b: np.array(BOOT[f"{b}_primary"]["r_full"]) for b in "XZ"}
for b in "XZ":
    assert round(RFULL[b][:25].mean(), 4) == R43[f"{b}_primary"]["D1_mean"]
    assert round(RFULL[b][25:].mean(), 4) == R43[f"{b}_primary"]["B2_quads_mean"]
assert (R43["X_primary"]["diff_D1_minus_B2"], R43["Z_primary"]["diff_D1_minus_B2"]) == (0.5124, 0.5464)

REPL = [("development", "50", MAN["dev_r43_reference"], C["dev"]),
        ("validation", "90", fd.vd()["results"]["r43_unified"], C["val"]),
        ("held-out test", "170", R43, C["test"])]

ALG = fd.uni()["part3_ratio_algebra_only"]["rows"]

QF = fd.quad_family()
RUNS = list(fd.vfs()["order4_per_quad"].keys())
assert len(RUNS) == 10
G4 = {r: np.asarray(fd.vfs()["order4_per_quad"][r]["strat_1s_w0"]["g2"]) for r in RUNS}
CRIT4 = fd.vf()["results"]["d7_order4"]["crit_g2"]
FAMS = [("D4_distant_ctrl4", "distant controls", C["ctrl"], 100),
        ("D1_diamond_t0", "same-round plaquettes", C["supp"], 25),
        ("D2_mixed_SI_gt0", "cross-round, in model", C["supp"], 25),
        ("D2_mixed_SI_eq0", "cross-round, not in model", C["forb"], 75),
        ("D2_fwd_XZ_0011", "forward X→Z, not in model", C["forb"], 25),
        ("D2_fwd_ZX_0011", "forward Z→X, not in model", C["forb"], 25)]
TICK = {"D4_distant_ctrl4": "distant\ncontrols", "D1_diamond_t0": "same-round\nplaquettes",
        "D2_mixed_SI_gt0": "cross-round,\nin model", "D2_mixed_SI_eq0": "cross-round,\nnot in model",
        "D2_fwd_XZ_0011": "forward X→Z,\nnot in model", "D2_fwd_ZX_0011": "forward Z→X,\nnot in model"}
SHORT = {"D4_distant_ctrl4": "controls", "D1_diamond_t0": "plaquettes", "D2_mixed_SI_gt0": "cross, in model",
         "D2_mixed_SI_eq0": "cross, not in model", "D2_fwd_XZ_0011": "fwd X→Z", "D2_fwd_ZX_0011": "fwd Z→X"}
COUNT20 = {f: [int((G4[r][QF == f] >= 20).sum()) for r in RUNS] for f, *_ in FAMS}
assert COUNT20["D1_diamond_t0"] == [25] * 10 and COUNT20["D2_mixed_SI_gt0"] == [25] * 10
assert (min(COUNT20["D2_mixed_SI_eq0"]), max(COUNT20["D2_mixed_SI_eq0"])) == (49, 58)
fwd = COUNT20["D2_fwd_XZ_0011"] + COUNT20["D2_fwd_ZX_0011"]
assert (min(fwd), max(fwd)) == (12, 18) and sum(COUNT20["D4_distant_ctrl4"]) == 0

# ======================================================================= legend
OVERVIEW = ("Some three-detector correlations are just the shadow of a four-detector one: a Y error on a data qubit "
            "flips all four surrounding stabilizers at once, so any three of them look correlated too. The ratio "
            "R4/3 = w1234 / w123 asks how much of a three-body weight the enclosing four-body term accounts for.")
LEGEND = [
    ("a)",
     "Left: the distance-7 chip. Teal dots are the 25 interior data qubits; blue rings are the 7 data qubits that "
     "enclose the strongest circuit-forbidden three-detector motifs. Right: the seven four-detector groups tested around "
     "one data qubit (solid = round t, pale = round t+1). The circuit's mid-cycle Hadamard on data qubits means only "
     "two groups are produced by the standard noise model (teal); the other five have model weight exactly zero (blue)."),
    ("b)",
     "R4/3 for each quad on the single 170-cycle round of the held-out test set, with bootstrap mean and 95% interval "
     "(resampling shots in clusters). Y-error plaquettes sit near 0.76; quads enclosing circuit-forbidden triples near "
     "0.2–0.25."),
    ("c)",
     "The difference is much the same in the development, validation and test data; only the 170-cycle round is the "
     "formal test."),
    ("d)",
     "About three-quarters of the circuit-forbidden three-body weight is not explained by the tested four-detector "
     "term. The inset is the exact first-order algebra (R4/3 = q when a four-detector event flips each detector with "
     "probability q); it explains the ratio's meaning and is not a claim about which physical mechanism produces it. "
     "Far right, the same quads as physical fault probabilities (dot = mean, bar = range): plaquettes occur almost three "
     "times as often as the reference circuit model assumes (diamond); enclosing quads are about 25 times rarer still, but "
     "the model gives them exactly zero."),
    ("e)",
     "Every four-body test on the 10 held-out distance-7 runs (each dot one quad in one run). Distant controls never "
     "reach G² = 20 (dashed line; the Bonferroni line is dotted), all in-model quads do, and most not-in-model "
     "cross-round quads do too."),
    ("f)",
     "Number of quads with G² ≥ 20 per run; values between the dotted and dashed lines of e are not counted as signal."),
]

c = fs.Canvas(panel_h_mm=170, legend=LEGEND, overview=OVERVIEW,
              title="Fig. 3 | The four-body/three-body ratio separates Y-error plaquettes from circuit-forbidden "
                    "cross-round motifs.")

# ---------------------------------------------------------------- (a) geometry
c.label("a", 1, 1, "Where the four-detector groups sit")
L = c.ax(2, 8, 44, 46)
for k, (x, y) in enumerate(XY):
    fs.plaquette(L, x, y, fc="#F4F4F4" if TYP[k] == "X" else "#E2E2E2", ec="white", lw=0.5, z=1)
for (x, y) in D1_DQ:
    L.add_patch(Circle((x, y), 0.26, fc=C["supp"], ec="none", zorder=3))
for (x, y) in B2_DQ:
    L.add_patch(Circle((x, y), 0.55, fc="none", ec=C["forb"], lw=1.1, zorder=4))
L.add_patch(Circle(ICON_DQ, 0.75, fc="none", ec=INK, lw=0.6, ls=(0, (1.5, 1)), zorder=4))
fs.lattice_axes(L, XY)
c.text(4, 54.5, "light/dark plaquettes: X/Z stabilizers", fontsize=SMALL_PT - 0.3, color=MUTED)
c.text(4, 57.3, "dashed circle: data qubit drawn at right", fontsize=SMALL_PT - 0.3, color=MUTED)

LAB = {"D1_diamond_t0": "same\nround", "D2_mixed_SI_gt0": "cross-\nround", "D2_mixed_SI_eq0": "cross-\nround",
       "D2_fwd_XZ_0011": "forward\nX→Z", "D2_fwd_ZX_0011": "forward\nZ→X"}
ix0, iw = 50, 9.4
for j, q in enumerate(icons):
    col = C["supp"] if q["family"] in SUPPORTED else C["forb"]
    I = c.ax(ix0 + j * iw, 14, iw - 0.6, iw - 0.6)
    dx, dy = ICON_DQ
    for (s, t) in q["nodes"]:
        x, y = XY[s]
        fs.plaquette(I, x - dx, y - dy, fc=col if t == 0 else (C["supp_l"] if col == C["supp"] else C["forb_l"]),
                     ec="white", lw=0.6, z=2)
        I.text(x - dx, y - dy, TYP[s] + ("" if t == 0 else "'"), ha="center", va="center", fontsize=SMALL_PT - 0.8,
               color="white" if t == 0 else INK, zorder=3)
    I.add_patch(Circle((0, 0), 0.16, fc=INK, zorder=4))
    I.set_xlim(-2.1, 2.1)
    I.set_ylim(-2.1, 2.1)
    I.set_aspect("equal")
    I.axis("off")
    c.text(ix0 + j * iw + (iw - 0.6) / 2, 24.2, LAB[q["family"]], fontsize=SMALL_PT - 0.9, ha="center", color=col,
           linespacing=0.95)
c.text(ix0, 9.5, "seven four-detector groups around one data qubit (' = next round)", fontsize=SMALL_PT, color=INK)
# brackets
for (j0, j1, txt, col) in [(0, 1, "in circuit model\n(weight > 0)", C["supp"]), (2, 6, "not in circuit model (weight = 0)", C["forb"])]:
    xa, xb = ix0 + j0 * iw + 0.5, ix0 + j1 * iw + iw - 1.1
    c.fig.add_artist(Line2D([c.fx(xa), c.fx(xb)], [c.fy(30.5)] * 2, color=col, lw=0.8))
    c.text((xa + xb) / 2, 31.5, txt, fontsize=SMALL_PT, ha="center", color=col, linespacing=1.0)
c.text(ix0, 38, "25 same-round + 25 in-model cross-round quads", fontsize=SMALL_PT, color=C["supp"])
c.text(ix0, 41, "75 not-in-model cross-round + 50 forward quads", fontsize=SMALL_PT, color=C["forb"])
c.text(ix0, 44, "100 distant control quads (no shared data qubit)", fontsize=SMALL_PT, color=MUTED)
c.text(ix0, 49, "mid-cycle Hadamard on data qubits between CZ layers 1 and 2", fontsize=SMALL_PT, color=INK)
c.text(ix0, 52, "decides which cross-round split the circuit can produce", fontsize=SMALL_PT, color=INK)

# ---------------------------------------------------------------- (b) per-quad R43
c.label("b", 120, 1, "R4/3 per quad, 170-cycle test round")
B = c.ax(130, 10, 48, 42)
rng = np.random.default_rng(20261210)
for i, b in enumerate("XZ"):
    rr = RFULL[b]
    pr = R43[f"{b}_primary"]
    for grp, sl, col, ci_key, mean_key, nm in [(0, slice(0, 25), C["supp"], "D1_boot_ci95", "D1_boot_mean", "plaquettes"),
                                               (1, slice(25, 34), C["forb"], "B2_quads_boot_ci95", "B2_quads_boot_mean", "enclosing")]:
        x0 = i * 2.6 + grp * 1.0
        v = rr[sl]
        B.plot(x0 + rng.uniform(-0.22, 0.22, len(v)), v, "o", ms=2.4, mfc=col, mec="white", mew=0.25, alpha=0.85, zorder=2)
        lo, hi = pr[ci_key]
        B.plot([x0 + 0.33, x0 + 0.33], [lo, hi], color=INK, lw=1.4, zorder=3, solid_capstyle="butt")
        B.plot([x0 + 0.27, x0 + 0.39], [pr[mean_key]] * 2, color=INK, lw=0.8, zorder=3)
        B.text(x0 + 0.45, pr[mean_key], f"{pr[mean_key.replace('_boot', '')]:.4f}", fontsize=SMALL_PT - 0.4,
               va="center", color=col)
    B.text(i * 2.6 + 0.5, 1.02, f"{b} basis", ha="center", fontsize=SMALL_PT + 0.3, color=INK)
B.set_xticks([0, 1, 2.6, 3.6])
B.set_xticklabels(["25\nplaquettes", "9\nenclosing", "25\nplaquettes", "9\nenclosing"], fontsize=SMALL_PT)
B.set_xlim(-0.5, 4.5)
B.set_ylim(0, 1.06)
B.set_ylabel(r"$R_{4/3}=w_{1234}/w_{123}$")

# ---------------------------------------------------------------- (c) replication forest
c.label("c", 1, 64, "Difference, plaquettes minus enclosing quads")
F = c.ax(30, 72, 26, 34)
rows = []
for name, cyc, d, col in REPL:
    for b in "XZ":
        p = d[f"{b}_primary"]
        rows.append((f"{name}, {cyc} cycles, {b}", p["diff_D1_minus_B2"], p["diff_boot_ci95"], col, cyc == "170"))
for i, (lab, m, (lo, hi), col, prim) in enumerate(rows):
    y = len(rows) - 1 - i
    F.plot([lo, hi], [y, y], color=col if col != C["dev"] else "#9A9A9A", lw=1.6 if prim else 1.0, solid_capstyle="butt")
    F.plot(m, y, "D" if prim else "o", ms=3.4 if prim else 2.6, mfc=col if col != C["dev"] else "#9A9A9A", mec="white", mew=0.3)
    F.text(0.585, y, f"{m:+.4f}".replace("-", "−"), fontsize=SMALL_PT - 0.4, va="center", color=INK if prim else MUTED,
           fontweight="bold" if prim else "normal")
    c.text(2, 72 + (i + 0.4) * 34 / (len(rows) + 0.2) - 0.1, lab, fontsize=SMALL_PT - 0.3, color=INK if prim else MUTED,
           fontweight="bold" if prim else "normal", va="center")
F.set_yticks([])
F.spines["left"].set_visible(False)
F.set_xlim(0.40, 0.58)
F.set_xticks([0.4, 0.5])
F.set_ylim(-0.6, len(rows) - 0.4)
F.set_xlabel("difference in R4/3 (95% CI)")
c.text(2, 69.3, "bold = confirmatory test; others = context", fontsize=SMALL_PT - 0.3, color=MUTED)

# ---------------------------------------------------------------- (d) share + algebra
c.label("d", 66, 64, "How much of the three-body weight is four-body, and how often do such faults occur?")
S = c.ax(84, 74, 28, 24)
bars = [("plaquettes, X", R43["X_primary"]["D1_mean"], C["supp"]), ("plaquettes, Z", R43["Z_primary"]["D1_mean"], C["supp"]),
        ("enclosing, X", R43["X_primary"]["B2_quads_mean"], C["forb"]), ("enclosing, Z", R43["Z_primary"]["B2_quads_mean"], C["forb"])]
for i, (lab, v, col) in enumerate(bars):
    y = len(bars) - 1 - i
    S.barh(y, v, color=col, height=0.62, lw=0)
    S.barh(y, 1 - v, left=v, color="white", ec=col, height=0.62, lw=0.6, hatch="////")
    S.text(v / 2, y, f"{100 * v:.0f}%", ha="center", va="center", fontsize=SMALL_PT - 0.3, color="white", fontweight="bold")
    S.text(-0.03, y, lab, ha="right", va="center", fontsize=SMALL_PT - 0.3, color=INK)
S.set_xlim(0, 1)
S.set_yticks([])
S.spines["left"].set_visible(False)
S.set_xticks([0, 0.5, 1])
S.set_xticklabels(["0", "50%", "100%"])
S.set_xlabel("share of three-body weight", fontsize=SMALL_PT + 0.4)
c.text(117, 101, "solid: share carried by the", fontsize=SMALL_PT - 0.3, color=INK)
c.text(117, 103.8, "tested four-detector term", fontsize=SMALL_PT - 0.3, color=INK)
c.text(117, 106.6, "hatched: not explained by it", fontsize=SMALL_PT - 0.3, color=INK)

A = c.ax(121, 76, 13, 13)
qq = [r["q"] for r in ALG]
A.plot([0, 0.6], [0, 0.6], color=C["faint"], lw=0.6)
A.plot(qq, [r["R43_exact"] for r in ALG], "o", ms=2.6, mfc=INK, mec="white", mew=0.3)
A.set_xlim(0, 0.6)
A.set_ylim(0, 0.6)
A.set_xticks([0, 0.5])
A.set_yticks([0, 0.5])
A.tick_params(labelsize=TICK_PT - 1)
A.set_xlabel("flip prob. q", fontsize=SMALL_PT - 0.4, labelpad=0.5)
A.set_ylabel("exact R4/3", fontsize=SMALL_PT - 0.4, labelpad=0.5)
A.set_title("algebra only", fontsize=SMALL_PT - 0.4, pad=1, color=MUTED, style="italic")

P4 = fd.up()["R3_effect_sizes"]["h3_r170_order4"]
PA = c.ax(154, 74, 24, 24)
for i, (b, key, col) in enumerate([("X", "d1_plaquettes_25", C["supp"]), ("Z", "d1_plaquettes_25", C["supp"]),
                                   ("X", "b2_enclosing_quads_9", C["forb"]), ("Z", "b2_enclosing_quads_9", C["forb"])]):
    s = P4[f"{b}/r170"][key]
    y = 3 - i
    PA.plot([s["min_p_hw"], s["max_p_hw"]], [y, y], color=col, lw=1.2, alpha=0.5, solid_capstyle="butt")
    PA.plot(s["mean_p_hw"], y, "o", ms=3.6, mfc=col, mec="white", mew=0.3, zorder=3)
    n = s["mean_p_hw"]
    PA.text(n, y + 0.24, f"{n:.5f}" if n > 0.001 else f"{n:.6f}", fontsize=SMALL_PT - 0.5, color=col, ha="center", va="bottom")
    PA.text(-0.03, y, ("plaquettes, " if i < 2 else "enclosing, ") + b, transform=PA.get_yaxis_transform(), ha="right",
            va="center", fontsize=SMALL_PT - 0.5)
    ref = s["mean_p_si1000"]
    if ref > 0:
        PA.plot(ref, y, "D", ms=3.0, mfc="white", mec=INK, mew=0.7, zorder=4)
    else:
        PA.text(8e-3, y, "model: 0", fontsize=SMALL_PT - 0.5, color=INK, ha="center", va="center")
assert round(P4["X/r170"]["d1_plaquettes_25"]["mean_p_si1000"], 5) == 0.00187
PA.text(1.75e-3, 2.5, "model\n0.00187", fontsize=SMALL_PT - 0.5, color=INK, ha="right", va="center", linespacing=0.95)
PA.set_xscale("log")
PA.set_xlim(4e-5, 2e-2)
PA.set_xticks([1e-4, 1e-3, 1e-2])
PA.set_xticklabels(["0.0001", "0.001", "0.01"])
PA.set_ylim(-0.55, 3.65)
PA.set_yticks([])
PA.spines["left"].set_visible(False)
PA.set_xlabel("fault probability", fontsize=SMALL_PT + 0.4)

# ---------------------------------------------------------------- (e) order-4 landscape
c.label("e", 1, 116, "Every four-body test on 10 held-out runs")
E = c.ax(12, 124, 96, 38)
for i, (f, lab, col, n) in enumerate(FAMS):
    v = np.concatenate([G4[r][QF == f] for r in RUNS])
    x = i + rng.uniform(-0.32, 0.32, len(v))
    E.plot(x, np.clip(v, 0.02, None), "o", ms=1.4, mfc=col, mec="none", alpha=0.55, zorder=2)
    med = np.median(v)
    E.plot([i - 0.38, i + 0.38], [med, med], color=INK, lw=0.8, zorder=3)
    tot = int((v >= 20).sum())
    E.text(i, 1.6e5, f"{tot}/{len(v):,}\n≥ 20", ha="center", va="bottom", fontsize=SMALL_PT - 0.4, color=col if col != C["ctrl"] else MUTED)
E.axhline(20, color=INK, lw=0.6, ls="--", zorder=1)
E.axhline(CRIT4, color=MUTED, lw=0.5, ls=":", zorder=1)
E.text(5.6, 24, "G² = 20", fontsize=SMALL_PT - 0.4, va="bottom", ha="left", clip_on=False)
E.text(5.6, CRIT4 * 0.9, f"Bonferroni\n{CRIT4}", fontsize=SMALL_PT - 0.6, va="top", ha="left", color=MUTED, clip_on=False)
E.set_yscale("log")
E.set_ylim(0.02, 1.4e6)
E.set_xlim(-0.55, 5.55)
E.set_xticks(range(len(FAMS)))
E.set_xticklabels([TICK[f] + f"\n({n} per run)" for f, _, _, n in FAMS], fontsize=SMALL_PT)
E.set_ylabel("four-body test statistic G²")

# ---------------------------------------------------------------- (f) counts heatmap
c.label("f", 124, 116, "Quads with G² ≥ 20, per run")
Hm = c.ax(141, 124, 37, 30)
M = np.array([[COUNT20[f][j] / n for j in range(10)] for f, _, _, n in FAMS])
Hm.imshow(M, aspect="auto", cmap="Greys", vmin=0, vmax=1.25, interpolation="nearest")
for i, (f, lab, col, n) in enumerate(FAMS):
    for j in range(10):
        v = COUNT20[f][j]
        Hm.text(j, i, str(v), ha="center", va="center", fontsize=SMALL_PT - 1.0, color="white" if v / n > 0.6 else INK)
    c.text(140, 124 + (i + 0.5) * 30 / len(FAMS) - 1.2, f"{SHORT[f]} /{n}", fontsize=SMALL_PT - 0.7, ha="right",
           color=col if col != C["ctrl"] else MUTED)
Hm.set_yticks([])
Hm.set_xticks(range(10))
Hm.set_xticklabels([r.replace("/r", "\n") for r in RUNS], fontsize=SMALL_PT - 1.0)
Hm.tick_params(length=0, pad=1)
for sp in Hm.spines.values():
    sp.set_visible(False)
Hm.set_xlabel("basis / cycles", fontsize=SMALL_PT, labelpad=1)

c.save("fig3_order4_attribution")
