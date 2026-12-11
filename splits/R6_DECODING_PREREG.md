# Pre-Registered Post-Confirmatory Logical Decoding Validation (`R6 Route A`)

- **Governance Tier:** Post-`AUDIT 3` PI-authorised logical decoding validation (**`R6 Route A`**), explicitly authorised by PI (Oliver J. Rimington) on 2026-12-11 (`"Option 1 I think we must"`).
- **Strict Ledger Separation:** Strictly separate from the closed `AUDIT 1`–`AUDIT 3` confirmatory syndrome-tomography ledger (`AUDIT 3 VERIFIED` for `{H1, H3, H4}` on Willow 105Q; `H2` failed `VAL_DEV`/`VAULT_FINAL` and was withdrawn) and from `splits/EXTERNAL_OOD_PREREG.md`. All 21 locked confirmatory and governance files checked by [`verify_promotion_integrity.py`](../scripts/verify_promotion_integrity.py) remain byte-for-byte untouched (`21/21` SHA256 parity).
- **Remaining Permanent Seals:** The external `google_72Q_surface_code_d3_d5_set1.zip` and `set2.zip` archives remain 100% sealed and untested. All raw downloads and `.b8` files for `R6 Route A` reside strictly outside the repository under `/tmp/weft_qec_r6_cache/` so zero raw blobs or `obs_flips` filenames exist inside `/home/oliver/code/weft-qec` (preserving `0` forbidden filenames in `verify_promotion_integrity.py`).
- **Pre-Registration Seal at Commit Time:** At the commit of this document and `scripts/run_r6_decoding_validation.py`, **zero `VAULT_FINAL` (`r170`–`r250`) `obs_flips_actual.b8` or `obs_flips_predicted.b8` bytes have been downloaded or read**. Pipeline design and sanity checks were executed strictly on `DEV` (`r50`, `r70`) prior to unsealing `VAULT_FINAL` observables.

---

## 1. Target Experimental Cohort & Zero-Overfitting Cross-Validation

- **Source Archive:** Google Quantum AI 105-qubit Willow surface-code dataset (`10.5281/zenodo.13273331`, `google_105Q_surface_code_d3_d5_d7.zip`).
- **Runs (`10` total, `500,000` shots):** Distance-7 patch `d7_at_q6_7`, both bases (`X`, `Z`), all five `VAULT_FINAL` cycle depths `r in {170, 190, 210, 230, 250}` (`50,000` shots/run).
- **2-Fold Out-of-Sample Shot Cross-Validation (per run):**
  - Fold 0: train exclusively on shots `0..24,999` (`detection_events.b8` ONLY); evaluate logical decoding exclusively on disjoint shots `25,000..49,999`.
  - Fold 1: train exclusively on shots `25,000..49,999` (`detection_events.b8` ONLY); evaluate logical decoding exclusively on disjoint shots `0..24,999`.
  - **Zero label leakage:** `obs_flips_actual.b8` is never accessed during training-fold parameter estimation or hyperedge selection. Out-of-sample predictions from Fold 0 and Fold 1 are concatenated across all `50,000` shots per run for evaluation.

---

## 2. Frozen Estimator & DEM Augmentation Specification

1. **Candidate Space & Composable Decomposition:**
   - Candidate Order-3 motifs (`M3 = 1,236` partitioned by `A1_same_3r`, `A2_same_gap`, `A3_nbr_3r`, `B1_spatial_t0`, `B2_spatiotemp_t01`; excluding `C_distant_ctrl`) and Order-4 quads (`M4 = 275` deduplicated quads `D1`, `D2_*` excluding `D4_distant_ctrl4`, plus `48` `A4_same_4r` 4-round same-stabiliser temporal quads).
   - **Strict circuit-forbidden (`w_DEM == 0`) filter:** Exclude any motif or quad whose test-round (`t0 = 10`) detector set is a subset of any positive-probability error mechanism in the reference `SI1000` DEM.
   - **Schwartzman-Nowik et al. (`2611.06605`) pair-of-edges composition (`e1 ^ e2`):** Retain only candidates admitting at least one decomposition into two existing base graphlike edges/singletons (`(1, 2)` for Order-3; `(2, 2)` for Order-4) whose XOR logical-observable `L0` flip parity is invariant across all valid decompositions.
   - **Decomposed DEM insertion rule:** For each selected translation-invariant template with estimated positive probability `p_hat` (`1e-7 < p_hat < 0.45`), instantiate across bulk rounds `t in 1..R-2-max_dt` (if absent from base mechanisms) and distribute `p_split = p_hat / len(decomps)` equally across all valid `e1 ^ e2` decompositions using `error(p_split) ... ^ ...`.

