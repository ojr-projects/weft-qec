"""Figure 1 — Parity-space duality, constrained profile-likelihood mechanics, and adversarial calibration.

  a  Why primal log-linear three-way terms fire on purely pairwise XOR circuits, and why the
     Walsh-Hadamard dual weight w123 does not (exact algebra, computed here; no data).
  b  Profile-likelihood deviance curves vs symmetric Wald parabolas on five real exemplars
     (manuscript_plot_cache_raw_diagnostics.json: exemplar_tables_and_profile_lrt_curves).
  c  Collider-free distant-witness stratification geometry on the distance-7 lattice
     (frozen_dev_manifest_v05.json: motif 797 remote stabilizers; canonical_config).
  d  Null QQ plot of four stratification designs under drift + bursts
     (manuscript_plot_cache_raw_diagnostics.json: synthetic_oracle_fail_g2_samples).
  e  Family-wise error rate across synthetic stress tests (v05_canonical_gates.json, v01_qec_oracle_gate.json).
  f  Power contrasts (same sources).
  g  Pairwise-only local null on simulated Willow geometry, five estimators
     (r2_r4_r5_r7_upgrades_results.json: R5 pairwise_local_null; also the R2 published-z-test points in e, f).

Deterministic; reads only committed JSONs. Run:  python scripts/plot_fig1.py
"""
from __future__ import annotations

import itertools

import numpy as np
from matplotlib.lines import Line2D
from scipy.stats import chi2

import figdata as fd
import figstyle as fs
from figstyle import ANNOT_PT, AX_LABEL_PT, C, SMALL_PT, TICK_PT

INK, MUTED = C["ink"], C["muted"]

# ======================================================================= data
G = fd.gates()
V1 = fd.v01()
CA = fd.cache()

# -- (a) exact XOR triangle algebra -------------------------------------------------------
MECH = [(1, 0, 0), (0, 1, 0), (0, 0, 1), (1, 1, 0), (1, 0, 1), (0, 1, 1)]  # singles + pairs only


def xor_dist(p_single, p_pair):
    pr = [p_single] * 3 + [p_pair] * 3
    P = np.zeros(8)
    for bits in itertools.product([0, 1], repeat=6):
        w = np.prod([p if b else 1 - p for p, b in zip(pr, bits)])
        d = np.zeros(3, int)
        for b, m in zip(bits, MECH):
            if b:
                d ^= np.array(m)
        P[d[0] * 4 + d[1] * 2 + d[2]] += w
    return P


CELLS = [(i >> 2 & 1, i >> 1 & 1, i & 1) for i in range(8)]
SUBSETS = [(), (0,), (1,), (2,), (0, 1), (0, 2), (1, 2), (0, 1, 2)]
SUB_LAB = ["{}", "1", "2", "3", "12", "13", "23", "123"]


def theta123(P):
    return sum((-1) ** (3 - sum(c)) * np.log(P[i]) for i, c in enumerate(CELLS))


def parity_C(P):
    return np.array([sum(P[i] * (-1) ** sum(c[j] for j in S) for i, c in enumerate(CELLS)) for S in SUBSETS])


def w123(P):
    Cs = dict(zip(SUB_LAB, parity_C(P)))
    return -np.log(Cs["1"] * Cs["2"] * Cs["3"] * Cs["123"] / (Cs["12"] * Cs["13"] * Cs["23"])) / 8


P0 = xor_dist(0.005, 0.005)
TH0, W0 = theta123(P0), w123(P0)
assert round(TH0, 2) == -9.48 and abs(W0) < 1e-12
FACT = np.linspace(1.0, 1.5, 41)
D_TH = np.array([theta123(xor_dist(0.005, 0.005 * f)) - TH0 for f in FACT])
D_W = np.array([w123(xor_dist(0.005, 0.005 * f)) - W0 for f in FACT])
assert np.abs(D_W).max() < 1e-12

# -- (b) exemplars -------------------------------------------------------------------------
EX = CA["exemplar_tables_and_profile_lrt_curves"]
assert EX["source_run"] == "d7_at_q6_7/X/r170"
EXEMPLARS = [
    ("top10_class2_0", "Circuit-forbidden triple", "three-body; top-ranked", C["forb"]),
    ("hotspot_stab0_A1", "Stabilizer 0 over 3 rounds", "three-body; temporal hotspot", C["hot"]),
    ("distant_ctrl_null", "Distant control triple", "three-body; expected null", C["ctrl"]),
    ("d1_diamond_quad_0", "Same-round Y plaquette", "four-body; circuit-supported", C["supp"]),
    ("b2_enclosing_quad_0", "Quad enclosing a forbidden triple", "four-body; cross-round", C["forb"]),
]

