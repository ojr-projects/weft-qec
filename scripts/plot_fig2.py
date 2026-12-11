"""Figure 2 — Shape of the 44-run Willow landscape, real-data competitor contrast, and burst-free calibration.

  a  Panorama: per-stabilizer detection rate in all 44 runs (2 patches x 2 bases x 11 cycle counts),
     with the hotspot stabilizers marked (manuscript_plot_cache_raw_diagnostics.json: per_stabilizer_marginal_rates).
  b  The same rates averaged over runs, drawn on the physical lattices, hotspots ringed.
  c  Per-shot detection-fraction distributions: real runs vs 2% synthetic burst injection
     (cache: shot_activity_and_strata_occupancy); burst flags of all 44 runs asserted = 0.
  d  Occupancy of the 4 x 15 distant-witness strata, real vs burst-injected (same cache).
  e  Downward burst-injection sweep on a real development run (r2_r4_r5_r7_upgrades_results.json: R7) with the 5%
     anchor (v05_willow_dev_unified.json: part1_burst_stress_2pct_5pct) and the published z-test contrast (R2).
  f  Null QQ of 2,000 + 2,000 held-out final-test distant-control triples, three estimators
     (vault_final_audit3_sidecar.json; frozen_dev_manifest_v05.json for control indices).
  g  Per-run mean G2 on the same controls, paired across estimators.
  h  Order-4 inflation bound on 1,000 final-test distant control quads (vault_final_audit3_results.json).

Framing per [T12-S18](b),(c): final-test runs are burst-free, so f-g show calibration and removal of
fine-stratification inflation, not an advantage over pooled Wald; burst robustness comes from e only.
Deterministic; reads only committed JSONs. Run:  python scripts/plot_fig2.py
"""
from __future__ import annotations

import numpy as np
from matplotlib.colors import LogNorm, Normalize
from matplotlib.lines import Line2D
from scipy.stats import chi2

import figdata as fd
import figstyle as fs
from figstyle import ANNOT_PT, C, SMALL_PT, TICK_PT

INK, MUTED = C["ink"], C["muted"]
CMAP = "cividis"

# ======================================================================= data
CA = fd.cache()
PR = CA["per_stabilizer_marginal_rates"]
assert PR["n_runs"] == 44 and len(PR["runs"]) == 44
SPLIT_ORDER = {"dev": 0, "val_dev": 1, "vault_final": 2}
SPLIT_NAME = {"dev": "development", "val_dev": "held-out validation", "vault_final": "held-out test"}
SPLIT_COL = {"dev": C["dev"], "val_dev": C["val"], "vault_final": C["test"]}


def runs_for(patch):
    rr = [v for v in PR["runs"].values() if v["patch"] == patch]
    rr.sort(key=lambda v: (SPLIT_ORDER[v["split"]], int(v["round"][1:]), v["basis"]))
    return rr


R7, R5 = runs_for(fd.D7), runs_for(fd.D5)
assert len(R7) == 22 and len(R5) == 22
M7 = np.array([r["mean_rate_per_stab"] for r in R7])
M5 = np.array([r["mean_rate_per_stab"] for r in R5])
VMIN, VMAX = 0.035, 0.135

# burst flags: all 44 runs (8 development, 16 validation, 20 final test)
FL = dict(fd.uni()["part2_dev_tomography"]["burst_anatomies"])
FL.update(fd.vd()["preregistered_hypotheses"]["burst_regime_flags"])
FL.update(fd.vf()["preregistered_hypotheses"]["burst_regime_flags"])
assert len(FL) == 44 and all(v["frac_gt_2x_med"] == 0.0 for v in FL.values())

SA = CA["shot_activity_and_strata_occupancy"]["runs"]
BURST = fd.uni()["part1_burst_stress_2pct_5pct"]["burst_arms"]
assert BURST["burst_2pct"]["anatomy"]["T_bulk"] == 49  # d7 X r50 development run
assert (BURST["burst_2pct"]["ctrl_o3_unstrat_dmw_1s"]["hits_bonf"], BURST["burst_5pct"]["ctrl_o3_unstrat_dmw_1s"]["hits_bonf"]) == (100, 198)
assert (BURST["burst_2pct"]["ctrl_o3_strat_1s_w0"]["hits_bonf"], BURST["burst_5pct"]["ctrl_o3_strat_1s_w0"]["hits_bonf"]) == (0, 0)

