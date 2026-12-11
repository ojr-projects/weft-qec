# `weft-qec` *(Archived / Parked — Technical Note)*

> **Status (`2026-12-11`):** **PARKED / ARCHIVED** by PI decision — see [`KILL_REPORT.md`](KILL_REPORT.md).  
> **Summary:** While all statistical, external-transfer (`results/external_ood_transfer_results.json`), `R2`–`R7` domain-fit (`results/r2_r4_r5_r7_upgrades_results.json`), and pre-registered `R6 Route A` logical decoding (`results/r6_decoding_validation_results.json`) validations succeeded cleanly, the core Walsh–Hadamard parity-moment algebra independently exists in the 2022–2026 QEC literature (`Wagner 2022`, `Blume-Kohout & Young 2025`, `Takou & Brown 2025`, `Arms et al. 2025`, `Takou et al. 2026`, `Ye & Zhang 2026`, `Schwartzman-Nowik et al. 2026`), archival Willow/Sycamore datasets are burst-sparse, and the selective Order-4/temporal decoding edge over parity-relearned `SI1000` is modest (`−340` / `−0.23%` across `500,000` shots). The repository is preserved as an archived reproducible record rather than pursued as a standalone preprint.

---

## What `WEFT-QEC` Demonstrated

1. **Calibrated Finite-Sample Hypothesis Testing in Parity Space (`H1`, `R1`, `R2`, `R5`):** Complementing established parity-moment inversion on binary Pauli detector error models ($p_S = (1 - e^{-2w_S})/2$), `WEFT-QEC` uses exact Schur-complement constrained profile likelihood-ratio tests stratified across `(time_block x fixed_width_distant_half_activity)` (`d >= 4`), paired with a 4-detector witness barrier (`M_mix2`) and a ternary ($A = 3$) `{0, 1, leaked}` iterative proportional fitting extension. It maintains calibrated Type I error (`0/6,180` hits on a pairwise-only local Willow null; `0/2,000` on Sycamore controls) where `Arms et al. Alg. 4` (`12/6,180` local null, `197/2,000` Sycamore), pooled Wald (`8/6,180` local null), and fine-stratified Wald (`38/6,180` local null) inflate, while matching `Arms et al.` and `Takou & Brown` point estimates within `1.34 × 10⁻⁵`.
2. **Order-4 / Order-3 Attribution (`H3`, `R3`) & Undecomposed Physical Support (`R4`):** On surface-code lattices, $R_{4/3} = w_{1234} / w_{123}^{\text{eff}}$ separates expected four-body $Y$-error plaquettes from circuit-forbidden cross-round motifs ($\hat{p} = 0.00527$ / `0.00505` vs `0.000225` / `0.000190`), while undecomposed 15-term two-qubit Pauli Stim DEM verification confirms exact `240/1,236` support (`0` newly supported).
3. **Out-of-Sample Logical Decoding (`R6 Route A`):** On `500,000` held-out distance-7 shots (`PyMatching 2.4.0`, two-fold CV), adding WEFT-confirmed `O4/A4` hyperedges reduces errors across `9/10` runs (`0.294582 → 0.293902`, `−340` errors vs `base_pij`, $p = 1.85 \times 10^{-4}$; `−267` atop `RL`, $p = 2.00 \times 10^{-3}$), whereas composable Order-3 triples help `X` (`−373`) yet degrade `Z` (`+250`).

---

## Confirmatory Summary (`VAULT_FINAL` `r170..r250`, Route 1)

All primary confirmatory metrics below trace directly to [`results/vault_final_audit3_results.json`](results/vault_final_audit3_results.json) (`overall_go = True` for `{H1, H3, H4}`), governed by `[T12-S18]` ([`docs/audit/AUDIT_LOG_UPSTREAM_TRACK12.md`](docs/audit/AUDIT_LOG_UPSTREAM_TRACK12.md)). Primary evaluation covers one device and dataset (`google_105Q_surface_code_d3_d5_d7.zip`, patches `d7_at_q6_7` and `d5_at_q4_7` from `10.5281/zenodo.13273331`); during the closed `AUDIT 1–3` ledger, `72Q`, `6804040`, `repetition`, and `obs_flips_*` remained 100% sealed (`0` files). Separately afterwards under explicit PI authorisations, external OOD transfers (`splits/EXTERNAL_OOD_PREREG.md`) and two-fold `R6 Route A` decoding validation on `VAULT_FINAL` `obs_flips_actual.b8` (`splits/R6_DECODING_PREREG.md`) executed in `/tmp/` without modifying any locked files; **`72Q` surface-code archives (`set1`, `set2`) remain 100% permanently sealed (`0` files)**.

