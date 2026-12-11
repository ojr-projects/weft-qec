"""Read-only data access + literal assertions shared by the WEFT-QEC figure scripts (Mode C, M2).

Every number drawn in Figures 1-4 is read from committed JSONs in results/ (never typed by hand),
and the [T12-S18] literals are asserted here against those files so a figure cannot be built if a
figure input drifts from the audited values.

Inputs (all read-only; none are written):
  results/frozen_dev_manifest_v05.json          lattice coordinates, motif/quad families, frozen H3/H4 sets
  results/vault_final_audit3_results.json       final-test summaries (20 runs, r170-r250)
  results/vault_final_audit3_sidecar.json       final-test per-motif / per-quad G2 and w_hat arrays
  results/val_dev_audit2_results.json           validation-holdout summaries (16 runs, r90-r150)
  results/val_dev_audit2_sidecar.json           validation-holdout per-motif arrays
  results/manuscript_plot_cache_raw_diagnostics.json  44-run marginal rates, shot activity, exemplar curves
  results/v05_canonical_gates.json, results/v01_qec_oracle_gate.json  synthetic gates
  results/v05_willow_dev_unified.json           development-set tomography + burst-injection stress test
  results/external_ood_transfer_results.json    post-AUDIT 3 zero-tuning external transfer (ED Fig. 2 only;
                                                Sycamore d=5, 10 runs; Willow 72Q d=29 repetition, 4 runs)
"""
from __future__ import annotations

from functools import lru_cache

import numpy as np
from scipy.stats import chi2

from figstyle import load

Q95 = float(chi2.isf(0.05, 1))            # 3.8415: the ">3.84" body threshold used by the runners
CRIT48 = float(chi2.isf(0.05 / 48, 1))    # [T12-S18](b): 10.752
assert round(CRIT48, 3) == 10.752, CRIT48

D7, D5 = "d7_at_q6_7", "d5_at_q4_7"
TEST_ROUNDS = ["r170", "r190", "r210", "r230", "r250"]
VAL_ROUNDS = ["r90", "r110", "r130", "r150"]
DEV_ROUNDS = ["r50", "r70"]


@lru_cache(None)
def man():
    return load("results/frozen_dev_manifest_v05.json")


@lru_cache(None)
def vf():
    return load("results/vault_final_audit3_results.json")


@lru_cache(None)
def vfs():
    return load("results/vault_final_audit3_sidecar.json")


@lru_cache(None)
def ood():
    return load("results/external_ood_transfer_results.json")


@lru_cache(None)
def up():
    """Field-baseline, effect-size, local-null, bootstrap and burst-sweep results (2026-12-11)."""
    return load("results/r2_r4_r5_r7_upgrades_results.json")


@lru_cache(None)
def dec():
    """Out-of-sample logical decoding results (2026-12-11)."""
    return load("results/r6_decoding_validation_results.json")


SYC, R72 = "cohort_a_sycamore_d5", "cohort_b_willow72_rep29"
OOD_EST = ["strat_1s_w0", "unstrat_1s_w0", "pooled_dmw_w0", "strat_dmw_w0"]


def ood_runs(cohort):
    return ood()[cohort]["runs"]


def ood_ctrl_g2(cohort, method, single_window=False):
    """All distant-control G2 values of one estimator, pooled over runs (200 per run)."""
    key = "controls_200_w1_independent" if single_window else "controls_200"
    return np.concatenate([r[key][method]["g2_all"] for r in ood_runs(cohort).values()])


def ood_a1(cohort):
    """Per-stabilizer three-round persistence rows (w_hat, G2 against w = 0, per-stabilizer significance)."""
    return [s for r in ood_runs(cohort).values() for s in r["A1_per_stabilizer"]]


