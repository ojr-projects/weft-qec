"""Figure 5 — Post-audit, descriptive zero-tuning external transfer to two other
Google processors (post-AUDIT 3; strictly separate from the closed Willow 105Q confirmatory ledger of Figs 2-4).

Post-confirmatory, PI-authorized, pre-registered (splits/EXTERNAL_OOD_PREREG.md, dc05636) one-shot run (30fb235) of
the frozen pipeline on Google Sycamore 2023 (distance-5 surface code, 10 runs, 2,000 distant controls) and Google
Willow 72-qubit (distance-29 repetition code, 4 runs x 1,000 cycles, 800 distant controls). Strictly outside the
closed AUDIT 1-3 ledger on Willow 105Q; Willow 105Q appears only as a grey reference in (a)-(c). Deterministic.

  a  Per-shot detection activity: three processor generations (shot-level histograms; Willow 105Q median band)
  b  Four-cycle window tails (15 fixed activity bins of the frozen stratifier), incl. the rare 72-qubit spikes
  c  Fraction of shots above twice the run median, per run, against the burst-active criterion 0.005
  d  QQ of all distant controls, four estimators, three regimes (Sycamore; 72Q all windows; 72Q one window/shot)
  e  Mean G2 / body / Bonferroni table for the same 12 estimator x regime cells (doubles as colour key for d)
  f  Three-round persistence: amplitude vs significance per stabilizer and run (~10x amplitude drop)
  g  Dynamic range: distant controls vs local beyond-model families on both processors (>3,000x)

Inputs (read-only): results/external_ood_transfer_results.json; Willow 105Q references from
results/manuscript_plot_cache_raw_diagnostics.json, results/v05_willow_dev_unified.json, and the burst flags in
results/{val_dev_audit2,vault_final_audit3}_results.json. All quoted literals asserted in figdata.assert_ood_literals().
"""
from __future__ import annotations

import numpy as np
from matplotlib.colors import LinearSegmentedColormap, TwoSlopeNorm
from matplotlib.patches import Rectangle
from scipy.stats import chi2

import figdata as fd
import figstyle as fs
from figstyle import AX_LABEL_PT, C, SMALL_PT, TICK_PT

SYC, R72 = fd.SYC, fd.R72
C_SYC, C_R72, C_105 = "#882255", "#44AA99", "#6E6E6E"
EST = [("strat_1s_w0", "stratified profile LRT (this work)", C["method"], 1.3),
       ("unstrat_1s_w0", "unstratified profile LRT", C["other"], 0.8),
       ("pooled_dmw_w0", "pooled delta-method Wald", C["poolw"], 0.9),
       ("strat_dmw_w0", "fine-stratified delta-method Wald", C["finew"], 0.9)]
R2F = fd.up()["R2_field_baseline"]
ARMS_KEY = {(SYC, False): "sycamore_d5_controls_2000", (R72, False): "willow72_all_win_controls_800",
            (R72, True): "willow72_w1_c500_controls_800"}
REG = [(SYC, False, "pooled_controls_summary", "Sycamore 2023", "2,000 controls"),
       (R72, False, "pooled_controls_summary_w249", "Willow 72-qubit", "all windows (800)"),
       (R72, True, "pooled_controls_summary_w1_independent", "Willow 72-qubit", "one window/shot (800)")]
D = fd.ood()
RS, RB = fd.ood_runs(SYC), fd.ood_runs(R72)
CRIT = {SYC: next(iter(RS.values()))["crit_all"], R72: next(iter(RB.values()))["crit_all"]}
assert (round(CRIT[SYC], 3), round(CRIT[R72], 3)) == (15.579, 15.96)
ACT = np.array(next(iter(RB.values()))["window_anatomy"]["win_rate_hist_15_act_edges"])
assert ACT.tolist() == D["canonical_config"]["act_edges"]