METHODS = [("strat_1s_w0", "stratified profile LRT (this work)", C["method"]),
           ("pooled_dmw_w0", "pooled delta-method Wald", C["poolw"]),
           ("strat_dmw_w0", "fine-stratified delta-method Wald", C["finew"])]
CRIT = {fd.D7: fd.vf()["results"]["d7_order3"]["crit_g2"], fd.D5: fd.vf()["results"]["d5_order3"]["crit_g2"]}
O4 = fd.vf()["results"]["d7_order4"]["by_run"]
O4B = fd.vf()["preregistered_hypotheses"]["H1_null_calibration"]["d7_o4_inflation_bound"]
o4_means = [O4[r]["controls_100"]["strat_1s_w0"]["mean_g2"] for r in O4]
assert round(float(np.mean(o4_means)), 4) == O4B["avg_mean_g2"] == 1.1223
o4_all = np.concatenate([np.asarray(fd.vfs()["order4_per_quad"][r]["strat_1s_w0"]["g2"])[fd.quad_family() == "D4_distant_ctrl4"]
                         for r in O4])
assert len(o4_all) == 1000 and round(o4_all.max(), 3) == 14.404 and int((o4_all >= 20).sum()) == 0
assert int((o4_all >= fd.vf()["results"]["d7_order4"]["crit_g2"]).sum()) == 1

HOT_CONF, HOT_DESC = (0, 26), (13, 14)

# ======================================================================= legend
OVERVIEW = ("The whole dataset at a glance (a–d), then a head-to-head test of three estimators on held-out real data "
            "(f–h), beside the one setting where the likelihood and pooled Wald tests really differ, injected bursts (e).")
LEGEND = [
    ("a)",
     "Every row is one run of Google's Willow processor (distance-7 patch left, 36 interior and 12 boundary stabilizers; "
     "distance-5 right, 16 and 8; X and Z memory experiments; 50 to 250 error-correction cycles; 50,000 shots each), every column one stabilizer; colour is how "
     "often that stabilizer fires. The grey bar shows the data split of each run: development, held-out validation "
     "or held-out test. Triangles mark the hotspot stabilizers of Fig. 4 (filled = confirmed, open = "
     "descriptive only)."),
    ("b)", "The same rates averaged over runs and drawn where each stabilizer sits on the chip."),
    ("c)",
     "How many detectors fire in each shot. Real runs (grey to black) have no burst tail at all: in none of the 44 "
     "runs does any shot exceed twice the median rate. Adding synthetic bursts to 2% of shots (vermilion) creates "
     "that tail."),
    ("d)",
     "Shots per stratum (rows: time blocks; columns: activity of distant stabilizers). Bursts are pushed into the "
     "high-activity columns, where they are compared only with each other."),
    ("e)",
     "How many injected bursts it takes to break each test: share of 600 distant control triples wrongly flagged on a real "
     "development run (200 at 0%), as the share of shots given a synthetic burst rises to 2%. Tests without strata fail from 0.5–1%; "
     "both stratified tests hold. Real Willow runs sit at the far left (no shot above twice the median; in this run "
     "0.040% of four-cycle windows above a 0.20 detection fraction). The published moment-inversion z-test (Arms et al.) runs hot even without bursts: "
     "on 600 distance-7 development controls its mean G² is 1.81 (ideal 1) with one false positive, against 0.93 and none "
     "for this work."),
    ("f)",
     "The 20 held-out test runs, 200 distant control triples each, where no true signal is expected. Points on "
     "the diagonal mean correct p-values (numbers: Bonferroni hits, and the share of G² above 3.84, ideally 5%); this "
     "work and the pooled Wald test both sit on it, while the fine-stratified Wald test drifts above (too many small "
     "p-values)."),
    ("g)",
     "Mean G² per run on the same runs (1.0 is ideal). Because none of these runs contained bursts, this confirms "
     "calibration and removes the fine-stratification inflation; it does not show an advantage over pooled Wald, and "
     "it is not a test of burst robustness."),
    ("h)",
     "Four-body version on 1,000 distant control quads: the mean G² per run stays below the inflation bound of 1.60. "
     "This is an inflation bound, not exact chi-squared calibration (ideal would be 1.0)."),
]

