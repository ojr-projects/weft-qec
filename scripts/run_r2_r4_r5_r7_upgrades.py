#!/usr/bin/env python3
"""
run_r2_r4_r5_r7_upgrades.py — Reproducible validation suite for domain-fit upgrades R2, R3, R4, R5, and R7.

Strictly read-only on all 21 SHA256-locked confirmatory files and permanently excludes all
logical-observable files (obs_flips*) and external 72Q surface-code archives.
Raw DEV and external caches are read strictly from /tmp/ outside the repository.

Outputs atomic JSON (allow_nan=False) to results/r2_r4_r5_r7_upgrades_results.json.
"""
from __future__ import annotations

import json
import os
import sys
import time
from collections import Counter
from itertools import combinations
from pathlib import Path
from typing import Any, Dict, List

os.environ.setdefault("OMP_NUM_THREADS", "3")
os.environ.setdefault("OPENBLAS_NUM_THREADS", "3")
os.environ.setdefault("MKL_NUM_THREADS", "3")

import numpy as np
from scipy.stats import chi2

REPO_ROOT = Path(__file__).resolve().parents[1]
SCRIPTS_DIR = REPO_ROOT / "scripts"
RESULTS_DIR = REPO_ROOT / "results"
OUT_PATH = RESULTS_DIR / "r2_r4_r5_r7_upgrades_results.json"

sys.path.insert(0, str(SCRIPTS_DIR))
if Path("/tmp/weft_r4_site").is_dir():
    sys.path.insert(0, "/tmp/weft_r4_site")

import stim  # noqa: E402
import weft_qec_core as wc  # noqa: E402
if Path("/tmp/weft_r4_site/_bitplane_popcnt.so").exists():
    wc._SO_PATH = Path("/tmp/weft_r4_site/_bitplane_popcnt.so")

import willow_io as wio  # noqa: E402
import v01_qec_oracle_gate as v01  # noqa: E402
import v02_willow_dev_probe as v02  # noqa: E402
import run_external_ood_transfer as ext_mod  # noqa: E402

DEV_CACHE = Path("/tmp/weft_r4_willow_dev")
EXT_CACHE = Path("/tmp/weft_qec_ext_ood_cache")


def atomic_write_json(path: Path, payload: Any) -> None:
    tmp = path.with_suffix(".json.tmp")
    txt = json.dumps(payload, indent=2, allow_nan=False)
    tmp.write_text(txt, encoding="utf-8")
    os.replace(tmp, path)


def w_to_p(w: np.ndarray | float) -> np.ndarray | float:
    arr = np.asarray(w, dtype=np.float64)
    out = 0.5 * (1.0 - np.exp(-2.0 * arr))
    return float(out) if np.ndim(w) == 0 else out


def arms_alg4_1sample_batch(tabs_unstrat_8: np.ndarray) -> Dict[str, np.ndarray]:
    """
    Exact Arms et al. (arXiv:2512.10814v2, Alg. 3/4, Eqs. 40-41, 46):
      mu_B = (1 + c_B) / (N + 2), omega_B = -ln(1 - 2*mu_B)
      psi_S = 0.25 * (w_1 + w_2 + w_3 + w_123 - w_12 - w_13 - w_23) = 2 * w_123
      mu_S = (1 + n_111) / (N + 2), sigma_S = sqrt(mu_S * (1 - mu_S) / N)
      Z_Arms = psi_S / (2 * sigma_S), g2_eq = Z_Arms^2
    """
    t = np.asarray(tabs_unstrat_8, dtype=np.float64)
    if t.ndim == 3:
        t = t[:, 0, :]
    N = np.sum(t, axis=-1)
    a_idx = np.arange(8)
    b_idx = np.arange(1, 8)
    pop_odd = np.array([[bin(int(a & b)).count("1") % 2 for b in b_idx] for a in a_idx], dtype=np.float64)
    c_B = t @ pop_odd
    mu_B = (1.0 + c_B) / (N[:, None] + 2.0)
    omega_B = -np.log(np.maximum(1.0 - 2.0 * mu_B, 1e-12))
    signs = np.array([1.0, 1.0, -1.0, 1.0, -1.0, -1.0, 1.0], dtype=np.float64)
    psi_S = 0.25 * (omega_B @ signs)
    w_hat = 0.5 * psi_S
    p_hat = 0.5 * (1.0 - np.exp(-psi_S))

    n_111 = t[:, 7]
    mu_S = (1.0 + n_111) / (N + 2.0)
    sigma_S = np.sqrt(np.maximum(mu_S * (1.0 - mu_S) / np.maximum(N, 1.0), 1e-30))
    z_arms = psi_S / (2.0 * sigma_S)
    return {"z": z_arms, "g2": z_arms ** 2, "w_hat": w_hat, "p_hat": p_hat, "psi_S": psi_S, "sigma_S": sigma_S}


def takou_plugin_batch(tabs_unstrat_8: np.ndarray) -> np.ndarray:
    """Exact Takou et al. (arXiv:2606.11496v2, App. B Eq. 24) parity inclusion-exclusion plug-in."""
    t = np.asarray(tabs_unstrat_8, dtype=np.float64)
    if t.ndim == 3:
        t = t[:, 0, :]
    N = np.maximum(np.sum(t, axis=-1), 1.0)
    pop_odd = np.array([[bin(int(a & b)).count("1") % 2 for b in range(1, 8)] for a in range(8)], dtype=np.float64)
    c_B = t @ pop_odd
    m_B = 1.0 - 2.0 * c_B / N[:, None]
    num = m_B[:, 0] * m_B[:, 1] * m_B[:, 3] * m_B[:, 6]
    den = m_B[:, 2] * m_B[:, 4] * m_B[:, 5]
    ratio = np.where(np.abs(den) > 1e-15, num / den, 0.0)
    q = np.where(ratio > 0.0, ratio ** 0.25, 1.0)
    return np.clip(0.5 * (1.0 - q), 0.0, 1.0)