2. **Unsupervised Time-Pooled Parity Base Re-Learning (`base_pij`):**
   - Starting from the exact `SI1000` DEM mechanism topology, re-estimate bulk-round mechanism probabilities (`1 <= t_min` and `t_max <= R - 2`, preserving circuit temporal boundaries untouched) via translation-invariant time-pooled Walsh–Hadamard parity inversion with top-down subtraction (`order 4 -> 3 -> 2 -> 1`, clamped to `[1e-6, 0.45]`) on the training fold's `detection_events.b8`.

3. **Exact 9 Frozen Decoding Arms (`PyMatching 2.4.0`, `enable_correlations=True`):**
   1. `base_si1000`: Unmodified `correlated_matching_decoder_with_si1000_prior/error_model.dem`.
   2. `base_rl`: Unmodified `correlated_matching_decoder_with_rl_optimized_prior/error_model.dem`.
   3. `base_pij`: Unsupervised parity-relearned `SI1000` DEM (zero added hyperedges).
   4. `rl_plus_weft_o4_a4`: `base_rl` + confirmed circuit-forbidden composable Order-4 `D2` (`G2 >= 14.010`, `w_hat > 0`) and `A4` (`G2 >= 10.752`, `w_hat > 0`) hyperedges from `WEFT-QEC` stratified profile LRT (`CANONICAL_CONFIG`, `min_stratum_n = 500`, `boundary_eps = 1e-4`).
   5. `rl_plus_weft_o3_o4_a4`: `base_rl` + confirmed circuit-forbidden composable Order-3 (`G2 >= 16.850`, `w_hat > 0`) + Order-4 `D2`/`A4` hyperedges.
   6. `pij_plus_weft_o4_a4`: `base_pij` + confirmed circuit-forbidden composable Order-4 `D2`/`A4` hyperedges.
   7. `pij_plus_weft_o3_o4_a4`: `base_pij` + confirmed circuit-forbidden composable Order-3 + Order-4 `D2`/`A4` hyperedges.
   8. `pij_plus_arms_o3_o4_a4`: `base_pij` + circuit-forbidden composable Order-3 (`Z_Arms^2 >= 16.850`, `w_hat > 0`) + Order-4 `D2` (`Z_Arms^2 >= 14.010`, `w_hat > 0`) + `A4` (`Z_Arms^2 >= 10.752`, `w_hat > 0`) hyperedges selected by `Arms et al.` Beta(1,1) parity `Z`-test.
   9. `pij_plus_loose_o3_o4_a4`: `base_pij` + uncalibrated loose-threshold circuit-forbidden composable Order-3 (`p_hat >= 1e-4`) + Order-4 `D2`/`A4` (`p_hat >= 5e-5`) hyperedges using `Arms et al.` plug-in rates (benchmarking low-threshold augmentation per `2611.06605`).

4. **Sanity Reference Check:**
   - Also compute logical error rate of Google's archived `obs_flips_predicted.b8` (for `si1000` and `rl_optimized` priors) alongside exact shot agreement with `PyMatching(enable_correlations=True)` on `base_si1000` and `base_rl`.

---

## 3. Pre-Registered Evaluation Metrics (Descriptive Out-of-Sample Reporting)

- **Per-run metrics:** Out-of-sample LER (`errors / 50,000`), relative $\Delta\mathrm{LER}$ against `base_pij`, `base_rl`, and `base_si1000`, exact two-sided McNemar discordant pairs `(fixed, broken)` and exact binomial $p$-value, mean added templates and DEM error instructions per fold, and decode wall time.
- **Pooled-basis & error-suppression-rate metrics (across `r in {170, 190, 210, 230, 250}` per basis):** Pooled LER (`total_errors / 250,000`), pooled relative $\Delta\mathrm{LER}$, pooled McNemar test, and fitted logical error per round $\epsilon_L$ via inverse-variance weighted linear regression of $\ln(1 - 2 P_L(r)) = r \ln(1 - 2\epsilon_L) + b$.
- **Commitment to honest reporting:** All 9 arms and all per-run outcomes are reported transparently in `results/r6_decoding_validation_results.json` and the manuscript without post-hoc arm pruning or threshold tuning on `VAULT_FINAL`.

---

## 4. Pre-Registration & One-Shot Execution Commands

```bash
# Step A (sanity check strictly on DEV before fetching VAULT_FINAL observables):
/home/oliver/micromamba/envs/chimera/bin/python -u scripts/run_r6_decoding_validation.py --split dev --out /tmp/weft_qec_r6_cache/dev_selftest.json

# Step B (one-shot VAULT_FINAL execution after committing pre-reg & script):
/home/oliver/micromamba/envs/chimera/bin/python -u scripts/run_r6_decoding_validation.py --split vault_final --confirm-r6-prereg
```