c = fs.Canvas(panel_h_mm=186, legend=LEGEND, overview=OVERVIEW,
              title="Fig. 2 | All 44 Willow runs are burst-free, and on held-out runs the stratified profile "
                    "test is calibrated while fine-stratified Wald is inflated.")

# ---------------------------------------------------------------- (a) panorama heatmaps
c.label("a", 1, 1, "Shape of the data: 44 runs × every interior and boundary stabilizer")
TOP, H = 14, 48


def heat(x, w, M, runs, patch, show_rows):
    ax = c.ax(x, TOP, w, H)
    ax.imshow(M, aspect="auto", cmap=CMAP, vmin=VMIN, vmax=VMAX, interpolation="nearest")
    ax.set_yticks([])
    n = M.shape[1]
    ticks = [0, 12, 24, 36, 47] if n == 48 else [0, 12, 23]
    ax.set_xticks(ticks)
    ax.tick_params(labelsize=TICK_PT - 0.4, length=1.5)
    ax.set_xlabel("stabilizer index", fontsize=SMALL_PT + 0.3, labelpad=1)
    for sp in ax.spines.values():
        sp.set_visible(False)
    # split boundaries
    prev = None
    for i, r in enumerate(runs):
        if prev is not None and r["split"] != prev:
            ax.axhline(i - 0.5, color="white", lw=1.0)
        prev = r["split"]
    # hotspot markers
    if patch == fd.D7:
        for k in HOT_CONF + HOT_DESC:
            conf = k in HOT_CONF
            ax.plot(k, -1.3, marker="v", ms=3.0, mfc=C["hot"] if conf else "white", mec=C["hot"], mew=0.6,
                    clip_on=False)
            ax.text(k + {13: -0.7, 14: 0.7}.get(k, 0), -2.4, str(k), ha={13: "right", 14: "left"}.get(k, "center"),
                    va="bottom", fontsize=SMALL_PT - 0.6, color=C["hot"])
    ax.set_ylim(len(runs) - 0.5, -0.5)
    ax.set_title("distance-7 patch (36 interior + 12 boundary)" if patch == fd.D7 else "distance-5 patch (16 + 8)",
                 fontsize=SMALL_PT + 0.3, pad=20, color=INK, loc="right")
    # split / basis strip
    s = c.ax(x - 4.2, TOP, 2.2, H)
    for i, r in enumerate(runs):
        s.add_patch(__import__("matplotlib.patches", fromlist=["R"]).Rectangle((0, i - 0.5), 1, 1,
                                                                              fc=SPLIT_COL[r["split"]], ec="white", lw=0.2))
    s.set_xlim(0, 1)
    s.set_ylim(len(runs) - 0.5, -0.5)
    s.axis("off")
    if show_rows:
        for i, r in enumerate(runs):
            if r["basis"] == "X":
                c.text(x - 4.6, TOP + (i + 0.5) * H / len(runs) - 0.6, f"{r['round'][1:]}",
                       fontsize=SMALL_PT - 1.1, ha="right", color=MUTED)
    return ax