| Hypothesis | Scope & Pre-Registered Target | Confirmed `VAULT_FINAL` Result (`r170..r250`) | Key Scope & Caveat (`T12-S18`) |
|---|---|---|---|
| **`H1`** (O3 Calibration & O4 Inflation Bound) | `d7` & `d5` `C_distant_ctrl` (`2,000` tests/patch via `strat_1s_w0`) + `d7` `D4` Order-4 bound (`avg_mean_g2 <= 1.60`) | **`PASS`**: `d7_o3` `avg=0.9662`, `0/2,000` hits; `d5_o3` `avg=0.9715`, `0/2,000` hits (`4.30%` > `3.8415`); `d7_o4` `avg=1.1223 <= 1.60`, `excess/W=0.002398`, `max \|w4_hat\|=1.20e-6`, `0/1,000` hits `>= 20` | All `20/20` runs were burst-free (`CLEAN_OR_MILD`); `pooled_dmw_w0` is equally calibrated (`0/2,000`), so `VAULT_FINAL` confirms burst-free calibration (not burst-robustness or superiority over `pooled_dmw_w0`); `strat_dmw_w0` shows fine-stratification inflation; O4 is an inflation bound |
| **`H2`** (Cross-Basis `X` vs `Z` Pearson `r >= 0.90`) | Withdrawn post-`VAL_DEV`; logged descriptively only | **`WITHDRAWN / FAILED`**: Failed `0.90` on `d7 B1 Class I` in `3/4` `VAL_DEV` rounds (`r90, r130, r150`) and recurred in `4/5` `VAULT_FINAL` rounds (`r190..r250`: `0.7634, 0.7308, 0.5326, 0.4791`) | Individual Class I weights are unstable between `d7` acquisitions; post-hoc `E48` localization (`594`, `668`, cluster `28/34/35/38`) is descriptive observation only |
| **`H3`** ($R_{4/3}$ Separation on `r170`) | `X/r170` & `Z/r170` (`B=200` shot bootstrap): `D1 > 0.55`, `B2_quads < 0.45`, `diff CI_lo > 0.20` | **`PASS`**: `X/r170` `0.7628` vs `0.2504` (`CI [0.4918, 0.5348]`); `Z/r170` `0.7629` vs `0.2165` (`CI [0.5237, 0.5671]`) | Scoped to `1` pre-named round (`r170`), `25` `D1` vs `9` enclosing `B2_df` quads on `7` data qubits, shot-cluster bootstrap |
| **`H4`** (Top-10 `Class II` & Hotspots) | Frozen `DEV r50` top-10 `Class II` + stabs `0` & `26` (`crit48 = 10.752`, `>= 8/10` runs) | **`PASS`**: Top-10 `10/10` same-sign & `10/10` Bonf sig on `10/10` runs; `stab 0` `10/10` (`A4 10/10`); `stab 26` `9/10` (`Z/r170 9.95 < 10.752`, `A4 6/10`) | Stabs `13` (`6/10`) & `14` (`8/10`) and `RL_DEM` `Z` asymmetry (`4/10` same-sign) are descriptive no-claim context |

### Post-Confirmatory External OOD Transfer & `R2`/`R5`/`R6`/`R7` Summary

Authorized separately by the PI after `AUDIT 3` closed (`splits/EXTERNAL_OOD_PREREG.md`, `splits/R6_DECODING_PREREG.md`) without altering any of the 21 locked files:

| Study / Cohort | Scale & Comparator | Verified Result |
|---|---|---|
| **Sycamore 2023 `d=5`** (`zenodo.6804040`) | `10` runs, `2,000` controls | `strat_1s_w0 mean=1.0338` (`5.10%` body, `0/2,000` hits) vs `Arms Alg. 4` (`197/2,000`, `mean 5.8007`) and `strat_dmw_w0` (`1.1675`); `A1` med $\hat{p}=0.00388$ |
| **Willow 72Q `d=29` Rep** (`W=249` & `W=1`) | `4` runs (`24.9M` win/run), `800` controls | `strat_1s_w0` `0/800` on `W=249` & `W=1` vs `Arms Alg. 4` (`2/800` & `9/800`) and `pooled_dmw_w0` (`2/800` on `W=1`); `A1` med $\hat{p}=0.000360$; local $G^2 \le 35,810.3$ |
| **Pairwise Local Null (`R5`)** | `6,180` tests (`5 × 50k` Stim reps) | `strat_lrt 0/6,180`, `unstrat_lrt 0/6,180` vs `pooled_dmw 8/6,180`, `arms_alg4 12/6,180`, `strat_dmw 38/6,180` |
| **Out-of-Sample Decoding (`R6`)** | `10` `VAULT_FINAL` `d7` runs (`500k` shots, 2-fold CV) | `pij_plus_weft_o4_a4` (`0.293902`) improves `base_pij` (`0.294582`, −340 errors, $p = 1.85 \times 10^{-4}$, `9/10` runs) and `base_rl` (`0.298296`, −2,197); `O3+O4+A4` helps `X` yet harms `Z` |

---

## Verify Locked Artifact Digests

```bash
python3 scripts/verify_promotion_integrity.py
```