def summarize_g2(g2: np.ndarray, crit: float) -> Dict[str, Any]:
    arr = np.asarray(g2, dtype=np.float64)
    return {
        "n": int(arr.size),
        "mean_g2": round(float(np.mean(arr)), 4),
        "body_gt_38415_cnt": int(np.sum(arr > 3.841458820694124)),
        "body_pct": round(float(100.0 * np.mean(arr > 3.841458820694124)), 2),
        "bonf_hits": int(np.sum(arr > crit)),
        "max_g2": round(float(np.max(arr)), 3),
    }


def make_full_pauli_noisy_circuit(ideal_circ: stim.Circuit) -> stim.Circuit:
    """Annotate ideal Stim circuit with full circuit-level 1Q/2Q depolarising noise (SI1000-style channels)."""
    all_qubits = list(range(ideal_circ.num_qubits))
    flat = ideal_circ.flattened()
    noisy = stim.Circuit()
    tick_buf: List[stim.CircuitInstruction] = []

    def flush_tick(buf: List[stim.CircuitInstruction]) -> None:
        used = set()
        has_gate = False
        for inst in buf:
            nm = inst.name
            if nm in ("QUBIT_COORDS", "SHIFT_COORDS", "DETECTOR", "OBSERVABLE_INCLUDE", "CX"):
                noisy.append(inst)
                continue
            targs = [t.value for t in inst.targets_copy() if not t.is_combiner]
            if nm in ("M", "MR"):
                has_gate = True
                used.update(targs)
                noisy.append("DEPOLARIZE1", targs, 0.005)
                noisy.append(inst)
                if nm == "MR":
                    noisy.append("DEPOLARIZE1", targs, 0.002)
            elif nm == "R":
                has_gate = True
                used.update(targs)
                noisy.append(inst)
                noisy.append("DEPOLARIZE1", targs, 0.002)
            elif nm == "CZ":
                has_gate = True
                used.update(targs)
                noisy.append(inst)
                noisy.append("DEPOLARIZE2", targs, 0.005)
            elif nm in ("H", "X", "Y", "Z", "S", "SQRT_X", "SQRT_Y", "SQRT_Z"):
                has_gate = True
                used.update(targs)
                noisy.append(inst)
                noisy.append("DEPOLARIZE1", targs, 0.001)
            else:
                noisy.append(inst)
        if has_gate:
            idle = [q for q in all_qubits if q not in used]
            if idle:
                noisy.append("DEPOLARIZE1", idle, 0.0005)
        noisy.append("TICK")

    for inst in flat:
        if inst.name == "TICK":
            flush_tick(tick_buf)
            tick_buf = []
        else:
            tick_buf.append(inst)
    if tick_buf:
        flush_tick(tick_buf)
    return noisy


def dem_mechanisms_from_stim(stim_dem: stim.DetectorErrorModel):
    mechs = []
    for inst in stim_dem.flattened():
        if inst.type == "error":
            p = float(inst.args_copy()[0])
            parity: Dict[int, int] = {}
            for t in inst.targets_copy():
                if t.is_relative_detector_id():
                    parity[t.val] = parity.get(t.val, 0) ^ 1
            dets = tuple(sorted(k for k, v in parity.items() if v == 1))
            if p > 0 and dets:
                mechs.append((p, dets))
    return mechs


def compute_w_dem_for_motifs(mechanisms, det_map: np.ndarray, motifs, t_starts: List[int]):
    dset_to_mw: Dict[frozenset[int], List[tuple[int, int]]] = {}
    for midx, m in enumerate(motifs):
        for widx, t0 in enumerate(t_starts):
            d_set = frozenset(int(det_map[t0 + dt, s]) for s, dt in m["nodes"])
            dset_to_mw.setdefault(d_set, []).append((midx, widx))
    w_sum = np.zeros((len(motifs), len(t_starts)), dtype=np.float64)
    max_len = 0
    for p, dets in mechanisms:
        L = len(dets)
        if L > max_len:
            max_len = L
        if L < 3 or L > 12:
            continue
        w = -0.5 * np.log(1.0 - 2.0 * p)
        for tri in combinations(dets, 3):
            fs = frozenset(tri)
            if fs in dset_to_mw:
                for midx, widx in dset_to_mw[fs]:
                    w_sum[midx, widx] += w
    return w_sum, max_len


def inject_bursts_hw(Z_in: np.ndarray, frac: float, rng: np.random.Generator) -> np.ndarray:
    Z_b = Z_in.copy()
    if frac <= 0.0:
        return Z_b
    n_sh, Tb, ns = Z_b.shape
    n_burst = max(1, int(round(frac * n_sh)))
    decay = [0.45 * (0.92 ** k) for k in range(20)]
    for sh in rng.choice(n_sh, size=n_burst, replace=False):
        tb0 = int(rng.integers(0, Tb - len(decay) + 1))
        for k, pb in enumerate(decay):
            Z_b[sh, tb0 + k, :] ^= (rng.random(ns) < pb).astype(np.uint8)
    return Z_b


def win_gt_020_frac(Z_in: np.ndarray, t_starts: List[int]) -> float:
    cnt = 0
    tot = 0
    n_sh = Z_in.shape[0]
    for t0_w in t_starts:
        r = Z_in[:, t0_w : t0_w + 4, :].mean(axis=(1, 2))
        cnt += int(np.sum(r > 0.20))
        tot += n_sh
    return cnt / max(tot, 1)