heat(14, 66, M7, R7, fd.D7, True)
heat(87, 33, M5, R5, fd.D5, False)
c.text(1, TOP + H / 2 - 4, "cycles", fontsize=SMALL_PT - 0.5, color=MUTED, rotation=90, va="center")
c.text(1.2, TOP + 1, "each\nrow\npair:\nX, Z", fontsize=SMALL_PT - 1.1, color=MUTED, linespacing=1.0)
# split key
for j, sp in enumerate(["dev", "val_dev", "vault_final"]):
    yy = 67.5 + j * 3.1
    c.fig.patches.append(__import__("matplotlib.patches", fromlist=["R"]).Rectangle(
        (c.fx(125), c.fy(yy + 0.6)), 2.2 / c.w, 2.0 / c.h, fc=SPLIT_COL[sp], ec="none", transform=c.fig.transFigure))
    n = sum(1 for v in PR["runs"].values() if v["split"] == sp)
    c.text(128.5, yy - 1.4, f"{SPLIT_NAME[sp]} ({n} runs)", fontsize=SMALL_PT, color=INK)
cb = c.ax(87, 69.5, 33, 1.8)
import matplotlib as mpl  # noqa: E402

mpl.colorbar.ColorbarBase(cb, cmap=mpl.colormaps[CMAP], norm=Normalize(VMIN, VMAX), orientation="horizontal")
cb.tick_params(labelsize=TICK_PT - 0.5, length=1.2)
cb.set_xlabel("detection rate per stabilizer per round", fontsize=SMALL_PT + 0.2, labelpad=1)

# ---------------------------------------------------------------- (b) lattice maps
c.label("b", 124, 1, "Rates on the chip")
for (patch, M, x, w, title) in [(fd.D7, M7, 125, 34, "distance 7"), (fd.D5, M5, 160, 20, "distance 5")]:
    L = c.ax(x, 14 if patch == fd.D7 else 20, w, w)
    XY = fd.xy(patch)
    mean = M.mean(0)
    cm = mpl.colormaps[CMAP]
    for k, (xx, yy) in enumerate(XY):
        fs.plaquette(L, xx, yy, fc=cm((mean[k] - VMIN) / (VMAX - VMIN)), ec="white", lw=0.4, z=2)
    if patch == fd.D7:
        for k in HOT_CONF + HOT_DESC:
            xx, yy = XY[k]
            fs.plaquette(L, xx, yy, fc="none", ec=C["hot"], lw=1.3 if k in HOT_CONF else 0.8, z=4, r=1.0)
            L.text(xx, yy, str(k), ha="center", va="center", fontsize=SMALL_PT - 0.8, color="white",
                   fontweight="bold", zorder=5)
    fs.lattice_axes(L, XY)
    L.set_title(title, fontsize=SMALL_PT + 0.3, pad=1, color=INK)
c.text(125, 51, "pink outline = hotspot stabilizers", fontsize=SMALL_PT, color=C["hot"])
c.text(125, 54, "(0, 26 confirmed; 13, 14 descriptive)", fontsize=SMALL_PT, color=C["hot"])
c.text(125, 58.5, f"all 44 runs: 0 shots above 2× the", fontsize=SMALL_PT, color=INK, fontweight="bold")
c.text(125, 61.5, "median rate (no burst-active run)", fontsize=SMALL_PT, color=INK, fontweight="bold")

# ---------------------------------------------------------------- (c) shot activity
c.label("c", 1, 84, "Per-shot activity: real vs injected bursts")
A = c.ax(11, 93, 42, 28)
for key, col, lw, ls, lab in [("X/r50", C["dev"], 0.8, "-", None), ("Z/r50", C["dev"], 0.8, "-", None),
                              ("X/r90", C["val"], 0.8, "-", None), ("Z/r90", C["val"], 0.8, "-", None),
                              ("X/r170", C["test"], 0.9, "-", "real runs (6 shown)"), ("Z/r170", C["test"], 0.9, "-", None),
                              ("synthetic_2pct_burst_stress", C["finew"], 1.1, "--", "2% bursts injected")]:
    h = SA[key]
    e = np.array(h["hist_bin_edges"])
    cnt = np.array(h["hist_counts"], float)
    dens = cnt / cnt.sum()
    mids = (e[:-1] + e[1:]) / 2
    m = dens > 0
    A.plot(mids[m], dens[m], color=col, lw=lw, ls=ls, label=lab)