# Willow 105Q references (burst flags of all 44 runs; window histograms of the 6 real cached runs)
FL = dict(fd.uni()["part2_dev_tomography"]["burst_anatomies"])
FL.update(fd.vd()["preregistered_hypotheses"]["burst_regime_flags"])
FL.update(fd.vf()["preregistered_hypotheses"]["burst_regime_flags"])
assert len(FL) == 44 and all(v["frac_gt_2x_med"] == 0.0 for v in FL.values())
AN105 = dict(fd.uni()["part2_dev_tomography"]["burst_anatomies"])
for src in (fd.vd(), fd.vf()):
    AN105.update(src["results"]["burst_anatomies"])
assert len(AN105) == 44 and set(AN105) == set(FL), (len(AN105), set(FL) ^ set(AN105))
MED105 = [v["med_rate"] for v in AN105.values()]
BURST = {k: fd.uni()["part1_burst_stress_2pct_5pct"]["burst_arms"][k]["anatomy"]["frac_gt_2x_med"]
         for k in ("burst_2pct", "burst_5pct")}
assert BURST == {"burst_2pct": 0.01082, "burst_5pct": 0.02524}
SA = fd.cache()["shot_activity_and_strata_occupancy"]["runs"]
REAL105 = [k for k in SA if not k.startswith("synthetic")]
assert len(REAL105) == 6

OVERVIEW = ("The same frozen analysis, with no settings changed, applied to public data from two other Google processors: "
            "Sycamore (2023), a distance-5 surface-code chip whose median detection fraction is ~2.1× that of Willow "
            "105-qubit (10 runs, 50,000 shots each), and Willow 72-qubit, a distance-29 repetition code (a 1D chain of "
            "28 checks folded across the chip; 4 runs of 1,000 cycles, 100,000 shots and 24.9 million four-cycle "
            "windows each). Bursts were too rare on either chip to reach the burst-active criterion (a–c), so these data "
            "test calibration and transfer, not burst protection, which rests only on the injection test of Fig. 2e.")
LEGEND = [
    ("a)", "How busy each chip is: the fraction of detectors that fire in a whole shot (each curve scaled to peak 1). "
           "The grey band is the range of run medians on the Willow 105-qubit data of Figs 2–4. Triangles mark twice "
           "each chip's median, the level we use to flag burst-like shots."),
    ("b)", "The same at the level of four-cycle windows, binned exactly as the frozen stratifier bins them. On 72-qubit "
           "Willow a few short spikes do exist above 0.20, but they are only 812–1,554 windows per run, at most "
           "0.006% of the 24.9 million. The last bin pools every window at 0.50 or above (Sycamore maximum 0.531)."),
    ("c)", "Per run, the fraction of shots above twice the run median (0 is drawn at the left edge). Every real run on all "
           "three processors stays below our burst-active criterion (0.005, dashed); only the artificial bursts we "
           "injected into a real Willow run in Fig. 2e cross it."),
    ("d)", "Calibration on distant control triples, which should show nothing. Each curve plots the sorted test statistic "
           "against what pure chance predicts (diagonal); dashed = the full-scan Bonferroni threshold, so a point above "
           "it is a false discovery. Colours as in e; without bursts, stratified, unstratified and pooled likelihood "
           "agree. In the one-window-per-shot slice the joint counts are tiny (about a dozen per triple): pooled Wald "
           "then throws two false positives (up to 22.56) and fine-stratified Wald collapses below the diagonal. The "
           "stratified profile likelihood has no false positives but runs slightly above the diagonal there (mean "
           "1.12; 7.6% above the 95% point, against 5% ideal)."),
    ("e)", "The same cases in numbers: mean statistic (1 is ideal; blue below, red above), share above the 95% point "
           "(5% ideal) and Bonferroni false positives (boxed when not zero). Added here is the published moment-inversion "
           "z-test of Arms et al., which flags 197 of 2,000 Sycamore controls."),
    ("f)", "Three-round persistence on single stabilizers, one dot per stabilizer and run: fault probability "
           "(horizontal) against strength of evidence (vertical). Every dot is positive on both chips, but the typical effect is "
           "about 10× smaller on the Willow 72-qubit chain (median 0.000360 vs 0.00388; bars at the bottom: middle half). The two cohorts differ in chip, "
           "code and circuit, so this is not a pure chip-generation effect. 24.9 million windows per run still put "
           "every 72-qubit dot far above threshold."),
    ("g)", "Dynamic range. Grey dots: distant controls (values below 0.01 drawn at 0.01). Coloured: local effects that "
           "the device's own error model does not contain, either all values or the largest per run (diamonds), with "
           "how many tests pass the full-scan threshold (the per-stabilizer threshold of f for the two "
           "same-stabilizer, 3-round rows). The strongest local signal (35,810.3) is more than 3,000× the "
           "largest 72-qubit control (11.383). The 72-qubit model has no three-body terms at all, and the folded chain "
           "makes chain neighbours also chip neighbours, so we do not name a single physical cause. Arms et al. "
           "previously reported adjacent-detector flipping and radiation events."),
]