# -- (c) stratification geometry -------------------------------------------------------------
XY7 = fd.xy(fd.D7)
REF = fd.spec(fd.D7)["motifs"][CA["shot_activity_and_strata_occupancy"]["reference_motif_idx"]]
assert REF["idx"] == 797 and len(REF["rem_stabs"]) == CA["shot_activity_and_strata_occupancy"]["n_rem_stabs"] == 33
CFG = G["canonical_config"]
assert CFG["n_time_blocks"] == 4 and CFG["n_act_bins"] == 15 and CFG["min_stratum_n"] == 500

# -- (d) synthetic QQ -------------------------------------------------------------------------
SY = CA["synthetic_oracle_fail_g2_samples"]
QQ_ARMS = [
    ("unstratified_dd", "No stratification", "#3B3B3B", "-"),
    ("inwindow_collider", "In-window conditioning", "#7F8C99", "--"),
    ("quantile_disjoint", "Quantile strata", "#A9B3BC", ":"),
    ("canonical_fixed_width_distant_lrt", "Fixed-width distant\nstrata (this work)", C["method"], "-"),
]

# -- (e) family-wise error rates ---------------------------------------------------------------
g1, g2_, g3, g4 = (G["gate_1_miscal_and_dmw"], G["gate_2_burst_collider_canonical"],
                   G["gate_3_rare_event_lrt_vs_dmw"], G["gate_4_power_dmw_and_barrier"])
g5, g6 = G["gate_5_willow_geom_1sample_burst"], G["gate_6_order4_formal"]
b2, b5 = g5["burst_2pct_10seeds"], g5["burst_5pct_5seeds"]
R2G = fd.up()["R2_field_baseline"]["synthetic_gates"]
AG1, AG2, AG3 = R2G["gate1_25reps"], R2G["gate2_25reps"], R2G["gate3_50null_100pwr"]
assert (AG2["strat_lrt_fwer"], AG3["arms_alg4_power"]) == (0.12, 0.91)
# rows: (label, sub-label, [(baseline name, fwer, colour)], ours fwer, ours label)
FWER_ROWS = [
    ("Pairwise rates miscalibrated 1.35×", "three-body, 50 replicates",
     [("primal log-linear", g1["primal_fwer"], C["other"]), ("moment z-test", AG1["arms_alg4_fwer"], C["arms"])], g1["strat_1s_xor2_cal"]["fwer"]),
    ("Drift + 0.3% bursts", "three-body, 50 replicates",
     [("unstratified", g2_["fwer_unstratified_dd"], C["other"]),
      ("in-window", g2_["fwer_inwindow_collider"], C["other"]),
      ("quantile strata", g2_["fwer_quantile_disjoint"], C["other"]),
      ("moment z-test", AG2["arms_alg4_fwer"], C["arms"])], g2_["canonical_1s_xor2_cal"]["fwer"]),
    ("Rare events (detection rate 0.005)", "three-body, 50 replicates",
     [("marginal Wald", g3["naive_marginal_wald_fwer"], C["other"]),
      ("unregularised delta Wald", g3["dmw_1s_pc0_fwer"], C["other"]),
      ("moment z-test", AG3["arms_alg4_fwer"], C["arms"])], g3["strat_1s_xor2_cal"]["fwer"]),
    ("Y-error plaquette background", "three-body, 50 replicates",
     [("connected cumulant", g4["k3_bonf_bg_fwer"], C["other"])], g4["dd_bg_y4_cal"]["fwer"]),
    ("Willow geometry, 2% bursts", "three-body, 10 replicates",
     [("pooled LRT", b2["o3_pooled_1s_exact_null996"]["fwer"], C["other"]),
      ("pooled Wald", b2["o3_pooled_dmw_1s_exact_null996"]["fwer"], C["poolw"]),
      ("fine-stratified Wald", b2["o3_dmw_1s_exact_null996"]["fwer"], C["finew"])],
     b2["o3_strat_1s_exact_null996"]["fwer"]),
    ("Willow geometry, 5% bursts", "three-body, 5 replicates",
     [("pooled LRT", b5["o3_pooled_1s_exact_null996"]["fwer"], C["other"]),
      ("pooled Wald", b5["o3_pooled_dmw_1s_exact_null996"]["fwer"], C["poolw"]),
      ("fine-stratified Wald", b5["o3_dmw_1s_exact_null996"]["fwer"], C["finew"])],
     b5["o3_strat_1s_exact_null996"]["fwer"]),
    ("Four-body null, 14 nuisance terms", "four-body, 20 replicates",
     [("fine-stratified Wald", g6["all14_nonzero_null"]["dmw_1s_order4_cal"]["fwer"], C["finew"])],
     g6["all14_nonzero_null"]["strat_1s_xor3_cal"]["fwer"]),
    ("Four-body, miscalibrated / bursts", "four-body, 20 replicates",
     [("primal 16-cell", g6["order4_oracle_fails"]["primal16_miscal_fwer"], C["other"]),
      ("pooled LRT", g6["order4_oracle_fails"]["pooled_1s_burst_fwer"], C["other"])],
     g6["order4_oracle_fails"]["strat_1s_burst_cal"]["fwer"]),
]
# spec literals ([T12-S18] does not cover these; FIGURE_SPEC §1 Fig 1)
assert (g1["primal_fwer"], g2_["fwer_quantile_disjoint"], g2_["inwindow_negative_sign_frac"]) == (1.0, 0.98, 0.9903)
assert g6["all14_nonzero_null"]["dmw_1s_order4_cal"]["fwer"] == 0.35 and b2["o3_dmw_1s_exact_null996"]["fwer"] == 0.5

