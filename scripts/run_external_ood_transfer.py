#!/usr/bin/env python3
"""
Post-AUDIT 3 zero-tuning external OOD transfer check for Track 12 (WEFT-QEC, Extended Data Fig. 2).

Pre-registered in splits/EXTERNAL_OOD_PREREG.md prior to downloading any .b8 bytes.
Strictly separate from the closed AUDIT 1-3 confirmatory ledger; leaves all 21 locked
confirmatory files byte-for-byte untouched and stores all raw downloads and compiled C
objects strictly outside the repo under /tmp/weft_qec_ext_ood_cache/.

Permanently blocks any obs_flips* file or URL via assert_no_obs_flips().
"""

from __future__ import annotations

import ctypes
import hashlib
import json
import math
import os
import re
import shutil
import subprocess
import sys
import time
from collections import Counter
from pathlib import Path
from typing import Any, Dict, List, Optional, Sequence, Tuple

os.environ.setdefault("OMP_NUM_THREADS", "3")
os.environ.setdefault("OPENBLAS_NUM_THREADS", "3")
os.environ.setdefault("MKL_NUM_THREADS", "3")

import numpy as np
from scipy.stats import chi2

SCRIPTS_DIR = Path(__file__).resolve().parent
REPO_ROOT = SCRIPTS_DIR.parent
RESULTS_DIR = REPO_ROOT / "results"
OUT_PATH = RESULTS_DIR / "external_ood_transfer_results.json"

EXT_CACHE_ROOT = Path("/tmp/weft_qec_ext_ood_cache")
CKPT_DIR = EXT_CACHE_ROOT / "checkpoints"
C_SRC_PATH = EXT_CACHE_ROOT / "ext_accum.c"
SO_PATH = EXT_CACHE_ROOT / "ext_accum.so"

if str(SCRIPTS_DIR) not in sys.path:
    sys.path.insert(0, str(SCRIPTS_DIR))

import weft_qec_core as wc  # noqa: E402
import willow_io as wio  # noqa: E402
import v02_willow_dev_probe as vp  # noqa: E402
import v03_willow_hyperedge_tomography as v3  # noqa: E402
import v05_willow_dev_unified as v05_u  # noqa: E402

CFG = wc.CANONICAL_CONFIG
ACT_EDGES = np.asarray(CFG["act_edges"], dtype=np.float64)
S_MAX = int(CFG["s_max"])  # 60 = 4 * 15
N_TIME_BLOCKS = int(CFG["n_time_blocks"])  # 4
N_ACT_BINS = int(CFG["n_act_bins"])  # 15

SYCAMORE_URL = (
    "https://zenodo.org/records/6804040/files/google_qec3v5_experiment_data.zip?download=1"
)
WILLOW72_REP_URL = (
    "https://zenodo.org/records/13273331/files/google_72Q_repetition_code_d29.zip?download=1"
)

COHORT_A_RUNS: List[Tuple[str, int]] = [
    (basis, rnd)
    for rnd in (17, 19, 21, 23, 25)
    for basis in ("X", "Z")
]

COHORT_B_RUNS: List[Tuple[str, str]] = [
    ("X", "sample_00"),
    ("X", "sample_50"),
    ("Z", "sample_00"),
    ("Z", "sample_50"),
]


# ---------------------------------------------------------------------------
# Hard obs_flips Guard & Integrity Self-Test
# ---------------------------------------------------------------------------

def assert_no_obs_flips(path_or_entry: str | Path) -> None:
    """Fail-closed guard permanently refusing any obs_flips* download or read."""
    low = str(path_or_entry).lower()
    if "obs_flips" in low:
        raise PermissionError(
            f"Hard scope violation: obs_flips files are permanently excluded ({path_or_entry})"
        )


def _run_guard_selftest() -> None:
    for probe in ("obs_flips_actual.b8", "dir/obs_flips_predicted_by_pymatching.01"):
        try:
            assert_no_obs_flips(probe)
        except PermissionError:
            continue
        raise AssertionError(f"obs_flips guard failed to block {probe}")