c = fs.Canvas(panel_h_mm=161, legend=LEGEND, overview=OVERVIEW,
              title="Fig. 5 | Zero-tuning transfer to two other Google processors (descriptive; separate from the "
                    "Willow 105-qubit results of Figs 2–4).")


def style(ax):
    fs.despine(ax)
    ax.tick_params(labelsize=TICK_PT, length=2, pad=1.5)


# ============================================================================ (a) shot activity
c.label("a", 1, 1, "How busy each chip is, per shot")
A = c.ax(10, 10, 52, 30)
for coh, col, lab in [(R72, C_R72, "Willow 72-qubit\n(distance-29 chain)"), (SYC, C_SYC, "Sycamore 2023\n(distance 5)")]:
    runs = fd.ood_runs(coh).values()
    e = np.array(next(iter(runs))["shot_anatomy"]["hist_bin_edges"])
    cnt = np.sum([r["shot_anatomy"]["hist_counts"] for r in runs], axis=0).astype(float)
    y = cnt / cnt.max()
    A.fill_between(e[:-1], y, step="post", color=col, alpha=0.25, lw=0)
    A.step(e[:-1], y, where="post", color=col, lw=0.8)
    med = np.median([r["shot_anatomy"]["med_rate"] for r in runs])
    A.plot(2 * med, -0.04, marker="^", ms=3.2, color=col, clip_on=False, zorder=5)
lo, hi = min(MED105), max(MED105)
A.axvspan(lo, hi, color=C_105, alpha=0.35, lw=0)
A.plot(2 * np.median(MED105), -0.04, marker="^", ms=3.2, color=C_105, clip_on=False, zorder=5)
A.text(0.003, 1.42, "Willow 72-qubit: median 0.047–0.051", fontsize=SMALL_PT - 0.3, color=C_R72, ha="left", va="center")
A.text(0.003, 1.27, f"Willow 105-qubit (band): {lo:.3f}–{hi:.3f}", fontsize=SMALL_PT - 0.3, color=C_105, ha="left",
       va="center")
A.text(0.205, 0.80, "Sycamore 2023\nmedian 0.159–0.163\n(~3× noisier)", fontsize=SMALL_PT - 0.3, color=C_SYC,
       ha="left", va="center")
A.set_xlim(0, 0.36)
A.set_ylim(0, 1.5)
A.set_yticks([0, 0.5, 1])
A.set_xlabel("fraction of detectors firing in a shot", fontsize=AX_LABEL_PT)
A.set_ylabel("relative frequency", fontsize=AX_LABEL_PT)
style(A)