POWER_ROWS = [
    ("Rare signal, one sample", [("pseudocount Wald", g3["rare_power_dmw_1s_pc05"], C["other"]),
                                ("moment z-test", AG3["arms_alg4_power"], C["arms"])],
     g3["rare_power_lrt_1s"]),
    ("Rare signal, two sample", [("pseudocount Wald", g3["rare_power_dmw_2s_pc05"], C["other"])],
     g3["rare_power_lrt_2s"]),
    ("Signal beside Y plaquettes", [("connected cumulant", g4["k3_matched_fwer_power"], C["other"])],
     g4["dd_power"]),
    ("Leakage, three-state model", [("binarised, leaked→1", V1["gate_5"]["binarized_leak_to_1_power"], C["other"]),
                                             ("binarised, leaked→0", V1["gate_5"]["binarized_leak_to_0_power"], C["other"])],
     V1["gate_5"]["signal_power_1df"]),
]
assert [r[2] for r in POWER_ROWS] == [1.0, 0.9, 0.92, 1.0]
assert (g4["mix2_true_pass_frac"], g4["mix2_decoy_reject_frac"]) == (1.0, 1.0)

# ======================================================================= legend
OVERVIEW = ("How the method works, and how it behaves when its competitors are fed data designed to break them. Panels "
            "a and c–g use exact algebra or simulated data; panel b uses one real distance-7 run from the held-out test set.")
LEGEND = [
    ("a)",
     "A detector error model adds faults modulo 2 (XOR). Even when only single and pairwise faults exist, the ordinary "
     f"('primal') three-way log-linear term is far from zero ({fs.minus(f'{TH0:.2f}')} at fault rate 0.005), and it "
     "shifts as soon as the pairwise rates are slightly wrong (grey). In parity space (a Walsh–Hadamard transform) the "
     "three-body weight w123 is exactly zero for any pairwise circuit, however miscalibrated (purple)."),
    ("b)",
     "Each curve tests one hypothesised interaction value w0: the solid line is the exact constrained profile "
     "likelihood-ratio statistic G², the dashed line is the symmetric quadratic (Wald) approximation. Where events "
     "are rare and skewed, the Wald parabola understates the evidence against w0 = 0; on the distant control they agree."),
    ("c)",
     "To absorb drift and bursts without conditioning on the tested detectors (which creates collider bias), each "
     "shot is binned by time block and by the activity of stabilizers at least four lattice steps away (purple). "
     "The hatched halo is excluded; a burst confined inside it would not be quarantined."),
    ("d)",
     "Quantile–quantile plot of 2,024 null triples under drift and 0.3% bursts: points on the diagonal mean "
     "correct p-values. Only fixed-width distant strata stay on it (numbers are Bonferroni false positives)."),
    ("e)", "Family-wise error rate (chance of any false positive): grey, amber and vermilion dots are competing "
     "methods, purple is this work (5–50 simulated replicates per test); the dashed line is the nominal 5%. Sky blue "
     "is the published moment-inversion z-test (Arms et al., Algorithm 4): it fails the first two tests (25 replicates) "
     "and is over-cautious on rare events. On those 25 drift-and-burst replicates this work had 3 false alarms (0.12)."),
    ("f)", "Power to detect planted signals. All of d–f are controlled simulations chosen to trigger one failure "
     "mode each; real-data behaviour is in Fig. 2."),
    ("g)", "A harder null: simulated Willow data that keep every single and pairwise fault but contain no three-body "
     "fault (6,180 tests: 5,180 on neighbouring detectors, 1,000 on distant ones). Left, Bonferroni false positives; "
     "right, share of each motif family above the 95% point (5% ideal). Only the likelihood-ratio tests have no false "
     "positives; this work runs slightly high in the body (6.15%), and its largest value (16.67) is just below the "
     "threshold (16.85)."),
]

