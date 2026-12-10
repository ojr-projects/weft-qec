# `weft-qec` — Audit & Release State

- **Current Phase:** **`MODE C — M3 & M4 COMPLETE, READY FOR M5` (`AUDIT 3 VERIFIED` for `{H1, H3, H4}`)**
- **Upstream Lineage:** Promoted from [`ojr-projects/weft-hillclimb`](https://github.com/ojr-projects/weft-hillclimb) Track `12_weft_qec` (`WEFT-QEC`) at commit `15e04c8` (`AUDIT 3 VERIFIED` at `a92e7de`).
- **Vault Status:** `DEV` (`r01..r70`, open during `SANDBOX`), `VAL_DEV` (`r90..r150`, spent at `AUDIT 2`), **`VAULT_FINAL` (`r170..r250`, spent in one-shot `AUDIT 3` execution — NO FURTHER CONFIRMATORY USE)**; **`72Q`, Sycamore `6804040`, `repetition`, and `obs_flips_{predicted,actual}.b8` remain 100% permanently sealed** (`0` files).

---

## Confirmatory Audit Ledger (`AUDIT 1`–`AUDIT 3`)

| Audit Pass | Stage / Split | Verdict | Key Commit / Reference |
|---|---|---|---|
| **AUDIT 1, Pass 1** | `DEV` pre-unseal (`v0.4`) | **`NO-GO`** (`T12-S1`..`T12-S10`) | [`docs/audit/AUDIT_LOG_UPSTREAM_TRACK12.md`](docs/audit/AUDIT_LOG_UPSTREAM_TRACK12.md) |
| **AUDIT 1, Pass 2** | `DEV` freeze check (`v0.5`) | **`NO-GO`** (narrow: `T12-S11`, `T12-S12`; `T12-S1`–`T12-S10` closed) | [`docs/audit/AUDIT_LOG_UPSTREAM_TRACK12.md`](docs/audit/AUDIT_LOG_UPSTREAM_TRACK12.md) |
| **AUDIT 1, Pass 3** | `DEV` runner & lock diff (`f03307e`) | **`AUDIT 1 GO`** (`T12-S11`–`T12-S13` closed; `T12-S14` logged) | `45b1ba3` / [`docs/audit/HANDOFF_12_WEFT_QEC_AUDIT_1_PASS3.md`](docs/audit/HANDOFF_12_WEFT_QEC_AUDIT_1_PASS3.md) |
| **AUDIT 2** | `VAL_DEV` one-shot (`r90..r150`, `55fd2ac`) | **`overall_go = False` (NO-GO)** (`H1`, `H3`, `H4` pass; **`H2` failed `3/4` `d7 Class I` rounds**; `T12-S15`, `T12-S16`) | [`results/val_dev_audit2_results.json`](results/val_dev_audit2_results.json) |
| **AUDIT 3 Pre-Unseal** | Route 1 `VAULT_FINAL` freeze (`ffa32b6`) | **`AUDIT 3 PRE-UNSEAL GO`** (`T12-S15`, `T12-S16` closed; `T12-S17` logged) | `abfd83e` / [`docs/audit/HANDOFF_12_WEFT_QEC_VAULT_PREUNSEAL.md`](docs/audit/HANDOFF_12_WEFT_QEC_VAULT_PREUNSEAL.md) |
| **AUDIT 3 Final** | `VAULT_FINAL` one-shot (`r170..r250`, `dafb3f2`) | **`AUDIT 3 VERIFIED`** for `{H1, H3, H4}` (`overall_go = True`, `0` mismatches; `H2` descriptive `4/5` failure; `T12-S17` closed; **`T12-S18` logged**) | `a92e7de` / [`results/vault_final_audit3_results.json`](results/vault_final_audit3_results.json) |

---

## Binding Mode C Scope & Wording Steers (`[T12-S18]` `[WORDING]`)

These rules bind all Mode C drafting (`M1`–`M7`), figures, and package summaries unless explicitly marked `[WAIVED — O.J.R.]`:

1. **`(a)` `H2` on `VAULT_FINAL`:** State the outcome, not only the withdrawal: `d7` `B1` Class I cross-basis agreement is below `0.90` in `4/5` final-test rounds (`r190..r250`: `0.7634, 0.7308, 0.5326, 0.4791`), after `3/4` on `VAL_DEV`. Individual Class I weights are not stable between acquisitions on `d7`. Fable `E48` localization (`594`, `668`, cluster `28/34/35/38`) is post-hoc observation, not a confirmed result.
2. **`(b)` Exact literals:** The 48-test hotspot threshold is `crit48 = chi2.isf(0.05/48, 1) = 10.752` (never `10.73`). The `d5` control body fraction is `86/2,000 = 4.30%` (never `4.35%`).
3. **`(c)` What `H1` supports:** On the `20` `VAULT_FINAL` runs (`0` burst-active runs), `pooled_dmw_w0` is as well calibrated on controls (`d7` avg `0.9677`, `0/2,000`; `d5` `0.9697`, `0/2,000`) as stratified LRT. `VAULT_FINAL` therefore confirms calibration on burst-free runs; it does not show an advantage over `pooled_dmw_w0` and does not test burst robustness. The inflated baseline is `strat_dmw_w0` (fine stratification Neyman–Scott inflation). Order-4 remains an inflation bound (`avg_mean_g2 <= 1.60` binding at `mean_W = 51.0`), not nominal $\chi^2_1$ calibration.
4. **`(d)` `H3` and `H4` scope:** `H3` is `1` pre-named round (`r170`), `25` `D1` quads against `9` enclosing `B2_df` quads on `7` data qubits, with a shot-cluster bootstrap. `H4` hotspots are stabilizers `0` (`10/10`) and `26` (`9/10`, `A4 6/10`) only; stabilizers `13` (`6/10`) and `14` (`8/10`) are descriptive. `decoder_prior_characterization_vs_RL_DEM` shows `4/10` same-sign in every `Z` run and carries no claim.
5. **`(e)` Generality & literature:** One device and dataset (`d7_at_q6_7` and `d5_at_q4_7` patches). `72Q`, `6804040`, and `repetition` were never tested and stay sealed. Inspect Wagner et al. (*Quantum* 2022) directly before citing theorem-level details.

---

## Mode C Pipeline Tracker (`docs/MANUSCRIPT_PROTOCOL.md`)

- **M1** (Reference seed, outline, abstract `FIGURE_SPEC.md` §1): **Complete** (`manuscript/references_seed.md`, `manuscript/outline.md`, `manuscript/FIGURE_SPEC.md`, `manuscript/MANUSCRIPT_CHECKLIST.md`)
- **M2** (Claude Opus figures + mandatory `edfig1_governance`): **Complete** (`figures/fig1`–`fig4`, `figures/edfig1_governance`, `scripts/plot_*.py`, `manuscript/FIGURE_SPEC.md` §2; integrity `21/21 PASS`)
- **M3** (Full manuscript draft + Methods §4.1): **Complete** (`manuscript/draft.md`, ultra-brief 95-word §4.1 + `Extended Data Note 1`, `Tables 1–2`, `Supplementary Tables S1–S6`)
- **M4** (Independent big-picture sense check): **Complete** (`manuscript/review_m4_neon.md`; all 18 findings integrated into `manuscript/draft.md`)
- **M5** (Editorial & visual back-and-forth): *Ready / Next*
- **M6** (Dual independent reference verification): *Pending*
- **M6.5** (Single-PDF typesetting & layout audit): *Pending*
- **M7** (O.J.R. deep read & release / Zenodo DOI): *Pending*