# ============================================================================ (b) window tails
c.label("b", 66, 1, "Four-cycle windows: rare spikes")
B = c.ax(77, 10, 48, 30)
edges = np.concatenate([[0], ACT, [0.62]])  # last bin (>0.50) drawn to 0.62
fine_e = np.array(SA[REAL105[0]]["hist_bin_edges"])
cnt105 = np.sum([SA[k]["hist_counts"] for k in REAL105], axis=0).astype(float)
reb = np.array([cnt105[(fine_e[:-1] >= a - 1e-12) & (fine_e[:-1] < b - 1e-12)].sum() for a, b in zip(edges[:-1], edges[1:])])
assert sum(SA[k]["hist_overflow_gt_030"] for k in REAL105) == 0
series = [(C_105, reb / reb.sum(), "Willow 105-qubit (6 runs)")]
for coh, col, lab in [(SYC, C_SYC, "Sycamore"), (R72, C_R72, "Willow 72-qubit")]:
    h = np.sum([r["window_anatomy"]["win_rate_hist_15_counts"] for r in fd.ood_runs(coh).values()], axis=0).astype(float)
    series.append((col, h / h.sum(), lab))
for col, f, lab in series:
    m = f > 0
    xs = np.repeat(edges, 2)[1:-1]
    ys = np.repeat(np.where(m, f, np.nan), 2)
    B.plot(xs, ys, color=col, lw=0.9, label=lab)
B.axvspan(0.20, 0.62, color=C["band"], lw=0, zorder=0)
B.set_yscale("log")
B.set_xlim(0, 0.62)
assert ACT[-1] == 0.5 and max(r["window_anatomy"]["max_win_rate"] for r in RS.values()) == 0.53125
B.set_xticks([0, 0.1, 0.2, 0.3, 0.4, 0.56])
B.set_xticklabels(["0", "0.1", "0.2", "0.3", "0.4", "≥0.50"])
B.axvline(0.5, color=C["faint"], lw=0.5, ls=":", zorder=0)
B.set_ylim(1e-9, 1.5)
B.set_yticks([1e-8, 1e-6, 1e-4, 1e-2, 1])
B.set_xlabel("fraction of detectors firing in a window", fontsize=AX_LABEL_PT)
B.set_ylabel("fraction of windows", fontsize=AX_LABEL_PT)
wa = [r["window_anatomy"] for r in RB.values()]
B.annotate(f"72-qubit: {min(w['n_windows_gt_020'] for w in wa):,}–{max(w['n_windows_gt_020'] for w in wa):,} windows "
           f"\nper run above 0.20 (≤ 0.006%\nof 24.9 million; max {max(w['max_win_rate'] for w in wa):.3f})",
           (0.27, 2e-6), xytext=(0.355, 1.5e-9), fontsize=SMALL_PT - 0.5, color=C_R72, va="bottom",
           arrowprops=dict(arrowstyle="-", color=C_R72, lw=0.5))
B.legend(loc="lower left", frameon=False, fontsize=SMALL_PT - 0.3, handlelength=1.2, borderaxespad=0.1)
style(B)

# ============================================================================ (c) burst-active fraction per run
c.label("c", 130, 1, "Burst-like shots, per run")
Cx = c.ax(150, 10, 28, 30)
ZERO = 3e-6
rows = [("Willow 105-qubit\n(44 runs)", [v["frac_gt_2x_med"] for v in FL.values()], C_105),
        ("Sycamore 2023\n(10 runs)", [r["shot_anatomy"]["frac_gt_2x_med"] for r in RS.values()], C_SYC),
        ("Willow 72-qubit\n(4 runs)", [r["shot_anatomy"]["frac_gt_2x_med"] for r in RB.values()], C_R72),
        ("bursts injected\n(Fig. 2e)", [BURST["burst_2pct"], BURST["burst_5pct"]], C["finew"])]
rng = np.random.default_rng(7)
for i, (lab, v, col) in enumerate(rows):
    v = np.array(v, float)
    y = 3 - i + (np.array([0.12, -0.12]) if i == 3 else rng.uniform(-0.22, 0.22, len(v)))
    Cx.scatter(np.where(v > 0, v, ZERO), y, s=5, color=col, lw=0, alpha=0.85, zorder=3, clip_on=False)