c = fs.Canvas(panel_h_mm=198, legend=LEGEND, overview=OVERVIEW,
              title="Fig. 1 | Parity-space weights and stratified profile likelihood stay calibrated where "
                    "standard estimators fail.")

# ---------------------------------------------------------------- (a) schematic
c.label("a", 1, 1, "Pairwise XOR circuits: primal vs parity-space three-body terms")
A = c.blank(2, 7, 110, 50)
# triangle of detectors
tri = {1: (12, 13), 2: (6.5, 24), 3: (17.5, 24)}
for (i, j) in [(1, 2), (1, 3), (2, 3)]:
    A.plot([tri[i][0], tri[j][0]], [tri[i][1], tri[j][1]], color=MUTED, lw=1.0, zorder=1)
for k, (x, y) in tri.items():
    A.add_patch(__import__("matplotlib.patches", fromlist=["Circle"]).Circle((x, y), 1.9, fc="white", ec=INK,
                                                                               lw=0.7, zorder=3))
    A.text(x, y, str(k), ha="center", va="center", fontsize=ANNOT_PT, fontweight="bold", zorder=4)
A.text(12, 4.0, "three detectors", ha="center", fontsize=ANNOT_PT, color=INK)
A.text(12, 7.3, "single + pairwise faults only", ha="center", fontsize=SMALL_PT, color=MUTED)
A.text(12, 35.5, "faults combine by XOR", ha="center", fontsize=SMALL_PT, color=MUTED, style="italic")
fs.arrow(A, 18, 13, 23, 9.5, color=MUTED)
fs.arrow(A, 18, 25.5, 21.5, 31.5, color=MUTED)

# primal cell table (log p) inset
ax1 = c.ax(2 + 31, 7 + 1.5, 26, 13)
ax1.bar(range(8), -np.log10(P0), color=C["other"], width=0.7)
ax1.set_xticks(range(8))
ax1.set_xticklabels(["".join(map(str, cc)) for cc in CELLS], fontsize=SMALL_PT - 0.4, rotation=90)
ax1.set_ylabel(r"$-\log_{10}p$", fontsize=SMALL_PT, labelpad=1)
ax1.tick_params(labelsize=SMALL_PT, length=1.5)
ax1.set_ylim(0, 4.5)
ax1.set_title("primal: 8 cell probabilities", fontsize=SMALL_PT, pad=1.5, color=INK)
A.text(63, 7.0, "three-way log-linear term", fontsize=SMALL_PT, color=MUTED)
A.text(63, 10.5, rf"$\theta_{{123}}$ = {fs.minus(f'{TH0:.2f}')}", fontsize=AX_LABEL_PT, color=C["other"],
       fontweight="bold")
A.text(63, 14.5, "≠ 0 with no three-body fault", fontsize=SMALL_PT, color=C["other"])

# dual parity inset
ax2 = c.ax(2 + 31, 7 + 27, 26, 13)
Cs = parity_C(P0)
ax2.bar(range(8), Cs, color=C["method"], width=0.7)
ax2.set_xticks(range(8))
ax2.set_xticklabels(SUB_LAB, fontsize=SMALL_PT - 0.4)
ax2.set_ylim(0.9, 1.0)
ax2.set_yticks([0.9, 0.95, 1.0])
ax2.set_ylabel("$C_S$", fontsize=SMALL_PT, labelpad=1)
ax2.tick_params(labelsize=SMALL_PT, length=1.5)
ax2.set_title(r"parity space: $C = H_8\,p$", fontsize=SMALL_PT, pad=1.5, color=INK)
A.text(63, 31.5, "parity-space three-body weight", fontsize=SMALL_PT, color=MUTED)
A.text(63, 35.5, r"$-8\,w_{123}=\log\dfrac{C_1C_2C_3C_{123}}{C_{12}C_{13}C_{23}}$", fontsize=AX_LABEL_PT,
       color=C["method"], va="top")
