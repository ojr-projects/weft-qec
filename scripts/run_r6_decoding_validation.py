#!/usr/bin/env python3
"""
run_r6_decoding_validation.py — Pre-registered Post-Confirmatory Logical Decoding Validation (R6 Route A).

Protocol locked in splits/R6_DECODING_PREREG.md prior to downloading or reading any
VAULT_FINAL (r170-r250) obs_flips_actual.b8 bytes.
Strictly separate from the closed AUDIT 1-3 confirmatory ledger; leaves all 21 locked
confirmatory files byte-for-byte untouched and stores all raw downloads strictly
outside the repository under /tmp/weft_qec_r6_cache/.
"""
from __future__ import annotations

import argparse
from collections import defaultdict
from concurrent.futures import ProcessPoolExecutor
import gc
import json
import multiprocessing
import os
from pathlib import Path
import sys
import time
from typing import Any, Dict, List, Sequence, Tuple
import urllib.request
import zlib

os.environ.setdefault("OMP_NUM_THREADS", "1")
os.environ.setdefault("OPENBLAS_NUM_THREADS", "1")
os.environ.setdefault("MKL_NUM_THREADS", "1")

import numpy as np
from scipy.stats import binomtest

REPO_ROOT = Path(__file__).resolve().parents[1]
SCRIPTS_DIR = REPO_ROOT / "scripts"
RESULTS_DIR = REPO_ROOT / "results"
OUT_VAULT_FINAL = RESULTS_DIR / "r6_decoding_validation_results.json"

sys.path.insert(0, str(SCRIPTS_DIR))
if Path("/tmp/weft_r4_site").is_dir():
    sys.path.insert(0, "/tmp/weft_r4_site")

import stim  # noqa: E402
import pymatching  # noqa: E402
import weft_qec_core as wc  # noqa: E402
if Path("/tmp/weft_r4_site/_bitplane_popcnt.so").exists():
    wc._SO_PATH = Path("/tmp/weft_r4_site/_bitplane_popcnt.so")
import willow_io as wio  # noqa: E402
import v02_willow_dev_probe as v02  # noqa: E402
import v03_willow_hyperedge_tomography as v03  # noqa: E402

ZIP_URL = "https://zenodo.org/records/13273331/files/google_105Q_surface_code_d3_d5_d7.zip?download=1"
R6_CACHE_ROOT = Path("/tmp/weft_qec_r6_cache")

ARM_NAMES = [
    "base_si1000",
    "base_rl",
    "base_pij",
    "rl_plus_weft_o4_a4",
    "rl_plus_weft_o3_o4_a4",
    "pij_plus_weft_o4_a4",
    "pij_plus_weft_o3_o4_a4",
    "pij_plus_arms_o3_o4_a4",
    "pij_plus_loose_o3_o4_a4",
]


def atomic_write_json(path: Path, payload: Any) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    tmp = path.with_suffix(path.suffix + ".tmp")
    tmp.write_text(json.dumps(payload, indent=2, allow_nan=False), encoding="utf-8")
    os.replace(tmp, path)


def get_cd_index() -> Dict[str, List[int]]:
    idx_candidates = [
        Path("/tmp/weft_r4_willow_dev/_cd_index.json"),
        R6_CACHE_ROOT / "_cd_index.json",
    ]
    for p in idx_candidates:
        if p.exists() and p.stat().st_size > 1000:
            return json.loads(p.read_text(encoding="utf-8"))
    # Fallback: use willow_io central directory parser into R6_CACHE_ROOT
    R6_CACHE_ROOT.mkdir(parents=True, exist_ok=True)
    idx = wio.fetch_zip_cd_index(ZIP_URL, R6_CACHE_ROOT / "_cd_index.json")
    return idx


def fetch_member(idx: Dict[str, List[int]], member: str, dst: Path) -> Path:
    if dst.exists() and dst.stat().st_size > 0:
        return dst
    if member not in idx:
        raise KeyError(f"Member missing from _cd_index.json: {member}")
    comp_method, comp_size, uncomp_size, lfh_offset = idx[member]
    dst.parent.mkdir(parents=True, exist_ok=True)
    req_len = 30 + len(member.encode("utf-8")) + 512 + comp_size
    for attempt in range(4):
        try:
            req = urllib.request.Request(
                ZIP_URL,
                headers={"Range": f"bytes={lfh_offset}-{lfh_offset + req_len - 1}"},
            )
            with urllib.request.urlopen(req, timeout=120) as resp:
                buf = resp.read()
            if buf[:4] != b"PK\x03\x04":
                raise RuntimeError(f"Unexpected LFH signature {buf[:4]!r} for {member}")
            nlen = int.from_bytes(buf[26:28], "little")
            elen = int.from_bytes(buf[28:30], "little")
            start = 30 + nlen + elen
            raw = buf[start : start + comp_size]
            if len(raw) != comp_size:
                raise RuntimeError(f"Short read for {member}: {len(raw)} vs {comp_size}")
            out = zlib.decompress(raw, -15) if comp_method == 8 else raw
            if len(out) != uncomp_size:
                raise RuntimeError(f"Size mismatch for {member}: {len(out)} vs {uncomp_size}")
            tmp = dst.with_suffix(dst.suffix + ".tmp")
            tmp.write_bytes(out)
            os.replace(tmp, dst)
            return dst
        except Exception:
            if attempt == 3:
                raise
            time.sleep(2.0 * (attempt + 1))
    return dst