def assert_ood_literals():
    """ED Fig. 2 literals (FIGURE_SPEC §1, draft §2.5 / Table 3 / Table S7), recomputed from the raw arrays."""
    d = ood()
    assert d["prereg_path"] == "splits/EXTERNAL_OOD_PREREG.md"
    assert len(ood_runs(SYC)) == 10 and len(ood_runs(R72)) == 4
    want = {  # (summary block, method): (n, mean, n_gt_384, hits_bonf_all, max)
        (SYC, "pooled_controls_summary", "strat_1s_w0"): (2000, 1.0338, 102, 0, 15.17),
        (SYC, "pooled_controls_summary", "unstrat_1s_w0"): (2000, 1.043, 104, 0, 15.296),
        (SYC, "pooled_controls_summary", "pooled_dmw_w0"): (2000, 1.04, 101, 0, 14.492),
        (SYC, "pooled_controls_summary", "strat_dmw_w0"): (2000, 1.1675, 140, 0, 14.264),
        (R72, "pooled_controls_summary_w249", "strat_1s_w0"): (800, 1.0614, 44, 0, 11.383),
        (R72, "pooled_controls_summary_w249", "unstrat_1s_w0"): (800, 1.0599, 47, 0, 11.273),
        (R72, "pooled_controls_summary_w249", "pooled_dmw_w0"): (800, 1.059, 44, 0, 11.557),
        (R72, "pooled_controls_summary_w249", "strat_dmw_w0"): (800, 1.1304, 50, 0, 13.855),
        (R72, "pooled_controls_summary_w1_independent", "strat_1s_w0"): (800, 1.1179, 61, 0, 11.78),
        (R72, "pooled_controls_summary_w1_independent", "unstrat_1s_w0"): (800, 1.0248, 47, 0, 11.207),
        (R72, "pooled_controls_summary_w1_independent", "pooled_dmw_w0"): (800, 1.0619, 41, 2, 22.559),
        (R72, "pooled_controls_summary_w1_independent", "strat_dmw_w0"): (800, 0.7416, 14, 0, 8.953),
    }
    for (coh, blk, m), (n, mean, nb, hits, mx) in want.items():
        s = d[coh][blk][m]
        assert (s["n_controls_total"], s["mean_g2"], s["n_gt_384"], s["total_hits_bonf_all"], s["max_g2"]) == \
            (n, mean, nb, hits, mx), (coh, blk, m, s)
        g = ood_ctrl_g2(coh, m, single_window="w1" in blk)
        assert len(g) == n and int((g > Q95).sum()) == nb and round(float(g.mean()), 4) == mean, (coh, blk, m)
        crit = next(iter(ood_runs(coh).values()))["crit_all"]
        assert int((g > crit).sum()) == hits, (coh, blk, m)
    assert d[R72]["pooled_controls_summary_w1_independent"]["pooled_dmw_w0"]["total_hits_bonf_200"] == 3
    assert d[R72]["pooled_controls_summary_w1_independent"]["pooled_dmw_w0"]["emp_q999"] == 18.911
    # three-round persistence: ~10x amplitude drop, 100% positive on both processors
    a, b = ood_a1(SYC), ood_a1(R72)
    wa, wb = np.array([s["w_hat"] for s in a]), np.array([s["w_hat"] for s in b])
    assert len(a) == 240 and len(b) == 112 and (wa > 0).all() and (wb > 0).all()
    assert (round(float(np.median(wa)), 6), round(float(np.median(wb)), 6)) == (0.003894, 0.00036)
    assert [round(float(x), 6) for x in (wa.min(), wa.max(), wb.min(), wb.max())] == \
        [0.000392, 0.013086, 0.000162, 0.001181]
    nsig = [sum(s["sig_stab_bonf"] for s in r["A1_per_stabilizer"]) for r in ood_runs(SYC).values()]
    assert (min(nsig), max(nsig)) == (22, 24), nsig
    assert all(s["sig_stab_bonf"] for s in b)
    assert round(max(s["g2_w0"] for s in a), 2) == 830.19
    gb = [s["g2_w0"] for s in b]
    run_max = [max(s["g2_w0"] for s in r["A1_per_stabilizer"]) for r in ood_runs(R72).values()]
    # NB: 23,705.4-33,043.5 is the range of per-run MAXIMA; single stabilizers go down to 594.8 (all >> 9.7577)
    assert (round(min(run_max), 1), round(max(run_max), 1), round(min(gb), 1)) == (23705.4, 33043.5, 594.8)
    # local beyond-model signal vs distant controls on 72Q
    fam = lambda f: [r["family_summary"][f] for r in ood_runs(R72).values()]
    assert round(max(x["max_g2_w0"] for x in fam("A3_nbr_3r")), 1) == 35810.3
    assert 35810.3 / 11.383 > 3000
    assert [(min(x["hits_w0_all"] for x in fam(f)), max(x["hits_w0_all"] for x in fam(f))) for f in
            ("A2_same_gap", "A3_nbr_3r", "B1_ClassII", "B2_ClassII")] == [(28, 28), (65, 68), (73, 75), (70, 78)]
    assert round(max(x["max_g2_w0"] for x in fam("B1_ClassII")), 1) == 32230.7
    assert round(max(x["max_g2_w0"] for x in fam("B2_ClassII")), 1) == 565.5
    # Sycamore: circuit-supported spatial weights vs the 2023 circuit model; forbidden cross-round
    fs_ = lambda f: [r["family_summary"][f] for r in ood_runs(SYC).values()]
    b1 = fs_("B1_ClassI")
    assert (min(x["hits_wDEM_all"] for x in b1), max(x["hits_wDEM_all"] for x in b1)) == (32, 42)
    assert round(max(x["max_g2_wDEM"] for x in b1), 2) == 542.44
    assert {x["mean_w_dem"] for x in b1} == {0.012898}
    assert round(max(x["max_g2_w0"] for x in fs_("B2_ClassII")), 2) == 421.19
    # burst sparsity caveat
    sh = {k: r["shot_anatomy"] for c in (SYC, R72) for k, r in ((c + k, r) for k, r in ood_runs(c).items())}
    assert max(v["frac_gt_2x_med"] for k, v in sh.items() if SYC in k) == 0.00082
    assert all(v["frac_gt_2x_med"] == 0 for k, v in sh.items() if R72 in k)
    wa_ = [r["window_anatomy"] for r in ood_runs(R72).values()]
    assert sorted(w["n_windows_gt_020"] for w in wa_) == [812, 1063, 1175, 1554]
    assert max(w["win_frac_gt_020"] for w in wa_) <= 0.00006 + 2e-6 and max(w["max_win_rate"] for w in wa_) == 0.348214
    meds = [round(v["med_rate"], 4) for k, v in sh.items()]
    assert (min(m for m, k in zip(meds, sh) if SYC in k), max(m for m, k in zip(meds, sh) if SYC in k)) == (0.1589, 0.1625)
    assert (min(m for m, k in zip(meds, sh) if R72 in k), max(m for m, k in zip(meds, sh) if R72 in k)) == (0.0468, 0.0512)
    return True