A.text(63, 43.5, r"$w_{123}$ = 0 exactly", fontsize=AX_LABEL_PT, color=C["method"], fontweight="bold")

# miscalibration curve
ax3 = c.ax(97, 7 + 4, 14, 30)
ax3.plot(FACT, np.abs(D_TH), color=C["other"], lw=1.1)
ax3.plot(FACT, np.abs(D_W), color=C["method"], lw=1.3)
ax3.set_xlim(1, 1.5)
ax3.set_ylim(-0.03, 0.85)
ax3.set_xticks([1, 1.5])
ax3.set_xlabel("pairwise rate\nmisspecified (×)", fontsize=SMALL_PT, labelpad=1)
ax3.set_ylabel("|shift in three-body term|", fontsize=SMALL_PT, labelpad=1)
ax3.tick_params(labelsize=SMALL_PT, length=1.5)
i135 = int(np.argmin(np.abs(FACT - 1.35)))
ax3.annotate("primal", (FACT[i135], abs(D_TH[i135])), xytext=(1.03, 0.70), fontsize=SMALL_PT,
             color=C["other"], arrowprops=dict(arrowstyle="-", color=C["other"], lw=0.4))
ax3.text(1.49, 0.05, "parity\nspace", fontsize=SMALL_PT, color=C["method"], ha="right")

# ---------------------------------------------------------------- (c) stratification lattice
c.label("c", 116, 1, "Collider-free distant-witness strata")
L = c.ax(116, 9, 38, 46)
tested = {n[0] for n in REF["nodes"]}
remote = set(REF["rem_stabs"])
for k, (x, y) in enumerate(XY7):
    if k in tested:
        fs.plaquette(L, x, y, fc=C["forb"], ec="white", lw=0.5, z=3)
    elif k in remote:
        fs.plaquette(L, x, y, fc=C["method_l"], ec="white", lw=0.5, z=2)
    else:
        fs.plaquette(L, x, y, fc="white", ec=C["faint"], lw=0.4, z=2, hatch="//////")
for n in REF["nodes"]:
    x, y = XY7[n[0]]
    L.text(x, y, f"t+{n[1]}" if n[1] else "t", ha="center", va="center", fontsize=SMALL_PT - 0.6, color="white",
           fontweight="bold", zorder=5)
fs.lattice_axes(L, XY7)
c.text(157, 10, "tested triple", fontsize=SMALL_PT, color=C["forb"], fontweight="bold")
c.text(157, 13, "(3 detectors)", fontsize=SMALL_PT, color=MUTED)
c.text(157, 19, f"{len(remote)} distant", fontsize=SMALL_PT, color=C["method"], fontweight="bold")
c.text(157, 22, "witnesses (≥4", fontsize=SMALL_PT, color=C["method"])
c.text(157, 25, "lattice steps)", fontsize=SMALL_PT, color=C["method"])
c.text(157, 31, "excluded halo", fontsize=SMALL_PT, color=MUTED, fontweight="bold")
c.text(157, 34, "(local bursts", fontsize=SMALL_PT, color=MUTED)
c.text(157, 37, "here are not", fontsize=SMALL_PT, color=MUTED)
c.text(157, 40, "quarantined)", fontsize=SMALL_PT, color=MUTED)
c.text(157, 46.5, f"strata = {CFG['n_time_blocks']} time", fontsize=SMALL_PT, color=INK)
c.text(157, 49.5, f"blocks × {CFG['n_act_bins']} fixed-", fontsize=SMALL_PT, color=INK)
c.text(157, 52.5, "width activity bins", fontsize=SMALL_PT, color=INK)