def parse_dem_full(dem: stim.DetectorErrorModel):
    mechs = {}
    graph_edges = {}
    det_to_mechs = defaultdict(set)
    mlist = []
    for inst in dem.flattened():
        if inst.type != "error":
            continue
        p = float(inst.args_copy()[0])
        t = inst.targets_copy()
        ds = frozenset(x.val for x in t if x.is_relative_detector_id())
        obs = tuple(sorted(x.val for x in t if x.is_logical_observable_id()))
        mechs[ds] = (p, obs)
        m_i = len(mlist)
        mlist.append((ds, p))
        if p > 0:
            for d in ds:
                det_to_mechs[d].add(m_i)
        cd, co, parts = [], [], []
        for x in t:
            if x.is_separator():
                if cd:
                    parts.append((frozenset(cd), tuple(sorted(co))))
                cd, co = [], []
            elif x.is_relative_detector_id():
                cd.append(x.val)
            elif x.is_logical_observable_id():
                co.append(x.val)
        if cd:
            parts.append((frozenset(cd), tuple(sorted(co))))
        if len(parts) == 1 and len(parts[0][0]) <= 2:
            graph_edges[parts[0][0]] = (p, parts[0][1])
        else:
            for dset, o in parts:
                if len(dset) <= 2 and dset not in graph_edges:
                    graph_edges[dset] = (0.0, o)
    return mechs, graph_edges, det_to_mechs, mlist


def find_decomp(det_set: frozenset[int], g_edges: Dict[frozenset[int], Tuple[float, Tuple[int, ...]]]):
    dl = sorted(det_set)
    out = []
    if len(dl) == 3:
        for i in range(3):
            e1 = frozenset([dl[i]])
            e2 = frozenset([dl[j] for j in range(3) if j != i])
            if e1 in g_edges and e2 in g_edges:
                obs = tuple(sorted(set(g_edges[e1][1]) ^ set(g_edges[e2][1])))
                out.append((e1, e2, obs))
    elif len(dl) == 4:
        for (a, b), (c, d) in [((0, 1), (2, 3)), ((0, 2), (1, 3)), ((0, 3), (1, 2))]:
            e1 = frozenset([dl[a], dl[b]])
            e2 = frozenset([dl[c], dl[d]])
            if e1 in g_edges and e2 in g_edges:
                obs = tuple(sorted(set(g_edges[e1][1]) ^ set(g_edges[e2][1])))
                out.append((e1, e2, obs))
    return out


def format_edge(e: frozenset[int], obs: Tuple[int, ...]) -> str:
    return " ".join([f"D{d}" for d in sorted(e)] + [f"L{o}" for o in obs])


def arms_alg4_order3_batch(tabs_unstrat_8: np.ndarray) -> Tuple[np.ndarray, np.ndarray]:
    t = np.asarray(tabs_unstrat_8, dtype=np.float64)
    if t.ndim == 3:
        t = t[:, 0, :]
    N = np.sum(t, axis=-1)
    pop_odd = np.array([[bin(int(a & b)).count("1") % 2 for b in range(1, 8)] for a in range(8)], dtype=np.float64)
    c_B = t @ pop_odd
    mu_B = (1.0 + c_B) / (N[:, None] + 2.0)
    omega_B = -np.log(np.maximum(1.0 - 2.0 * mu_B, 1e-12))
    signs = np.array([1.0, 1.0, -1.0, 1.0, -1.0, -1.0, 1.0], dtype=np.float64)
    psi_S = 0.25 * (omega_B @ signs)
    w_hat = 0.5 * psi_S
    mu_S = (1.0 + t[:, 7]) / (N + 2.0)
    sigma_S = np.sqrt(np.maximum(mu_S * (1.0 - mu_S) / np.maximum(N, 1.0), 1e-30))
    z = w_hat / sigma_S
    return z * z, w_hat