Cx.axvline(0.005, color=C["ink"], lw=0.6, ls="--")
Cx.text(0.0045, 3.6, "burst-active 0.005", fontsize=SMALL_PT - 0.5, va="center", ha="right")
for xx, yy, lab in [(BURST["burst_2pct"], 0.12, "2%"), (BURST["burst_5pct"], -0.12, "5%")]:
    Cx.text(xx * 0.8, yy, lab, fontsize=SMALL_PT - 0.6, color=C["finew"], ha="right", va="center")
Cx.set_xscale("log")
Cx.set_xlim(2e-6, 0.06)
Cx.set_xticks([ZERO, 1e-4, 1e-2])
Cx.set_xticklabels(["0", r"$10^{-4}$", r"$10^{-2}$"])
Cx.set_yticks([3, 2, 1, 0])
Cx.set_yticklabels([r[0] for r in rows], fontsize=SMALL_PT - 0.3)
Cx.set_ylim(-0.6, 3.9)
Cx.set_xlabel("shots above 2× median", fontsize=AX_LABEL_PT)
style(Cx)

# ============================================================================ (d) QQ, three regimes
c.label("d", 1, 52, "Distant controls: four tests, three settings")
for j, (coh, w1, blk, name, sub) in enumerate(REG):
    Q = c.ax(10 + j * 32, 63, 27, 32)
    n = None
    for key, lab, col, lw in EST[::-1]:
        g = np.sort(fd.ood_ctrl_g2(coh, key, single_window=w1))
        n = len(g)
        q = chi2.ppf((np.arange(1, n + 1) - 0.5) / n, 1)
        Q.plot(q, g, color=col, lw=lw, zorder=4 if key == "strat_1s_w0" else 3)
        hits = g > CRIT[coh]
        if hits.any():
            Q.scatter(q[hits], g[hits], s=9, color=col, zorder=6, lw=0)
    Q.plot([0, 16], [0, 16], color=C["faint"], lw=0.6, zorder=1)
    Q.axhline(CRIT[coh], color=C["ink"], lw=0.5, ls="--", zorder=2)
    Q.text(0.4, CRIT[coh] + 0.4, f"Bonferroni {CRIT[coh]:.2f}", fontsize=SMALL_PT - 0.6, va="bottom")
    Q.set_xlim(0, 14)
    Q.set_ylim(0, 25)
    Q.set_title(f"{name}\n{sub}", fontsize=SMALL_PT, pad=2, color=C_SYC if coh == SYC else C_R72)
    Q.set_xlabel("expected (chance)", fontsize=AX_LABEL_PT)
    if j == 0:
        Q.set_ylabel("observed statistic G²", fontsize=AX_LABEL_PT)
    else:
        Q.set_yticklabels([])
    style(Q)
    if w1:
        s = D[R72][blk]["pooled_dmw_w0"]
        Q.annotate(f"pooled Wald:\n{s['total_hits_bonf_all']} false positives\n(max {s['max_g2']:.2f})",
                   (12.2, 22.3), xytext=(1.0, 21.5), fontsize=SMALL_PT - 0.6, color="#9A5B00", va="center",
                   arrowprops=dict(arrowstyle="-", color=C["poolw"], lw=0.5))
        Q.text(13.6, 4.5, "fine-stratified\nWald collapses", fontsize=SMALL_PT - 0.6, color=C["finew"], ha="right",
               va="center")

