# `weft-qec`

**Exact Pure Order-3 and Order-4 Walsh–Hadamard Möbius Profile Likelihood Ratio Tests and Distant-Witness Burst Stratification for Quantum Error Correction Syndromes.**

> Originated in the [`weft-hillclimb`](https://github.com/ojr-projects/weft-hillclimb) program (`Track 12: 12_weft_qec`) and promoted to this standalone repository after clearing independent read-only statistical and code audits (`AUDIT 1`–`AUDIT 3`, `AUDIT 3 VERIFIED` for `{H1, H3, H4}` at `ojr-projects/weft-hillclimb@a92e7de` / `15e04c8`).

---

## What `WEFT-QEC` Solves

1. **Primal–Dual Möbius Duality on Binary Pauli Detector Error Models (DEMs):** Standard circuit-level Pauli DEMs are $\mathbb{F}_2$ (XOR) convolutions of independent fault hyperedges rather than primal log-linear Gibbs models. A primal three-way log-linear interaction $\theta_{123}$ is strongly nonzero even on a pure pairwise XOR triangle and explodes under 1-body/2-body miscalibration. Transforming into Walsh–Hadamard parity-moment dual space ($C = H_{2^k} p$) isolates exact pure $k$-body XOR hyperedge parameters ($w_{123}$, $w_{1234}$) that vanish identically under arbitrary lower-order miscalibration.
2. **Exact Constrained Profile LRT & Collider-Free Burst Stratification (`H1`):** Under rare $(1,1,1)$ Poisson skew and global drift or cosmic-ray bursts, marginal Wald estimators fail or inflate, while conditioning on total syndrome weight in the tested window induces severe Berkson collider bias. `WEFT-QEC` uses exact Schur-complement constrained profile likelihood-ratio tests stratified across `(time_block x fixed_width_distant_half_activity)` (`d >= 4`), paired with a 4-detector witness barrier (`M_mix2`) and a ternary ($A = 3$) `{0, 1, leaked}` iterative proportional fitting extension.
3. **Order-4 / Order-3 Attribution ($R_{4/3}$) & Persistent Hardware Signatures (`H3`, `H4`):** On surface-code stabilizer lattices, $R_{4/3} = w_{1234} / w_{123}^{\text{eff}}$ cleanly separates expected four-body $Y$-error plaquettes from circuit-forbidden cross-round multi-body motifs, while stratified 1-sample profile LRTs recover reproducible circuit-forbidden triples and persistent single-stabilizer temporal hotspots.

---

## Confirmatory Summary (`VAULT_FINAL` `r170..r250`, Route 1)

All metrics below trace directly to [`results/vault_final_audit3_results.json`](results/vault_final_audit3_results.json) (`overall_go = True` for `{H1, H3, H4}`), governed by the binding scope in `[T12-S18]` ([`docs/audit/AUDIT_LOG_UPSTREAM_TRACK12.md`](docs/audit/AUDIT_LOG_UPSTREAM_TRACK12.md)). Primary confirmatory evaluation covers one device and dataset (`google_105Q_surface_code_d3_d5_d7.zip`, patches `d7_at_q6_7` and `d5_at_q4_7` from `10.5281/zenodo.13273331`); `72Q` surface-code archives (`set1`, `set2`) and all `obs_flips_*` files remain 100% permanently sealed (`0` files).

| Hypothesis | Scope & Pre-Registered Target | Confirmed `VAULT_FINAL` Result (`r170..r250`) | Key Scope & Caveat (`T12-S18`) |
|---|---|---|---|
| **`H1`** (O3 Calibration & O4 Inflation Bound) | `d7` & `d5` `C_distant_ctrl` (`2,000` tests/patch via `strat_1s_w0`) + `d7` `D4` Order-4 bound (`avg_mean_g2 <= 1.60`) | **`PASS`**: `d7_o3` `avg=0.9662`, `0/2,000` hits; `d5_o3` `avg=0.9715`, `0/2,000` hits (`4.30%` > `3.84`); `d7_o4` `avg=1.1223 <= 1.60`, `excess/W=0.002398`, `max \|w4_hat\|=1.20e-6`, `0/1,000` hits `>= 20` | All `20/20` runs were burst-free (`CLEAN_OR_MILD`); `pooled_dmw_w0` is equally calibrated (`0/2,000`), so `VAULT_FINAL` confirms burst-free calibration (not burst-robustness or superiority over `pooled_dmw_w0`); `strat_dmw_w0` shows fine-stratification inflation; O4 is an inflation bound |
| **`H2`** (Cross-Basis `X` vs `Z` Pearson `r >= 0.90`) | Withdrawn post-`VAL_DEV`; logged descriptively only | **`WITHDRAWN / FAILED`**: Failed `0.90` on `d7 B1 Class I` in `3/4` `VAL_DEV` rounds (`r90, r130, r150`) and recurred in `4/5` `VAULT_FINAL` rounds (`r190..r250`: `0.7634, 0.7308, 0.5326, 0.4791`) | Individual Class I weights are unstable between `d7` acquisitions; post-hoc `E48` localization (`594`, `668`, cluster `28/34/35/38`) is descriptive observation only |
| **`H3`** ($R_{4/3}$ Separation on `r170`) | `X/r170` & `Z/r170` (`B=200` shot bootstrap): `D1 > 0.55`, `B2_quads < 0.45`, `diff CI_lo > 0.20` | **`PASS`**: `X/r170` `0.7628` vs `0.2504` (`CI [0.4918, 0.5348]`); `Z/r170` `0.7629` vs `0.2165` (`CI [0.5237, 0.5671]`) | Scoped to `1` pre-named round (`r170`), `25` `D1` vs `9` enclosing `B2_df` quads on `7` data qubits, shot-cluster bootstrap |
| **`H4`** (Top-10 `Class II` & Hotspots) | Frozen `DEV r50` top-10 `Class II` + stabs `0` & `26` (`crit48 = 10.752`, `>= 8/10` runs) | **`PASS`**: Top-10 `10/10` same-sign & `10/10` Bonf sig on `10/10` runs; `stab 0` `10/10` (`A4 10/10`); `stab 26` `9/10` (`Z/r170 9.95 < 10.752`, `A4 6/10`) | Stabs `13` (`6/10`) & `14` (`8/10`) and `RL_DEM` `Z` asymmetry (`4/10` same-sign) are descriptive no-claim context |

### Post-Confirmatory External OOD Transfer (`Extended Data Fig. 2`)

Authorized separately by the PI after `AUDIT 3` closed (`splits/EXTERNAL_OOD_PREREG.md`, `dc05636` -> `scripts/run_external_ood_transfer.py`, `30fb235`) without altering any of the 21 locked files:

| Cohort & Slice | Scope & Scale | Verified External Transfer Result (`CANONICAL_CONFIG`, Zero Retuning) |
|---|---|---|
| **Sycamore 2023 `d=5` Surface Code** (`zenodo.6804040`) | `10` runs (`X`/`Z` × `r17..r25`), `50k` shots, `24` bulk stabilizers, `2,000` controls | `strat_1s_w0 mean=1.0338` (`5.10%` body, `0/2,000` Bonf hits) vs `strat_dmw_w0 1.1675` (`7.00%`); burst-sparse (`shot > 2x med <= 0.00082`); `A1` `100%` pos (`med w_hat=0.003894`, `22–24/24` sig, max `830.2`) |
| **Willow 72Q `d=29` Repetition Code** (`W=249`, `zenodo.13273331`) | `4` runs (`X`/`Z` × `sample_{00,50}`), `100k` shots × `1,000` cycles = `24.9M` windows/run, `800` controls | `strat_1s_w0 mean=1.0614` (`5.50%`, `0/800` hits) vs `strat_dmw_w0 1.1304` (`6.25%`); transient 4r spikes `<= 0.006%`; `A1` drops ~10× (`med 0.000360`, `28/28` sig up to `33,043.5`), local signals reach `35,810.3` (>3,000× control max) |
| **Willow 72Q Sparse `W=1` Slice** | Cycle `500` single window (`100k` indep. shots/run), `800` controls | `strat_1s_w0` holds `0/800` hits (`max 11.780`), whereas `pooled_dmw_w0` leaks `2/800` full-scan Bonf hits (`max 22.559`) and `strat_dmw_w0` collapses (`mean 0.7416`, `1.75%` body) |

---

## Repository Layout & Provenance Integrity

- `scripts/` — Frozen `v0.1`–`v0.5` confirmatory pipeline and C99 bitplane scanner (`bitplane_popcnt.c`) copied byte-identically from `weft-hillclimb@15e04c8`, plus `verify_promotion_integrity.py`. *(Note: historical Track 12 scripts resolve paths relative to their original monorepo depth and are kept byte-identical to preserve SHA256 audit locks; Mode C plotting scripts operate on `results/` and `results/manuscript_plot_cache_raw_diagnostics.json`.)*
- `splits/` — Disjoint acquisition-run split protocol, `VAL_DEV` & `VAULT_FINAL` pre-registrations, and SHA256 lock manifests (`LOCK_SHA256.txt`, `LOCK_VAULT_FINAL_SHA256.txt`).
- `results/` — All `v0.1`–`v0.5` synthetic and real-hardware outputs (`val_dev_audit2_*.json`, `vault_final_audit3_*.json`, `frozen_dev_manifest_v05.json`) plus `manuscript_plot_cache_raw_diagnostics.json` (`339 KB` read-only cache across all `44` unsealed runs).
- `docs/audit/` — Verbatim upstream audit log ([`AUDIT_LOG_UPSTREAM_TRACK12.md`](docs/audit/AUDIT_LOG_UPSTREAM_TRACK12.md)), all six handoff documents, and post-promotion [`AUDIT_LOG.md`](docs/audit/AUDIT_LOG.md).
- `docs/origin/` — Original Track 12 ideation intake, brief, pre-execution evaluation, and upstream status snapshot.
- `manuscript/` & `figures/` — Mode C manuscript preparation workspace (`M1`–`M7`, governed by [`docs/MANUSCRIPT_PROTOCOL.md`](docs/MANUSCRIPT_PROTOCOL.md)).

### Verify Locked Artifact Digests

```bash
python3 scripts/verify_promotion_integrity.py
```