def arms_alg4_order4_batch(tabs_unstrat_16: np.ndarray) -> Tuple[np.ndarray, np.ndarray]:
    t = np.asarray(tabs_unstrat_16, dtype=np.float64)
    if t.ndim == 3:
        t = t[:, 0, :]
    N = np.sum(t, axis=-1)
    pop_odd = np.array([[bin(int(a & b)).count("1") % 2 for b in range(1, 16)] for a in range(16)], dtype=np.float64)
    c_B = t @ pop_odd
    mu_B = (1.0 + c_B) / (N[:, None] + 2.0)
    omega_B = -np.log(np.maximum(1.0 - 2.0 * mu_B, 1e-12))
    signs = np.array([-1.0 if (bin(b).count("1") % 2 == 0) else 1.0 for b in range(1, 16)], dtype=np.float64)
    w_hat = (omega_B @ signs) / 16.0
    mu_S = (1.0 + t[:, 15]) / (N + 2.0)
    sigma_S = np.sqrt(np.maximum(mu_S * (1.0 - mu_S) / np.maximum(N, 1.0), 1e-30))
    z = w_hat / sigma_S
    return z * z, w_hat


def relearn_dem_parity_pooled(
    base_dem: stim.DetectorErrorModel,
    Z_3d: np.ndarray,
    det_to_st: Dict[int, Tuple[int, int]],
    n_rounds: int,
) -> stim.DetectorErrorModel:
    """Unsupervised time-pooled parity inversion (4 -> 3 -> 2 -> 1) on bulk rounds 1..R-2."""
    mechs_by_t = defaultdict(list)
    inst_list = []
    for inst in base_dem.flattened():
        if inst.type != "error":
            inst_list.append(("other", str(inst)))
            continue
        p0 = float(inst.args_copy()[0])
        t = inst.targets_copy()
        ds = sorted(set(x.val for x in t if x.is_relative_detector_id()))
        if not ds or not all(d in det_to_st for d in ds):
            inst_list.append(("other", str(inst)))
            continue
        sts = [det_to_st[d] for d in ds]
        tmin = min(rt for _, rt in sts)
        tmax = max(rt for _, rt in sts)
        if tmin < 1 or tmax > n_rounds - 2:
            inst_list.append(("other", str(inst)))
            continue
        tmpl = tuple(sorted((s, rt - tmin) for s, rt in sts))
        t_str = " ".join(
            "^" if x.is_separator() else (f"D{x.val}" if x.is_relative_detector_id() else f"L{x.val}")
            for x in t
        )
        inst_list.append(("bulk", tmpl, p0, t_str))
        mechs_by_t[tmpl].append(p0)

    uniq_tmpls = list(mechs_by_t.keys())
    w_marg: Dict[Tuple[Tuple[int, int], ...], float] = {}
    for tmpl in uniq_tmpls:
        k = len(tmpl)
        max_dt = max(dt for _, dt in tmpl)
        cols = [Z_3d[:, 1 + dt : n_rounds - 1 - max_dt + dt, s].ravel() for s, dt in tmpl]
        w = 0.0
        for mask in range(1, 1 << k):
            pop = bin(mask).count("1")
            acc = None
            for bit in range(k):
                if (mask >> bit) & 1:
                    acc = cols[bit] if acc is None else (acc ^ cols[bit])
            c_m = 1.0 - 2.0 * float(np.mean(acc))
            if c_m <= 1e-9:
                w = 0.0
                break
            sign = 1.0 if (pop % 2 == 1) else -1.0
            w += sign * np.log(c_m)
        w_marg[tmpl] = -w / float(1 << k)

    by_k = defaultdict(list)
    for tmpl in uniq_tmpls:
        by_k[len(tmpl)].append(tmpl)
    w_pure = dict(w_marg)
    for k_hi in (4, 3, 2):
        for tmpl_hi in by_k[k_hi]:
            wh = max(w_pure[tmpl_hi], 0.0)
            if wh <= 0.0:
                continue
            nodes = list(tmpl_hi)
            for mask in range(1, (1 << k_hi) - 1):
                sub = [nodes[b] for b in range(k_hi) if (mask >> b) & 1]
                stmin = min(dt for _, dt in sub)
                sub_norm = tuple(sorted((s, dt - stmin) for s, dt in sub))
                if sub_norm in w_pure:
                    w_pure[sub_norm] -= wh

    out_lines = []
    for item in inst_list:
        if item[0] == "other":
            out_lines.append(item[1])
        else:
            _, tmpl, _, t_str = item
            wp = max(w_pure.get(tmpl, 0.0), 1e-6)
            p_new = min(0.45, max(1e-6, 0.5 * (1.0 - np.exp(-2.0 * wp))))
            out_lines.append(f"error({p_new:.8g}) {t_str}")
    return stim.DetectorErrorModel("\n".join(out_lines))