A.set_yscale("log")
A.set_xlim(0.02, 0.22)
A.set_ylim(1e-7, 0.5)
A.set_xlabel("fraction of detectors firing in a shot window")
A.set_ylabel("fraction of shot windows")
A.legend(loc="lower left", frameon=False, fontsize=SMALL_PT, handlelength=1.6)
A.annotate("burst tail", (0.165, 2e-4), xytext=(0.175, 3e-2), fontsize=SMALL_PT, color=C["finew"],
           arrowprops=dict(arrowstyle="-", color=C["finew"], lw=0.5))

# ---------------------------------------------------------------- (d) strata occupancy
c.label("d", 60, 84, "Distant-witness strata occupancy")
for j, (key, title) in enumerate([("X/r170", "real run (held-out test)"), ("synthetic_2pct_burst_stress", "with 2% bursts")]):
    occ = np.array(SA[key]["strata_occupancy_4x4"], float)
    assert occ.shape == (4, 15)
    occ = occ / occ.sum()
    D = c.ax(70, 93 + j * 15.5, 40, 9.5)
    D.imshow(np.where(occ > 0, occ, np.nan), aspect="auto", cmap="Purples", norm=LogNorm(1e-6, 0.1),
             interpolation="nearest")
    D.set_yticks([0, 3])
    D.set_yticklabels(["1", "4"])
    D.set_xticks([0, 7, 14] if j == 1 else [])
    D.set_xticklabels(["low", "", "high"] if j == 1 else [])
    D.tick_params(labelsize=TICK_PT - 0.6, length=1.2)
    D.set_ylabel("time\nblock", fontsize=SMALL_PT, labelpad=1)
    D.set_title(title, fontsize=SMALL_PT + 0.2, pad=1.5, color=C["finew"] if j else INK)
    for sp in D.spines.values():
        sp.set_visible(False)
    if j == 1:
        D.set_xlabel("distant-stabilizer activity bin (15 fixed-width bins)", fontsize=SMALL_PT + 0.1, labelpad=1)
        D.annotate("bursts\nland\nhere", (13.4, 1.5), xytext=(15.4, 1.5), fontsize=SMALL_PT, color=C["finew"], va="center",
                   arrowprops=dict(arrowstyle="-|>", color=C["finew"], lw=0.5, mutation_scale=5),
                   annotation_clip=False)
c.text(111, 95, "empty", fontsize=SMALL_PT - 0.5, color=MUTED)
c.text(111, 98, "cells", fontsize=SMALL_PT - 0.5, color=MUTED)
c.text(111, 101, "white", fontsize=SMALL_PT - 0.5, color=MUTED)

# ---------------------------------------------------------------- (e) downward burst sweep
c.label("e", 120, 84, "How many bursts break each test?")
SW = fd.up()["R7_burst_fraction_sweep"]
DV = fd.up()["R2_field_baseline"]["dev_d7_controls_600"]
assert (DV["strat_lrt"]["bonf_hits"], DV["arms_alg4"]["bonf_hits"]) == (0, 1)
SW_ARMS = [("strat_dmw", "fine-stratified Wald", C["finew"], 0.9), ("unstrat_lrt", "unstratified LRT", C["other"], 0.9),
           ("pooled_dmw", "pooled Wald", C["poolw"], 0.9), ("arms_alg4", "moment z-test\n(Arms et al.)", C["arms"], 1.1),
           ("strat_lrt", "this work", C["method"], 1.5)]
fr = np.array([r["burst_shot_frac"] for r in SW]) * 100
xp = np.where(fr > 0, fr, 0.004)  # the un-injected level sits at the left edge of the log axis
B = c.ax(131, 92, 32, 30)
B.axvspan(0.003, 0.0055, color=C["band"], lw=0, zorder=0)
for k, lab, col, lw in SW_ARMS:
    y = [100 * r[k]["bonf_hits"] / r[k]["n"] for r in SW]
    B.plot(xp, y, "o-", color=col, lw=lw, ms=2.8, mec="white", mew=0.3, zorder=4 if k == "strat_lrt" else 3,
           clip_on=False)