def _sha256_file(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as fh:
        for chunk in iter(lambda: fh.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


def _atomic_write_json(path: Path, payload: Dict[str, Any]) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    raw = json.dumps(payload, indent=2, allow_nan=False)
    tmp = path.with_name(f".{path.name}.tmp")
    tmp.write_text(raw + "\n", encoding="utf-8")
    tmp.replace(path)


# ---------------------------------------------------------------------------
# C99 Exact Table Accumulator (Compiled Outside Repo)
# ---------------------------------------------------------------------------

_C99_SOURCE = r"""
#include <stdint.h>
#include <string.h>

int accum_group_o3(
    const uint8_t *z0,
    const uint8_t *z1,
    const uint8_t *z2,
    const uint8_t *z3,
    int n_stab,
    const int32_t *st_u8,
    int64_t n_rows,
    int n_m,
    const int32_t *si,
    const int32_t *dti,
    const int32_t *sj,
    const int32_t *dtj,
    const int32_t *sk,
    const int32_t *dtk,
    int stride_tab,
    int64_t *out_tabs
) {
    const uint8_t *z_planes[4] = {z0, z1, z2, z3};
    int64_t local[480];
    if (stride_tab > 480) {
        return -1;
    }
    for (int m = 0; m < n_m; ++m) {
        const uint8_t *zi = z_planes[dti[m]] + (size_t)si[m] * (size_t)n_rows;
        const uint8_t *zj = z_planes[dtj[m]] + (size_t)sj[m] * (size_t)n_rows;
        const uint8_t *zk = z_planes[dtk[m]] + (size_t)sk[m] * (size_t)n_rows;
        memset(local, 0, (size_t)stride_tab * sizeof(int64_t));
        for (int64_t r = 0; r < n_rows; ++r) {
            int b = ((int)zi[r] << 2) | ((int)zj[r] << 1) | (int)zk[r];
            local[st_u8[r] + b] += 1;
        }
        int64_t *dst = out_tabs + (size_t)m * (size_t)stride_tab;
        for (int k = 0; k < stride_tab; ++k) {
            dst[k] += local[k];
        }
    }
    return 0;
}
"""

_LIB_CACHE: Optional[ctypes.CDLL] = None


def _get_accum_lib() -> ctypes.CDLL:
    global _LIB_CACHE
    if _LIB_CACHE is not None:
        return _LIB_CACHE
    EXT_CACHE_ROOT.mkdir(parents=True, exist_ok=True)
    C_SRC_PATH.write_text(_C99_SOURCE, encoding="utf-8")
    need_build = (not SO_PATH.exists()) or (C_SRC_PATH.stat().st_mtime > SO_PATH.stat().st_mtime)
    if need_build:
        cc = shutil.which("gcc") or shutil.which("clang")
        if cc is None:
            raise RuntimeError("No C compiler (gcc/clang) found")
        subprocess.run(
            [cc, "-O3", "-shared", "-fPIC", "-o", str(SO_PATH), str(C_SRC_PATH)],
            check=True,
        )
    lib = ctypes.CDLL(str(SO_PATH))
    lib.accum_group_o3.argtypes = [
        ctypes.POINTER(ctypes.c_uint8),
        ctypes.POINTER(ctypes.c_uint8),
        ctypes.POINTER(ctypes.c_uint8),
        ctypes.POINTER(ctypes.c_uint8),
        ctypes.c_int,
        ctypes.POINTER(ctypes.c_int32),
        ctypes.c_int64,
        ctypes.c_int,
        ctypes.POINTER(ctypes.c_int32),
        ctypes.POINTER(ctypes.c_int32),
        ctypes.POINTER(ctypes.c_int32),
        ctypes.POINTER(ctypes.c_int32),
        ctypes.POINTER(ctypes.c_int32),
        ctypes.POINTER(ctypes.c_int32),
        ctypes.c_int,
        ctypes.POINTER(ctypes.c_int64),
    ]
    lib.accum_group_o3.restype = ctypes.c_int
    _LIB_CACHE = lib
    return lib


# ---------------------------------------------------------------------------
# Standalone Parsers & Bulk Tensor Indexing
# ---------------------------------------------------------------------------

def parse_stim_dem_text(raw_text: str) -> Dict[str, Any]:
    """Parse a Stim .dem text string identically to willow_io.parse_stim_dem."""
    lines = wio._expand_dem_repeats(raw_text.splitlines())
    det_offset = 0
    coord_shift = [0.0, 0.0, 0.0]
    det_coords: Dict[int, Tuple[float, float, float]] = {}
    mechanisms: List[Tuple[float, Tuple[int, ...]]] = []
    max_det_seen = -1

    for ln in lines:
        if ln.startswith("error("):
            m = re.match(r"^error\(([^)]+)\)\s*(.*)$", ln)
            if not m:
                raise ValueError(f"Malformed error line: {ln}")
            prob = float(m.group(1))
            toks = m.group(2).split()
            parity_set = set()
            for tok in toks:
                if tok == "^" or tok.startswith("L"):
                    continue
                if tok.startswith("D"):
                    d = det_offset + int(tok[1:])
                    if d > max_det_seen:
                        max_det_seen = d
                    if d in parity_set:
                        parity_set.remove(d)
                    else:
                        parity_set.add(d)
                else:
                    raise ValueError(f"Unknown DEM target token '{tok}' in line: {ln}")
            if prob > 0.0 and parity_set:
                mechanisms.append((prob, tuple(sorted(parity_set))))
        elif ln.startswith("shift_detectors"):
            m = re.match(r"^shift_detectors(?:\(([^)]*)\))?\s+(-?\d+)$", ln)
            if not m:
                raise ValueError(f"Malformed shift_detectors line: {ln}")
            if m.group(1):
                c_parts = [float(x.strip()) for x in m.group(1).split(",") if x.strip()]
                for idx_c in range(min(3, len(c_parts))):
                    coord_shift[idx_c] += c_parts[idx_c]
            det_offset += int(m.group(2))
        elif ln.startswith("detector"):
            m = re.match(r"^detector(?:\(([^)]*)\))?\s+(.+)$", ln)
            if not m:
                raise ValueError(f"Malformed detector line: {ln}")
            local_coords = (
                [float(x.strip()) for x in m.group(1).split(",") if x.strip()]
                if m.group(1)
                else [0.0, 0.0, 0.0]
            )
            full_c = (
                (local_coords[0] if len(local_coords) > 0 else 0.0) + coord_shift[0],
                (local_coords[1] if len(local_coords) > 1 else 0.0) + coord_shift[1],
                (local_coords[2] if len(local_coords) > 2 else 0.0) + coord_shift[2],
            )
            for tok in m.group(2).split():
                if tok.startswith("D"):
                    d = det_offset + int(tok[1:])
                    if d > max_det_seen:
                        max_det_seen = d
                    det_coords[d] = full_c
        elif ln.startswith("logical_observable"):
            continue
        else:
            raise ValueError(f"Unhandled DEM instruction: {ln}")

    n_det = max(max_det_seen + 1, (max(det_coords.keys()) + 1) if det_coords else 0)
    coords_arr = np.full((n_det, 3), np.nan, dtype=np.float64)
    for d, xyz in det_coords.items():
        coords_arr[d] = xyz

    return {
        "n_det": n_det,
        "coords": coords_arr,
        "mechanisms": mechanisms,
    }


def parse_simple_yml(text: str) -> Dict[str, Any]:
    """Parse flat key: value metadata YAML (Sycamore properties.yml)."""
    out: Dict[str, Any] = {}
    for ln in text.splitlines():
        s = ln.split("#", 1)[0].strip()
        if not s or ":" not in s:
            continue
        k, v = s.split(":", 1)
        k = k.strip()
        v = v.strip()
        if re.fullmatch(r"-?\d+", v):
            out[k] = int(v)
        elif re.fullmatch(r"-?\d+\.\d*", v):
            out[k] = float(v)
        else:
            out[k] = v
    return out


def build_bulk_det_map(coords: np.ndarray, n_det: int) -> Dict[str, Any]:
    """Extract aligned bulk detector index grid det_map (T_bulk, n_stab) for t=1..T_max-1."""
    ts = sorted({int(round(float(c[2]))) for c in coords})
    bulk_ts = [t for t in ts if 1 <= t <= ts[-1] - 1]
    if not bulk_ts:
        raise ValueError(f"No bulk timestamps found in {ts}")
    t_to_idx = {t: i for i, t in enumerate(bulk_ts)}
    per_t_xy: Dict[int, List[Tuple[float, float]]] = {t: [] for t in bulk_ts}
    for d in range(n_det):
        t = int(round(float(coords[d, 2])))
        if t in t_to_idx:
            per_t_xy[t].append((float(coords[d, 0]), float(coords[d, 1])))
    ref_xys = set(per_t_xy[bulk_ts[0]])
    for t in bulk_ts:
        if len(per_t_xy[t]) != len(ref_xys) or set(per_t_xy[t]) != ref_xys:
            raise ValueError(
                f"Non-uniform bulk stabilizer coordinates at t={t}: len={len(per_t_xy[t])} vs {len(ref_xys)}"
            )
    xy_list = sorted(ref_xys)
    xy_arr = np.array(xy_list, dtype=np.float64)
    n_stab = len(xy_list)
    xy_to_s = {xy: s for s, xy in enumerate(xy_list)}

    det_map = np.full((len(bulk_ts), n_stab), -1, dtype=np.int64)
    for d in range(n_det):
        t = int(round(float(coords[d, 2])))
        if t in t_to_idx:
            xy = (float(coords[d, 0]), float(coords[d, 1]))
            det_map[t_to_idx[t], xy_to_s[xy]] = d
    if np.any(det_map < 0):
        raise ValueError("Incomplete bulk spacetime grid (unfilled detector entry)")

    dists = np.hypot(xy_arr[:, 0:1] - xy_arr[:, 0:1].T, xy_arr[:, 1:2] - xy_arr[:, 1:2].T)
    return {
        "det_map": det_map,
        "bulk_ts": bulk_ts,
        "xy": xy_arr,
        "n_stab": n_stab,
        "dists": dists,
    }


def _fetch_entry_checked(
    url: str,
    cd_index: Dict[str, Tuple[int, int, int, int]],
    zip_key: str,
    dest_path: Path,
) -> Path:
    assert_no_obs_flips(zip_key)
    assert_no_obs_flips(dest_path)
    if zip_key not in cd_index:
        raise FileNotFoundError(f"Missing Zip64 entry: {zip_key}")
    expected_size = int(cd_index[zip_key][2])
    if dest_path.exists() and int(dest_path.stat().st_size) == expected_size:
        return dest_path
    dest_path.parent.mkdir(parents=True, exist_ok=True)
    data = wio._fetch_zip_entry(url, cd_index[zip_key])
    if len(data) != expected_size:
        raise ValueError(
            f"Zip64 size mismatch on {zip_key}: got {len(data)} != expected {expected_size}"
        )
    tmp = dest_path.with_name(f".{dest_path.name}.tmp")
    tmp.write_bytes(data)
    tmp.replace(dest_path)
    if int(dest_path.stat().st_size) != expected_size:
        raise ValueError(
            f"Post-write size mismatch on {dest_path}: {dest_path.stat().st_size} != {expected_size}"
        )
    time.sleep(0.15)
    return dest_path


# ---------------------------------------------------------------------------
# Streaming Chunked C99 Table Accumulator & Window/Shot Anatomy
# ---------------------------------------------------------------------------

def stream_b8_build_tables(
    b8_path: Path,
    det_map: np.ndarray,
    n_det: int,
    n_shots: int,
    motifs: Sequence[Dict[str, Any]],
    t_starts: Sequence[int],
    chunk_shots: int = 5000,
    w1_t_start: Optional[int] = None,
) -> Dict[str, Any]:
    """Stream .b8 in shot chunks and build exact (M, S_max, 8) tables + exact anatomy histograms."""
    assert_no_obs_flips(b8_path)
    bytes_per_shot = (n_det + 7) // 8
    expected_bytes = n_shots * bytes_per_shot
    actual_bytes = int(b8_path.stat().st_size)
    if actual_bytes != expected_bytes:
        raise ValueError(
            f"{b8_path}: expected {expected_bytes} bytes ({n_shots} x {bytes_per_shot}), got {actual_bytes}"
        )

    lib = _get_accum_lib()
    T_bulk, n_stab = det_map.shape
    W = len(t_starts)
    t_arr = np.asarray(t_starts, dtype=np.int64)
    M_tot = len(motifs)

    # Deduplicate remote stabilizer masks identically to v02.build_single_dataset_tables
    uniq_rems: List[np.ndarray] = []
    rem_groups: List[List[int]] = []
    rem_to_uid: Dict[Tuple[int, ...], int] = {}
    for idx_m, m in enumerate(motifs):
        rem_arr = np.asarray(m["rem_stabs"], dtype=np.int64)
        key = tuple(rem_arr.tolist())
        uid = rem_to_uid.get(key)
        if uid is None:
            uid = len(uniq_rems)
            rem_to_uid[key] = uid
            uniq_rems.append(rem_arr)
            rem_groups.append([])
        rem_groups[uid].append(idx_m)

    luts: List[np.ndarray] = []
    for rem_arr in uniq_rems:
        denom = float(4 * rem_arr.size)
        ks = np.arange(4 * rem_arr.size + 1, dtype=np.float64)
        luts.append(np.searchsorted(ACT_EDGES, ks / denom, side="right").astype(np.int32))

    n_uniq = len(uniq_rems)
    R_full = np.zeros((n_stab, n_uniq), dtype=np.float32)
    for u, rem_arr in enumerate(uniq_rems):
        R_full[rem_arr, u] = 1.0

    # Pre-pack node coordinate arrays per unique remote mask for C99 call
    grp_arrays: List[Dict[str, Any]] = []
    for u in range(n_uniq):
        g = rem_groups[u]
        n_m = len(g)
        grp_arrays.append({
            "g_idx": np.asarray(g, dtype=np.int64),
            "n_m": n_m,
            "si": np.asarray([motifs[i]["nodes"][0][0] for i in g], dtype=np.int32),
            "dti": np.asarray([motifs[i]["nodes"][0][1] for i in g], dtype=np.int32),
            "sj": np.asarray([motifs[i]["nodes"][1][0] for i in g], dtype=np.int32),
            "dtj": np.asarray([motifs[i]["nodes"][1][1] for i in g], dtype=np.int32),
            "sk": np.asarray([motifs[i]["nodes"][2][0] for i in g], dtype=np.int32),
            "dtk": np.asarray([motifs[i]["nodes"][2][1] for i in g], dtype=np.int32),
            "buf": np.zeros((n_m, S_MAX, 8), dtype=np.int64),
        })

    tabs = np.zeros((M_tot, S_MAX, 8), dtype=np.int64)
    shot_rates = np.zeros(n_shots, dtype=np.float64)
    win_k_max = 4 * n_stab
    win_sum_hist = np.zeros(win_k_max + 1, dtype=np.int64)
    Z_w1_3d = (
        np.zeros((n_shots, 4, n_stab), dtype=np.uint8)
        if w1_t_start is not None
        else None
    )

    with b8_path.open("rb") as fh:
        for s0 in range(0, n_shots, chunk_shots):
            s1 = min(n_shots, s0 + chunk_shots)
            cnt = s1 - s0
            raw = np.frombuffer(fh.read(cnt * bytes_per_shot), dtype=np.uint8).reshape(cnt, bytes_per_shot)
            bits = np.unpackbits(raw, axis=1, bitorder="little")[:, :n_det]
            Z_chunk = np.ascontiguousarray(bits[:, det_map], dtype=np.uint8)  # (cnt, T_bulk, n_stab)
            shot_rates[s0:s1] = Z_chunk.mean(axis=(1, 2))
            if Z_w1_3d is not None:
                Z_w1_3d[s0:s1] = Z_chunk[:, w1_t_start : w1_t_start + 4, :]

            n_rows_c = cnt * W
            Z_dt = [
                np.ascontiguousarray(Z_chunk[:, t_arr + dt, :].transpose(2, 0, 1).reshape(n_stab, n_rows_c))
                for dt in range(4)
            ]
            win_sum_i16 = (
                Z_dt[0].astype(np.int16)
                + Z_dt[1].astype(np.int16)
                + Z_dt[2].astype(np.int16)
                + Z_dt[3].astype(np.int16)
            )
            win_tot_k = win_sum_i16.sum(axis=0, dtype=np.int32)
            win_sum_hist += np.bincount(win_tot_k, minlength=win_k_max + 1)

            win_flat = np.ascontiguousarray(win_sum_i16.T.astype(np.float32))
            tb_offset = np.repeat(((np.arange(s0, s1) * N_TIME_BLOCKS) // n_shots) * N_ACT_BINS, W).astype(np.int32)

            p_z0 = Z_dt[0].ctypes.data_as(ctypes.POINTER(ctypes.c_uint8))
            p_z1 = Z_dt[1].ctypes.data_as(ctypes.POINTER(ctypes.c_uint8))
            p_z2 = Z_dt[2].ctypes.data_as(ctypes.POINTER(ctypes.c_uint8))
            p_z3 = Z_dt[3].ctypes.data_as(ctypes.POINTER(ctypes.c_uint8))

            for u0 in range(0, n_uniq, 64):
                u1 = min(n_uniq, u0 + 64)
                sums = np.rint(win_flat @ R_full[:, u0:u1]).astype(np.int32)
                for u in range(u0, u1):
                    ga = grp_arrays[u]
                    ga["buf"].fill(0)
                    st_u8 = np.ascontiguousarray((tb_offset + luts[u][sums[:, u - u0]]) * 8, dtype=np.int32)
                    rc = lib.accum_group_o3(
                        p_z0, p_z1, p_z2, p_z3,
                        int(n_stab),
                        st_u8.ctypes.data_as(ctypes.POINTER(ctypes.c_int32)),
                        int(n_rows_c),
                        int(ga["n_m"]),
                        ga["si"].ctypes.data_as(ctypes.POINTER(ctypes.c_int32)),
                        ga["dti"].ctypes.data_as(ctypes.POINTER(ctypes.c_int32)),
                        ga["sj"].ctypes.data_as(ctypes.POINTER(ctypes.c_int32)),
                        ga["dtj"].ctypes.data_as(ctypes.POINTER(ctypes.c_int32)),
                        ga["sk"].ctypes.data_as(ctypes.POINTER(ctypes.c_int32)),
                        ga["dtk"].ctypes.data_as(ctypes.POINTER(ctypes.c_int32)),
                        int(S_MAX * 8),
                        ga["buf"].ctypes.data_as(ctypes.POINTER(ctypes.c_int64)),
                    )
                    if rc != 0:
                        raise RuntimeError(f"accum_group_o3 failed with rc={rc}")
                    tabs[ga["g_idx"]] += ga["buf"]

    un = tabs.sum(axis=1, keepdims=True)
    return {
        "tabs": tabs,
        "un": un,
        "shot_rates": shot_rates,
        "win_sum_hist": win_sum_hist,
        "Z_w1_3d": Z_w1_3d,
    }


def verify_c99_table_parity() -> None:
    """Assert bit-for-bit integer parity between stream_b8_build_tables and v02.build_single_dataset_tables."""
    rng = np.random.default_rng(20261210)
    n_shots, T_bulk, n_stab = 200, 20, 24
    n_det = T_bulk * n_stab
    # Place 24 stabilizers on a 4x6 grid
    coords = np.zeros((n_det, 3), dtype=np.float64)
    det_map = np.zeros((T_bulk, n_stab), dtype=np.int64)
    idx = 0
    for t in range(T_bulk):
        for r in range(4):
            for c in range(6):
                coords[idx] = (float(c), float(r), float(t))
                det_map[t, r * 6 + c] = idx
                idx += 1
    Z_3d = (rng.random((n_shots, T_bulk, n_stab)) < 0.08).astype(np.uint8)
    xy = coords[:n_stab, :2]
    dists = np.hypot(xy[:, 0:1] - xy[:, 0:1].T, xy[:, 1:2] - xy[:, 1:2].T)
    motifs = vp.enumerate_motifs(xy, dists)
    t_starts = [2, 6, 10, 14]

    tabs_ref, un_ref = vp.build_single_dataset_tables(Z_3d, motifs, t_starts)

    # Pack into temporary .b8 outside repo
    EXT_CACHE_ROOT.mkdir(parents=True, exist_ok=True)
    tmp_b8 = EXT_CACHE_ROOT / "_parity_check_tmp.b8"
    Z_flat = Z_3d.reshape(n_shots, n_det)
    packed = np.packbits(Z_flat, axis=1, bitorder="little")
    tmp_b8.write_bytes(packed.tobytes())

    try:
        res_c = stream_b8_build_tables(
            tmp_b8, det_map=det_map, n_det=n_det, n_shots=n_shots,
            motifs=motifs, t_starts=t_starts, chunk_shots=73, w1_t_start=6,
        )
    finally:
        if tmp_b8.exists():
            tmp_b8.unlink()

    if not np.array_equal(res_c["tabs"], tabs_ref):
        diff = int(np.max(np.abs(res_c["tabs"] - tabs_ref)))
        raise AssertionError(f"C99 parity mismatch on tabs: max_abs_diff={diff}")
    if not np.array_equal(res_c["un"], un_ref):
        raise AssertionError("C99 parity mismatch on un")
    if not np.allclose(res_c["shot_rates"], Z_3d.mean(axis=(1, 2)), atol=1e-12):
        raise AssertionError("Shot rate parity mismatch")
    if not np.array_equal(res_c["Z_w1_3d"], Z_3d[:, 6:10, :]):
        raise AssertionError("W=1 slice parity mismatch")
    print("  [PARITY] stream_b8_build_tables vs v02.build_single_dataset_tables: EXACT 0 DIFF (chunk_shots=73)", flush=True)


# ---------------------------------------------------------------------------
# Anatomy & Statistical Summaries
# ---------------------------------------------------------------------------

def summarize_shot_and_window_anatomy(
    shot_rates: np.ndarray,
    win_sum_hist: np.ndarray,
    T_bulk: int,
    n_stab: int,
    n_windows_per_shot: int,
) -> Dict[str, Any]:
    n_sh = int(shot_rates.size)
    med = float(np.median(shot_rates))
    q_size = n_sh // 4
    q_means = [float(shot_rates[q * q_size : (q + 1) * q_size].mean()) for q in range(4)]

    bin_edges = np.round(np.linspace(0.0, 0.30, 61), 4)
    in_range = shot_rates[shot_rates <= 0.30]
    sh_counts, _ = np.histogram(in_range, bins=bin_edges)

    shot_anat = {
        "n_shots": n_sh,
        "T_bulk": int(T_bulk),
        "n_stab": int(n_stab),
        "n_windows_per_shot": int(n_windows_per_shot),
        "mean_rate": round(float(shot_rates.mean()), 6),
        "med_rate": round(med, 6),
        "p95_rate": round(float(np.quantile(shot_rates, 0.95)), 6),
        "p99_rate": round(float(np.quantile(shot_rates, 0.99)), 6),
        "p999_rate": round(float(np.quantile(shot_rates, 0.999)), 6),
        "max_rate": round(float(shot_rates.max()), 6),
        "frac_gt_2x_med": round(float(np.mean(shot_rates > 2.0 * med)), 6),
        "frac_gt_4x_med": round(float(np.mean(shot_rates > 4.0 * med)), 6),
        "quartile_means": [round(x, 6) for x in q_means],
        "quartile_drift_ratio": round(float(max(q_means) / max(min(q_means), 1e-12)), 4),
        "hist_bin_edges": [float(x) for x in bin_edges],
        "hist_counts": [int(x) for x in sh_counts],
        "hist_overflow_gt_030": int(np.sum(shot_rates > 0.30)),
    }

    # Exact 4-round window anatomy from integer histogram (0 .. 4 * n_stab)
    tot_win = int(win_sum_hist.sum())
    win_k_max = int(win_sum_hist.size - 1)
    r_vals = np.arange(win_k_max + 1, dtype=np.float64) / float(win_k_max)
    cdf = np.cumsum(win_sum_hist) / float(tot_win)

    def _disc_q(q: float) -> float:
        idx = min(int(np.searchsorted(cdf, q, side="left")), win_k_max)
        return float(r_vals[idx])

    med_w = _disc_q(0.50)
    nz_k = np.where(win_sum_hist > 0)[0]
    max_w = float(r_vals[int(nz_k[-1])]) if nz_k.size > 0 else 0.0
    mean_w = float(np.sum(win_sum_hist * r_vals) / float(tot_win))

    win_bin_idx = np.searchsorted(ACT_EDGES, r_vals, side="right")
    win_hist_15 = np.bincount(win_bin_idx, weights=win_sum_hist, minlength=N_ACT_BINS).astype(np.int64)

    win_anat = {
        "n_total_windows": tot_win,
        "mean_win_rate": round(mean_w, 6),
        "med_win_rate": round(med_w, 6),
        "p95_win_rate": round(_disc_q(0.95), 6),
        "p99_win_rate": round(_disc_q(0.99), 6),
        "p999_win_rate": round(_disc_q(0.999), 6),
        "max_win_rate": round(max_w, 6),
        "win_frac_gt_2x_med": round(float(win_sum_hist[r_vals > 2.0 * med_w].sum() / float(tot_win)), 6),
        "win_frac_gt_4x_med": round(float(win_sum_hist[r_vals > 4.0 * med_w].sum() / float(tot_win)), 6),
        "win_frac_gt_10x_med": round(float(win_sum_hist[r_vals > 10.0 * med_w].sum() / float(tot_win)), 6),
        "win_frac_gt_020": round(float(win_sum_hist[r_vals > 0.20].sum() / float(tot_win)), 6),
        "n_windows_gt_020": int(win_sum_hist[r_vals > 0.20].sum()),
        "win_rate_hist_15_act_edges": [float(x) for x in ACT_EDGES],
        "win_rate_hist_15_counts": [int(x) for x in win_hist_15.tolist()],
    }
    return {"shot_anatomy": shot_anat, "window_anatomy": win_anat}


def _pack_ctrl_full(g2_arr: np.ndarray, crit_all: float, crit_200: float) -> Dict[str, Any]:
    d = v05_u._ctrl_dist_stats(g2_arr, crit_all)
    d["hits_bonf_200"] = int(np.sum(np.asarray(g2_arr) > crit_200))
    d["crit_all"] = round(float(crit_all), 4)
    d["crit_200"] = round(float(crit_200), 4)
    d["g2_all"] = [round(float(x), 5) for x in g2_arr]
    return d


def evaluate_tables_and_signals(
    tabs: np.ndarray,
    un: np.ndarray,
    motifs: Sequence[Dict[str, Any]],
    xy: np.ndarray,
    dists: np.ndarray,
    stab_types: Sequence[str],
    w_dem_run: np.ndarray,
) -> Dict[str, Any]:
    n_stab = int(xy.shape[0])
    M_tot = len(motifs)
    crit_all = float(chi2.isf(0.05 / float(M_tot), 1))
    crit_200 = float(chi2.isf(0.05 / 200.0, 1))
    crit_stab = float(chi2.isf(0.05 / float(n_stab), 1))

    r_w0 = wc.xor2_g2_1sample_stratified_batch(
        tabs, w_null=0.0,
        refine_top_k=CFG["refine_top_k_o3"], rao_pre_thresh=CFG["rao_pre_thresh"],
        min_stratum_n=CFG["min_stratum_n"], boundary_eps=CFG["boundary_eps"],
        max_iter_h0=CFG["max_iter_h0"], max_iter_h1=CFG["max_iter_h1"],
    )
    r_wdem = wc.xor2_g2_1sample_stratified_batch(
        tabs, w_null=w_dem_run,
        refine_top_k=CFG["refine_top_k_o3"], rao_pre_thresh=CFG["rao_pre_thresh"],
        min_stratum_n=CFG["min_stratum_n"], boundary_eps=CFG["boundary_eps"],
        max_iter_h0=CFG["max_iter_h0"], max_iter_h1=CFG["max_iter_h1"],
    )
    r_un0 = wc.xor2_g2_1sample_stratified_batch(
        un, w_null=0.0,
        refine_top_k=CFG["refine_top_k_o3"], rao_pre_thresh=CFG["rao_pre_thresh"],
        min_stratum_n=CFG["min_stratum_n"], boundary_eps=CFG["boundary_eps"],
        max_iter_h0=CFG["max_iter_h0"], max_iter_h1=CFG["max_iter_h1"],
    )
    r_pool0 = wc.baseline_delta_method_wald_1sample(
        un, w_null=0.0, pseudocount=0.5, min_stratum_n=CFG["min_stratum_n"],
    )
    r_dmw0 = wc.baseline_delta_method_wald_1sample(
        tabs, w_null=0.0, pseudocount=0.5, min_stratum_n=CFG["min_stratum_n"],
    )
    k3_vec = v05_u._naive_k_ijk(un[:, 0, :])

    fams = np.array([m["family"] for m in motifs])
    is_c1 = np.asarray(w_dem_run) > 1e-9
    cm = fams == "C_distant_ctrl"
    rem_lens = np.array([len(m["rem_stabs"]) for m in motifs], dtype=np.int64)
    cm_ge5 = cm & (rem_lens >= 5)
    cm_lt5 = cm & (rem_lens < 5)

    # Mean stratum occupancy across the 200 distant controls (4 x 15)
    ctrl_occ = tabs[cm].sum(axis=-1).mean(axis=0).reshape(N_TIME_BLOCKS, N_ACT_BINS)

    # Active strata count summary for C_distant_ctrl
    n_act_ctrl = r_w0["n_active_strata"][cm]

    ctrl_rem_diag = {}
    for sub_name, mask_sub in (("rem_ge5", cm_ge5), ("rem_lt5", cm_lt5)):
        if int(np.sum(mask_sub)) == 0:
            continue
        ctrl_rem_diag[sub_name] = {
            "n": int(np.sum(mask_sub)),
            "strat_1s_w0": v05_u._ctrl_dist_stats(r_w0["g2"][mask_sub], crit_all),
            "unstrat_1s_w0": v05_u._ctrl_dist_stats(r_un0["g2"][mask_sub], crit_all),
            "pooled_dmw_w0": v05_u._ctrl_dist_stats(r_pool0["g2"][mask_sub], crit_all),
            "strat_dmw_w0": v05_u._ctrl_dist_stats(r_dmw0["g2"][mask_sub], crit_all),
        }

    # Family summaries (including Class I vs Class II on Sycamore)
    fam_summary: Dict[str, Any] = {}
    for fam_name, mask_f in (
        ("A1_same_3r", fams == "A1_same_3r"),
        ("A2_same_gap", fams == "A2_same_gap"),
        ("A3_nbr_3r", fams == "A3_nbr_3r"),
        ("B1_ClassI", (fams == "B1_spatial_t0") & is_c1),
        ("B1_ClassII", (fams == "B1_spatial_t0") & (~is_c1)),
        ("B2_ClassI", (fams == "B2_spatiotemp_t01") & is_c1),
        ("B2_ClassII", (fams == "B2_spatiotemp_t01") & (~is_c1)),
    ):
        n_f = int(np.sum(mask_f))
        if n_f == 0:
            continue
        fam_summary[fam_name] = {
            "n": n_f,
            "mean_w_hw": round(float(r_w0["w_hat"][mask_f].mean()), 6),
            "mean_w_dem": round(float(np.asarray(w_dem_run)[mask_f].mean()), 6),
            "hits_w0_all": int(np.sum(r_w0["g2"][mask_f] > crit_all)),
            "hits_wDEM_all": int(np.sum(r_wdem["g2"][mask_f] > crit_all)),
            "max_g2_w0": round(float(r_w0["g2"][mask_f].max()), 3),
            "max_g2_wDEM": round(float(r_wdem["g2"][mask_f].max()), 3),
        }

    # Per-stabilizer A1 array
    a1_idx = np.where(fams == "A1_same_3r")[0]
    a1_rows = []
    for idx_m in a1_idx:
        s = int(motifs[idx_m]["nodes"][0][0])
        g2_dem = float(r_wdem["g2"][idx_m])
        a1_rows.append({
            "stab_id": s,
            "stab_type": stab_types[s],
            "xy": [float(xy[s, 0]), float(xy[s, 1])],
            "g2_w0": round(float(r_w0["g2"][idx_m]), 4),
            "z_w0": round(float(r_w0["z"][idx_m]), 4),
            "w_hat": round(float(r_w0["w_hat"][idx_m]), 7),
            "w_dem": round(float(w_dem_run[idx_m]), 7),
            "g2_wDEM": round(g2_dem, 4),
            "z_wDEM": round(float(r_wdem["z"][idx_m]), 4),
            "sig_stab_bonf": bool(g2_dem > crit_stab),
        })

    # Top-20 beyond-DEM local hits across all non-control families
    non_ctrl = np.where(~cm)[0]
    order_top = non_ctrl[np.argsort(-r_wdem["g2"][non_ctrl])[:20]]
    top_hits = []
    for idx_m in order_top:
        idx_int = int(idx_m)
        m = motifs[idx_int]
        top_hits.append({
            "motif_idx": idx_int,
            "family": m["family"],
            "class_label": "ClassI" if is_c1[idx_int] else "ClassII",
            "nodes": [[int(s), int(dt)] for s, dt in m["nodes"]],
            "w_hat": round(float(r_w0["w_hat"][idx_int]), 7),
            "w_dem": round(float(w_dem_run[idx_int]), 7),
            "g2_wDEM": round(float(r_wdem["g2"][idx_int]), 4),
            "z_wDEM": round(float(r_wdem["z"][idx_int]), 4),
            "g2_w0": round(float(r_w0["g2"][idx_int]), 4),
            "k3_naive": round(float(k3_vec[idx_int]), 7),
        })

    return {
        "n_stab": n_stab,
        "M_motifs": M_tot,
        "crit_all": round(crit_all, 4),
        "crit_200": round(crit_200, 4),
        "crit_stab": round(crit_stab, 4),
        "strata_occupancy_4x15": [[round(float(v), 2) for v in row] for row in ctrl_occ.tolist()],
        "ctrl_active_strata_min_med_max": [
            int(n_act_ctrl.min()),
            float(np.median(n_act_ctrl)),
            int(n_act_ctrl.max()),
        ],
        "controls_200": {
            "strat_1s_w0": _pack_ctrl_full(r_w0["g2"][cm], crit_all, crit_200),
            "unstrat_1s_w0": _pack_ctrl_full(r_un0["g2"][cm], crit_all, crit_200),
            "pooled_dmw_w0": _pack_ctrl_full(r_pool0["g2"][cm], crit_all, crit_200),
            "strat_dmw_w0": _pack_ctrl_full(r_dmw0["g2"][cm], crit_all, crit_200),
        },
        "controls_rem_diag": ctrl_rem_diag,
        "family_summary": fam_summary,
        "A1_per_stabilizer": a1_rows,
        "top20_beyond_dem_hits": top_hits,
    }


def _pool_control_stats(run_entries: Sequence[Dict[str, Any]], key_prefix: str = "controls_200") -> Dict[str, Any]:
    methods = ("strat_1s_w0", "unstrat_1s_w0", "pooled_dmw_w0", "strat_dmw_w0")
    out: Dict[str, Any] = {}
    for meth in methods:
        arrs = [np.asarray(r[key_prefix][meth]["g2_all"], dtype=np.float64) for r in run_entries]
        pooled = np.concatenate(arrs)
        tot_bonf_all = sum(int(r[key_prefix][meth]["hits_bonf"]) for r in run_entries)
        tot_bonf_200 = sum(int(r[key_prefix][meth]["hits_bonf_200"]) for r in run_entries)
        out[meth] = {
            "n_runs": len(run_entries),
            "n_controls_total": int(pooled.size),
            "mean_g2": round(float(pooled.mean()), 4),
            "max_run_mean_g2": round(float(max(r[key_prefix][meth]["mean_g2"] for r in run_entries)), 4),
            "n_gt_384": int(np.sum(pooled > 3.841458820694124)),
            "body_frac_gt_384": round(float(np.mean(pooled > 3.841458820694124)), 5),
            "emp_q99": round(float(np.quantile(pooled, 0.99)), 3),
            "emp_q999": round(float(np.quantile(pooled, 0.999)), 3),
            "max_g2": round(float(pooled.max()), 3),
            "total_hits_bonf_all": tot_bonf_all,
            "total_hits_bonf_200": tot_bonf_200,
        }
    return out


# ---------------------------------------------------------------------------
# Cohort Execution
# ---------------------------------------------------------------------------

def run_cohort_a_sycamore() -> Dict[str, Any]:
    print("\n=== COHORT A: Sycamore 2023 d=5 Surface Code (10.5281/zenodo.6804040) ===", flush=True)
    cache_dir = EXT_CACHE_ROOT / "sycamore_d5"
    cd_index = wio.read_remote_zip_cd(SYCAMORE_URL, cache_path=cache_dir / "_cd_index.json")

    runs_out: Dict[str, Any] = {}
    for basis, rnd in COHORT_A_RUNS:
        run_tag = f"surface_code_b{basis}_d5_r{rnd:02d}_center_5_5"
        run_key = f"{basis}/r{rnd:02d}"
        ckpt_file = CKPT_DIR / f"cohortA_{basis}_r{rnd:02d}.json"
        if ckpt_file.exists():
            print(f"  [CKPT] Loading Cohort A {run_key}", flush=True)
            runs_out[run_key] = json.loads(ckpt_file.read_text(encoding="utf-8"))
            continue

        t0 = time.time()
        prop_p = _fetch_entry_checked(SYCAMORE_URL, cd_index, f"{run_tag}/properties.yml", cache_dir / run_tag / "properties.yml")
        dem_p = _fetch_entry_checked(SYCAMORE_URL, cd_index, f"{run_tag}/circuit_detector_error_model.dem", cache_dir / run_tag / "circuit_detector_error_model.dem")
        b8_p = _fetch_entry_checked(SYCAMORE_URL, cd_index, f"{run_tag}/detection_events.b8", cache_dir / run_tag / "detection_events.b8")

        props = parse_simple_yml(prop_p.read_text(encoding="utf-8"))
        dem = parse_stim_dem_text(dem_p.read_text(encoding="utf-8"))
        n_det = int(dem["n_det"])
        n_shots = int(props["shots"])
        bulk = build_bulk_det_map(dem["coords"], n_det)
        T_bulk = len(bulk["bulk_ts"])
        if T_bulk != rnd - 1:
            raise ValueError(f"Unexpected Sycamore T_bulk={T_bulk} for r={rnd}")
        t_starts = list(range(2, T_bulk - 3, 4))

        # Infer stabilizer type from t=0 boundary detectors vs basis
        t0_coords = {
            (float(dem["coords"][d, 0]), float(dem["coords"][d, 1]))
            for d in range(n_det)
            if int(round(float(dem["coords"][d, 2]))) == 0
        }
        other_type = "Z" if basis == "X" else "X"
        stab_types = [
            basis if (float(bulk["xy"][s, 0]), float(bulk["xy"][s, 1])) in t0_coords else other_type
            for s in range(bulk["n_stab"])
        ]

        motifs = vp.enumerate_motifs(bulk["xy"], bulk["dists"])
        w_dem = v3.exact_dem_weights(dem["mechanisms"], bulk["det_map"], motifs, t0=6)

        ext = stream_b8_build_tables(
            b8_p, det_map=bulk["det_map"], n_det=n_det, n_shots=n_shots,
            motifs=motifs, t_starts=t_starts, chunk_shots=50_000, w1_t_start=None,
        )
        anat = summarize_shot_and_window_anatomy(
            ext["shot_rates"], ext["win_sum_hist"], T_bulk=T_bulk,
            n_stab=bulk["n_stab"], n_windows_per_shot=len(t_starts),
        )
        stat = evaluate_tables_and_signals(
            ext["tabs"], ext["un"], motifs=motifs, xy=bulk["xy"], dists=bulk["dists"],
            stab_types=stab_types, w_dem_run=w_dem,
        )
        elapsed = round(time.time() - t0, 2)
        entry = {
            "cohort": "sycamore_d5",
            "run_tag": run_tag,
            "basis": basis,
            "round": rnd,
            "t_starts": t_starts,
            "t0_dem": 6,
            "elapsed_sec": elapsed,
            "file_sha256": {
                "properties.yml": _sha256_file(prop_p),
                "circuit_detector_error_model.dem": _sha256_file(dem_p),
                "detection_events.b8": _sha256_file(b8_p),
            },
            **anat,
            **stat,
        }
        _atomic_write_json(ckpt_file, entry)
        runs_out[run_key] = entry
        sa, wa, c = entry["shot_anatomy"], entry["window_anatomy"], entry["controls_200"]
        print(
            f"  {run_key} ({elapsed:.1f}s): shots={sa['n_shots']} W={len(t_starts)} "
            f"sh_med={sa['med_rate']:.4f} sh>2x={sa['frac_gt_2x_med']:.5f} sh_max={sa['max_rate']:.4f} | "
            f"win>2x={wa['win_frac_gt_2x_med']:.5f} win>0.20={wa['win_frac_gt_020']:.5f} | "
            f"ctrl_g2: strat={c['strat_1s_w0']['mean_g2']:.3f} unstrat={c['unstrat_1s_w0']['mean_g2']:.3f} "
            f"poolDMW={c['pooled_dmw_w0']['mean_g2']:.3f} stratDMW={c['strat_dmw_w0']['mean_g2']:.3f}",
            flush=True,
        )

    pooled_ctrl = _pool_control_stats(list(runs_out.values()))
    return {
        "dataset": "Sycamore 2023 d=5 surface code",
        "runs": runs_out,
        "pooled_controls_summary": pooled_ctrl,
    }


def run_cohort_b_willow72_rep() -> Dict[str, Any]:
    print("\n=== COHORT B: Willow 72Q d=29 Linear Repetition Code (10.5281/zenodo.13273331) ===", flush=True)
    cache_dir = EXT_CACHE_ROOT / "willow72_rep_d29"
    cd_index = wio.read_remote_zip_cd(WILLOW72_REP_URL, cache_path=cache_dir / "_cd_index.json")

    runs_out: Dict[str, Any] = {}
    for basis, sample_id in COHORT_B_RUNS:
        run_tag = f"google_72Q_repetition_code_d29/{basis}/{sample_id}"
        run_key = f"{basis}/{sample_id}"
        ckpt_file = CKPT_DIR / f"cohortB_{basis}_{sample_id}.json"
        if ckpt_file.exists():
            print(f"  [CKPT] Loading Cohort B {run_key}", flush=True)
            runs_out[run_key] = json.loads(ckpt_file.read_text(encoding="utf-8"))
            continue

        t0 = time.time()
        print(f"  [FETCH+RUN] {run_key}...", flush=True)
        meta_p = _fetch_entry_checked(
            WILLOW72_REP_URL, cd_index, f"{run_tag}/metadata.json",
            cache_dir / basis / sample_id / "metadata.json",
        )
        dem_p = _fetch_entry_checked(
            WILLOW72_REP_URL, cd_index,
            f"{run_tag}/decoding_results/MWPM_decoder_with_RL_optimized_prior/error_model.dem",
            cache_dir / basis / sample_id / "error_model.dem",
        )
        b8_p = _fetch_entry_checked(
            WILLOW72_REP_URL, cd_index, f"{run_tag}/detection_events.b8",
            cache_dir / basis / sample_id / "detection_events.b8",
        )

        meta = json.loads(meta_p.read_text(encoding="utf-8"))
        dem = parse_stim_dem_text(dem_p.read_text(encoding="utf-8"))
        n_det = int(dem["n_det"])
        n_shots = int(meta["shots"])
        bulk = build_bulk_det_map(dem["coords"], n_det)
        T_bulk = len(bulk["bulk_ts"])
        if T_bulk != int(meta["cycles"]):
            raise ValueError(f"Unexpected repetition T_bulk={T_bulk} vs cycles={meta['cycles']}")
        t_starts = list(range(2, T_bulk - 3, 4))
        stab_types = [basis] * bulk["n_stab"]

        motifs = vp.enumerate_motifs(bulk["xy"], bulk["dists"])
        w_dem = v3.exact_dem_weights(dem["mechanisms"], bulk["det_map"], motifs, t0=10)

        ext = stream_b8_build_tables(
            b8_p, det_map=bulk["det_map"], n_det=n_det, n_shots=n_shots,
            motifs=motifs, t_starts=t_starts, chunk_shots=2000, w1_t_start=500,
        )
        anat = summarize_shot_and_window_anatomy(
            ext["shot_rates"], ext["win_sum_hist"], T_bulk=T_bulk,
            n_stab=bulk["n_stab"], n_windows_per_shot=len(t_starts),
        )
        stat = evaluate_tables_and_signals(
            ext["tabs"], ext["un"], motifs=motifs, xy=bulk["xy"], dists=bulk["dists"],
            stab_types=stab_types, w_dem_run=w_dem,
        )

        # Strictly independent W=1 diagnostic at t_bulk_idx = 500 (t=501..504)
        # Note: W=1 has N_tot=100k per motif, some high-activity strata have <500; CANONICAL min_stratum_n=500 applies identically.
        Z_w1 = ext["Z_w1_3d"]
        tabs_w1, un_w1 = vp.build_single_dataset_tables(Z_w1, motifs, [0], n_time_blocks=N_TIME_BLOCKS, act_edges=ACT_EDGES)
        fams = np.array([m["family"] for m in motifs])
        cm = fams == "C_distant_ctrl"
        crit_all = float(chi2.isf(0.05 / float(len(motifs)), 1))
        crit_200 = float(chi2.isf(0.05 / 200.0, 1))
        w1_strat = wc.xor2_g2_1sample_stratified_batch(
            tabs_w1[cm], w_null=0.0, refine_top_k=None,
            min_stratum_n=CFG["min_stratum_n"], boundary_eps=CFG["boundary_eps"],
            max_iter_h0=CFG["max_iter_h0"], max_iter_h1=CFG["max_iter_h1"],
        )
        w1_un = wc.xor2_g2_1sample_stratified_batch(
            un_w1[cm], w_null=0.0, refine_top_k=None,
            min_stratum_n=CFG["min_stratum_n"], boundary_eps=CFG["boundary_eps"],
            max_iter_h0=CFG["max_iter_h0"], max_iter_h1=CFG["max_iter_h1"],
        )
        w1_pool = wc.baseline_delta_method_wald_1sample(
            un_w1[cm], w_null=0.0, pseudocount=0.5, min_stratum_n=CFG["min_stratum_n"],
        )
        w1_dmw = wc.baseline_delta_method_wald_1sample(
            tabs_w1[cm], w_null=0.0, pseudocount=0.5, min_stratum_n=CFG["min_stratum_n"],
        )
        ctrl_w1 = {
            "t_bulk_start": 500,
            "n_shots": n_shots,
            "strat_1s_w0": _pack_ctrl_full(w1_strat["g2"], crit_all, crit_200),
            "unstrat_1s_w0": _pack_ctrl_full(w1_un["g2"], crit_all, crit_200),
            "pooled_dmw_w0": _pack_ctrl_full(w1_pool["g2"], crit_all, crit_200),
            "strat_dmw_w0": _pack_ctrl_full(w1_dmw["g2"], crit_all, crit_200),
        }

        elapsed = round(time.time() - t0, 2)
        entry = {
            "cohort": "willow72_d29_rep",
            "run_tag": run_tag,
            "basis": basis,
            "sample_id": sample_id,
            "n_windows": len(t_starts),
            "t_starts_summary": [t_starts[0], t_starts[-1], len(t_starts)],
            "t0_dem": 10,
            "elapsed_sec": elapsed,
            "file_sha256": {
                "metadata.json": _sha256_file(meta_p),
                "error_model.dem": _sha256_file(dem_p),
                "detection_events.b8": _sha256_file(b8_p),
            },
            **anat,
            **stat,
            "controls_200_w1_independent": ctrl_w1,
        }
        _atomic_write_json(ckpt_file, entry)
        runs_out[run_key] = entry
        sa, wa, c, cw1 = entry["shot_anatomy"], entry["window_anatomy"], entry["controls_200"], entry["controls_200_w1_independent"]
        print(
            f"  {run_key} ({elapsed:.1f}s): shots={sa['n_shots']} W={len(t_starts)} "
            f"sh_med={sa['med_rate']:.4f} sh>2x={sa['frac_gt_2x_med']:.5f} sh_max={sa['max_rate']:.4f} drift={sa['quartile_drift_ratio']:.3f} | "
            f"win>2x={wa['win_frac_gt_2x_med']:.5f} win>0.20={wa['win_frac_gt_020']:.5f} n>0.20={wa['n_windows_gt_020']} | "
            f"ctrl_W249: strat={c['strat_1s_w0']['mean_g2']:.3f} unstrat={c['unstrat_1s_w0']['mean_g2']:.3f} poolDMW={c['pooled_dmw_w0']['mean_g2']:.3f} stratDMW={c['strat_dmw_w0']['mean_g2']:.3f} | "
            f"ctrl_W1: strat={cw1['strat_1s_w0']['mean_g2']:.3f} unstrat={cw1['unstrat_1s_w0']['mean_g2']:.3f} poolDMW={cw1['pooled_dmw_w0']['mean_g2']:.3f}",
            flush=True,
        )

    pooled_w249 = _pool_control_stats(list(runs_out.values()), key_prefix="controls_200")
    pooled_w1 = _pool_control_stats(list(runs_out.values()), key_prefix="controls_200_w1_independent")
    return {
        "dataset": "Willow 72Q d=29 repetition code",
        "runs": runs_out,
        "pooled_controls_summary_w249": pooled_w249,
        "pooled_controls_summary_w1_independent": pooled_w1,
    }


def main() -> None:
    t_start = time.time()
    _run_guard_selftest()
    print("=== STARTUP: C99 Table Parity Self-Check ===", flush=True)
    verify_c99_table_parity()

    cohort_a = run_cohort_a_sycamore()
    cohort_b = run_cohort_b_willow72_rep()

    payload = {
        "track": "12_weft_qec",
        "stage": "post_audit3_external_ood_transfer",
        "prereg_path": "splits/EXTERNAL_OOD_PREREG.md",
        "canonical_config": dict(CFG),
        "elapsed_total_sec": round(time.time() - t_start, 2),
        "cohort_a_sycamore_d5": cohort_a,
        "cohort_b_willow72_rep29": cohort_b,
    }
    _atomic_write_json(OUT_PATH, payload)
    sz_mb = OUT_PATH.stat().st_size / (1024.0 * 1024.0)
    print(f"\nDONE run_external_ood_transfer -> {OUT_PATH} ({sz_mb:.2f} MB) in {payload['elapsed_total_sec']:.1f}s", flush=True)


if __name__ == "__main__":
    main()