def augment_dem_decomposed(
    base_dem: stim.DetectorErrorModel,
    st_to_det: Dict[Tuple[int, int], int],
    n_rounds: int,
    templates: Sequence[Tuple[List[Tuple[int, int]], float]],
) -> Tuple[stim.DetectorErrorModel, int, int]:
    """Insert valid e1^e2 decomposed hyperedges across bulk rounds (equal p split per 2611.06605)."""
    m_base, g_base, _, _ = parse_dem_full(base_dem)
    new_lines: List[str] = []
    n_tmpls_used = 0
    for nodes, p_val in templates:
        if not (1e-7 < p_val < 0.45):
            continue
        used_this = False
        max_dt = max(dt for _, dt in nodes)
        for t in range(1, n_rounds - 1 - max_dt):
            if not all((s, t + dt) in st_to_det for s, dt in nodes):
                continue
            dset = frozenset(st_to_det[(s, t + dt)] for s, dt in nodes)
            if dset in m_base:
                continue
            dc = find_decomp(dset, g_base)
            if not dc or len(set(x[2] for x in dc)) != 1:
                continue
            p_split = p_val / float(len(dc))
            for e1, e2, _ in dc:
                new_lines.append(f"error({p_split:.8g}) {format_edge(e1, g_base[e1][1])} ^ {format_edge(e2, g_base[e2][1])}")
            used_this = True
        if used_this:
            n_tmpls_used += 1
    if not new_lines:
        return base_dem, 0, 0
    return stim.DetectorErrorModel(str(base_dem) + "\n" + "\n".join(new_lines)), len(new_lines), n_tmpls_used


# Global fork-shared arrays for decode worker
_SHARED_DETS = None


def _decode_worker(task):
    arm_name, fold_id, sl_start, sl_end, dem_str = task
    t0 = time.time()
    dem = stim.DetectorErrorModel(dem_str)
    m = pymatching.Matching.from_detector_error_model(dem, enable_correlations=True)
    pred = m.decode_batch(_SHARED_DETS[sl_start:sl_end], enable_correlations=True)[:, 0].astype(np.uint8)
    dt = time.time() - t0
    return arm_name, fold_id, pred, dt


def mcnemar_stats(pred_arm: np.ndarray, pred_ref: np.ndarray, obs_act: np.ndarray) -> Dict[str, Any]:
    err_a = pred_arm != obs_act
    err_r = pred_ref != obs_act
    fixed = int(np.sum((~err_a) & err_r))
    broken = int(np.sum(err_a & (~err_r)))
    n_disc = fixed + broken
    pval = float(binomtest(fixed, n_disc, 0.5).pvalue) if n_disc > 0 else 1.0
    return {"fixed": fixed, "broken": broken, "net_delta_errors": broken - fixed, "p_mcnemar": pval}


def fit_eps_per_round(rounds_arr: np.ndarray, lers: np.ndarray, n_shots_per_run: int) -> Dict[str, float]:
    """Weighted least squares on ln(1 - 2*P_L(r)) = a + b*r -> eps_L = (1 - exp(b))/2."""
    r = np.asarray(rounds_arr, dtype=np.float64)
    p = np.clip(np.asarray(lers, dtype=np.float64), 1e-6, 0.49)
    F = 1.0 - 2.0 * p
    y = np.log(F)
    var_y = (4.0 * p * (1.0 - p)) / (float(n_shots_per_run) * (F ** 2))
    w = 1.0 / np.maximum(var_y, 1e-12)
    X = np.column_stack([np.ones_like(r), r])
    XwX = (X.T * w) @ X
    Xwy = (X.T * w) @ y
    cov = np.linalg.inv(XwX)
    beta = cov @ Xwy
    b = float(beta[1])
    se_b = float(np.sqrt(cov[1, 1]))
    eps = 0.5 * (1.0 - float(np.exp(b)))
    se_eps = 0.5 * float(np.exp(b)) * se_b
    return {"eps_per_round": eps, "se_eps": se_eps}