# ============================================================================ (e) table
c.label("e", 106, 52, "Mean statistic · share above 95% point · false positives")
T = c.blank(106, 61, 72, 36)
T.set_xlim(106, 178)
T.set_ylim(97, 61)
x0, cw, rh, y0 = 139.5, 12.8, 5.5, 69.5
cmap = LinearSegmentedColormap.from_list("div", ["#2C7FB8", "#FFFFFF", "#E34A33"])
norm = TwoSlopeNorm(vcenter=1.0, vmin=0.6, vmax=1.4)
for j, (coh, w1, blk, name, sub) in enumerate(REG):
    T.text(x0 + (j + 0.5) * cw, y0 - 1.0, f"{'Sycamore' if coh == SYC else '72-qubit'}\n{sub.split(' (')[0]}",
           ha="center", va="bottom", fontsize=SMALL_PT - 0.6, color=C_SYC if coh == SYC else C_R72, linespacing=0.95)
for i, (key, lab, col, _) in enumerate(EST + [("arms", "moment z-test (Arms et al.)", C["arms"], 1)]):
    yy = y0 + i * rh
    T.add_patch(Rectangle((106.5, yy + rh / 2 - 0.8), 1.6, 1.6, fc=col, ec="none"))
    T.text(108.8, yy + rh / 2, lab.replace(" (this work)", "\n(this work)"), va="center", fontsize=SMALL_PT - 0.4,
           fontweight="bold" if key == "strat_1s_w0" else "normal", linespacing=1.25)
    for j, (coh, w1, blk, name, sub) in enumerate(REG):
        if key == "arms":
            a = R2F[ARMS_KEY[(coh, w1)]]["arms_alg4"]
            s = dict(mean_g2=a["mean_g2"], body_frac_gt_384=a["body_pct"] / 100, total_hits_bonf_all=a["bonf_hits"])
        else:
            s = D[coh][blk][key]
        hit = s["total_hits_bonf_all"] > 0
        T.add_patch(Rectangle((x0 + j * cw + 0.25, yy + 0.25), cw - 0.5, rh - 0.5, fc=cmap(norm(min(s["mean_g2"], 1.4))),
                              ec=C["ink"] if hit else "white", lw=1.0 if hit else 0.4))
        T.text(x0 + (j + 0.5) * cw, yy + rh / 2 - 0.9, f"{s['mean_g2']:.4f}", ha="center", va="center",
               fontsize=SMALL_PT - 0.3, fontweight="bold" if key == "strat_1s_w0" else "normal")
        T.text(x0 + (j + 0.5) * cw, yy + rh / 2 + 1.4, f"{100 * s['body_frac_gt_384']:.2f}% · {s['total_hits_bonf_all']}",
               ha="center", va="center", fontsize=SMALL_PT - 0.9, color=C["ink"])

# ============================================================================ (f) persistence amplitude vs evidence
c.label("f", 1, 104, "Three-round persistence: ~10× smaller on the 72-qubit chain")
F = c.ax(12, 114, 62, 40)
meds = {}
for coh, col, lab in [(SYC, C_SYC, "Sycamore 2023"), (R72, C_R72, "Willow 72-qubit")]:
    a1 = fd.ood_a1(coh)
    w = 0.5 * (1 - np.exp(-2 * np.array([s["w_hat"] for s in a1])))  # weight -> fault probability
    g = np.array([s["g2_w0"] for s in a1])
    sig = np.array([s["sig_stab_bonf"] for s in a1])
    F.scatter(w[sig], g[sig], s=5, color=col, lw=0, alpha=0.75, zorder=5)
    F.scatter(w[~sig], g[~sig], s=6, facecolor="white", edgecolor=col, lw=0.5, zorder=6)
    meds[coh] = np.median(w)
    F.axvline(meds[coh], color=col, lw=0.6, ls=(0, (3, 2)), zorder=1)
    ref = fd.up()["R3_effect_sizes"]["external_cohorts"]["sycamore_a1_240" if coh == SYC else "willow72_a1_112"]
    assert abs(meds[coh] / ref["p_med"] - 1) < 2e-3
    F.plot(ref["p_iqr"], [0.45, 0.45], color=col, lw=3.0, alpha=0.6, solid_capstyle="butt", zorder=7)