B.set_xscale("log")
B.set_xlim(0.003, 2.2)
B.set_ylim(-2, 100)
B.set_xticks([0.004, 0.01, 0.1, 1])
B.set_xticklabels(["0", "0.01", "0.1", "1"])
B.set_xlabel("shots with an injected burst (%)")
B.set_ylabel("controls wrongly flagged (%)")
B.text(0.0062, 90, "real runs:\n0 of 2.2 million shots\nabove 2× median", fontsize=SMALL_PT - 0.3, color=INK, va="top")
assert sum(1 for _ in FL) * 50000 == 2_200_000
for k, lab, col, _ in SW_ARMS[1:4]:
    y = 100 * SW[-1][k]["bonf_hits"] / SW[-1][k]["n"]
    B.text(2.35, y, lab, fontsize=SMALL_PT - 0.2, color=col if col != C["arms"] else "#1F78B4", va="center", linespacing=0.95)
B.text(2.35, 3, "this work &\nfine-strat. Wald: 0", fontsize=SMALL_PT - 0.2, color=C["method"], va="center", linespacing=0.95,
       fontweight="bold")
h5 = {k: BURST["burst_5pct"][v]["hits_bonf"] for k, v in (("pooled Wald", "ctrl_o3_unstrat_dmw_1s"),
                                                         ("this work", "ctrl_o3_strat_1s_w0"))}
c.text(131, 129.6, f"at 5% of shots: pooled Wald {h5['pooled Wald']}/200, this work {h5['this work']}/200", fontsize=SMALL_PT - 0.3,
       color=MUTED)

# ---------------------------------------------------------------- (f) QQ held-out controls
c.label("f", 1, 134, "Head-to-head on held-out test controls (20 burst-free runs)")
for j, patch in enumerate([fd.D7, fd.D5]):
    Q = c.ax(11 + j * 44, 144, 32, 30)
    n = 2000
    exp = -np.log10((np.arange(1, n + 1) - 0.5) / n)
    for meth, lab, col in METHODS[::-1]:
        g = np.sort(fd.ctrl_g2(patch, meth))[::-1]
        obs = -np.log10(chi2.sf(g, 1))
        Q.plot(exp, obs, color=col, lw=1.3 if meth == "strat_1s_w0" else 1.0, zorder=3 if meth == "strat_1s_w0" else 2)
    Q.plot([0, 6], [0, 6], color=C["faint"], lw=0.6, zorder=1)
    bonf = -np.log10(chi2.sf(CRIT[patch], 1))
    Q.axhline(bonf, color=MUTED, lw=0.5, ls=(0, (2, 2)))
    Q.set_xlim(0, 3.5)
    Q.set_ylim(0, 6.2)
    Q.set_xlabel(r"expected $-\log_{10}p$")
    if j == 0:
        Q.set_ylabel(r"observed $-\log_{10}p$")
    Q.set_title(f"distance {7 if patch == fd.D7 else 5}: 2,000 control triples", fontsize=SMALL_PT + 0.3, pad=1.5)
    Q.text(3.4, bonf + 0.1, "Bonferroni", ha="right", fontsize=SMALL_PT - 0.4, color=MUTED, va="bottom")
    # direct annotations
    yy = 0.94
    for meth, lab, col in METHODS:
        g = fd.ctrl_g2(patch, meth)
        hits = int((g >= CRIT[patch]).sum())
        body = int((g > fd.Q95).sum())
        Q.text(0.03, yy, f"{hits} hits · {body}/2,000 = {100 * body / 2000:.2f}%", transform=Q.transAxes,
               fontsize=SMALL_PT - 0.5, color=col, va="center")
        yy -= 0.085

# ---------------------------------------------------------------- (g) paired per-run means
c.label("g", 112, 134, "Mean G² per run")
P = c.ax(122, 144, 30, 30)
xs = {"strat_1s_w0": 0, "pooled_dmw_w0": 1, "strat_dmw_w0": 2}
for patch, mk in [(fd.D7, "o"), (fd.D5, "s")]:
    per = {m: fd.ctrl_run_means(patch, m) for m, _, _ in METHODS}
    for r in per["strat_1s_w0"]:
        P.plot([0, 1, 2], [per[m][r] for m in xs], color=C["faint"], lw=0.4, zorder=1)
    for m, lab, col in METHODS:
        v = list(per[m].values())
        P.plot(np.full(len(v), xs[m]) + (-0.12 if patch == fd.D7 else 0.12), v, mk, ms=2.3, mfc=col, mec="white",
               mew=0.25, zorder=3)
