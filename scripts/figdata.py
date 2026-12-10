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
    return True


assert_literals()