thr = sorted({next(iter(RS.values()))["crit_stab"], next(iter(RB.values()))["crit_stab"]})
F.axhspan(thr[0], thr[1], color=C["ink"], alpha=0.6, lw=0)
F.text(1.05e-4, thr[1] * 1.2, f"per-stabilizer threshold {thr[0]:.2f}–{thr[1]:.2f}", fontsize=SMALL_PT - 0.5,
       va="bottom", ha="left")
F.annotate("", (meds[R72], 1.5e6), (meds[SYC], 1.5e6),
           arrowprops=dict(arrowstyle="-|>", color=C["ink"], lw=0.7, mutation_scale=6))
F.text(np.sqrt(meds[R72] * meds[SYC]), 2.1e6, f"median {meds[SYC]:.5f} → {meds[R72]:.6f} (÷ {meds[SYC] / meds[R72]:.1f})",
       ha="center", va="bottom", fontsize=SMALL_PT - 0.4)
nsig = [sum(s["sig_stab_bonf"] for s in r["A1_per_stabilizer"]) for r in RS.values()]
F.text(1.9e-2, 0.7, f"Sycamore 2023\n240 stabilizer-runs, all positive\n{min(nsig)}–{max(nsig)} of 24 above "
                       f"threshold per run (open = below)", fontsize=SMALL_PT - 0.5, color=C_SYC, ha="right", va="bottom", bbox=dict(fc="white", ec="none", pad=0.6, alpha=0.9))
gb = [s["g2_w0"] for s in fd.ood_a1(R72)]
F.text(1.05e-4, 4e4, f"Willow 72-qubit: 112 stabilizer-runs,\nall positive, all above threshold\n"
                       f"(G² {min(gb):,.0f}–{max(gb):,.0f})", fontsize=SMALL_PT - 0.5, color=C_R72, ha="left",
       va="bottom", bbox=dict(fc="white", ec="none", pad=0.6, alpha=0.9))
F.set_xscale("log")
F.set_yscale("log")
F.set_xlim(1e-4, 2e-2)
F.set_ylim(0.2, 1.5e7)
F.set_yticks([1, 1e2, 1e4, 1e6])
F.set_xlabel("three-round fault probability (model: 0)", fontsize=AX_LABEL_PT)
F.set_ylabel("G² (strength of evidence)", fontsize=AX_LABEL_PT)
style(F)

# ============================================================================ (g) dynamic range ladder
c.label("g", 80, 104, "Local signals vs distant controls")
G = c.ax(118, 114, 42, 40)
FLOOR = 0.01


def fam(coh, f, key="max_g2_w0", hk="hits_w0_all"):
    v = [r["family_summary"][f] for r in fd.ood_runs(coh).values()]
    return [x[key] for x in v], (min(x[hk] for x in v), max(x[hk] for x in v), v[0]["n"])