# ---------------------------------------------------------------- (b) exemplar curves
c.label("b", 1, 57, "Profile likelihood vs Wald parabola on five real Willow exemplars")
bw, gap, x0 = 28.6, 5.6, 9
for i, (key, name, sub, col) in enumerate(EXEMPLARS):
    e = EX["exemplars"][key]
    w = np.array(e["w0_grid"]) * 1e3
    lrt, wald = np.array(e["g2_profile_lrt"]), np.array(e["g2_wald_quadratic"])
    ax = c.ax(x0 + i * (bw + gap), 67, bw, 23)
    ax.plot(w, wald, color=MUTED, lw=0.8, ls="--", zorder=2)
    ax.plot(w, lrt, color=C["method"], lw=1.2, zorder=3)
    ax.plot([e["w_hat"] * 1e3] * 2, [0, 0.72 * 1.18 * max(lrt.max(), wald.max())], color=col, lw=0.6, ls=":", zorder=1)
    ax.set_xlim(w.min(), w.max())
    ymax = max(lrt.max(), wald.max())
    ax.set_ylim(0, ymax * 1.18)
    ax.tick_params(labelsize=TICK_PT - 0.4)
    if ymax > 2000:
        ax.yaxis.set_major_formatter(__import__("matplotlib.ticker", fromlist=["F"]).FuncFormatter(lambda v, _: f"{v/1000:g}k"))
    ax.set_xlabel(r"hypothesised $w_0$ (×10$^{-3}$)", fontsize=SMALL_PT, labelpad=1)
    if i == 0:
        ax.set_ylabel("test statistic G²", fontsize=AX_LABEL_PT)
    ax.set_title(name, fontsize=ANNOT_PT, color=col, fontweight="bold", pad=7.5)
    ax.text(0.5, 1.02, sub, transform=ax.transAxes, ha="center", va="bottom", fontsize=SMALL_PT, color=MUTED)
    j0 = int(np.argmin(np.abs(np.array(e["w0_grid"])))) if key == "distant_ctrl_null" else 0
    if key == "distant_ctrl_null":
        txt = f"G²(0) = {e['g2_at_w0_eq_0']:.2f}"
        ax.text(0.16, 0.93, txt, transform=ax.transAxes, fontsize=SMALL_PT, color=C["method"], va="top")
        ax.text(0.16, 0.80, "curves agree", transform=ax.transAxes, fontsize=SMALL_PT, color=MUTED, va="top")
    else:
        ax.text(0.97, 0.93, f"profile G²(0) = {lrt[0]:,.0f}", transform=ax.transAxes, ha="right", va="top",
                fontsize=SMALL_PT, color=C["method"], bbox=dict(fc="white", ec="none", pad=0.3))
        ax.text(0.97, 0.80, f"Wald G²(0) = {wald[0]:,.0f}", transform=ax.transAxes, ha="right", va="top",
                fontsize=SMALL_PT, color=MUTED, bbox=dict(fc="white", ec="none", pad=0.3))
    if i == 0:
        ax.text(e["w_hat"] * 1e3, ymax * 0.30, r" $\hat w$", color=col, fontsize=SMALL_PT, ha="left")
leg_h = [Line2D([], [], color=C["method"], lw=1.2), Line2D([], [], color=MUTED, lw=0.8, ls="--"),
         Line2D([], [], color=INK, lw=0.6, ls=":")]
c.fig.legend(leg_h, ["profile likelihood ratio (this work)", "Wald quadratic", r"estimate $\hat w$"],
             loc="upper right", bbox_to_anchor=(c.fx(179), c.fy(56.2)), ncol=3, frameon=False, fontsize=SMALL_PT,
             handlelength=1.8, columnspacing=1.2)

# ---------------------------------------------------------------- (d) QQ
c.label("d", 1, 98, "Null calibration under drift + bursts")
Q = c.ax(10, 106, 36, 40)
n = SY["n_triples"]
exp = -np.log10((np.arange(1, n + 1) - 0.5) / n)[::-1]
for key, lab, col, ls in QQ_ARMS:
    arm = SY["arms"][key]
    obs = -np.log10(np.clip(chi2.sf(np.sort(arm["g2_sorted"]), 1), 1e-300, 1))
    Q.plot(exp, obs, color=col, lw=1.2 if "canonical" in key else 0.9, ls=ls, zorder=3 if "canonical" in key else 2)