def main() -> int:
    t_start = time.time()
    manifest = json.loads((RESULTS_DIR / "frozen_dev_manifest_v05.json").read_text())
    sidecar = json.loads((RESULTS_DIR / "vault_final_audit3_sidecar.json").read_text())
    ext_res = json.loads((RESULTS_DIR / "external_ood_transfer_results.json").read_text())
    CFG = manifest["canonical_config"]
    ACT_EDGES = np.array(CFG["act_edges"], dtype=np.float64)

    out: Dict[str, Any] = {
        "schema_version": "1.0",
        "generated_utc": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()),
        "description": "Domain-fit statistical upgrades R2, R3, R4, R5, and R7 without mutating locked confirmatory assets.",
    }

    # =========================================================================
    # SECTION R3: Physical probability effect sizes & 95% CIs
    # =========================================================================
    print("=== [R3] Extracting physical probabilities p=(1-exp(-2w))/2 ===", flush=True)
    run50x = wio.load_willow_dev_run("d7_at_q6_7", "X", "r50", prior="si1000", cache_dir=DEV_CACHE)
    bulk50x = v02.build_bulk_tensor(run50x)
    motifs_d7 = v02.enumerate_motifs(bulk50x["xy"], bulk50x["dists"])
    fams_d7 = np.array([mt["family"] for mt in motifs_d7])
    t_st50 = list(range(0, bulk50x["Z_hw_3d"].shape[1] - 3, 4))

    o3_runs = sidecar["order3_per_motif"]["d7_at_q6_7"]
    run_names_vf = list(o3_runs.keys())
    top10_idx = manifest["h4_frozen"]["class2_top10_indices"]
    hot_idx = manifest["h4_frozen"]["persistent_hotspot_stabs"]

    def extract_o3_effect_rows(indices: List[int]) -> List[Dict[str, Any]]:
        rows = []
        for mi in indices:
            p_vals, se_p_vals, g2_vals, w_vals = [], [], [], []
            for rn in run_names_vf:
                w = float(o3_runs[rn]["strat_1s_w0"]["w_hat"][mi])
                g2 = float(o3_runs[rn]["strat_1s_w0"]["g2"][mi])
                se_w = abs(w) / np.sqrt(max(g2, 1e-12)) if abs(w) > 0 else 0.0
                p = float(w_to_p(w))
                se_p = float(np.exp(-2.0 * w) * se_w)
                w_vals.append(w)
                p_vals.append(p)
                se_p_vals.append(se_p)
                g2_vals.append(g2)
            p_med = float(np.median(p_vals))
            se_med = float(np.median(se_p_vals))
            coords_dt = [([float(v) for v in bulk50x["xy"][s]], int(dt)) for s, dt in motifs_d7[mi]["nodes"]]
            rows.append({
                "motif_idx": int(mi),
                "family": motifs_d7[mi]["family"],
                "coords_dt": coords_dt,
                "p_dem": 0.0,
                "p_med": p_med,
                "p_med_ci95": [p_med - 1.95996 * se_med, p_med + 1.95996 * se_med],
                "p_min": float(np.min(p_vals)),
                "p_max": float(np.max(p_vals)),
                "se_p_med": se_med,
                "w_med": float(np.median(w_vals)),
                "g2_med": float(np.median(g2_vals)),
                "g2_min": float(np.min(g2_vals)),
                "g2_max": float(np.max(g2_vals)),
            })
        return rows

    d1_idx = manifest["h3_frozen"]["d1_quad_indices"]
    b2_q_idx = manifest["h3_frozen"]["b2_unique_quad_indices"]
    o4_runs = sidecar["order4_per_quad"]
    h3_p = {}
    for rn in ("X/r170", "Z/r170"):
        w_hw = np.array(o4_runs[rn]["strat_1s_w0"]["w_hat"], dtype=np.float64)
        w_si = np.array(o4_runs[rn]["w4_si_run"], dtype=np.float64)
        p_hw = w_to_p(w_hw)
        p_si = w_to_p(w_si)
        h3_p[rn] = {
            "d1_plaquettes_25": {
                "mean_p_hw": float(np.mean(p_hw[d1_idx])),
                "min_p_hw": float(np.min(p_hw[d1_idx])),
                "max_p_hw": float(np.max(p_hw[d1_idx])),
                "mean_p_si1000": float(np.mean(p_si[d1_idx])),
                "min_p_si1000": float(np.min(p_si[d1_idx])),
                "max_p_si1000": float(np.max(p_si[d1_idx])),
            },
            "b2_enclosing_quads_9": {
                "mean_p_hw": float(np.mean(p_hw[b2_q_idx])),
                "min_p_hw": float(np.min(p_hw[b2_q_idx])),
                "max_p_hw": float(np.max(p_hw[b2_q_idx])),
                "mean_p_si1000": float(np.mean(p_si[b2_q_idx])),
            },
        }

    syc_a1_w, syc_b1_w, syc_b1_dem = [], [], []
    for r in ext_res["cohort_a_sycamore_d5"]["runs"].values():
        syc_a1_w.extend([item["w_hat"] for item in r["A1_per_stabilizer"]])
        syc_b1_w.append(r["family_summary"]["B1_ClassI"]["mean_w_hw"])
        syc_b1_dem.append(r["family_summary"]["B1_ClassI"]["mean_w_dem"])
    w72_a1_w = []
    for r in ext_res["cohort_b_willow72_rep29"]["runs"].values():
        w72_a1_w.extend([item["w_hat"] for item in r["A1_per_stabilizer"]])
    syc_a1_p = w_to_p(syc_a1_w)
    w72_a1_p = w_to_p(w72_a1_w)

    out["R3_effect_sizes"] = {
        "top10_forbidden": extract_o3_effect_rows(top10_idx),
        "hotspots": extract_o3_effect_rows(hot_idx),
        "h3_r170_order4": h3_p,
        "external_cohorts": {
            "sycamore_a1_240": {
                "p_dem": 0.0,
                "p_med": float(np.median(syc_a1_p)),
                "p_iqr": [float(np.quantile(syc_a1_p, 0.25)), float(np.quantile(syc_a1_p, 0.75))],
                "p_range": [float(np.min(syc_a1_p)), float(np.max(syc_a1_p))],
            },
            "willow72_a1_112": {
                "p_dem": 0.0,
                "p_med": float(np.median(w72_a1_p)),
                "p_iqr": [float(np.quantile(w72_a1_p, 0.25)), float(np.quantile(w72_a1_p, 0.75))],
                "p_range": [float(np.min(w72_a1_p)), float(np.max(w72_a1_p))],
            },
            "sycamore_b1_classI": {
                "med_p_hw": float(np.median(w_to_p(syc_b1_w))),
                "med_p_dem": float(np.median(w_to_p(syc_b1_dem))),
            },
        },
    }

    # =========================================================================
    # SECTION R4: Undecomposed full-Pauli Stim DEM verification
    # =========================================================================
    print("=== [R4] Undecomposed Full-Pauli Stim DEM Support Recount ===", flush=True)
    covered_b2_idx = manifest["h3_frozen"]["covered_b2_df_indices"]
    r4_res = {}
    for basis in ("X", "Z"):
        run_dir = DEV_CACHE / "d7_at_q6_7" / basis / "r50"
        run_si = wio.load_willow_dev_run("d7_at_q6_7", basis, "r50", prior="si1000", cache_dir=DEV_CACHE)
        bulk = v02.build_bulk_tensor(run_si)
        motifs = v02.enumerate_motifs(bulk["xy"], bulk["dists"])
        t_st = list(range(0, bulk["Z_hw_3d"].shape[1] - 3, 4))
        det_map = bulk["det_map"]
        w_si, _ = compute_w_dem_for_motifs(run_si["mechanisms"], det_map, motifs, t_st)

        ideal_circ = stim.Circuit((run_dir / "circuit_ideal.stim").read_text())
        noisy_circ = make_full_pauli_noisy_circuit(ideal_circ)
        undecomp_dem = noisy_circ.detector_error_model(decompose_errors=False)
        undecomp_mechs = dem_mechanisms_from_stim(undecomp_dem)
        ord_counts = {str(k): int(v) for k, v in sorted(Counter(len(d) for _, d in undecomp_mechs).items())}
        w_un, max_l = compute_w_dem_for_motifs(undecomp_mechs, det_map, motifs, t_st)

        fams = np.array([mt["family"] for mt in motifs])
        fam_summary = {}
        for fam in ("A1_same_3r", "A2_same_gap", "A3_nbr_3r", "B1_spatial_t0", "B2_spatiotemp_t01", "C_distant_ctrl"):
            mk = (fams == fam)
            s1 = int(np.sum(np.max(w_si[mk], axis=1) > 1e-12))
            s2 = int(np.sum(np.max(w_un[mk], axis=1) > 1e-12))
            flipped = int(np.sum((np.max(w_si[mk], axis=1) <= 1e-12) & (np.max(w_un[mk], axis=1) > 1e-12)))
            fam_summary[fam] = {"n": int(np.sum(mk)), "si1000_supported": s1, "undecomp_supported": s2, "newly_supported": flipped}

        r4_res[f"d7_{basis}_r50"] = {
            "undecomp_order_counts": ord_counts,
            "max_mechanism_detectors": int(max_l),
            "total_motifs": len(motifs),
            "si1000_supported_total": int(np.sum(np.max(w_si, axis=1) > 1e-12)),
            "undecomp_supported_total": int(np.sum(np.max(w_un, axis=1) > 1e-12)),
            "family_breakdown": fam_summary,
            "top10_max_w_undecomp": float(np.max([np.max(w_un[i]) for i in top10_idx])),
            "covered_b2_still_zero": int(sum(1 for i in covered_b2_idx if np.max(w_un[i]) <= 1e-12)),
            "covered_b2_total": len(covered_b2_idx),
        }
        print(f"  {basis}/r50: SI1000={r4_res[f'd7_{basis}_r50']['si1000_supported_total']}, Undecomp={r4_res[f'd7_{basis}_r50']['undecomp_supported_total']}, top10_max={r4_res[f'd7_{basis}_r50']['top10_max_w_undecomp']:.1e}", flush=True)
    out["R4_undecomposed_dem_check"] = r4_res

    # =========================================================================
    # SECTION R2: Field Baselines (Arms Alg 4 & Takou Eq 24 vs WEFT-QEC)
    # =========================================================================
    print("=== [R2] Running Field Baselines (Gates 1-3, DEV, Sycamore, Willow 72Q) ===", flush=True)
    rng = np.random.default_rng(20260301)
    stencil = v01.build_surface_code_stencil()
    M_st = int(stencil["M"])
    T_st = (M_st * (M_st - 1) * (M_st - 2)) // 6
    crit_syn = float(chi2.isf(0.05 / T_st, 1))

    g1_lrt, g1_arms = [], []
    for _ in range(25):
        ZA, _, _ = v01.simulate_qec_xor_dem(rng, 150_000, stencil, p1=0.0135, p2_space=0.0135, p2_time=0.0162, p2_hook=0.0108)
        sA = wc.extract_all_stratified_tables(ZA)["tables"]
        g1_lrt.append(wc.xor2_g2_1sample_stratified_batch(sA, w_null=0.0, refine_top_k=CFG["refine_top_k_o3"], min_stratum_n=CFG["min_stratum_n"], boundary_eps=CFG["boundary_eps"])["g2"])
        g1_arms.append(arms_alg4_1sample_batch(np.sum(sA, axis=1))["g2"])

    drift = np.array([0.65, 0.85, 1.15, 1.45])
    g2_lrt, g2_arms = [], []
    for _ in range(25):
        ZA, ZremA, tA = v01.simulate_qec_xor_dem(rng, 150_000, stencil, p1=0.009, p2_space=0.007, p2_time=0.008, p2_hook=0.005, n_blocks=4, drift_scales=drift, burst_prob=0.003, burst_flip=0.40)
        stA, S_fw = wc.compute_fixed_activity_strata(ZremA, tA)
        sA = wc.extract_all_stratified_tables(ZA, strata=stA, n_strata=S_fw)["tables"]
        g2_lrt.append(wc.xor2_g2_1sample_stratified_batch(sA, w_null=0.0, refine_top_k=CFG["refine_top_k_o3"], min_stratum_n=CFG["min_stratum_n"], boundary_eps=CFG["boundary_eps"])["g2"])
        g2_arms.append(arms_alg4_1sample_batch(np.sum(sA, axis=1))["g2"])

    g3_lrt_n, g3_arms_n = [], []
    for _ in range(50):
        ZA, _, _ = v01.simulate_qec_xor_dem(rng, 100_000, stencil, p1=0.0025, p2_space=0.0005, p2_time=0.0006, p2_hook=0.0003)
        sA = wc.extract_all_stratified_tables(ZA)["tables"]
        g3_lrt_n.append(wc.xor2_g2_1sample_stratified_batch(sA, w_null=0.0, refine_top_k=CFG["refine_top_k_o3"], min_stratum_n=CFG["min_stratum_n"], boundary_eps=CFG["boundary_eps"])["g2"])
        g3_arms_n.append(arms_alg4_1sample_batch(np.sum(sA, axis=1))["g2"])
    p_lrt = p_arms = 0
    for _ in range(100):
        ZA, _, _ = v01.simulate_qec_xor_dem(rng, 100_000, stencil, p1=0.002, p2_space=0.001, p2_time=0.001, p2_hook=0.0005, planted_3body=((0, 1, 2), 2.5e-4))
        bA = (ZA[:, 0].astype(np.int32) << 2) | (ZA[:, 1].astype(np.int32) << 1) | ZA[:, 2].astype(np.int32)
        tA = np.bincount(bA, minlength=8)[None, None, :]
        p_lrt += int(wc.xor2_g2_1sample_stratified_batch(tA, w_null=0.0, refine_top_k=None, min_stratum_n=CFG["min_stratum_n"], boundary_eps=CFG["boundary_eps"])["g2"][0] > crit_syn)
        p_arms += int(arms_alg4_1sample_batch(tA)["g2"][0] > crit_syn)

    # Real DEV d7 controls + top-10 point-estimate concordance
    cm_d7 = (fams_d7 == "C_distant_ctrl")
    dev_ctrl_lrt, dev_ctrl_arms = [], []
    top10_concordance = []
    for bas, rnd in (("X", "r50"), ("Z", "r50"), ("X", "r70")):
        rh = wio.load_willow_dev_run("d7_at_q6_7", bas, rnd, prior="si1000", cache_dir=DEV_CACHE)
        bh = v02.build_bulk_tensor(rh)
        t_st = list(range(0, bh["Z_hw_3d"].shape[1] - 3, 4))
        t_st_h, t_un_h = v02.build_single_dataset_tables(bh["Z_hw_3d"], motifs_d7, t_st, act_edges=ACT_EDGES)
        rl = wc.xor2_g2_1sample_stratified_batch(t_st_h, w_null=0.0, refine_top_k=CFG["refine_top_k_o3"], min_stratum_n=CFG["min_stratum_n"], boundary_eps=CFG["boundary_eps"])
        ra = arms_alg4_1sample_batch(t_un_h)
        pt = takou_plugin_batch(t_un_h)
        dev_ctrl_lrt.append(rl["g2"][cm_d7])
        dev_ctrl_arms.append(ra["g2"][cm_d7])
        if bas == "X" and rnd == "r50":
            for rank_i, mi in enumerate(top10_idx, 1):
                top10_concordance.append({
                    "rank": rank_i,
                    "motif_idx": int(mi),
                    "p_lrt": float(w_to_p(rl["w_hat"][mi])),
                    "p_arms": float(ra["p_hat"][mi]),
                    "p_takou": float(pt[mi]),
                    "g2_lrt": float(rl["g2"][mi]),
                    "z2_arms": float(ra["g2"][mi]),
                })

    # External Cohorts (Sycamore d5 & Willow 72Q)
    syc_lrt, syc_arms = [], []
    for basis, rnd in ext_mod.COHORT_A_RUNS:
        rtag = f"surface_code_b{basis}_d5_r{rnd:02d}_center_5_5"
        props = ext_mod.parse_simple_yml((EXT_CACHE / "sycamore_d5" / rtag / "properties.yml").read_text())
        dem = ext_mod.parse_stim_dem_text((EXT_CACHE / "sycamore_d5" / rtag / "circuit_detector_error_model.dem").read_text())
        bulk = ext_mod.build_bulk_det_map(dem["coords"], int(dem["n_det"]))
        t_starts = list(range(2, len(bulk["bulk_ts"]) - 3, 4))
        motifs_s = v02.enumerate_motifs(bulk["xy"], bulk["dists"])
        cm_s = np.array([mt["family"] == "C_distant_ctrl" for mt in motifs_s])
        res_t = ext_mod.stream_b8_build_tables(
            EXT_CACHE / "sycamore_d5" / rtag / "detection_events.b8",
            det_map=bulk["det_map"], n_det=int(dem["n_det"]), n_shots=int(props["shots"]),
            motifs=motifs_s, t_starts=t_starts, chunk_shots=50_000, w1_t_start=None,
        )
        rl = wc.xor2_g2_1sample_stratified_batch(res_t["tabs"][cm_s], w_null=0.0, refine_top_k=None, min_stratum_n=CFG["min_stratum_n"], boundary_eps=CFG["boundary_eps"])
        ra = arms_alg4_1sample_batch(res_t["un"][cm_s])
        syc_lrt.append(rl["g2"])
        syc_arms.append(ra["g2"])

    w72_lrt_all, w72_arms_all, w72_lrt_w1, w72_arms_w1 = [], [], [], []
    for basis, sid in ext_mod.COHORT_B_RUNS:
        meta = json.loads((EXT_CACHE / "willow72_rep_d29" / basis / sid / "metadata.json").read_text())
        dem = ext_mod.parse_stim_dem_text((EXT_CACHE / "willow72_rep_d29" / basis / sid / "error_model.dem").read_text())
        bulk = ext_mod.build_bulk_det_map(dem["coords"], int(dem["n_det"]))
        t_starts = list(range(2, len(bulk["bulk_ts"]) - 3, 4))
        motifs_w = v02.enumerate_motifs(bulk["xy"], bulk["dists"])
        cm_w = np.array([mt["family"] == "C_distant_ctrl" for mt in motifs_w])
        res_t = ext_mod.stream_b8_build_tables(
            EXT_CACHE / "willow72_rep_d29" / basis / sid / "detection_events.b8",
            det_map=bulk["det_map"], n_det=int(dem["n_det"]), n_shots=int(meta["shots"]),
            motifs=motifs_w, t_starts=t_starts, chunk_shots=2000, w1_t_start=500,
        )
        rl_a = wc.xor2_g2_1sample_stratified_batch(res_t["tabs"][cm_w], w_null=0.0, refine_top_k=None, min_stratum_n=CFG["min_stratum_n"], boundary_eps=CFG["boundary_eps"])
        ra_a = arms_alg4_1sample_batch(res_t["un"][cm_w])
        w72_lrt_all.append(rl_a["g2"])
        w72_arms_all.append(ra_a["g2"])

        tabs_w1, un_w1 = v02.build_single_dataset_tables(res_t["Z_w1_3d"], motifs_w, [0], n_time_blocks=4, act_edges=ACT_EDGES)
        rl_1 = wc.xor2_g2_1sample_stratified_batch(tabs_w1[cm_w], w_null=0.0, refine_top_k=None, min_stratum_n=CFG["min_stratum_n"], boundary_eps=CFG["boundary_eps"])
        ra_1 = arms_alg4_1sample_batch(un_w1[cm_w])
        w72_lrt_w1.append(rl_1["g2"])
        w72_arms_w1.append(ra_1["g2"])

    out["R2_field_baseline"] = {
        "synthetic_gates": {
            "gate1_25reps": {
                "strat_lrt_fwer": float(np.mean([np.max(x) > crit_syn for x in g1_lrt])),
                "strat_lrt_mean": float(np.mean(g1_lrt)),
                "arms_alg4_fwer": float(np.mean([np.max(x) > crit_syn for x in g1_arms])),
                "arms_alg4_mean": float(np.mean(g1_arms)),
                "arms_alg4_body_pct": float(100.0 * np.mean(np.concatenate(g1_arms) > 3.841458820694124)),
            },
            "gate2_25reps": {
                "strat_lrt_fwer": float(np.mean([np.max(x) > crit_syn for x in g2_lrt])),
                "strat_lrt_mean": float(np.mean(g2_lrt)),
                "arms_alg4_fwer": float(np.mean([np.max(x) > crit_syn for x in g2_arms])),
                "arms_alg4_mean": float(np.mean(g2_arms)),
                "arms_alg4_body_pct": float(100.0 * np.mean(np.concatenate(g2_arms) > 3.841458820694124)),
            },
            "gate3_50null_100pwr": {
                "strat_lrt_fwer": float(np.mean([np.max(x) > crit_syn for x in g3_lrt_n])),
                "strat_lrt_mean": float(np.mean(g3_lrt_n)),
                "strat_lrt_power": p_lrt / 100.0,
                "arms_alg4_fwer": float(np.mean([np.max(x) > crit_syn for x in g3_arms_n])),
                "arms_alg4_mean": float(np.mean(g3_arms_n)),
                "arms_alg4_body_pct": float(100.0 * np.mean(np.concatenate(g3_arms_n) > 3.841458820694124)),
                "arms_alg4_power": p_arms / 100.0,
            },
        },
        "dev_d7_controls_600": {"strat_lrt": summarize_g2(np.concatenate(dev_ctrl_lrt), 16.850), "arms_alg4": summarize_g2(np.concatenate(dev_ctrl_arms), 16.850)},
        "dev_d7_x_r50_top10_concordance": top10_concordance,
        "sycamore_d5_controls_2000": {"strat_lrt": summarize_g2(np.concatenate(syc_lrt), 15.5793), "arms_alg4": summarize_g2(np.concatenate(syc_arms), 15.5793)},
        "willow72_all_win_controls_800": {"strat_lrt": summarize_g2(np.concatenate(w72_lrt_all), 15.9604), "arms_alg4": summarize_g2(np.concatenate(w72_arms_all), 15.9604)},
        "willow72_w1_c500_controls_800": {"strat_lrt": summarize_g2(np.concatenate(w72_lrt_w1), 15.9604), "arms_alg4": summarize_g2(np.concatenate(w72_arms_w1), 15.9604)},
    }

    # =========================================================================
    # SECTION R5: Pairwise-Only Local Null (5x50k) + Shot-Block Bootstrap VIF
    # =========================================================================
    print("=== [R5] Pairwise-Only Local Null (5 seeds x 1,236 motifs) & Shot-Block Bootstrap VIF ===", flush=True)
    pair_mechs = [(p, d) for p, d in run50x["mechanisms"] if len(d) <= 2]
    rng_r5 = np.random.default_rng(20261210)
    fam_list = ["A1_same_3r", "A2_same_gap", "A3_nbr_3r", "B1_spatial_t0", "B2_spatiotemp_t01", "C_distant_ctrl"]
    ests = ["strat_lrt", "unstrat_lrt", "pooled_dmw", "strat_dmw", "arms_alg4"]
    acc_r5 = {e: {f: [] for f in fam_list} for e in ests}

    for _ in range(5):
        Z_sim = wio.sample_dem_shots(pair_mechs, run50x["n_det"], 50_000, rng_r5)[:, bulk50x["det_map"]]
        t_st, t_un = v02.build_single_dataset_tables(Z_sim, motifs_d7, t_st50, act_edges=ACT_EDGES)
        r_st = wc.xor2_g2_1sample_stratified_batch(
            t_st, w_null=0.0, refine_top_k=CFG["refine_top_k_o3"],
            min_stratum_n=CFG["min_stratum_n"], boundary_eps=CFG["boundary_eps"],
            max_iter_h0=CFG["max_iter_h0"], max_iter_h1=CFG["max_iter_h1"],
        )
        g_un, _, _ = wc.xor2_g2_1sample_batch(t_un[:, 0, :])
        g_pd = wc.baseline_delta_method_wald_1sample(t_un, w_null=0.0, pseudocount=0.5, min_stratum_n=0)["g2"]
        g_sd = wc.baseline_delta_method_wald_1sample(t_st, w_null=0.0, pseudocount=0.5, min_stratum_n=CFG["min_stratum_n"])["g2"]
        g_ar = arms_alg4_1sample_batch(t_un)["g2"]
        for f in fam_list:
            mk = (fams_d7 == f)
            acc_r5["strat_lrt"][f].append(r_st["g2"][mk])
            acc_r5["unstrat_lrt"][f].append(g_un[mk])
            acc_r5["pooled_dmw"][f].append(g_pd[mk])
            acc_r5["strat_dmw"][f].append(g_sd[mk])
            acc_r5["arms_alg4"][f].append(g_ar[mk])

    local_null_summary: Dict[str, Any] = {"by_family": {}, "overall_6180": {}}
    for f in fam_list:
        local_null_summary["by_family"][f] = {e: summarize_g2(np.concatenate(acc_r5[e][f]), 16.850) for e in ests}
    for e in ests:
        all_e = np.concatenate([np.concatenate(acc_r5[e][f]) for f in fam_list])
        local_null_summary["overall_6180"][e] = summarize_g2(all_e, 16.850)
        print(f"  R5 overall {e:12s}: mean={local_null_summary['overall_6180'][e]['mean_g2']:.4f}, body={local_null_summary['overall_6180'][e]['body_pct']:.2f}%, bonf={local_null_summary['overall_6180'][e]['bonf_hits']}/6180", flush=True)

    # Shot-Block Bootstrap VIF on DEV d7 X/r50 (W=12) and X/r70 (W=17)
    a1_sample = list(hot_idx) + [i for i in range(0, 48, 5) if i not in hot_idx][:10]
    dset_map = {}
    for midx, mt in enumerate(motifs_d7):
        d_set = frozenset(int(bulk50x["det_map"][t_st50[0] + dt, s]) for s, dt in mt["nodes"])
        dset_map.setdefault(d_set, []).append(midx)
    w_si_t0 = np.zeros(len(motifs_d7))
    for p, d in run50x["mechanisms"]:
        if 3 <= len(d) <= 12:
            w = -0.5 * np.log(1.0 - 2.0 * p)
            for tri in combinations(d, 3):
                fs = frozenset(tri)
                if fs in dset_map:
                    for midx in dset_map[fs]:
                        w_si_t0[midx] += w
    supp_b_idx = [int(i) for i in np.where((np.isin(fams_d7, ["B1_spatial_t0", "B2_spatiotemp_t01"])) & (w_si_t0 > 1e-9))[0][:20]]
    ctrl_idx = [int(i) for i in np.where(fams_d7 == "C_distant_ctrl")[0][:50]]
    panel_idx = list(top10_idx) + supp_b_idx + a1_sample + ctrl_idx
    panel_groups = (
        ["top10_forb"] * len(top10_idx)
        + ["supp_b1_b2"] * len(supp_b_idx)
        + ["a1_temporal"] * len(a1_sample)
        + ["c_ctrl"] * len(ctrl_idx)
    )
    grp_arr = np.array(panel_groups)
    vif_results = {}
    B_boot = 200
    for rnd in ("r50", "r70"):
        rhw = wio.load_willow_dev_run("d7_at_q6_7", "X", rnd, prior="si1000", cache_dir=DEV_CACHE)
        bulk = v02.build_bulk_tensor(rhw)
        Z_3d = bulk["Z_hw_3d"]
        n_shots, Tb, _ = Z_3d.shape
        t_st = list(range(0, Tb - 3, 4))
        W = len(t_st)
        t_arr = np.array(t_st, dtype=np.int64)
        tb = ((np.arange(n_shots) * CFG["n_time_blocks"]) // n_shots)[:, None]
        n_p = len(panel_idx)
        st_arr = np.zeros((n_p, n_shots, W), dtype=np.int32)
        b3_arr = np.zeros((n_p, n_shots, W), dtype=np.int32)
        for k, mi in enumerate(panel_idx):
            mt = motifs_d7[mi]
            rem = np.asarray(mt["rem_stabs"], dtype=np.int64)
            denom = float(4 * rem.size)
            w_sum = np.zeros((n_shots, W), dtype=np.int32)
            for dt in range(4):
                w_sum += Z_3d[:, t_arr + dt, :][:, :, rem].sum(axis=2, dtype=np.int32)
            st_arr[k] = tb * CFG["n_act_bins"] + np.searchsorted(ACT_EDGES, w_sum / denom, side="right").astype(np.int32)
            (si, dti), (sj, dtj), (sk, dtk) = mt["nodes"]
            b3_arr[k] = (
                (Z_3d[:, t_arr + dti, si].astype(np.int32) << 2)
                | (Z_3d[:, t_arr + dtj, sj].astype(np.int32) << 1)
                | Z_3d[:, t_arr + dtk, sk].astype(np.int32)
            )
        S_max = CFG["s_max"]
        tabs_full = np.zeros((n_p, S_max, 8), dtype=np.float64)
        for k in range(n_p):
            tabs_full[k] = np.bincount((st_arr[k] * 8 + b3_arr[k]).ravel(), minlength=S_max * 8).reshape(S_max, 8)
        res_full = wc.xor2_g2_1sample_stratified_batch(
            tabs_full, w_null=0.0, refine_top_k=n_p,
            min_stratum_n=CFG["min_stratum_n"], boundary_eps=CFG["boundary_eps"],
            max_iter_h0=CFG["max_iter_h0"], max_iter_h1=CFG["max_iter_h1"],
        )
        g2_f = np.maximum(res_full["g2"], 1e-12)
        w_f = res_full["w_hat"]
        var_naive_lrt = np.where(np.abs(w_f) > 1e-10, (w_f ** 2) / g2_f, np.nan)
        w_boots = np.zeros((B_boot, n_p), dtype=np.float64)
        rng_b = np.random.default_rng(777 + W)
        for b in range(B_boot):
            ih = rng_b.integers(0, n_shots, size=n_shots)
            tb_b = np.zeros((n_p, S_max, 8), dtype=np.float64)
            for k in range(n_p):
                tb_b[k] = np.bincount((st_arr[k, ih] * 8 + b3_arr[k, ih]).ravel(), minlength=S_max * 8).reshape(S_max, 8)
            rb = wc.xor2_g2_1sample_stratified_batch(
                tb_b, w_null=0.0, refine_top_k=n_p,
                min_stratum_n=CFG["min_stratum_n"], boundary_eps=CFG["boundary_eps"],
                max_iter_h0=CFG["max_iter_h0"], max_iter_h1=CFG["max_iter_h1"],
            )
            w_boots[b] = rb["w_hat"]
        var_boot = np.var(w_boots, axis=0, ddof=1)
        vif_lrt = var_boot / var_naive_lrt
        g2_adj = (w_f ** 2) / var_boot

        grp_stats = {}
        for gname in ("top10_forb", "supp_b1_b2", "a1_temporal", "c_ctrl"):
            mk = (grp_arr == gname)
            v_ok = vif_lrt[mk][np.isfinite(vif_lrt[mk])]
            grp_stats[gname] = {
                "n": int(np.sum(mk)),
                "median_vif": round(float(np.median(v_ok)), 3),
                "iqr_vif": [round(float(np.quantile(v_ok, 0.25)), 3), round(float(np.quantile(v_ok, 0.75)), 3)],
                "max_vif": round(float(np.max(v_ok)), 3),
            }
        top10_vifs = []
        for idx_l in np.where(grp_arr == "top10_forb")[0]:
            top10_vifs.append({
                "motif_idx": int(panel_idx[idx_l]),
                "w_hat": float(w_f[idx_l]),
                "boot_sd": float(np.sqrt(var_boot[idx_l])),
                "g2_naive": round(float(g2_f[idx_l]), 2),
                "g2_boot_adj": round(float(g2_adj[idx_l]), 2),
                "vif": round(float(vif_lrt[idx_l]), 3),
            })
        vif_results[f"d7_X_{rnd}"] = {"windows": W, "B_boot": B_boot, "groups": grp_stats, "top10_motifs": top10_vifs}

    out["R5_local_null_and_bootstrap"] = {
        "pairwise_local_null": local_null_summary,
        "shot_block_bootstrap_vif": vif_results,
    }

    # =========================================================================
    # SECTION R7: Downward Burst-Fraction Sweep (DEV d7/X/r50)
    # =========================================================================
    print("=== [R7] Downward Burst-Fraction Sweep on DEV d7/X/r50 ===", flush=True)
    Z_clean = bulk50x["Z_hw_3d"]
    motifs_ctrl = [m for m in motifs_d7 if m["family"] == "C_distant_ctrl"]
    fracs = [0.0, 0.0001, 0.0005, 0.001, 0.002, 0.005, 0.01, 0.02]
    rng_r7 = np.random.default_rng(202612107)
    r7_rows = []
    for frac in fracs:
        acc_b = {k: [] for k in ests}
        sh2x_l, w020_l = [], []
        reps = 1 if frac == 0.0 else 3
        for _ in range(reps):
            Zb = inject_bursts_hw(Z_clean, frac, rng_r7)
            sr = Zb.mean(axis=(1, 2))
            sh2x_l.append(float(np.mean(sr > 2.0 * float(np.median(sr)))))
            w020_l.append(win_gt_020_frac(Zb, t_st50))
            t_st, t_un = v02.build_single_dataset_tables(Zb, motifs_ctrl, t_st50, act_edges=ACT_EDGES)
            acc_b["strat_lrt"].append(wc.xor2_g2_1sample_stratified_batch(t_st, w_null=0.0, refine_top_k=CFG["refine_top_k_o3"], min_stratum_n=CFG["min_stratum_n"], boundary_eps=CFG["boundary_eps"])["g2"])
            acc_b["unstrat_lrt"].append(wc.xor2_g2_1sample_batch(t_un[:, 0, :])[0])
            acc_b["pooled_dmw"].append(wc.baseline_delta_method_wald_1sample(t_un, w_null=0.0, pseudocount=0.5, min_stratum_n=CFG["min_stratum_n"])["g2"])
            acc_b["strat_dmw"].append(wc.baseline_delta_method_wald_1sample(t_st, w_null=0.0, pseudocount=0.5, min_stratum_n=CFG["min_stratum_n"])["g2"])
            acc_b["arms_alg4"].append(arms_alg4_1sample_batch(t_un)["g2"])
        row = {
            "burst_shot_frac": frac,
            "obs_shot_gt_2x": round(float(np.mean(sh2x_l)), 6),
            "obs_win_gt_020": round(float(np.mean(w020_l)), 6),
        }
        for e in ests:
            row[e] = summarize_g2(np.concatenate(acc_b[e]), 16.850)
        r7_rows.append(row)
        print(f"  frac={frac*100:5.2f}% | win>0.20={row['obs_win_gt_020']*100:.4f}% | strat={row['strat_lrt']['mean_g2']:.3f} ({row['strat_lrt']['bonf_hits']}) | pooled_dmw={row['pooled_dmw']['mean_g2']:.3f} ({row['pooled_dmw']['bonf_hits']}) | arms={row['arms_alg4']['mean_g2']:.3f} ({row['arms_alg4']['bonf_hits']})", flush=True)

    out["R7_burst_fraction_sweep"] = r7_rows
    out["wall_seconds"] = round(time.time() - t_start, 2)
    atomic_write_json(OUT_PATH, out)
    print(f"\nDONE in {out['wall_seconds']:.1f}s -> {OUT_PATH}", flush=True)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