LAD = [  # (label, cohort, values, kind, count text)
    ("distant controls", SYC, fd.ood_ctrl_g2(SYC, "strat_1s_w0"), "ctrl", "0 / 2,000"),
    ("same stabilizer, 3 rounds", SYC, [s["g2_w0"] for s in fd.ood_a1(SYC)], "all", None),
    ("supported spatial, vs model", SYC, *fam(SYC, "B1_ClassI", "max_g2_wDEM", "hits_wDEM_all"), None),
    ("forbidden, cross-round", SYC, *fam(SYC, "B2_ClassII"), None),
    ("distant controls", R72, fd.ood_ctrl_g2(R72, "strat_1s_w0"), "ctrl", "0 / 800"),
    ("same stabilizer, 3 rounds", R72, [s["g2_w0"] for s in fd.ood_a1(R72)], "all", None),
    ("same stabilizer, gap", R72, *fam(R72, "A2_same_gap"), None),
    ("neighbour, 3 rounds", R72, *fam(R72, "A3_nbr_3r"), None),
    ("chain, same round", R72, *fam(R72, "B1_ClassII"), None),
    ("chain, cross-round", R72, *fam(R72, "B2_ClassII"), None),
]
nsy = [sum(s["sig_stab_bonf"] for s in r["A1_per_stabilizer"]) for r in RS.values()]
for i, (lab, coh, vals, kind, cnt) in enumerate(LAD):
    y = len(LAD) - 1 - i + (0.8 if coh == SYC else 0)
    col = C_SYC if coh == SYC else C_R72
    v = np.maximum(np.asarray(vals, float), FLOOR)
    if kind == "ctrl":
        G.scatter(v, y + rng.uniform(-0.28, 0.28, len(v)), s=1.2, color=C["ctrl"], lw=0, alpha=0.5, zorder=2)
    elif kind == "all":
        G.scatter(v, y + rng.uniform(-0.25, 0.25, len(v)), s=2.5, color=col, lw=0, alpha=0.7, zorder=3)
        cnt = f"{min(nsy)}–{max(nsy)} / 24" if coh == SYC else "28 / 28"
    else:
        G.scatter(v, np.full(len(v), y), s=9, marker="D", color=col, lw=0, zorder=4)
        lo_, hi_, n_ = kind
        cnt = f"{lo_}–{hi_} / {n_}" if lo_ != hi_ else f"{lo_} / {n_}"
    G.text(-0.03, y, lab, transform=G.get_yaxis_transform(), ha="right", va="center", fontsize=SMALL_PT - 0.4,
           color=C["ink"] if kind == "ctrl" else col)
    G.text(1.03, y, cnt, transform=G.get_yaxis_transform(), ha="left", va="center", fontsize=SMALL_PT - 0.5,
           color=C["muted"])
G.text(1.03, len(LAD) + 0.75, "pass / tests\nper run", transform=G.get_yaxis_transform(), ha="left", va="bottom",
       fontsize=SMALL_PT - 0.7, color=C["muted"])
G.axhline(5.95, color=C["faint"], lw=0.5)
G.text(-0.03, 10.35, "Sycamore 2023 (vs its circuit model)", transform=G.get_yaxis_transform(), ha="right",
       va="bottom", fontsize=SMALL_PT - 0.3, fontweight="bold", color=C_SYC)
G.text(-0.03, 5.42, "Willow 72-qubit (model has no 3-body terms)", transform=G.get_yaxis_transform(), ha="right",
       va="bottom", fontsize=SMALL_PT - 0.3, fontweight="bold", color=C_R72)
for coh in (SYC, R72):
    G.axvline(CRIT[coh], color=C["ink"], lw=0.5, ls="--", zorder=1)
ctrl_max = D[R72]["pooled_controls_summary_w249"]["strat_1s_w0"]["max_g2"]
top = max(r["family_summary"]["A3_nbr_3r"]["max_g2_w0"] for r in RB.values())
ya = -0.7
G.annotate("", (top, ya), (ctrl_max, ya), arrowprops=dict(arrowstyle="<|-|>", color=C["ink"], lw=0.6, mutation_scale=5))
G.text(np.sqrt(top * ctrl_max), ya - 0.45, f"strongest local {top:,.1f} ÷ largest control {ctrl_max} ≈ "
       f"{top / ctrl_max:,.0f}×", ha="center", va="top", fontsize=SMALL_PT - 0.5, bbox=dict(fc="white", ec="none", pad=0.6, alpha=0.9))
G.set_xscale("log")
G.set_xlim(FLOOR * 0.7, 1e5)
G.set_xticks([1e-2, 1, 1e2, 1e4])
G.set_ylim(-2.3, len(LAD) + 0.75)
G.set_yticks([])
G.set_xlabel("G²  (dashed: full-scan Bonferroni ≈ 15.6–16.0)", fontsize=AX_LABEL_PT)
style(G)
G.spines["left"].set_visible(False)

c.save("fig5_external_ood")