mx = 10.5
Q.plot([0, mx], [0, mx], color=C["faint"], lw=0.6, zorder=1)
bonf = -np.log10(0.05 / n)
Q.axhline(bonf, color=MUTED, lw=0.5, ls=(0, (2, 2)))
Q.text(0.1, bonf + 0.15, "Bonferroni", fontsize=SMALL_PT, color=MUTED, va="bottom")
Q.set_xlim(0, 3.6)
Q.set_ylim(0, mx)
Q.set_xlabel(r"expected $-\log_{10}p$ (χ²$_1$ null)")
Q.set_ylabel(r"observed $-\log_{10}p$")
ends = {"unstratified_dd": 9.6, "inwindow_collider": 8.4, "quantile_disjoint": 6.5, "canonical_fixed_width_distant_lrt": 2.6}
for key, lab, col, ls in QQ_ARMS:
    h = SY["arms"][key]["n_bonf_hits"]
    Q.text(3.65, ends[key], f"{lab}\n{h}/{n:,} false +", fontsize=SMALL_PT, color=col, va="center", ha="left",
           fontweight="bold" if "canonical" in key else "normal", clip_on=False)

# ---------------------------------------------------------------- (e) FWER dumbbell
c.label("e", 70, 98, "Family-wise error rate across synthetic stress tests")
E = c.ax(120, 106, 28, 44)
ny = len(FWER_ROWS)
for i, (lab, sub, bases, ours) in enumerate(FWER_ROWS):
    y = ny - 1 - i
    xs = [b[1] for b in bases] + [ours]
    E.plot([min(xs), max(xs)], [y, y], color=C["faint"], lw=0.8, zorder=1)
    for k, (bn, bv, bc) in enumerate(bases):
        E.plot(bv, y + (k - (len(bases) - 1) / 2) * 0.16, "o", ms=3.2, mfc=bc, mec="white", mew=0.3, zorder=3)
    E.plot(ours, y, "o", ms=4.0, mfc=C["method"], mec="white", mew=0.4, zorder=4)
    yt = 106 + (ny - 0.4 - y) / (ny + 0.2) * 44
    c.text(71, yt - 2.3, lab, fontsize=SMALL_PT + 0.2, color=INK)
    c.text(71, yt + 0.3, ", ".join(b[0] for b in bases), fontsize=SMALL_PT - 0.5,
           color=MUTED)
    c.text(117.5, yt - 0.9, f"{ours:.2f}", fontsize=SMALL_PT - 0.3, color=C["method"], ha="right")
E.axvline(0.05, color=MUTED, lw=0.5, ls=(0, (2, 2)), zorder=0)
E.set_ylim(-0.6, ny - 0.4)
E.set_yticks([])
E.spines["left"].set_visible(False)
E.set_xlim(-0.04, 1.05)
E.set_xticks([0, 0.5, 1])
E.set_xlabel("family-wise error rate")

# ---------------------------------------------------------------- (f) power
c.label("f", 151, 98, "Power")
Pw = c.ax(152, 106, 22, 36)
npw = len(POWER_ROWS)
for i, (lab, bases, ours) in enumerate(POWER_ROWS):
    y = npw - 1 - i
    xs = [b[1] for b in bases] + [ours]
    Pw.plot([min(xs), max(xs)], [y, y], color=C["faint"], lw=0.8, zorder=1)
    for bn, bv, bc in bases:
        Pw.plot(bv, y, "o", ms=3.2, mfc=bc, mec="white", mew=0.3, zorder=3)
        arms = bc == C["arms"]
        Pw.text(bv + (0.02 if arms else 0), y - 0.22, f"{bv:.2f}", fontsize=SMALL_PT - 0.7, color="#1F78B4" if arms else MUTED,
                ha="left" if arms else ("right" if bv == 0.89 else "center"), va="top")
    Pw.plot(ours, y, "o", ms=4.0, mfc=C["method"], mec="white", mew=0.4, zorder=4, clip_on=False)
    Pw.text(ours + 0.07, y, f"{ours:.2f}", fontsize=SMALL_PT - 0.7, color=C["method"], ha="left", va="center")
    Pw.text(0.0, y + 0.30, lab, fontsize=SMALL_PT - 0.5, color=INK, va="bottom")
Pw.set_ylim(-0.6, npw - 0.2)
Pw.set_yticks([])
Pw.spines["left"].set_visible(False)
Pw.set_xlim(0, 1.0)
Pw.spines["bottom"].set_bounds(0, 1)
Pw.set_xticks([0, 0.5, 1])
Pw.set_xlabel("power")
c.text(152, 150.5, "Witness barrier: 100% of planted", fontsize=SMALL_PT - 0.3, color=C["method"])
c.text(152, 153.1, "three-body terms kept, 100% of", fontsize=SMALL_PT - 0.3, color=C["method"])
c.text(152, 155.7, "burst decoys rejected", fontsize=SMALL_PT - 0.3, color=C["method"])

