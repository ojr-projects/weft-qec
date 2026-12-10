# Pre-Registered Post-Confirmatory External OOD Transfer Protocol (`Extended Data Fig. 2`)

- **Governance Tier:** Post-`AUDIT 3` PI-authorized zero-tuning external out-of-distribution (OOD) transfer check (`Extended Data Fig. 2`), authorized by PI (O.J.R.) on 2026-12-10.
- **Strict Ledger Separation:** Strictly separate from the closed `AUDIT 1`–`AUDIT 3` confirmatory ledger (`AUDIT 3 VERIFIED` for `{H1, H3, H4}` on Willow 105Q; `H2` failed `VAL_DEV`/`VAULT_FINAL` and retired). All 21 locked confirmatory and governance artifacts checked by [`verify_promotion_integrity.py`](../scripts/verify_promotion_integrity.py) remain byte-for-byte untouched (`21/21` SHA256 parity).
- **Seal Status at Registration:** **0 syndrome bytes read or downloaded** from either Cohort A or Cohort B (only remote Zip64 central directories and public `metadata.json` / `properties.yml` / `.dem` headers inspected to verify run names, shot counts, cycle counts, and stabilizer geometries). All `obs_flips*` files (`obs_flips_actual.*`, `obs_flips_predicted*`) remain **100% permanently excluded** (`PermissionError` guard before every HTTP Range request and file read).
- **Zero Repo Contamination Rule:** Raw downloaded `.b8`, `.dem`, `metadata.json`, `properties.yml`, and compiled C shared objects are stored strictly outside the repository under `/tmp/weft_qec_ext_ood_cache/` so zero raw blobs or sealed external-vault filenames (`72q`, `6804040`, `repetition`, `obs_flips`) exist inside `/home/oliver/code/weft-qec`.

---

## 1. Exact Target Cohorts (Locked Prior to `.b8` Download)

### Cohort A — Google Sycamore 2023 `d=5` 2D Surface Code
- **Source:** Google Quantum AI *Nature* 2023 (`10.5281/zenodo.6804040`, archive `google_qec3v5_experiment_data.zip`).
- **Runs (`10` total):** `surface_code_b{X,Z}_d5_r{17,19,21,23,25}_center_5_5` (`X` and `Z` bases, rounds `R in {17, 19, 21, 23, 25}`).
- **Dimensions & Bulk Windows:** `50,000` shots per run, `24` bulk stabilizers (`d=5` 2D grid), bulk rounds `t = 1..R-1` (`T_bulk = R - 1`), non-overlapping 4-round bulk windows `t_starts = range(2, T_bulk - 3, 4)` (`W = 3, 4, 4, 5, 5` windows/shot for `r17..r25`).
- **Files Fetched per Run:** `properties.yml`, `detection_events.b8`, `circuit_detector_error_model.dem` (exact analytical `w_DEM` evaluated at `t0 = 6`). Zero `obs_flips*` or `measurements.b8` entries fetched.

### Cohort B — Google Willow 72-Qubit `d=29` 1D Repetition Code
- **Source:** Google Quantum AI *Nature* 2025 (`10.5281/zenodo.13273331`, archive `google_72Q_repetition_code_d29.zip`).
- **Runs (`4` total, spanning both bases and early/mid sequential epochs):** `google_72Q_repetition_code_d29/{X,Z}/sample_{00,50}`.
- **Dimensions & Bulk Windows:** `100,000` shots per run, `1,000` bulk cycles (`t = 1..1000`, verified identical 28-stabilizer `(x, y)` coordinates across all `1,000` rounds), yielding `100M` stabilizer-cycles per run and `t_starts = range(2, 1000 - 3, 4)` (`W = 249` non-overlapping 4-round bulk windows/shot = `24.9M` detector-windows per run).
- **Files Fetched per Run:** `metadata.json`, `detection_events.b8`, `decoding_results/MWPM_decoder_with_RL_optimized_prior/error_model.dem` (exact analytical `w_DEM` evaluated at `t0 = 10`; pure pairwise MWPM DEM with `w_DEM = 0` on all Order-3 motifs). Zero `obs_flips*` or `measurements.b8` entries fetched.

---

## 2. Frozen Zero-Tuning Method (`CANONICAL_CONFIG`)

