# `weft-qec` — Audit & Release State

- **Current Phase:** **`PARKED / ARCHIVED TECHNICAL NOTE (2026-12-11 — SEE KILL_REPORT.md)`** *(Completed `AUDIT 1–3` `{H1, H3, H4}`, post-`AUDIT 3` external transfer, `R1–R9` domain-fit upgrades, pre-registered `R6 Route A` decoding validation, and `M6.5` 32 pp. PDF build; `M7` preprint release & Zenodo DOI cancelled per PI decision so `weft-repair` stays purely focused on mutagenesis.)*
- **Upstream Lineage:** Promoted from [`ojr-projects/weft-hillclimb`](https://github.com/ojr-projects/weft-hillclimb) Track `12_weft_qec` (`WEFT-QEC`) at commit `15e04c8` (`AUDIT 3 VERIFIED` at `a92e7de`).
- **Vault Status:** `DEV` (`r01..r70`, open during `SANDBOX`), `VAL_DEV` (`r90..r150`, spent at `AUDIT 2`), **`VAULT_FINAL` (`r170..r250`, spent in one-shot `AUDIT 3` execution — NO FURTHER CONFIRMATORY USE)**. Throughout the entire closed `AUDIT 1`–`AUDIT 3` confirmatory ledger, **`72Q`, Sycamore `6804040`, `repetition`, and `obs_flips_{predicted,actual}.b8` remained 100% sealed (`0` files)**. On 2026-12-10, under separate PI authorization (`splits/EXTERNAL_OOD_PREREG.md`, `dc05636`), a zero-tuning post-confirmatory OOD check ran once (`30fb235`) on Sycamore `d=5` (`6804040`) and Willow 72Q `d=29` repetition (`13273331`) strictly outside the closed `AUDIT 3` ledger (raw downloads cached in `/tmp/` only). On 2026-12-11, under explicit PI authorisation for **`R6 Route A`** (`splits/R6_DECODING_PREREG.md`, `901a655`, committed before downloading any `VAULT_FINAL` `obs_flips_actual.b8` bytes), `scripts/run_r6_decoding_validation.py` executed once across all 10 `VAULT_FINAL` `d7` runs (`500,000` shots, two-fold cross-validation; raw results committed at `98d190e` in `results/r6_decoding_validation_results.json`, raw downloads strictly in `/tmp/`). **`72Q` surface-code archives (`set1`, `set2`) remain 100% permanently sealed (`0` files)** and `verify_promotion_integrity.py` remains `21/21` PASS.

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

## Post-`AUDIT 3` Domain-Fit Upgrades & `R6 Route A` Decoding Validation (2026-12-11)

- **Upgrade Suite (`13933e4`, `R2`/`R3`/`R4`/`R5`/`R7`):** [`scripts/run_r2_r4_r5_r7_upgrades.py`](scripts/run_r2_r4_r5_r7_upgrades.py) -> [`results/r2_r4_r5_r7_upgrades_results.json`](results/r2_r4_r5_r7_upgrades_results.json): benchmarked `Arms et al. Alg. 4` & `Takou & Brown Eq. 24` (`R2`), computed physical probabilities $\hat{p}$ with 95% CIs (`R3`), verified `240/1,236` undecomposed full-Pauli Stim DEM support (`0` newly supported, `R4`), ran `6,180` pairwise-only local nulls (`0/6,180` stratified LRT vs `8` pooled Wald, `12` Arms, `38` fine-stratified Wald) + `200`-replicate shot-block bootstrap VIFs (`R5`), and ran the downward burst sweep `0.00%–2.00%` (`R7`).
- **PI-Authorised `R6 Route A` Decoding Validation (`901a655` → `98d190e`):** [`splits/R6_DECODING_PREREG.md`](splits/R6_DECODING_PREREG.md) -> [`scripts/run_r6_decoding_validation.py`](scripts/run_r6_decoding_validation.py) -> [`results/r6_decoding_validation_results.json`](results/r6_decoding_validation_results.json): 9-arm two-fold out-of-sample CV across all `10` `VAULT_FINAL` `d7` runs (`500,000` shots) in `PyMatching 2.4.0`: `base_si1000` (`0.307728`), `base_rl` (`0.298296`), `base_pij` (`0.294582`, `-6,573` vs `SI1000`, `-1,857` vs `RL`), **`pij_plus_weft_o4_a4` (`0.293902`, `-340` net errors vs `base_pij`, McNemar $p = 1.85 \times 10^{-4}$; `X` `-173` $p = 0.0120$; `Z` `-167` $p = 0.00522$; `9/10` runs improved)**, `rl_plus_weft_o4_a4` (`0.297762`, `-267` vs `RL`, $p = 2.00 \times 10^{-3}`), whereas bundled `O3 + O4 + A4` helps `X` (`-373` to `-410`) and harms `Z` (`+250` WEFT, `+275` Arms, `+266` Loose, `+533` RL+O3/O4/A4).
- **Governance & Lint Alignment:** `manuscript/draft.md` and `scripts/build_manuscript_pdf.py` updated to `MANUSCRIPT_PROTOCOL.md` (`243aa6f`, whole-paper process-free rules, NO `Extended Data Note 1`, `edfig1_governance` moved to repo-only `figures/process_governance.*`) + `Figures 1–6` and the PDF rebuilt by Claude Opus (2026-12-11).

---

## Mode C Pipeline Tracker (`docs/MANUSCRIPT_PROTOCOL.md`)

- **M1** (`manuscript/references_seed.md`, `manuscript/FIGURE_SPEC.md` §1, `manuscript/MANUSCRIPT_CHECKLIST.md`): **Updated (`2026-12-11`)** with `R1`–`R9`, `24` verified references, and `Figure 6` + repo-only `process_governance` §1 briefs.
- **M2** (Claude Opus 5.5 figures + repo-only `process_governance`): **Complete (2026-12-11)** — `Figs 1–6` and `figures/process_governance.{pdf,png}`.
- **M3** (Full manuscript draft, `Tables 1–4`, `Supplementary Tables S1–S10`): **Complete & upgraded (`2026-12-11`)** — full `R1`–`R9` integration + `243aa6f` whole-paper process-free & exact-AI-version lint pass (`--lint-only` exit `0`).
- **M4** (Independent big-picture sense check): **Round 1 + Round 2 Complete** (`manuscript/review_m4_neon.md`, `manuscript/review_m4_neon_round2.md`).
- **M5** (Editorial & visual back-and-forth): **Initial pass complete; `Fig. 6` visual review done 2026-12-11**.
- **M6** (Dual independent reference checks): **Original `18/18` verified (`refcheck_neon.md`, `refcheck_opus.md`); `7` new 2025–2026 arXiv/Crossref DOIs verified (`24/24` total)**.
- **M6.5** (Single-PDF typesetting & visual layout audit): **Complete (2026-12-11)** — 32 pp., lint gate passing; open points for the PI in `docs/audit/AUDIT_LOG.md` (`M2/M6.5-OPUS-2`).
- **M7** (O.J.R. deep read & release / Zenodo DOI): **Cancelled (`2026-12-11`) — Project parked / archived in [`KILL_REPORT.md`](KILL_REPORT.md)** (`M1`–`M6.5` artifacts preserved reproducibly in repository).