# method key for e-f
kh = [Line2D([], [], ls="", marker="o", ms=4, mfc=C["method"], mec="white"),
      Line2D([], [], ls="", marker="o", ms=3.2, mfc=C["poolw"], mec="white"),
      Line2D([], [], ls="", marker="o", ms=3.2, mfc=C["finew"], mec="white"),
      Line2D([], [], ls="", marker="o", ms=3.2, mfc=C["arms"], mec="white"),
      Line2D([], [], ls="", marker="o", ms=3.2, mfc=C["other"], mec="white")]
c.fig.legend(kh, ["this work (stratified profile LRT)", "pooled delta-method Wald", "fine-stratified delta-method Wald",
                  "moment z-test (Arms et al. Alg. 4)", "other"], loc="upper right",
             bbox_to_anchor=(c.fx(179), c.fy(158.2)), ncol=5, frameon=False, fontsize=SMALL_PT, handletextpad=0.2,
             columnspacing=0.8)

# ---------------------------------------------------------------- (g) pairwise-only local null
LN = fd.up()["R5_local_null_and_bootstrap"]["pairwise_local_null"]
NULL_EST = [("strat_lrt", "stratified profile LRT (this work)", C["method"]), ("unstrat_lrt", "unstratified profile LRT", C["other"]),
            ("pooled_dmw", "pooled delta-method Wald", C["poolw"]), ("arms_alg4", "moment z-test (Arms et al. Alg. 4)", C["arms"]),
            ("strat_dmw", "fine-stratified delta-method Wald", C["finew"])]
NULL_FAM = [("A1_same_3r", "same check,\n3 rounds"), ("A2_same_gap", "same check,\ngap"), ("A3_nbr_3r", "neighbour,\n3 rounds"),
            ("B1_spatial_t0", "spatial,\none round"), ("B2_spatiotemp_t01", "spatial,\ncross-round"),
            ("C_distant_ctrl", "distant\ncontrols")]
assert sum(LN["by_family"][f]["strat_lrt"]["n"] for f, _ in NULL_FAM) == 6180
c.label("g", 1, 163, "Pairwise-only null on simulated Willow geometry: no three-body fault exists")
H = c.ax(43, 171, 33, 20)
for i, (k, lab, col) in enumerate(NULL_EST):
    y = len(NULL_EST) - 1 - i
    s = LN["overall_6180"][k]
    H.barh(y, s["bonf_hits"], height=0.62, color=col, lw=0)
    H.text(s["bonf_hits"] + 0.8, y, f"{s['bonf_hits']}", va="center", fontsize=SMALL_PT, color=INK)
    H.text(-0.8, y, lab, va="center", ha="right", fontsize=SMALL_PT, fontweight="bold" if i == 0 else "normal",
           color=C["method"] if i == 0 else INK)
H.set_yticks([])
H.set_xlim(0, 42)
H.set_xlabel("false positives among 6,180 tests", fontsize=AX_LABEL_PT)
W = c.ax(92, 168, 76, 20)
for k, lab, col in NULL_EST[::-1]:
    v = [LN["by_family"][f][k]["body_pct"] for f, _ in NULL_FAM]
    W.plot(range(6), v, "o-", color=col, ms=3.6 if k == "strat_lrt" else 2.8, lw=1.1 if k == "strat_lrt" else 0.6,
           mec="white", mew=0.3, zorder=4 if k == "strat_lrt" else 3)
W.axhline(5, color=MUTED, lw=0.5, ls=(0, (2, 2)), zorder=1)
W.text(5.35, 5.0, "5% ideal", fontsize=SMALL_PT - 0.2, color=MUTED, va="center", ha="left", clip_on=False)
W.set_xlim(-0.3, 5.3)
W.set_ylim(0, 17)
W.set_yticks([0, 5, 10, 15])
W.set_xticks(range(6))
W.set_xticklabels([f"{lab}\n({LN['by_family'][f]['strat_lrt']['n']:,})" for f, lab in NULL_FAM], fontsize=SMALL_PT)
W.set_ylabel("% above 95% point", fontsize=AX_LABEL_PT)

c.save("fig1_mechanism_calibration")