P.axhline(1.0, color=MUTED, lw=0.5, ls=(0, (2, 2)))
P.set_xticks([0, 1, 2])
P.set_xticklabels(["this\nwork", "pooled\nWald", "fine-strat.\nWald"], fontsize=SMALL_PT)
P.set_xlim(-0.45, 2.45)
P.set_ylabel("mean G² over 200 controls")
for patch, yoff, nm in [(fd.D7, 0, "d7"), (fd.D5, 1, "d5")]:
    pass
avg = {m: (float(np.mean(list(fd.ctrl_run_means(fd.D7, m).values()))),
           float(np.mean(list(fd.ctrl_run_means(fd.D5, m).values())))) for m, _, _ in METHODS}
P.text(2.0, 1.82, f"avg {avg['strat_dmw_w0'][0]:.4f} (distance 7)\n{avg['strat_dmw_w0'][1]:.4f} (distance 5)", fontsize=SMALL_PT - 0.7,
       color=C["finew"], ha="center", va="bottom")
assert round(avg["strat_dmw_w0"][0], 4) == 1.389 and round(avg["pooled_dmw_w0"][1], 4) == 0.9697
P.set_ylim(0.75, 2.2)
P.legend([Line2D([], [], ls="", marker="o", ms=2.6, mfc=INK, mec="white"),
          Line2D([], [], ls="", marker="s", ms=2.6, mfc=INK, mec="white")], ["distance 7", "distance 5"],
         loc="upper left", frameon=False, fontsize=SMALL_PT - 0.4, handletextpad=0.1, borderaxespad=0.1)

# ---------------------------------------------------------------- (h) order-4 inflation bound
c.label("h", 156, 134, "Four-body bound")
O = c.ax(166, 144, 13, 30)
O.plot(np.zeros(len(o4_means)) + np.linspace(-0.15, 0.15, len(o4_means)), o4_means, "o", ms=2.6,
       mfc=C["method"], mec="white", mew=0.3)
O.axhline(1.6, color=C["finew"], lw=0.8, ls="--")
O.axhline(1.0, color=MUTED, lw=0.5, ls=(0, (2, 2)))
O.plot([-0.3, 0.3], [O4B["avg_mean_g2"]] * 2, color=C["method"], lw=1.2)
O.text(-0.38, 1.62, "bound 1.60", fontsize=SMALL_PT - 0.5, color=C["finew"], va="bottom")
O.text(-0.38, 1.47, f"avg {O4B['avg_mean_g2']:.4f}", fontsize=SMALL_PT - 0.5, color=C["method"], va="bottom")
O.set_xlim(-0.4, 0.4)
O.set_xticks([])
O.set_ylim(0.75, 1.75)
O.set_ylabel("mean G² per run (100 quads)", fontsize=SMALL_PT + 0.3)
O.spines["bottom"].set_visible(False)
c.text(157, 177, "1/1,000 Bonferroni hit", fontsize=SMALL_PT - 0.4, color=INK)
c.text(157, 179.8, f"(G² = {o4_all.max():.3f} < 20)", fontsize=SMALL_PT - 0.4, color=INK)
c.text(157, 182.6, "0/1,000 with G² ≥ 20", fontsize=SMALL_PT - 0.4, color=INK)

kh = [Line2D([], [], color=col, lw=1.4) for _, _, col in METHODS]
c.fig.legend(kh, [lab for _, lab, _ in METHODS], loc="upper left", bbox_to_anchor=(c.fx(10), c.fy(181.0)),
             ncol=3, frameon=False, fontsize=SMALL_PT, handlelength=1.6, columnspacing=1.2)

c.save("fig2_landscape_contrast")
