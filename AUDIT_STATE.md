# `weft-qec` — Audit & Release State

- **Current Phase:** **`MODE C — M6 CLOSED (Neon + Opus) & M6.5 PDF BUILD COMPLETE -> AWAITING O.J.R. M7 DEEP READ` (`AUDIT 3 VERIFIED` for `{H1, H3, H4}` + post-`AUDIT 3` external transfer)**
- **Upstream Lineage:** Promoted from [`ojr-projects/weft-hillclimb`](https://github.com/ojr-projects/weft-hillclimb) Track `12_weft_qec` (`WEFT-QEC`) at commit `15e04c8` (`AUDIT 3 VERIFIED` at `a92e7de`).
- **Vault Status:** `DEV` (`r01..r70`, open during `SANDBOX`), `VAL_DEV` (`r90..r150`, spent at `AUDIT 2`), **`VAULT_FINAL` (`r170..r250`, spent in one-shot `AUDIT 3` execution — NO FURTHER CONFIRMATORY USE)**. Throughout the entire closed `AUDIT 1`–`AUDIT 3` confirmatory ledger, **`72Q`, Sycamore `6804040`, `repetition`, and `obs_flips_{predicted,actual}.b8` remained 100% sealed (`0` files)**. On 2026-12-10, under separate PI authorization (`splits/EXTERNAL_OOD_PREREG.md`, `dc05636`), a zero-tuning post-confirmatory OOD check ran once (`30fb235`) on Sycamore `d=5` (`6804040`) and Willow 72Q `d=29` repetition (`13273331`) strictly outside the closed `AUDIT 3` ledger (raw downloads cached in `/tmp/` only); **`72Q` surface-code archives (`set1`, `set2`) and all `obs_flips*` files remain 100% permanently sealed (`0` files)** and `verify_promotion_integrity.py` remains `21/21` PASS.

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

## Post-`AUDIT 3` PI-Authorized External OOD Transfer (`Figure 5`)

- **Authorization & Separation:** Explicitly authorized by PI (O.J.R.) on 2026-12-10 strictly **after** `AUDIT 3` closed and **strictly separate** from the `AUDIT 3` confirmatory ledger (`21/21` locked confirmatory digests unchanged). Clarifies `[T12-S18](e)` two-tier scope: primary confirmatory claims stay Willow 105Q-only; external OOD cohorts test zero-tuning generalization while `72Q` surface-code sets and `obs_flips*` remain sealed.
- **Pre-Registration & One-Shot Execution:** [`splits/EXTERNAL_OOD_PREREG.md`](splits/EXTERNAL_OOD_PREREG.md) (`dc05636`, committed before downloading any `.b8` bytes) → [`scripts/run_external_ood_transfer.py`](scripts/run_external_ood_transfer.py) → [`results/external_ood_transfer_results.json`](results/external_ood_transfer_results.json) (`30fb235`, exact `0`-diff C99 parity check).
- **Verified Summary:** Sycamore `d=5` (`10` runs, `2,000` controls): `strat_1s_w0 mean=1.0338`, `5.10%` body, `0/2,000` hits; `strat_dmw_w0 mean=1.1675`, `7.00%`; `A1` `100%` positive (`med w_hat=0.003894`, `22–24/24` sig). Willow 72Q `d=29` rep (`4` runs, `W=249` = `24.9M` windows/run, `800` controls): `strat_1s_w0 mean=1.0614`, `5.50%`, `0/800` hits; sparse `W=1` (`100k` indep. shots): `pooled_dmw_w0` leaks `2/800` Bonf hits (`max 22.559`) and `strat_dmw_w0` collapses (`0.7416`) while `strat_1s_w0` holds `0/800` (`max 11.780`); `A1` drops ~10× (`med 0.000360`, `28/28` sig across `594.8–33,043.5`, per-run maxima `23,705.4–33,043.5`), local signals reach `35,810.3` (>3,000× control max). Both cohorts remain shot-level burst-sparse (`frac_gt_2x_med < 0.005`).

---

## Binding Mode C Scope & Wording Steers (`[T12-S18]` `[WORDING]`)

These rules bind all Mode C drafting (`M1`–`M7`), figures, and package summaries unless explicitly marked `[WAIVED — O.J.R.]`:

1. **`(a)` `H2` on `VAULT_FINAL`:** State the outcome, not only the withdrawal: `d7` `B1` Class I cross-basis agreement is below `0.90` in `4/5` final-test rounds (`r190..r250`: `0.7634, 0.7308, 0.5326, 0.4791`), after `3/4` on `VAL_DEV`. Individual Class I weights are not stable between acquisitions on `d7`. Fable `E48` localization (`594`, `668`, cluster `28/34/35/38`) is post-hoc observation, not a confirmed result.
2. **`(b)` Exact literals:** The 48-test hotspot threshold is `crit48 = chi2.isf(0.05/48, 1) = 10.752` (never `10.73`). The `d5` control body fraction is `86/2,000 = 4.30%` (never `4.35%`).
3. **`(c)` What `H1` supports:** On the `20` `VAULT_FINAL` runs (`0` burst-active runs), `pooled_dmw_w0` is as well calibrated on controls (`d7` avg `0.9677`, `0/2,000`; `d5` `0.9697`, `0/2,000`) as stratified LRT. `VAULT_FINAL` therefore confirms calibration on burst-free runs; it does not show an advantage over `pooled_dmw_w0` and does not test burst robustness. The inflated baseline is `strat_dmw_w0` (fine stratification Neyman–Scott inflation). Order-4 remains an inflation bound (`avg_mean_g2 <= 1.60` binding at `mean_W = 51.0`), not nominal $\chi^2_1$ calibration.
4. **`(d)` `H3` and `H4` scope:** `H3` is `1` pre-named round (`r170`), `25` `D1` quads against `9` enclosing `B2_df` quads on `7` data qubits, with a shot-cluster bootstrap. `H4` hotspots are stabilizers `0` (`10/10`) and `26` (`9/10`, `A4 6/10`) only; stabilizers `13` (`6/10`) and `14` (`8/10`) are descriptive. `decoder_prior_characterization_vs_RL_DEM` shows `4/10` same-sign in every `Z` run and carries no claim.
5. **`(e)` Generality & literature:** Primary confirmatory claims derive from one device and dataset (`d7_at_q6_7` and `d5_at_q4_7` patches). Throughout `AUDIT 1`–`AUDIT 3`, `72Q`, `6804040`, and `repetition` were never tested and stayed sealed; subsequently, under separate 2026-12-10 PI authorization (`dc05636`), `6804040` `d=5` and `72Q` `d=29` repetition were evaluated strictly as a post-confirmatory OOD transfer, while `72Q` surface-code sets and `obs_flips*` remain permanently sealed. Inspect Wagner et al. (*Quantum* 2022) directly before citing theorem-level details.

---

## Mode C Pipeline Tracker (`docs/MANUSCRIPT_PROTOCOL.md`)

- **M1** (Reference seed, outline, abstract `FIGURE_SPEC.md` §1): **Complete** (`manuscript/references_seed.md`, `manuscript/outline.md`, `manuscript/FIGURE_SPEC.md`, `manuscript/MANUSCRIPT_CHECKLIST.md`)
- **M2** (Claude Opus figures + mandatory `edfig1_governance`): **Complete** (`figures/fig1`–`fig4`, `figures/edfig1_governance`, `scripts/plot_*.py`, `manuscript/FIGURE_SPEC.md` §2; integrity `21/21 PASS`; **re-gen round complete**; promoting `edfig2_external_ood` → Main `Figure 5` (`figures/fig5_external_ood.{pdf,png}`) queued in `M5`)
- **M3** (Full manuscript draft + Methods §4.1 + post-`AUDIT 3` OOD integration): **Complete** (`manuscript/draft.md`, ultra-brief single-paragraph §4.1 + `Extended Data Note 1`, `Tables 1–3`, `Supplementary Tables S1–S7`)
- **M4** (Independent big-picture sense check): **Complete (Round 1 + Round 2)** (`manuscript/review_m4_neon.md`, `manuscript/review_m4_neon_round2.md`; all findings integrated into `manuscript/draft.md` & `manuscript/FIGURE_SPEC.md`)
- **M5** (Editorial & visual back-and-forth): **Complete** (`manuscript/m5_triage.md`, `draft.md` §§2.3–2.4 compliant, and Opus §2.4 figure-legend pass `62e04f1` visually verified across all 6 PNGs; integrity `21/21`, 0 sealed-vault files)
- **M6** (Dual independent reference verification): *Neon check complete* (`manuscript/refcheck_neon.md`: `PASS WITH MINOR FIXES`, `18/18` DOIs verified, `[13]` Wagner et al. 2022 + `[6]` Arms et al. 2025 + `[1]`–`[3]` Nature OA directly inspected, paywall triage = `NONE` needing gathering, `[5]`/`[12]`/`[4]`/`[6]`/`[14]`/`[16]` precision edits folded into `draft.md`) → *Opus check complete* (`manuscript/refcheck_opus.md`: `GO`; [6] Arms et al. now cited for radiation/TLS-like events on the same 72-qubit release; [13] credited for Walsh–Hadamard parity space; all P1/P2 folded into `draft.md`) → **M6 CLOSED**
- **M6.5** (Single-PDF typesetting & layout audit): **COMPLETE** — `scripts/build_manuscript_pdf.py` → `manuscript/WEFT_QEC_manuscript.pdf` (30 pp., tectonic + `MANUSCRIPT_PREAMBLE.tex`; §§2.2–2.4 lint gate inside the build; page-by-page visual audit) → *Awaiting O.J.R. M7*
- **M7** (O.J.R. deep read & release / Zenodo DOI): *Pending*