def run_single_dataset(
    basis: str,
    rnd: str,
    idx: Dict[str, List[int]],
    cache_split_dir: Path,
    manifest: Dict[str, Any],
    workers: int,
) -> Tuple[Dict[str, Any], Dict[str, np.ndarray]]:
    global _SHARED_DETS
    t_run0 = time.time()
    r_num = int(rnd[1:])
    prefix = f"google_105Q_surface_code_d3_d5_d7/d7_at_q6_7/{basis}/{rnd}"
    rdir = cache_split_dir / f"d7_{basis}_{rnd}"

    # Check per-run crash checkpoint outside repo
    ckpt_dir = R6_CACHE_ROOT / "checkpoints"
    ckpt_dir.mkdir(parents=True, exist_ok=True)
    split_tag = cache_split_dir.name
    ckpt_json = ckpt_dir / f"{split_tag}_{basis}_{rnd}.json"
    ckpt_npz = ckpt_dir / f"{split_tag}_{basis}_{rnd}.npz"
    if ckpt_json.exists() and ckpt_npz.exists():
        run_res = json.loads(ckpt_json.read_text(encoding="utf-8"))
        npz_data = np.load(ckpt_npz)
        preds_bundle = {k: np.array(npz_data[k], dtype=np.uint8) for k in npz_data.files}
        print(f"  [{basis}/{rnd}] loaded checkpoint ({ckpt_json.name})", flush=True)
        return run_res, preds_bundle

    req_files = [
        "detection_events.b8",
        "obs_flips_actual.b8",
        "metadata.json",
        "decoding_results/correlated_matching_decoder_with_si1000_prior/error_model.dem",
        "decoding_results/correlated_matching_decoder_with_si1000_prior/obs_flips_predicted.b8",
        "decoding_results/correlated_matching_decoder_with_rl_optimized_prior/error_model.dem",
        "decoding_results/correlated_matching_decoder_with_rl_optimized_prior/obs_flips_predicted.b8",
    ]
    for f in req_files:
        dst = rdir / f
        # Check DEV cache for non-obs files to save bandwidth if present
        alt = Path(f"/tmp/weft_r4_willow_dev/d7_at_q6_7/{basis}/{rnd}/{f}")
        if alt.exists() and not dst.exists():
            dst.parent.mkdir(parents=True, exist_ok=True)
            dst.symlink_to(alt)
        else:
            fetch_member(idx, f"{prefix}/{f}", dst)

    dem_si = stim.DetectorErrorModel.from_file(str(rdir / "decoding_results/correlated_matching_decoder_with_si1000_prior/error_model.dem"))
    dem_rl = stim.DetectorErrorModel.from_file(str(rdir / "decoding_results/correlated_matching_decoder_with_rl_optimized_prior/error_model.dem"))
    obs_act = np.fromfile(rdir / "obs_flips_actual.b8", dtype=np.uint8) & 1
    obs_goog_si = np.fromfile(rdir / "decoding_results/correlated_matching_decoder_with_si1000_prior/obs_flips_predicted.b8", dtype=np.uint8) & 1
    obs_goog_rl = np.fromfile(rdir / "decoding_results/correlated_matching_decoder_with_rl_optimized_prior/obs_flips_predicted.b8", dtype=np.uint8) & 1

    n_shots = len(obs_act)
    n_dets = dem_si.num_detectors
    dets = np.unpackbits(
        np.fromfile(rdir / "detection_events.b8", dtype=np.uint8).reshape(n_shots, -1),
        bitorder="little",
        axis=1,
    )[:, :n_dets]

    CFG = manifest["canonical_config"]
    act_edges = np.array(CFG["act_edges"], dtype=np.float64)
    d7_xy = [tuple(p) for p in manifest["d7_spec"]["xy"]]
    xy_to_s = {xy: i for i, xy in enumerate(d7_xy)}
    motifs_o3 = manifest["d7_spec"]["motifs"]
    quads_o4 = manifest["d7_quads"]
    a4_quads = [
        {
            "family": "A4_same_4r",
            "nodes": [(s, 0), (s, 1), (s, 2), (s, 3)],
            "rem_stabs": [j for j, (jx, jy) in enumerate(d7_xy) if ((jx - d7_xy[s][0]) ** 2 + (jy - d7_xy[s][1]) ** 2) ** 0.5 >= 4.0],
        }
        for s in range(48)
    ]
    all_q4 = list(quads_o4) + a4_quads

    coords = dem_si.get_detector_coordinates()
    st_to_det = {(xy_to_s[(float(c[0]), float(c[1]))], int(round(c[2]))): d for d, c in coords.items() if (float(c[0]), float(c[1])) in xy_to_s}
    det_to_st = {d: st for st, d in st_to_det.items()}

    Z_3d = np.zeros((n_shots, r_num, 48), dtype=np.uint8)
    for (s, t), d in st_to_det.items():
        if 0 <= t < r_num:
            Z_3d[:, t, s] = dets[:, d]

    # Identify strictly circuit-forbidden (zero superset in SI1000) + composable indices once at t=10
    _, g_si, det_to_m_si, mlist_si = parse_dem_full(dem_si)

    def has_si_superset(dset: frozenset[int]) -> bool:
        sets = [det_to_m_si.get(d, set()) for d in dset]
        return bool(set.intersection(*sets)) if sets else False

    o3_cand_idx = []
    for i, m in enumerate(motifs_o3):
        if m["family"] == "C_distant_ctrl":
            continue
        d10 = frozenset(st_to_det[(s, 10 + dt)] for s, dt in m["nodes"])
        if has_si_superset(d10) or not find_decomp(d10, g_si):
            continue
        o3_cand_idx.append(i)

    o4_cand_idx = []
    for i, q in enumerate(all_q4):
        if q["family"] == "D4_distant_ctrl4":
            continue
        d10 = frozenset(st_to_det[(s, 10 + dt)] for s, dt in q["nodes"])
        if has_si_superset(d10) or not find_decomp(d10, g_si):
            continue
        o4_cand_idx.append(i)

    o3_cand_motifs = [motifs_o3[i] for i in o3_cand_idx]
    o4_cand_quads = [all_q4[i] for i in o4_cand_idx]
    t_starts = list(range(1, r_num - 4, 4))

    # Build 2-fold DEM tasks strictly from Z_3d (zero obs_act visibility!)
    half = n_shots // 2
    folds = [(0, 0, half, half, n_shots), (1, half, n_shots, 0, half)]  # (fid, tr0, tr1, te0, te1)
    tasks = [
        ("base_si1000", -1, 0, n_shots, str(dem_si)),
        ("base_rl", -1, 0, n_shots, str(dem_rl)),
    ]
    aug_counts = {a: {"edges_added": [], "tmpls_added": []} for a in ARM_NAMES}

    for fid, tr0, tr1, te0, te1 in folds:
        Z_tr = Z_3d[tr0:tr1]
        dem_pij = relearn_dem_parity_pooled(dem_si, Z_tr, det_to_st, r_num)

        tabs3, un3 = v02.build_single_dataset_tables(Z_tr, o3_cand_motifs, t_starts, n_time_blocks=4, act_edges=act_edges)
        res3 = wc.xor2_g2_1sample_stratified_batch(
            tabs3, w_null=0.0, refine_top_k=len(o3_cand_motifs),
            min_stratum_n=CFG["min_stratum_n"], boundary_eps=CFG["boundary_eps"],
            max_iter_h0=CFG["max_iter_h0"], max_iter_h1=CFG["max_iter_h1"],
        )
        arms_z2_3, arms_w_3 = arms_alg4_order3_batch(un3)

        tabs4, un4 = v03.build_single_dataset_tables_4(Z_tr, o4_cand_quads, t_starts, n_time_blocks=4, act_edges=act_edges)
        res4 = wc.xor3_g2_1sample_stratified_batch(
            tabs4, w_null=0.0, refine_top_k=len(o4_cand_quads),
            min_stratum_n=CFG["min_stratum_n"], boundary_eps=CFG["boundary_eps"],
            max_iter_h0=CFG["max_iter_h0"], max_iter_h1=CFG["max_iter_h1"],
        )
        arms_z2_4, arms_w_4 = arms_alg4_order4_batch(un4)

        weft_o3, arms_o3, loose_o3 = [], [], []
        for k, mt in enumerate(o3_cand_motifs):
            w_l = float(res3["w_hat"][k])
            if res3["g2"][k] >= 16.850 and w_l > 0.0:
                weft_o3.append((mt["nodes"], float(0.5 * (1.0 - np.exp(-2.0 * w_l)))))
            wa = float(arms_w_3[k])
            pa = float(0.5 * (1.0 - np.exp(-2.0 * max(wa, 0.0))))
            if arms_z2_3[k] >= 16.850 and wa > 0.0:
                arms_o3.append((mt["nodes"], pa))
            if pa >= 1e-4:
                loose_o3.append((mt["nodes"], pa))

        weft_o4, arms_o4, loose_o4 = [], [], []
        for k, q in enumerate(o4_cand_quads):
            crit4 = 10.752 if q["family"] == "A4_same_4r" else 14.010
            w_l = float(res4["w_hat"][k])
            if res4["g2"][k] >= crit4 and w_l > 0.0:
                weft_o4.append((q["nodes"], float(0.5 * (1.0 - np.exp(-2.0 * w_l)))))
            wa = float(arms_w_4[k])
            pa = float(0.5 * (1.0 - np.exp(-2.0 * max(wa, 0.0))))
            if arms_z2_4[k] >= crit4 and wa > 0.0:
                arms_o4.append((q["nodes"], pa))
            if pa >= 5e-5:
                loose_o4.append((q["nodes"], pa))

        tasks.append(("base_pij", fid, te0, te1, str(dem_pij)))
        arm_specs = [
            ("rl_plus_weft_o4_a4", dem_rl, weft_o4),
            ("rl_plus_weft_o3_o4_a4", dem_rl, weft_o3 + weft_o4),
            ("pij_plus_weft_o4_a4", dem_pij, weft_o4),
            ("pij_plus_weft_o3_o4_a4", dem_pij, weft_o3 + weft_o4),
            ("pij_plus_arms_o3_o4_a4", dem_pij, arms_o3 + arms_o4),
            ("pij_plus_loose_o3_o4_a4", dem_pij, loose_o3 + loose_o4),
        ]
        for aname, bdem, tmpls in arm_specs:
            d_aug, n_ed, n_tm = augment_dem_decomposed(bdem, st_to_det, r_num, tmpls)
            aug_counts[aname]["edges_added"].append(n_ed)
            aug_counts[aname]["tmpls_added"].append(n_tm)
            tasks.append((aname, fid, te0, te1, str(d_aug)))

    # Free Z_3d before decoding workers fork!
    del Z_3d
    gc.collect()

    _SHARED_DETS = dets
    preds = {a: np.zeros(n_shots, dtype=np.uint8) for a in ARM_NAMES}
    wall_decode = {a: 0.0 for a in ARM_NAMES}

    ctx = multiprocessing.get_context("fork")
    with ProcessPoolExecutor(max_workers=workers, mp_context=ctx) as ex:
        for arm_name, fold_id, pred, dt in ex.map(_decode_worker, tasks):
            wall_decode[arm_name] += float(dt)
            if fold_id == -1:
                preds[arm_name] = pred
            elif fold_id == 0:
                preds[arm_name][half:n_shots] = pred
            else:
                preds[arm_name][0:half] = pred

    _SHARED_DETS = None
    del dets
    gc.collect()

    # Summarize & verify depth-invariant LER parity + shot agreement against Google reference
    ler_goog_si = float(np.mean(obs_goog_si != obs_act))
    ler_goog_rl = float(np.mean(obs_goog_rl != obs_act))
    ler_pm_si = float(np.mean(preds["base_si1000"] != obs_act))
    ler_pm_rl = float(np.mean(preds["base_rl"] != obs_act))
    agree_si = float(np.mean(preds["base_si1000"] == obs_goog_si))
    agree_rl = float(np.mean(preds["base_rl"] == obs_goog_rl))
    if (
        abs(ler_pm_si - ler_goog_si) > 0.04
        or abs(ler_pm_rl - ler_goog_rl) > 0.04
        or agree_si < 0.65
        or agree_rl < 0.65
    ):
        raise RuntimeError(
            f"Sanity check failed on {basis}/{rnd}: SI LER {ler_pm_si:.4f} vs {ler_goog_si:.4f} (agree={agree_si:.3f}), "
            f"RL LER {ler_pm_rl:.4f} vs {ler_goog_rl:.4f} (agree={agree_rl:.3f})"
        )

    arms_summary = {}
    for a in ARM_NAMES:
        errs = int(np.sum(preds[a] != obs_act))
        ler = float(errs / n_shots)
        arms_summary[a] = {
            "errors": errs,
            "shots": int(n_shots),
            "ler": ler,
            "mean_tmpls_added": float(np.mean(aug_counts[a]["tmpls_added"])) if aug_counts[a]["tmpls_added"] else 0.0,
            "mean_edges_added": float(np.mean(aug_counts[a]["edges_added"])) if aug_counts[a]["edges_added"] else 0.0,
            "decode_seconds": round(wall_decode[a], 2),
            "vs_base_pij": mcnemar_stats(preds[a], preds["base_pij"], obs_act) if a != "base_pij" else None,
            "vs_base_rl": mcnemar_stats(preds[a], preds["base_rl"], obs_act) if a != "base_rl" else None,
            "vs_base_si1000": mcnemar_stats(preds[a], preds["base_si1000"], obs_act) if a != "base_si1000" else None,
        }

    run_res = {
        "basis": basis,
        "rounds": r_num,
        "shots": int(n_shots),
        "n_detectors": int(n_dets),
        "candidate_counts": {"o3_composable_forb": len(o3_cand_idx), "o4_a4_composable_forb": len(o4_cand_idx)},
        "google_reference_check": {
            "google_si1000_ler": ler_goog_si,
            "google_rl_ler": ler_goog_rl,
            "pm_si1000_agreement": agree_si,
            "pm_rl_agreement": agree_rl,
        },
        "arms": arms_summary,
        "wall_seconds": round(time.time() - t_run0, 2),
    }
    print(
        f"  [{basis}/{rnd}] ({run_res['wall_seconds']:.1f}s) agree(SI={agree_si:.3f},RL={agree_rl:.3f}) | "
        f"SI={arms_summary['base_si1000']['ler']:.5f} RL={arms_summary['base_rl']['ler']:.5f} p_ij={arms_summary['base_pij']['ler']:.5f} | "
        f"pij+WEFT={arms_summary['pij_plus_weft_o3_o4_a4']['ler']:.5f} pij+Arms={arms_summary['pij_plus_arms_o3_o4_a4']['ler']:.5f} pij+Loose={arms_summary['pij_plus_loose_o3_o4_a4']['ler']:.5f}",
        flush=True,
    )
    preds_bundle = {a: preds[a] for a in ARM_NAMES}
    preds_bundle["_obs_act"] = obs_act
    tmp_npz = ckpt_npz.with_name(f"{ckpt_npz.stem}_tmp.npz")
    np.savez_compressed(tmp_npz, **preds_bundle)
    os.replace(tmp_npz, ckpt_npz)
    atomic_write_json(ckpt_json, run_res)
    return run_res, preds_bundle