@lru_cache(None)
def vd():
    return load("results/val_dev_audit2_results.json")


@lru_cache(None)
def vds():
    return load("results/val_dev_audit2_sidecar.json")


@lru_cache(None)
def cache():
    return load("results/manuscript_plot_cache_raw_diagnostics.json")


@lru_cache(None)
def gates():
    return load("results/v05_canonical_gates.json")


@lru_cache(None)
def v01():
    return load("results/v01_qec_oracle_gate.json")


@lru_cache(None)
def uni():
    return load("results/v05_willow_dev_unified.json")


def spec(patch):
    return man()["d7_spec" if patch == D7 else "d5_spec"]


def xy(patch):
    return np.array(spec(patch)["xy"], float)


def stab_types(patch):
    return spec(patch)["stab_types"]


def motif_family(patch):
    return np.array([m["family"] for m in spec(patch)["motifs"]])


def motif_class(patch):
    return np.array([m["class_label"] for m in spec(patch)["motifs"]])


def quad_family():
    return np.array([q["family"] for q in man()["d7_quads"]])


def ctrl_g2(patch, method, sidecar=None):
    """All distant-control G2 values for one estimator over every run in a sidecar (default: final test)."""
    s = sidecar or vfs()
    c = motif_family(patch) == "C_distant_ctrl"
    runs = s["order3_per_motif"][patch]
    return np.concatenate([np.asarray(runs[r][method]["g2"])[c] for r in runs])


def ctrl_run_means(patch, method):
    c = motif_family(patch) == "C_distant_ctrl"
    runs = vfs()["order3_per_motif"][patch]
    return {r: float(np.asarray(runs[r][method]["g2"])[c].mean()) for r in runs}


def a1_motif_index(patch=D7):
    """Single-stabilizer three-round (same stabilizer, rounds t, t+1, t+2) motif index per stabilizer."""
    return {m["nodes"][0][0]: m["idx"] for m in spec(patch)["motifs"] if m["family"] == "A1_same_3r"}