1. **Inference & Stratification (`weft_qec_core.py`, byte-identical to `AUDIT 3`):**
   - Exact frozen `CANONICAL_CONFIG`: `act_edges = [0.02, 0.04, 0.06, 0.08, 0.10, 0.12, 0.14, 0.16, 0.18, 0.20, 0.24, 0.28, 0.35, 0.50]` (`15` fixed-width disjoint-half activity bins), `n_time_blocks = 4`, `s_max = 60`, `min_stratum_n = 500`, `boundary_eps = 1e-4`, `refine_top_k_o3 = 256`, `rao_pre_thresh = 2.0`, `max_iter_h0 = 80`, `max_iter_h1 = 80`.
   - Exact unmodified `v02_willow_dev_probe.enumerate_motifs(xy, dists)` generating `A1_same_3r`, `A2_same_gap`, `A3_nbr_3r`, `B1_spatial_t0`, `B2_spatiotemp_t01`, and `C_distant_ctrl` (`200` distant negative controls per run with `d >= 4.0` distant-witness stratification and `>= 3.0` fallback).
   - **Geometry counts verified from DEM headers:**
     - Sycamore `d=5` (`n_stab = 24`): `M3 = 632` motifs (`A1: 24`, `A2: 24`, `A3: 124`, `B1: 116`, `B2: 144`, `C_distant_ctrl: 200`), `min_rem(C) = 2`, `med_rem(C) = 5.0`.
     - Willow 72Q `d=29` repetition (`n_stab = 28`): `M3 = 773` motifs (`A1: 28`, `A2: 28`, `A3: 158`, `B1: 155`, `B2: 204`, `C_distant_ctrl: 200`), `min_rem(C) = 2`, `med_rem(C) = 7.0`.

---

## 3. Pre-Registered Evaluation Metrics

1. **Shot-Level & 4-Round Window-Level Burst / Drift Anatomy:**
   - Shot-level (`compute_burst_anatomy` matching `v05`): `mean_rate`, `med_rate`, `p99`, `p999`, `max_rate`, `frac_gt_2x_med`, `frac_gt_4x_med`, `quartile_drift_ratio`.
   - Window-level across all `n_shots * W` 4-round bulk windows: `med_win_rate`, `p99_win_rate`, `p999_win_rate`, `max_win_rate`, `win_frac_gt_2x_med`, `win_frac_gt_4x_med`, `win_frac_gt_10x_med`, `win_frac_gt_020`, `n_windows_gt_020`, plus exact 15-bin window-rate histogram aligned to `CANONICAL_ACT_EDGES`.
2. **Primary Distant-Control Calibration & 4-Way Competitor Contrast (`C_distant_ctrl`, `200`/run):**
   - Side-by-side evaluation of `strat_1s_w0` (WEFT-QEC stratified profile-LRT), `unstrat_1s_w0` (unstratified profile-LRT), `pooled_dmw_w0` (pooled delta-method Wald), and `strat_dmw_w0` (fine-stratified delta-method Wald).
   - Metrics: `mean_g2`, `n_gt_384` (exact `chi2.isf(0.05, 1) = 3.841458820694124`), `max_g2`, `emp_q999`, `hits_bonf` at `crit_all = chi2.isf(0.05 / M_motifs, 1)` and `hits_bonf_200` at `crit200 = chi2.isf(0.05 / 200, 1)`.
   - Also record diagnostic stratification breakdown separating `C_distant_ctrl` motifs with `len(rem_stabs) >= 5` vs `< 5` (primary remains all `200` controls).
3. **Cohort B Single-Window Independence Diagnostic (`W = 1`):**
   - Evaluate `t_starts = [500]` (`100,000` strictly independent shots, 1 window/shot) on all 4 Cohort B runs with the exact same 4 control estimators to separate live burst-confounding effects from within-shot temporal correlation across `W = 249` pooled windows.
4. **Descriptive Beyond-DEM Physical Signal Discovery:**
   - Evaluate `strat_1s_wDEM` (`w_null = w_DEM` on Sycamore; `w_null = 0` on 72Q repetition) across `A1_same_3r` (single-stabilizer 3-round persistence hotspots at `crit_stab = chi2.isf(0.05 / n_stab, 1)`), `A2_same_gap`, `B1_spatial_t0`, and `B2_spatiotemp_t01` (with `Class I` `w_DEM > 1e-9` vs `Class II` `w_DEM <= 1e-9` breakdown on Sycamore).

---

## 4. One-Shot Execution Command

```bash
/home/oliver/micromamba/envs/chimera/bin/python scripts/run_external_ood_transfer.py
```

Outputs saved atomically (`allow_nan=False`) to `results/external_ood_transfer_results.json`.