def aggregate_basis(run_list: List[Tuple[Dict[str, Any], Dict[str, np.ndarray]]]) -> Dict[str, Any]:
    obs_all = np.concatenate([b["_obs_act"] for _, b in run_list])
    rounds_arr = np.array([r["rounds"] for r, _ in run_list], dtype=np.float64)
    n_shots_run = int(run_list[0][0]["shots"])
    total_shots = int(len(obs_all))
    pred_pooled = {a: np.concatenate([b[a] for _, b in run_list]) for a in ARM_NAMES}
    arms_out = {}
    for a in ARM_NAMES:
        errs = int(np.sum(pred_pooled[a] != obs_all))
        pooled_ler = float(errs / total_shots)
        per_run_lers = np.array([r["arms"][a]["ler"] for r, _ in run_list], dtype=np.float64)
        eps_fit = fit_eps_per_round(rounds_arr, per_run_lers, n_shots_run)
        arms_out[a] = {
            "total_errors": errs,
            "total_shots": total_shots,
            "pooled_ler": pooled_ler,
            "mean_tmpls_added": float(np.mean([r["arms"][a]["mean_tmpls_added"] for r, _ in run_list])),
            "mean_edges_added": float(np.mean([r["arms"][a]["mean_edges_added"] for r, _ in run_list])),
            "eps_per_round": eps_fit["eps_per_round"],
            "se_eps": eps_fit["se_eps"],
            "vs_base_pij": mcnemar_stats(pred_pooled[a], pred_pooled["base_pij"], obs_all) if a != "base_pij" else None,
            "vs_base_rl": mcnemar_stats(pred_pooled[a], pred_pooled["base_rl"], obs_all) if a != "base_rl" else None,
            "vs_base_si1000": mcnemar_stats(pred_pooled[a], pred_pooled["base_si1000"], obs_all) if a != "base_si1000" else None,
        }
    return {"rounds": [int(x) for x in rounds_arr], "arms": arms_out}


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--split", choices=["dev", "vault_final"], required=True)
    ap.add_argument("--confirm-r6-prereg", action="store_true")
    ap.add_argument("--out", type=Path, default=None)
    ap.add_argument("--workers", type=int, default=3)
    args = ap.parse_args()

    if args.split == "vault_final":
        if not args.confirm_r6_prereg:
            raise PermissionError("Refusing VAULT_FINAL R6 execution without --confirm-r6-prereg.")
        out_path = OUT_VAULT_FINAL
        rounds = ("r170", "r190", "r210", "r230", "r250")
    else:
        out_path = args.out or (R6_CACHE_ROOT / "dev_selftest.json")
        rounds = ("r50", "r70")

    t_start = time.time()
    manifest = json.loads((RESULTS_DIR / "frozen_dev_manifest_v05.json").read_text())
    idx = get_cd_index()
    cache_dir = R6_CACHE_ROOT / args.split

    runs_out: Dict[str, Any] = {}
    by_basis: Dict[str, List[Tuple[Dict[str, Any], Dict[str, np.ndarray]]]] = {"X": [], "Z": []}

    print(f"=== R6 Decoding Validation ({args.split}, rounds={rounds}, workers={args.workers}) ===", flush=True)
    for basis in ("X", "Z"):
        for rnd in rounds:
            r_dict, p_bundle = run_single_dataset(basis, rnd, idx, cache_dir, manifest, args.workers)
            runs_out[f"{basis}/{rnd}"] = r_dict
            by_basis[basis].append((r_dict, p_bundle))

    basis_summary = {b: aggregate_basis(by_basis[b]) for b in ("X", "Z")}

    # Overall pooled across X+Z
    overall_arms = {}
    all_pairs = by_basis["X"] + by_basis["Z"]
    obs_all = np.concatenate([b["_obs_act"] for _, b in all_pairs])
    tot_shots = int(len(obs_all))
    pred_all = {a: np.concatenate([b[a] for _, b in all_pairs]) for a in ARM_NAMES}
    for a in ARM_NAMES:
        errs = int(np.sum(pred_all[a] != obs_all))
        overall_arms[a] = {
            "total_errors": errs,
            "total_shots": tot_shots,
            "pooled_ler": float(errs / tot_shots),
            "mean_tmpls_added": float(np.mean([r["arms"][a]["mean_tmpls_added"] for r, _ in all_pairs])),
            "mean_edges_added": float(np.mean([r["arms"][a]["mean_edges_added"] for r, _ in all_pairs])),
            "vs_base_pij": mcnemar_stats(pred_all[a], pred_all["base_pij"], obs_all) if a != "base_pij" else None,
            "vs_base_rl": mcnemar_stats(pred_all[a], pred_all["base_rl"], obs_all) if a != "base_rl" else None,
            "vs_base_si1000": mcnemar_stats(pred_all[a], pred_all["base_si1000"], obs_all) if a != "base_si1000" else None,
        }

    payload = {
        "schema_version": "1.0",
        "prereg_doc": "splits/R6_DECODING_PREREG.md",
        "split": args.split,
        "generated_utc": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()),
        "wall_seconds": round(time.time() - t_start, 2),
        "runs": runs_out,
        "basis_summary": basis_summary,
        "overall_summary": {"total_shots": tot_shots, "arms": overall_arms},
    }
    atomic_write_json(out_path, payload)
    print(f"\nDONE R6 ({args.split}) in {payload['wall_seconds']:.1f}s -> {out_path}", flush=True)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