def hotspot_g2(stabs=(0, 26, 13, 14)):
    """Per-run G2 of the three-round temporal motif for each hotspot stabilizer (final test, 10 d7 runs)."""
    idx = a1_motif_index()
    runs = vfs()["order3_per_motif"][D7]
    return {k: {r: float(runs[r]["strat_1s_w0"]["g2"][idx[k]]) for r in runs} for k in stabs}


# ----------------------------------------------------------------- [T12-S18] literal assertions
def assert_literals():
    h1 = vf()["preregistered_hypotheses"]["H1_null_calibration"]
    assert h1["d7_o3"]["avg_mean_g2_all"] == 0.9662 and h1["d5_o3"]["avg_mean_g2_all"] == 0.9715
    assert h1["d7_o3"]["total_bonf_hits"] == 0 and h1["d5_o3"]["total_bonf_hits"] == 0
    assert h1["d7_o3"]["n_burst_active_runs"] == 0 and h1["d5_o3"]["n_burst_active_runs"] == 0
    o4 = h1["d7_o4_inflation_bound"]
    assert (o4["avg_mean_g2"], o4["mean_n_windows"], o4["total_bonf_hits"]) == (1.1223, 51.0, 1)
    flags = vf()["preregistered_hypotheses"]["burst_regime_flags"]
    assert len(flags) == 20 and all(v["regime"] == "CLEAN_OR_MILD" and v["frac_gt_2x_med"] == 0.0
                                    for v in flags.values())
    # (b) d5 body fraction 86/2,000 = 4.30% (exact chi2_1 95% quantile, as in the runner's n_gt_384)
    g = ctrl_g2(D5, "strat_1s_w0")
    assert len(g) == 2000 and int((g > Q95).sum()) == 86, int((g > Q95).sum())
    g7 = ctrl_g2(D7, "strat_1s_w0")
    assert int((g7 > Q95).sum()) == 85
    # (c) baselines on the controls
    pw7, pw5 = ctrl_g2(D7, "pooled_dmw_w0"), ctrl_g2(D5, "pooled_dmw_w0")
    fw7, fw5 = ctrl_g2(D7, "strat_dmw_w0"), ctrl_g2(D5, "strat_dmw_w0")
    assert round(pw7.mean(), 4) == 0.9677 and round(pw5.mean(), 4) == 0.9697
    assert round(fw7.mean(), 4) == 1.3890 and round(fw5.mean(), 4) == 1.1917
    c7, c5 = vf()["results"]["d7_order3"]["crit_g2"], vf()["results"]["d5_order3"]["crit_g2"]
    assert (int((pw7 >= c7).sum()), int((pw5 >= c5).sum())) == (0, 0)
    assert (int((fw7 >= c7).sum()), int((fw5 >= c5).sum())) == (3, 2)
    assert (round(fw7.max(), 3), round(fw5.max(), 3)) == (24.567, 20.39)
    # (a) H2 on the final test: d7 B1 Class I within-geometry r
    cb = vf()["results"]["d7_order3"]["cross_basis"]
    assert [cb[r]["B1_ClassI"]["weft_within_geom_r"] for r in TEST_ROUNDS] == [0.9584, 0.7634, 0.7308, 0.5326, 0.4791]
    cbv = vd()["results"]["d7_order3"]["cross_basis"]
    fails_val = [r for r in VAL_ROUNDS if cbv[r]["B1_ClassI"]["weft_within_geom_r"] < 0.90]
    assert fails_val == ["r90", "r130", "r150"], fails_val
    assert vd()["preregistered_hypotheses"]["H2_cross_basis_residuals"]["passed"] is False
    # (d) H3 / H4 scope
    r43 = vf()["results"]["r43_unified"]
    assert r43["X_primary"]["n_d1_quads"] == 25 and r43["X_primary"]["n_b2_enclosing_quads"] == 9
    assert r43["distinct_data_qubits"] == 7
    hg = hotspot_g2()
    nsig = {k: int(sum(g > CRIT48 for g in v.values())) for k, v in hg.items()}
    assert nsig == {0: 10, 26: 9, 13: 6, 14: 8}, nsig
    assert round(hg[26]["Z/r170"], 2) == 9.95
    assert (round(min(hg[0].values()), 2), round(max(hg[0].values()), 2)) == (116.28, 413.43)
    hs = vf()["results"]["h4_class2_and_hotspots"]["persistent_hotspots"]
    assert [sum(r["A1_sig_48"] for r in hs[k]["runs"].values()) for k in ("0", "26", "13", "14")] == [10, 9, 6, 8]
    assert [sum(r["A4_sig_48"] for r in hs[k]["runs"].values()) for k in ("0", "26", "13", "14")] == [10, 6, 8, 6]
    t10 = man()["h4_frozen"]["class2_top10_indices"]
    runs = vfs()["order3_per_motif"][D7]
    assert round(min(min(np.asarray(runs[r]["strat_1s_w0"]["g2"])[t10]) for r in runs), 1) == 281.5
    rl =vf()["results"]["decoder_prior_characterization_vs_RL_DEM"]["top10_rl_rep"]
    assert all(rl[f"Z/{r}"]["n_same_sign"] == 4 for r in TEST_ROUNDS)
    assert_ood_literals()
    assert_upgrade_literals()
    assert_decoding_literals()
    return True


def assert_upgrade_literals():
    u = up()
    ln = u["R5_local_null_and_bootstrap"]["pairwise_local_null"]["overall_6180"]
    assert {k: (v["n"], v["bonf_hits"]) for k, v in ln.items()} == {
        "strat_lrt": (6180, 0), "unstrat_lrt": (6180, 0), "pooled_dmw": (6180, 8), "strat_dmw": (6180, 38),
        "arms_alg4": (6180, 12)}
    r2 = u["R2_field_baseline"]
    dv = r2["dev_d7_controls_600"]["arms_alg4"]
    assert (dv["n"], dv["bonf_hits"], dv["mean_g2"]) == (600, 1, 1.8085)
    assert [r2[k]["arms_alg4"]["bonf_hits"] for k in ("sycamore_d5_controls_2000", "willow72_all_win_controls_800",
                                                      "willow72_w1_c500_controls_800")] == [197, 2, 9]
    sw = u["R7_burst_fraction_sweep"]
    assert [r["burst_shot_frac"] for r in sw] == [0.0, 0.0001, 0.0005, 0.001, 0.002, 0.005, 0.01, 0.02]
    assert all(r["strat_lrt"]["bonf_hits"] == 0 for r in sw)
    assert [r["strat_lrt"]["n"] for r in sw] == [200] + [600] * 7  # NB: the un-injected level has 200 controls
    q = u["R3_effect_sizes"]["h3_r170_order4"]
    assert [round(q[f"{b}/r170"]["d1_plaquettes_25"]["mean_p_hw"], 5) for b in "XZ"] == [0.00527, 0.00505]
    assert [round(q[f"{b}/r170"]["b2_enclosing_quads_9"]["mean_p_hw"], 6) for b in "XZ"] == [0.000225, 0.00019]
    v = u["R5_local_null_and_bootstrap"]["shot_block_bootstrap_vif"]
    assert [round(v[k]["groups"]["top10_forb"]["median_vif"], 2) for k in ("d7_X_r50", "d7_X_r70")] == [1.45, 1.27]
    assert min(m["g2_boot_adj"] for k in v for m in v[k]["top10_motifs"]) > 16.85


def assert_decoding_literals():
    d = dec()
    a = d["overall_summary"]["arms"]
    assert len(a) == 9 and len(d["runs"]) == 10 and all(r["shots"] == 50000 for r in d["runs"].values())
    tot = {k: sum(r["arms"][k]["errors"] for r in d["runs"].values()) for k in a}
    assert (tot["base_si1000"], tot["base_rl"], tot["base_pij"], tot["pij_plus_weft_o4_a4"]) == \
        (153864, 149148, 147291, 146951)
    assert min(tot, key=tot.get) == "pij_plus_weft_o4_a4"
    p = a["pij_plus_weft_o4_a4"]["vs_base_pij"]
    assert p["net_delta_errors"] == -340 and abs(p["p_mcnemar"] - 1.85e-4) < 1e-6
    assert a["rl_plus_weft_o4_a4"]["vs_base_rl"]["net_delta_errors"] == -267


assert_literals()
