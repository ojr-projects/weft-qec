# Abstract Figure Brief (`FIGURE_SPEC.md`) — Neon → Claude Opus

> **Division of Craft & Visual Guiderails (`docs/MANUSCRIPT_PROTOCOL.md` §1):**
> - **Gemini Neon fills Section 1 ONLY** — stating the *abstract scientific message*, decisive comparison, honest caveats, and verified source data paths. **Do NOT prescribe chart types, layouts, colors, or subplot grids.**
> - **Claude Opus fills Section 2** — with full creative freedom to explore visual encodings, build deterministic plotting scripts (`scripts/plot_*.py`), write rich for-dummies legends (rendered directly below each image in axis-label font size), and visually audit every rendered output.
> - **Plain Scientific Terminology (`docs/MANUSCRIPT_PROTOCOL.md` §2.2 Rule 4 & `[T12-S18]`):** All user-visible titles, axis labels, tick labels, and baked-in legends on Main Figures 1–4 MUST use plain scientific English (e.g., *development set*, *validation holdout*, *final test set*, *circuit-supported triples*, *circuit-forbidden triples*, *stratified profile LRT*, *pooled delta-method Wald*, *fine-stratified delta-method Wald*) with zero leaked internal split/version/code tokens (`DEV`, `VAL_DEV`, `VAULT_FINAL`, `v0.5`, `strat_1s_w0`, `pooled_dmw_w0`, `strat_dmw_w0`, `A1_same_3r`, `D1_diamond_t0`, `B2_df`). `Extended Data Fig. 1` (`edfig1_governance`) is the single governance figure where repository audit terminology (`SANDBOX`, `AUDIT 1–3`, `T12-S1`–`T12-S18`, `DEV`/`VAL_DEV`/`VAULT_FINAL`) is explicitly documented as procedural context for Methods §4.1 and `Extended Data Note 1`.

---

## Stage / Milestone
- **Project:** `weft-qec` (promoted from `12_weft_qec`)
- **Stage:** `MANUSCRIPT M4 COMPLETE -> M5` (`AUDIT 3 VERIFIED` for `{H1, H3, H4}` + post-`AUDIT 3` external OOD transfer promoted to Main `Figure 5`)

---

## Section 1 — Abstract Message Brief (Owner: Gemini Neon)

### Figure 1 — Primal–Dual Möbius Duality, Constrained Profile-LRT Mechanics, and Adversarial Calibration
- **Core Takeaway (1–2 plain sentences):** Standard binary Pauli detector error models combine faults via modulo-2 XOR convolution, causing primal log-linear three-body tests to fire falsely whenever lower-order error rates are miscalibrated; transforming into Walsh–Hadamard parity space isolates pure three- and four-body hyperedges ($w_{123}$, $w_{1234}$) that vanish identically on any pairwise circuit. Pairing an exact constrained profile likelihood-ratio test with collider-free fixed-width distant-stabilizer stratification ($d \ge 4$) and a four-detector witness barrier maintains nominal ~5% family-wise calibration across seven adversarial synthetic regimes where primal, unstratified, collider, marginal Wald, and fine-stratified Wald baselines fail, while improving rare-event power and ternary ($A = 3$) leakage-cascade detection.
- **Decisive Contrast / Baseline:**
  - Contrast the constrained profile likelihood deviance curve directly against the symmetric quadratic Wald approximation on real Willow exemplars (`top10_class2_0`, `hotspot_stab0_A1`, `distant_ctrl_null`, `d1_diamond_quad_0`, `b2_enclosing_quad_0`), exposing why the asymmetric likelihood profile behaves better under rare $(1,1,1)$ skew.
  - Contrast family-wise false-positive rates and power across all seven synthetic gates (`Gates 0–6`) plus the ternary leakage gate (`Gate 5` in `v01_qec_oracle_gate.json`): primal log-linear (`1.00` FWER under `1.35x` miscalibration vs dual `0.04`–`0.06`), unstratified / in-window collider (`1.00`, `99.03%` negative bias) / quantile disjoint (`0.98`) vs fixed-width distant-witness (`0.02`–`0.06`), marginal Wald (`1.00`) vs profile LRT (`0.00`; rare-event power `1.00` vs `0.89` 1-sample and `0.90` vs `0.73` 2-sample), connected cumulant $k_{ijk}$ (`1.00` background FWER, `0.16` matched power) vs profile LRT (`0.00` FWER, `0.92` power) + `M_mix2` burst-decoy rejection (`100%` pass vs `100%` reject), fine-stratified Wald Order-4 Neyman–Scott inflation (`0.35` vs `0.05`), and ternary $A=3$ leakage (`1.00` vs binarized `0.52`/`0.10`).
- **Honest Caveat / Boundary to Preserve Visually:** Note that synthetic Gate 0–6 parameters (shot counts $N = 100\text{k}\text{–}550\text{k}$, `0.3%`–`5%` burst fractions) are controlled simulations designed to stress specific failure modes, and that distant-stabilizer stratification ($d \ge 4$) cannot quarantine purely local bursts confined inside the exclusion halo.
- **Verified Source Artifacts (Read-Only Inputs):**
  - `results/v05_canonical_gates.json` (`gate_0_parity` through `gate_6_order4_formal`)
  - `results/v01_qec_oracle_gate.json` (`gate_5` ternary $A=3$ leakage cascade)
  - `results/manuscript_plot_cache_raw_diagnostics.json` (`exemplar_tables_and_profile_lrt_curves`, `synthetic_oracle_fail_g2_samples`)

### Figure 2 — Shape of the Surface-Code Landscape, Real-Data Competitor Contrast, and Burst-Free Calibration (`H1`)
- **Mandatory "Shape of the Data" Panorama Scope:** Showcase the full permitted breadth and geometry of all `44` Google Willow 105-qubit surface-code runs across both patches (`d7_at_q6_7` with `48` bulk stabilizers; `d5_at_q4_7` with `24` bulk stabilizers), both memory bases (`X`, `Z`), and all acquisition partitions (`r50`–`r250`), displaying per-stabilizer marginal detection rates, per-shot activity distributions (real burst-free runs vs synthetic `2%` burst injection), the `4 x 4` distant-witness strata occupancy, and overlaying confirmed `H4` hotspot stabilizers (`0`, `26`, plus descriptive `13`, `14`) directly onto the spatial stabilizer lattice so readers see where the findings sit inside the physical array.
- **Mandatory Real-Data Competitor-Improvement / Head-to-Head Contrast (`1c691fe` + `[T12-S18](c)`):** Directly on the `20` held-out final-test runs (`4,000` distant-control triples across `d7` and `d5`), contrast stratified 1-sample profile LRT (`0/2,000` hits on both patches; `mean G2 = 0.9662` on `d7`, `0.9715` on `d5`; `d5` body exceedance `86/2,000 = 4.30%`) side-by-side against:
  1. Fine-stratified delta-method Wald (`strat_dmw_w0`), showing how incidental-parameter stratification inflates Wald statistics across real data (`d7 avg = 1.3890`, `3/2,000` Bonferroni hits, `8.70% > 3.84`, max `24.567`; `d5 avg = 1.1917`, `2/2,000` hits, `7.30% > 3.84`, max `20.390`) while stratified profile LRT stays calibrated;
  2. Pooled delta-method Wald (`pooled_dmw_w0`), showing honestly that on these burst-free final-test runs (`0/20` burst-active runs), pooled Wald is equally well calibrated (`d7 avg = 0.9677, 0/2,000`; `d5 avg = 0.9697, 0/2,000`); and
  3. The real-Willow `2%` and `5%` burst-injection stress test (`v05_willow_dev_unified.json`), where `pooled_dmw_w0` collapses (`100/200` and `198/200` false positives) while stratified profile LRT holds `0/200`.
- **Core Takeaway (1–2 plain sentences):** Across all `44` surface-code acquisitions (`0` burst-active runs), stratified profile LRT achieves calibrated null distributions on `4,000` held-out distant-control triples and satisfies tightened four-body inflation bounds (`mean G2 = 1.1223 <= 1.60`, `0/1,000` hits `>= 20`), eliminating the fine-stratification inflation of delta-method Wald while preserving immunity under burst injection where pooled methods fail.
- **Honest Caveat / Boundary to Preserve Visually (`[T12-S18](b),(c)`):** Explicitly preserve that all `20` held-out final-test runs were burst-free (`CLEAN_OR_MILD`), so the held-out comparison confirms burst-free calibration and removal of fine-stratified Wald inflation rather than superiority over pooled Wald or a live burst-robustness test; frame Order-4 (`D4`, `1,000` tests, `1/1,000` at `G2 = 14.404 < 20`) strictly as a tightened inflation bound (`avg_mean_g2 <= 1.60` binding at `mean W = 51.0`), not nominal $\chi^2_1$ calibration; use exact `d5` body fraction `86/2,000 = 4.30%`.
- **Verified Source Artifacts (Read-Only Inputs):**
  - `results/manuscript_plot_cache_raw_diagnostics.json` (`per_stabilizer_marginal_rates`, `shot_activity_and_strata_occupancy`)
  - `results/vault_final_audit3_results.json` (`preregistered_hypotheses.H1_null_calibration`, `burst_regime_flags`, `results.d7_order3`, `results.d5_order3`, `results.d7_order4`)
  - `results/val_dev_audit2_results.json` (`preregistered_hypotheses.H1_null_calibration`)
  - `results/v05_willow_dev_unified.json` (`part1_burst_stress_2pct_5pct`)
- **Optional Post-Confirmatory Enriching OOD Reference (`results/external_ood_transfer_results.json`):** Decided in re-gen round: keep Figure 2 strictly Willow 105Q so `[T12-S18](c)`'s closed confirmatory boundary stays unblurred, and let Main `Figure 5` carry the full external OOD comparison.

### Figure 3 — Order-4 / Order-3 Attribution ($R_{4/3}$) Separates Expected $Y$-Error Plaquettes from Circuit-Forbidden Motifs (`H3`)
- **Core Takeaway (1–2 plain sentences):** The exact ratio $R_{4/3} = w_{1234} / w_{123}^{\text{eff}}$ cleanly separates same-round four-body $Y$-error plaquettes ($0.7628$ and $0.7629$ at `170` cycles) from enclosing quads of circuit-forbidden cross-round triples ($0.2504$ and $0.2165$; differences $+0.5124$ and $+0.5464$), revealing that roughly three-quarters of the circuit-forbidden three-body excess is not explained by the tested four-detector interaction. Grounding the Order-4 scan in the mid-cycle data-qubit Hadamard schedule shows exact correspondence between `25/25` circuit-supported mixed diamonds and circuit-forbidden cross-round excess (`49–58/75` at `G2 >= 20`) against `0/1,000` distant-control exceedances (`G2 >= 20`).
- **Decisive Contrast / Baseline:** Contrast $R_{4/3}$ (`25` same-round plaquettes vs `9` unique enclosing circuit-forbidden quads across `7` data qubits, `B = 200` shot-cluster bootstrap CIs) on the pre-named primary round (`r170`, `X` and `Z` bases) alongside replication context at `r50` and `r90`; contrast Order-4 signal families (`D1`, `D2_mixed_SI>0`, `D2_fwd`, `D2_mixed_SI=0`) against `D4` distant controls (`0/1,000` at `G2 >= 20`) across all `10` held-out distance-7 runs.
- **Honest Caveat / Boundary to Preserve Visually (`[T12-S18](d)`, `T12-S6`, `T12-S7`):** Scope `H3` strictly to `1` pre-named round (`r170`), `25` vs `9` quads on `7` data qubits with a shot-cluster bootstrap. Present $R_{4/3} = q + O(\epsilon)$ strictly as exact first-order conditional-independence algebra supporting *"not explained by the tested four-detector term"* rather than attributing the residual to a single physical leakage mechanism, and exclude Order-4 hits with `G2 < 20` (`Z/r210` control quad `218` at `14.404`) from signal counts.
- **Verified Source Artifacts (Read-Only Inputs):**
  - `results/vault_final_audit3_results.json` (`preregistered_hypotheses.H3_r43_separation`, `results.r43_unified`, `results.d7_order4`)
  - `results/val_dev_audit2_results.json` (`results.r43_unified`, `results.d7_order4`)
  - `results/v05_willow_dev_unified.json` (`part2_dev_tomography.r43_unified`, `part3_ratio_algebra_only`)
  - `results/v04_willow_audit_polish.json` (`part2_dedup_order4_r43`, `part4_leakage_mechanism`)

### Figure 4 — Reproducible Circuit-Forbidden Triples & Temporal Hotspots (`H4`) Alongside Cross-Basis Instability (`H2` Failure & Withdrawal)
- **Core Takeaway (1–2 plain sentences):** Frozen circuit-forbidden (`Class II`) top-10 triples replicate `10/10` across every held-out distance-7 run (`min G2 = 281.5`), and single-stabilizer three-round temporal hotspots persist at stabilizers `0` (`10/10`) and `26` (`9/10` against `crit48 = 10.752`). In sharp contrast, pre-registered cross-basis (`X` vs `Z`) Pearson stability of circuit-supported (`Class I`) weights failed below `0.90` in `3/4` validation-holdout rounds and recurred in `4/5` final-test rounds (`0.7634` down to `0.4791` in `r190`–`r250`), proving that individual `Class I` amplitudes shift across separate distance-7 acquisitions even while rank order (`0.87`–`0.98`) and distance-5 / `Class II` agreements remain high.
- **Decisive Contrast / Baseline:**
  - Confirmed `H4`: top-10 `Class II` replication (`10/10` same-sign and `10/10` Bonferroni significant across all `10/10` held-out runs) and per-run temporal hotspot `G2` margins for confirmed stabilizers `0` and `26` (vs `crit48 = 10.752`, showing `Z/r170 = 9.95` miss clearly) alongside descriptive-only trajectories of stabilizers `13` (`6/10`) and `14` (`8/10`).
  - Failed/Withdrawn `H2`: full 40-row cross-basis landscape across validation holdout (`r90`–`r150`) and final test (`r170`–`r250`), comparing `WEFT` Pearson $r$ vs `naive_k3` Pearson $r$ vs `WEFT` Spearman $\rho$ across `d7 B1/B2 Class I/II` and `d5 B1/B2 Class I/II` (showing `d7 B1 Class I` fails identically for `naive_k3`, while `WEFT` strongly outperforms `naive_k3` on `d7 B1 Class II` in `r210`–`r250`: `0.95` vs `0.70`–`0.81`).
- **Honest Caveat / Boundary to Preserve Visually (`[T12-S18](a),(b),(d)`):**
  - Report `H2` honestly as a **failed and withdrawn hypothesis** (`3/4` validation-holdout + `4/5` final-test failures on `d7 B1 Class I`); label post-hoc outlier localization (`motifs 594, 668`, stabilizer cluster `28/34/35/38`) explicitly as post-hoc observation, not a confirmed result.
  - Use exact threshold **`10.752`** (`chi2.isf(0.05/48, 1)`), label stabilizers `13` and `14` strictly as descriptive, and keep `decoder_prior_characterization_vs_RL_DEM` `Z` asymmetry (`4/10` same-sign) either omitted or explicitly marked descriptive no-claim context.
- **Verified Source Artifacts (Read-Only Inputs):**
  - `results/vault_final_audit3_results.json` (`results.h4_class2_and_hotspots`, `results.d7_order3`, `results.d5_order3`, `results.decoder_prior_characterization_vs_RL_DEM`)
  - `results/vault_final_audit3_sidecar.json` (post-hoc `E48` motif-level sensitivity / cluster `28/34/35/38` & motif `594`/`668` verification if needed)
  - `results/val_dev_audit2_results.json` (`preregistered_hypotheses.H2_cross_basis_residuals`, `results.h4_class2_and_hotspots`, `results.d7_order3`, `results.d5_order3`)

### Suite-Level Mechanism & Physics Coverage Check (`M1` Neon → `M2` Opus + `M5` Fig. 5 Promotion)
- **Competitor-Improvement / Real-Data Contrast Plot (`1c691fe`):** Covered directly in **Figure 2** on the `20` held-out final-test runs (`4,000` distant controls: `strat_1s_w0` vs fine-stratified `strat_dmw_w0` Neyman–Scott inflation vs burst-free `pooled_dmw_w0` parity, juxtaposed with the real-Willow `2%`/`5%` burst-injection stress test where `pooled_dmw_w0` breaks `100/200` and `198/200`), in **Figure 4** (`d7 B1 Class II` cross-basis agreement `0.95` vs `naive_k3` `0.70–0.81` in `r210`–`r250`), and in **Figure 5** (sparse `W=1` repetition-code rare-count contrast where `pooled_dmw_w0` leaks `2/800` full-scan Bonferroni hits at `max 22.559` and `strat_dmw_w0` collapses to `mean 0.7416` while `strat_1s_w0` holds `0/800`).
- **Inner Statistical / Numerical Mechanism Exposed Visually:** Must expose (1) the Walsh–Hadamard parity-space transformation and why $\theta_{123} \ne 0$ while $w_{123} \equiv 0$ on pairwise XOR circuits (`Figure 1`), (2) asymmetric constrained profile-LRT deviance curves vs quadratic Wald parabolas (`Figure 1`, using the 5 real Willow exemplars from `manuscript_plot_cache_raw_diagnostics.json`), (3) the `4 x 4` fixed-width distant-witness strata occupancy and collider-bias suppression (`Figure 1` & `Figure 2`), (4) the `H_data` mid-cycle schedule split separating `D2_mixed_SI>0` from `D2_mixed_SI=0` (`Figure 3`), and (5) massive-$N$ calibration ($1 + N\delta^2$ stress test at `24.9M` windows/run) + rare-count likelihood vs Wald separation (`Figure 5`).
- **Remaining Interesting Physics Audit (Buried in Tables/JSONs?):** Three verified primary findings and two cross-chip external findings should stay surfaced visually: (i) the clean `H_data` mid-cycle schedule split (`D2_mixed_SI>0` `25/25` vs `D2_mixed_SI=0` `49–58/75` at `G2 >= 20`), (ii) the ternary $A=3$ `{0, 1, leaked}` IPF cascade advantage (`1.00` vs `0.52`/`0.10`), (iii) the honest post-hoc `E48` localization (`594`, `668`, `28/34/35/38`) explaining why Pearson `H2` failed while Spearman rank correlation stayed `0.87–0.98` (strictly tagged post-hoc), (iv) the ~10-fold drop in three-round persistence amplitude from Sycamore 2023 (`0.003894`) to Willow 72-qubit (`0.000360`), and (v) the >3,000-fold signal-to-control dynamic range (`G2` up to `35,810.3` vs `max 11.383`) on Willow 72-qubit. Note that the `RL_DEM` `Z` asymmetry (`4/10` same-sign) carries no claim per `[T12-S18](d)`.

### Extended Data Fig. 1 (`edfig1_governance`) — Research & Audit Governance Cycle (`M2` Mandatory + Post-OOD Sync)
- **Core Takeaway:** Procedural context for brief Methods §4.1 and full `Extended Data Note 1` (not an empirical claim in its own right): transparently display the full hillclimbing, adversarial read-only auditing, `H2` failure/withdrawal, Route 1 pre-unseal tightening, internal-review bug fixes, sealed-vault lifecycle, and separate post-`AUDIT 3` PI-authorized external OOD transfer so reviewers can inspect anti-leakage hygiene at a glance.
- **Verified Governance & Result Inputs (Parsed Programmatically with `assert` Checks):**
  - `docs/audit/AUDIT_LOG_UPSTREAM_TRACK12.md` (all `6` audit passes across `AUDIT 1` Pass 1–3, `AUDIT 2`, `AUDIT 3` Pre-Unseal, `AUDIT 3` Final, and exact `18` steers `T12-S1`–`T12-S18`)
  - `AUDIT_STATE.md`, `LAB_NOTEBOOK.md` (Entries `001`–`015`), `splits/SPLIT_PROTOCOL.md`, `splits/VAL_DEV_PREREG.md`, `splits/VAULT_FINAL_PREREG.md`, `splits/EXTERNAL_OOD_PREREG.md`, `splits/LOCK_SHA256.txt`, `splits/LOCK_VAULT_FINAL_SHA256.txt`
  - All confirmatory, gate, & post-confirmatory OOD JSONs: `results/v01_qec_oracle_gate.json`, `results/v02_willow_dev_probe.json`, `results/v03_willow_hyperedge_tomography.json`, `results/v04_willow_audit_polish.json`, `results/v05_canonical_gates.json`, `results/v05_willow_dev_unified.json`, `results/val_dev_audit2_results.json`, `results/vault_final_audit3_results.json`, `results/external_ood_transfer_results.json`
- **Known Failures, Withdrawn Claims, Waivers & Pre-Unseal / Review Bugs to Include Explicitly (Zero Omissions):**
  1. **Pre-Exec Mathematical Pivot (`v0.1`):** Primal log-linear $\theta_{123}$ failed identically on pairwise XOR-DEMs -> pivoted to Dual-WEFT Walsh–Hadamard space before `v0.1`.
  2. **`v0.2`–`v0.3` Internal Review Optimizer Fixes (`36b1348c`):** Fixed `min(p) > 1e-12` boundary-stratum stall (`100/1236` truncated triples) via `boundary_eps = 1e-4`, and fixed unnormalized `N ~ 500k` BFGS finite-difference stall in `quad_mix2_barrier` via analytical `jac=True`.
  3. **`v0.3` -> `v0.4` Permutation Duplication & `Gate 2` Fixes (`9a9ec99a`):** `D2_rev_ZX_1100` / `D2_rev_XZ_1100` were permutation-identical multisets to `D2_fwd_*` -> deduplicated to `M4 = 275` unique quads in `v0.4`; updated `Gate 5` `10:1 -> 35:1` ratio and `Gate 2` `min_stratum_n = 500`, `boundary_eps = 0.1` (proven `< 2e-5` invariant in `v0.4`).
  4. **`AUDIT 1` Pass 1 `NO-GO` (`v0.4`, `T12-S1`–`T12-S10`):** Missing 1-sample stratified LRT & SOTA `baseline_delta_method_wald`; `Gate 3` `boundary_eps = 1e-4` & `Gate 6` Order-4 formal FWER gate missing; `R_{4/3}` physical leakage mechanism claim withdrawn (`T12-S6`, `T12-S7`). Remediated in `v0.5`.
  5. **`AUDIT 1` Pass 2 `NO-GO` (`v0.5`, `T12-S11`–`T12-S13`):** Runner lacked atomic serialization/sidecar/`--out` lock, `LOCK_SHA256.txt` missed `v02`–`v04`, and E2E `val_dev` branch test missing (`a22572f0` also caught `allow_val_dev=True` propagation bug). Remediated in `f03307e` -> `AUDIT 1 GO`.
  6. **`AUDIT 2` (`VAL_DEV` `r90`–`r150`, `overall_go = False` -> `VAULT_FINAL NO-GO`):** `H1`, `H3`, `H4` passed, while **pre-registered `H2` failed (`d7 B1 Class I < 0.90` in `3/4` rounds: `r90, r130, r150`)** -> `H2` permanently withdrawn (`WITHDRAWN_POST_VAL_DEV_DESCRIPTIVE_ONLY`).
  7. **Route 1 `VAULT_FINAL` Pre-Unseal Tightening (`T12-S15`):** Added binding `avg_mean_g2 <= 1.60` clause on `d7` Order-4 (`excess/W <= 0.040` allowed `3.04` at `mean_W = 51.0` and could not bind).
  8. **`AUDIT 3` Final (`VAULT_FINAL` `r170`–`r250`, `T12-S18`):** `overall_go = True` verified for `{H1, H3, H4}` (`0` mismatches); `H2` failure recurred descriptively (`4/5` rounds `r190`–`r250 < 0.90`; `E48` localization post-hoc); two literal corrections enforced (`crit48 = 10.752` and `d5` body `86/2,000 = 4.30%`).
  9. **External Vault Seal Throughout Confirmatory Ledger (`0` files):** `72Q`, Sycamore `6804040`, `repetition`, and `obs_flips_{predicted,actual}.b8` remained 100% sealed (`0` files) across the entire closed `AUDIT 1`–`AUDIT 3` ledger; subsequently, `72Q` surface-code sets (`set1`, `set2`) and all `obs_flips*` files remain permanently sealed (`0` files).
  10. **PI Waivers:** **Zero** `[WAIVED — O.J.R.]` tags across all `18` steers (`T12-S1`–`T12-S18`) prior to the separate 2026-12-10 PI authorization for `Figure 5`.
  11. **Post-`AUDIT 3` PI-Authorized External OOD Transfer (`dc05636` -> `30fb235`):** Strictly after `AUDIT 3` closed and under explicit PI authorization (2026-12-10), `splits/EXTERNAL_OOD_PREREG.md` pre-registered a one-shot, zero-tuning transfer on Sycamore `d=5` (`6804040`) and Willow 72Q `d=29` repetition (`13273331`) before fetching any `.b8` bytes, executed once (`results/external_ood_transfer_results.json`) with raw files cached strictly outside the repo (`/tmp/`), `obs_flips*` blocked, and `21/21` locked confirmatory digests unchanged; promoted to Main `Figure 5` (`fig5_external_ood`) so all cross-chip evidence appears in the main figure suite while keeping the boundary with `Figs. 2–4` explicit.

### Figure 5 (`fig5_external_ood`, promoted from `edfig2_external_ood`) — Post-Confirmatory Zero-Tuning External Transfer Across Sycamore `d=5` and Willow 72Q `d=29` Hardware
- **Core Takeaway (1–2 plain sentences):** Applied without retuning (`CANONICAL_CONFIG`, zero parameter changes) to an older, ~3× noisier Google Sycamore 2023 distance-5 surface-code processor (`10` runs) and a different 72-qubit Google Willow distance-29 repetition-code processor scaled to `24.9` million four-round windows per run (`4` runs), stratified profile likelihood remains calibrated across all `2,800` distant controls (`0` Bonferroni hits) while exposing rare-count tail false positives in pooled Wald and a ~10-fold cross-generation drop in single-stabilizer persistence amplitude accompanied by >3,000-fold local signal-to-control dynamic range.
- **Four Decisive Contrasts (Zero Chart/Layout Prescriptions — Plain English Labels):**
  1. **Cross-Generation Noise & Window-Tail Anatomy:** Contrast per-shot and 4-round window activity regimes across Sycamore distance-5 (`10` runs, shot median `0.1589–0.1625`, ~3× Willow 105Q, shot `> 2× med <= 0.00082`, max 4-round window `0.5313`), Willow 105Q (`~0.07–0.08`, zero shots `> 2× med`), and Willow 72-qubit distance-29 repetition (`4` runs, shot median `0.0468–0.0512`, `0` shots `> 2× med`, plus rare transient 4-round window spikes: `812–1,554` windows `> 0.20`, up to `0.3482`, constituting `0.003%–0.006%` of `24.9M` windows/run).
  2. **4-Way Distant-Control Calibration, Massive-$N$ Stress, and Sparse Single-Window Contrast:** Contrast stratified profile LRT against unstratified LRT, pooled delta-method Wald, and fine-stratified delta-method Wald across all `2,000` Sycamore controls (`mean G^2 = 1.0338`, body `5.10%`, `0` hits vs fine-stratified Wald `1.1675`, `7.00%`), all `800` Willow 72Q full `24.9M`-window controls (`1.0614`, body `5.50%`, `0` hits vs fine-stratified Wald `1.1304`, `6.25%` — proving structural bias resistance under massive-$N$ $1 + N\delta^2$ scaling), and the `800` sparse single-window independent controls (`100,000` shots at bulk cycle `500`), where fine-stratified Wald collapses over-conservatively (`0.7416`, `1.75%`), pooled delta-method Wald leaks extreme tail false positives (`q999 = 18.911`, `max = 22.559`, **`2/800` full-scan Bonferroni hits** and `3/800` control-family hits), and stratified profile LRT stays controlled (`1.1179`, `max = 11.780`, `0/800` hits).
  3. **Hardware-Generation 10× Persistence Drop Across Processor Generations:** Contrast single-stabilizer three-round persistence amplitudes and detection significance between Sycamore 2023 (`100%` positive, `median w_hat = 0.003894`, range `0.000392–0.013086`, `22–24 / 24` stabilizers exceeding per-run threshold `9.4746`, `max G^2 = 830.19`) and Willow 72-qubit (`100%` positive, ~10× smaller `median w_hat = 0.000360`, range `0.000162–0.001181`, yet cleanly resolved on `28 / 28` stabilizers in every run at `G^2 = 594.8–33,043.5`, per-run maxima `23,705.4–33,043.5`, against `9.7577` thanks to `24.9M`-window statistical power).
  4. **>3,000× Local Signal vs Distant Control Separation & Beyond-Model Physics:** Contrast distant negative controls (`max G^2 = 11.383` on Willow 72Q full windows) against local multi-round and spatial/neighbor beyond-DEM signals on Sycamore (`circuit-supported` spatial excess `+31%` over the 2023 circuit model, `0.01685–0.01690` vs `0.01290`, `32–42/48` hits, `max G^2 = 542.44`; `circuit-forbidden` cross-round `19–48/96` hits up to `421.19`) and on Willow 72-qubit (`28/28` three-round and gap persistence; `65–68/158` neighbor three-round up to `G^2 = 35,810.3`; `73–75/155` local chain triples up to `32,230.7`; `70–78/204` cross-round chain triples up to `565.5`, all against pairwise circuit weight `0`).
- **Honest Caveats to Preserve Visually (`[T12-S18]` Consistency):**
  - Strictly a **post-confirmatory external out-of-distribution transfer check**, cleanly separated from the closed primary `AUDIT 3` confirmatory ledger on Willow 105Q.
  - Because both external cohorts remain burst-sparse at the shot level (`frac_gt_2x_med <= 0.00082 < 0.005`, and Willow 72Q window spikes `<= 0.006%`), neither dataset exhibits sustained live bursts strong enough to separate stratified LRT from unstratified or pooled LRT (`1.0338` vs `1.0430` / `1.0400` on Sycamore; `1.0614` vs `1.0599` / `1.0590` on 72Q full windows); live burst-protection claims continue to rest on the real-data burst-injection test (`Figure 2e`).
  - Frame Willow 72-qubit repetition-code local signals strictly as unmodeled multi-round/local beyond-model physical correlations (noting 2D-folded chain adjacency) without attributing a single microscopic defect mechanism.
  - Plain scientific English only in all display titles, axis labels, and legends (no leaked `strat_1s_w0`, `pooled_dmw_w0`, `strat_dmw_w0`, `A1_same_3r`, `W=249`, `w_DEM`, `.json`, etc.).
- **Verified Source Artifacts (Read-Only Inputs):**
  - `results/external_ood_transfer_results.json` (`cohort_a_sycamore_d5`, `cohort_b_willow72_rep29`)
  - `results/vault_final_audit3_results.json` *(optional reference baseline if displaying Willow 105Q alongside Sycamore and 72Q)*

---

## Section 2 — Visual Design, Legend & Audit Sign-Off (Owner: Claude Opus)

*Delivered at `M2` (Claude Opus, 2026-12-10). The legend under each figure is baked into its PNG/PDF and is the
authoritative text; it lives in the `LEGEND` list of each script. This section records the design, the data each
panel reads, and the checks behind the sign-off.*

### 2.0 Build, Toolkit & Determinism
- **Scripts:** `scripts/plot_fig1.py` … `plot_fig4.py`, `scripts/plot_edfig1_governance.py`; shared style
  `scripts/figstyle.py` (adapted from `weft-repair`: Arial, 180 mm width, mm layout `Canvas`, legend at axis-label
  size 6.5 pt below each image, all in-figure text ≥ 5 pt); shared loaders `scripts/figdata.py`.
- **Run:** `cd scripts && python plot_figN.py` with any Python providing `numpy`, `scipy`, `matplotlib` (built with
  matplotlib 3.11.2 / scipy 1.18.1 / numpy 2.5.3). The system `python3` has no matplotlib; the scripts are not part
  of the locked set.
- **Determinism:** fixed PDF/PNG metadata and `svg.hashsalt`, no randomness. Re-running reproduces PDF and PNG
  byte for byte (checked on Fig. 3).
- **Literal guard:** `figdata.assert_literals()` runs on import and recomputes from `results/` every number a legend
  quotes (H1 counts, `crit48 = 10.752`, `d5` body `86/2,000`, baseline means/hits/max, H2 failure values, H3 CIs,
  hotspot counts and `9.95`, top-10 minimum `281.5`). A stale number stops the build.
- **Palette (CVD-safe, semantic, fixed across figures):** this estimator purple `#5E3C99`; pooled Wald orange
  `#E69F00`; fine-stratified Wald vermilion `#D55E00`; circuit-supported green `#009E73`; circuit-forbidden blue
  `#0072B2`; hotspots pink `#CC79A7`; controls/post hoc greys. Failure = vermilion open markers; post hoc = grey dashed.
- **Two numerical notes for M3/M5:**
  1. The body threshold is the exact quantile `chi2.isf(0.05, 1) = 3.8415`. With a rounded 3.84 the `d5` count
     becomes 87, because one control sits at G² = 3.84043. The figures use the exact quantile and show 86.
  2. The cache key `strata_occupancy_4x4` holds 4 time blocks × 15 distant-activity bins (60 strata). Fig. 2d
     plots and labels it as 4 × 15.

### Figure 1 — `figures/fig1_mechanism_calibration.{pdf,png}` (180 × 226 mm)
*Title:* Parity-space weights and stratified profile likelihood stay calibrated where primal and Wald-type tests fail.
- **a** Pairwise XOR triangle schematic (p = 0.005): primal θ123 = −9.48 against parity-space w123 ≡ 0, with the
  miscalibration curve. Exposes the Walsh–Hadamard mechanism. Source: `v05_canonical_gates.json` (gate 0).
- **b** Profile-LRT deviance vs Wald parabola on the 5 real exemplars (`exemplar_tables_and_profile_lrt_curves`).
- **c** d7 lattice geometry of one triple: distant witnesses (≥ 4 steps), hatched exclusion halo. This is the
  stratification mechanism.
- **d** QQ of four synthetic arms under drift + bursts (188/18/3/0 of 2,024 exceed). Source:
  `synthetic_oracle_fail_g2_samples`.
- **e** FWER dumbbell across the synthetic stress gates (primal 1.00, quantile-disjoint 0.98, in-window collider …).
- **f** Power, including the three-state leakage gate (`v01_qec_oracle_gate.json` gate 5, binarised arms vs
  three-state model), with the witness-barrier caveat: local bursts inside the halo cannot be quarantined.
- Caveat preserved: synthetic parameters are labelled as controlled simulations.

### Figure 2 — `figures/fig2_landscape_contrast.{pdf,png}` (180 × 248 mm)
*Title:* All 44 Willow runs are burst-free, and on held-out runs the stratified profile likelihood removes
fine-stratification inflation (calibration, not superiority).
- **a (mandatory panorama)** 44-run × stabilizer heatmaps (distance 7, 48; distance 5, 24) with
  development/validation/final-test strips; confirmed hotspots marked on the landscape.
- **b** Lattice rate maps with hotspot outlines.
- **c** Per-shot activity histograms: 6 real runs against the 2 % injected burst. **d** Strata occupancy (4 × 15),
  real vs burst. Together they show why none of the 44 runs is burst-active (all `frac_gt_2x_med = 0`).
- **e** Burst-injection stress on the real distance-7 X 50-cycle run: pooled Wald 100/200 → 198/200; pooled LRT
  118/199; unstratified two-sample 72/192; fine-stratified Wald 1/0; this work 0/0.
- **f (mandatory competitor contrast, `[T12-S18](c)`)** QQ of 2,000 held-out controls per patch for this
  estimator, fine-stratified Wald and pooled Wald. Annotations: body exceedance d7 85/2,000 (4.25 %), d5
  **86/2,000 = 4.30 %**; fine-stratified 8.70 % / 7.30 %, Bonferroni hits 3 / 2, max 24.567 / 20.39; pooled Wald
  0/2,000 on both patches.
- **g** Paired per-run mean G² slopegraph (fine-stratified avg 1.3890 on distance 7, 1.1917 on distance 5; pooled Wald
  and this work ≈ 0.97).
- **h** Four-body inflation bound: avg 1.1223 ≤ 1.60 at mean W = 51.0. It is labelled as a bound, not nominal χ²₁.
- **[T12-S18](c) framing:** the legend states that pooled Wald is as well calibrated on these burst-free runs. The
  held-out data confirm calibration and the removal of fine-stratified inflation, not an advantage over pooled Wald.
  Burst robustness is shown only by the injection in (e).

### Figure 3 — `figures/fig3_order4_attribution.{pdf,png}` (180 × 220 mm)
*Title:* The four-body/three-body ratio separates Y-error plaquettes from circuit-forbidden motifs.
- **a** Lattice with 25 same-round plaquettes on 7 data qubits and 9 enclosing quads. Quad icons around one data
  qubit are taken from the manifest; the plot asserts that supported ⇔ `w4_si_ref > 0`.
- **b** Per-quad R4/3 strips with bootstrap CIs at the pre-named 170-cycle round: X 0.7628 vs 0.2504, Z 0.7629 vs
  0.2165.
- **c** Replication forest of the difference: development +0.5177/+0.4757, validation +0.5140/+0.5212, final
  +0.5124 [0.4918, 0.5348] / +0.5464 [0.5237, 0.5671].
- **d** Shares of three-body weight explained by four-body terms, with the algebra inset (`part3_ratio_algebra_only`).
  It is labelled as first-order algebra (R4/3 = q + O(ε)), not a leakage mechanism (T12-S6/S7).
- **e** All order-4 G² on 10 held-out runs, log scale, with G² = 20 and Bonferroni 14.01 marked; 1/1,000 control hit
  (14.404), 0/1,000 ≥ 20.
- **f (remaining-physics surfacing)** G² ≥ 20 counts per family per run. This shows the mid-cycle schedule split:
  SI > 0 25/25 against SI = 0 49–58/75.
- Scope `[T12-S18](d)`: one pre-named round, 25 vs 9 quads, 7 data qubits, shot-cluster bootstrap.

### Figure 4 — `figures/fig4_replication_and_failure.{pdf,png}` (180 × 225 mm)
*Title:* Circuit-forbidden triples and hotspots replicate on held-out data; cross-basis stability of
circuit-supported weights does not.
- **a** Chip map: frozen top-10 triples, hotspots 0/26 (filled) and 13/14 (dashed, descriptive), post hoc sites in grey
  dashed, labelled "not a result".
- **b** 10 × 18 G² heatmap (8 validation + 10 final-test runs): all 180 cells ≥ 16.85 with the development sign,
  smallest final-test value 281.5.
- **c** Hotspot trajectories against **10.752**: stabilizer 0 10/10; 26 9/10 (Z, 170 cycles: 9.95 marked); 13 (6/10)
  and 14 (8/10) labelled descriptive.
- **d (H2 failure, `[T12-S18](a)`)** Cross-basis r landscape of all classes and patches. Distance-7 supported spatial
  triples are drawn thick; failure values are printed (validation 0.7007, 0.6904, 0.4723; final 0.7634, 0.7308,
  0.5326, 0.4791). The naive cumulant fails the same way and rank correlation stays high. The axis note reads "3/4
  failed … 4/5 failed".
- **e (post hoc, labelled)** 210-cycle X–Z scatter with the single driving motif, and a drop-one-motif dumbbell
  (0.893 / 0.974 / 0.988; the 250-cycle cluster 28/34/35/38 is not a single motif).
- **f** Circuit-forbidden triples: this estimator keeps r ≈ 0.95 while the naive cumulant drops to 0.70–0.81 at
  210–250 cycles.
- The decoder-prior Z asymmetry (4/10) is omitted from the main figures; it appears only in ED Fig. 1 as the
  narrowed S7 arm.

### Extended Data Fig. 1 — `figures/edfig1_governance.{pdf,png}` (180 × 219 mm; OOD sync 2026-12-10; M5 relabel)
*Title:* The research and audit cycle behind this paper (Track 12, WEFT-QEC, 7–10 December 2026).
Procedural context for Methods §4.1 and Extended Data Note 1. Repository names are deliberately kept here.
- **Layout:** a single rail across five columns (SANDBOX → AUDIT 1 → VAL_DEV → VAULT_FINAL → MODE C) with:
  - version nodes;
  - 6 audit circles (vermilion = NO-GO, black = GO/VERIFIED), each with a steer waffle (filled = BLOCKING,
    outline = WORDING, colour = kind);
  - SHA256 padlocks for the split lock, the freeze, the 11-file re-lock `6852431f…` and the vault lock `2c022d56…`
    (hashed at build time);
  - pre-registered test dot ledgers above the two one-shot runs;
  - inquiry arms above the rail: H1/H3/H4 confirmed; H2 failed 3/4 → withdrawn → descriptive 4/5 again; five
    arms closed or narrowed at AUDIT 1 pass 1 (S2, S3, S6, S7, S8);
  - a comb below the rail: v0.1–v0.4 bug fixes, the holdout-flag bug, the never-run Sycamore check, H2 failure,
    the Route 1 bound ≤ 1.60, post hoc H2 localisation, and the literal corrections 10.752 / 4.30 %;
  - seal lanes: DEV open; VAL_DEV and VAULT_FINAL sealed → one look → spent; Sycamore `6804040` + 72Q repetition
    `13273331` hatched (sealed, 0 files) through AUDITs 1–3, then a white dot and grey fill ("read once afterwards,
    outside the repository"); 72Q surface-code sets 1/2 and all logical-flip files hatched throughout (0 files);
  - **post-AUDIT 3 external leg (re-gen round):** a dashed branch hanging *below* the MODE C column, deliberately off
    the confirmatory rail: PI authorises separate check → padlock "pre-reg. `dc05636`" → "one pass · 14 runs
    `30fb235`" → Figure 5 (box relabelled at M5). The legend states that this was a new PI authorisation after the audits
    closed, not a waiver, and the 0-waiver count for T12-S1–S18 is unchanged.
- **Parsed and asserted from `docs/audit/AUDIT_LOG_UPSTREAM_TRACK12.md`:**
  - 6 pass headers in order A1-1, A1-2, A1-3, A2, PU, A3, with verdicts NO-GO, NO-GO, GO, NO-GO, GO, VERIFIED;
  - steer IDs exactly 1..18 (10/3/1/2/1/1 per pass), 8 BLOCKING and 10 WORDING;
  - every "WAIVED" occurrence is one of the 6 "*No `[WAIVED — O.J.R.]` tag was applied*" lines, so 0 waivers.
- **Also asserted:** the dot ledgers against the prereg JSONs (validation overall_go False with only H2 failing;
  final 8/8 passed; the H2 status string; 4/5 final rounds < 0.90); tier counts 8/16/20 from the cache.
- **Asserted for the external leg (git + files, at build time):** `dc05636` is an ancestor of `30fb235`, and the
  promotion commit `1716000` (AUDIT 3 closed) is an ancestor of `dc05636`; `dc05636` touches only
  `splits/EXTERNAL_OOD_PREREG.md`; `30fb235` adds the results JSON; the JSON names that prereg and holds 10 + 4
  runs with no logical-flip or measurement file among its hashed inputs; `verify_promotion_integrity.py` reports
  21/21 and 0 sealed-vault filenames.
- **Hand-transcribed, with sources named in the script docstring:** the version/bug-fix comb (LAB_NOTEBOOK
  001–015) and the steer-kind grouping. The kind grouping is the figure author's own reading and is labelled as
  such in the legend.

### Figure 5 — `figures/fig5_external_ood.{pdf,png}` (180 × 256 mm; promoted from Extended Data Fig. 2 at M5)
*Title:* Post-audit, descriptive zero-tuning transfer to two other Google processors: calibrated controls and
strong unmodelled local correlations. The first legend sentence states that the check is kept strictly separate
from the closed Willow 105-qubit confirmatory results of Figs 2–4.
Built by `scripts/plot_fig5_external_ood.py` (renamed from `plot_edfig2_external_ood.py`; the stale
`figures/edfig2_external_ood.*` files are removed) from `results/external_ood_transfer_results.json` only. Willow
105-qubit appears only as grey reference marks in a–c. Every quoted number is recomputed from the raw per-control
and per-stabilizer arrays in `figdata.assert_ood_literals()`, which now runs inside `assert_literals()`, so all six
figure builds check it. Cohort colours: Sycamore wine `#882255`, Willow 72-qubit teal `#44AA99`, Willow 105-qubit
grey. Estimator colours are the same as in the main figures.
- **a (contrast 1, shot anatomy)** Per-shot detection-fraction histograms, each scaled to peak 1: Sycamore medians
  0.159–0.163 (~3× noisier), 72-qubit 0.047–0.051, and the 44-run Willow 105-qubit median band 0.068–0.083.
  Triangles mark 2× median.
- **b (contrast 1, window tails)** Four-cycle window histograms in the frozen stratifier's 15 activity bins (105-qubit
  rebinned from the 6 cached runs). Annotation: 812–1,554 windows per run above 0.20 (≤ 0.006 % of 24.9 million;
  maximum 0.348). M5: the overflow bin is ticked "≥0.50" with a dotted edge at 0.50, and the legend says it pools
  every window at 0.50 or above (Sycamore maximum 0.531, asserted).
- **c (burst caveat)** Fraction of shots above twice the median, per run, for all 44 + 10 + 4 runs against the 0.005
  criterion. Only the 2 %/5 % injected bursts of Fig. 2e (0.0108, 0.0252) cross it.
- **d (contrast 2)** QQ plots for four estimators × three settings, with the full-scan Bonferroni line (15.58 /
  15.96). In the one-window-per-shot setting, pooled Wald has 2 points above it (max 22.56) and fine-stratified Wald
  falls below the diagonal. M5: the legend now also says that this work runs slightly above the diagonal in that
  setting (mean 1.12; 61/800 = 7.6 % above the 95 % point) with no false positives; it previously said "stays on it".
- **e (contrast 2, numbers + colour key)** 4 × 3 table of mean G², body > 3.8415 and Bonferroni hits. This work
  1.0338 / 1.0614 / 1.1179 with 0 hits; pooled Wald 1.0619 with 2 hits (boxed); fine-stratified 1.1675 / 1.1304 /
  **0.7416**.
- **f (contrast 3)** Persistence weight against G² for all 240 Sycamore and 112 72-qubit stabilizer-runs, all
  positive. Medians 0.003894 → 0.000360 (÷ 10.8). Sycamore has 22–24/24 above its per-stabilizer threshold per run
  (below-threshold points open); the 72-qubit chip has 112/112. M5: the panel title and legend now say "~10× smaller
  on the 72-qubit chain" and note that chip, code and circuit all differ, instead of "on the newer chip".
- **g (contrast 4)** Ladder on a log G² axis: distant controls against the local families on each chip (all values,
  or per-run maxima as diamonds), with pass counts per run. Sycamore families are tested against its circuit model:
  supported spatial 32–42/48, max 542.44; forbidden cross-round 19–48/96, max 421.19. The 72-qubit chip's model has
  no three-body terms. The bracket shows 35,810.3 ÷ 11.383 ≈ 3,146×. M5: the legend now says the two same-stabilizer,
  3-round rows count passes at the per-stabilizer threshold of f; the other rows count full-scan passes.
- **Caveats on the figure:** the title and the first legend paragraph say "after the audits, descriptive, not
  part of the pre-registered audited results". The closing legend paragraph says that neither chip had real bursts,
  so burst protection rests only on Fig. 2e. In g, no single physical cause is named, and the folded chain is
  mentioned.
- **Plain-terminology sweep:** 0 hits. The scan adds `W=`, `w_DEM`, `wDEM` and `_3r` to the token list of §2.5.
- **Wording flag (resolved in the draft at Round-2 M4):** "28/28 stabilizers … at statistics of
  23,705.4 to 33,043.5" gives the range of the **per-run maxima**. Individual 72-qubit stabilizers range from
  **594.8** to 33,043.5 (all far above 9.7577). The figure shows the true per-stabilizer range, and `figdata` asserts
  both ranges. Suggested draft wording: "all 28/28 stabilizers in every run exceeded threshold (statistics 594.8 to
  33,043.5; per-run maxima 23,705.4 to 33,043.5)."

### Main Figures 1–4 — re-gen round decision (2026-12-10)
Left unchanged, byte-identical to `5eb18f9`. An external-calibration inset in Fig. 2 would add a fourth regime to
an already eight-panel figure. It would also put post-audit, descriptive numbers next to the held-out final-test
contrast that `[T12-S18](c)` scopes, blurring the Willow 105-qubit confirmatory boundary. Extended Data Fig. 2 carried
the external comparison on its own; at M5 it was promoted to Figure 5, still a separate composite (§2.5, Table 3).

### 2.5 M2 Audit Sign-Off (Claude Opus)
- [x] Every PNG inspected at full resolution after its final render; collisions, clipping and sub-5 pt text fixed.
- [x] Plain-terminology sweep: every matplotlib `Text` in Figs 1–4 scanned at save time for
      `DEV|VAL_DEV|VAULT|dev|strat_|pooled_|dmw|_w0|A1_|A4_|D1_|B2_|d5|d7|T12-|H1–H4|snake_case|.json|SANDBOX|model
      names`. Result: **0 hits** in all four main figures. Positive control: the same scan finds 26 terms in ED
      Fig. 1, where repository terms are intended.
- [x] `[T12-S18]` (a) H2 3/4 + 4/5 stated with values, E48 labelled post hoc; (b) `10.752` and `86/2,000 = 4.30 %`
      exact and asserted; (c) burst-free calibration framing, pooled-Wald parity shown, O4 as an inflation bound;
      (d) H3/H4 scopes, 13/14 descriptive, RL_DEM Z asymmetry kept out of the main figures; (e) single device,
      two patches, and the sealed archives stated in ED Fig. 1.
- [x] Mandatory items: panorama (Fig. 2a), real-data competitor contrast (Fig. 2e–g), inner mechanism (Fig. 1a–c,
      Fig. 3d), remaining physics surfaced (Fig. 3f schedule split, Fig. 1f three-state leakage gate, Fig. 4f
      cumulant contrast), ED Fig. 1 built and asserted.
- [x] `python3 scripts/verify_promotion_integrity.py`: 21/21 SHA256 matched; 0 sealed-vault files.
- [x] **Re-gen round (2026-12-10, `ad48db6` →):** ED Fig. 2 built; ED Fig. 1 extended with the separate external
      leg and split seal lanes; both PNGs inspected at full resolution after the final render; ED Fig. 2 re-render
      byte-identical; Figs 1–4 untouched; integrity still 21/21 and 0 sealed-vault filenames.
- [x] **M5 round (2026-12-10, `7943279` →):** ED Fig. 2 promoted to Figure 5 (script renamed, stale files removed,
      title and first legend sentence state "post-audit, descriptive", separate from Figs 2–4); panel b overflow bin
      ticked "≥0.50"; three legend corrections (d, f, g above); ED Fig. 1 bottom box now reads "Figure 5". Both PNGs
      inspected at full resolution; Fig. 5 re-render byte-identical; plain-terminology sweep 0 hits on Figs 1–5;
      Figs 1–4 re-rendered byte-identical; `assert_literals()` passes; integrity 21/21 and 0 sealed-vault filenames.
- [x] **§2.4 legend pass (2026-12-10, `777171c` →):** `scripts/figstyle.py` legend engine rebuilt to the weft-phase
      geometry (#BDBDBD 0.45 pt hairline, 5 mm side margins, 2 mm above the title; 6.5 pt, line_h 1.25; bold
      `Fig. N | Title.` → 0.25 lh → plain overview → 0.30 lh → one `a)`…`h)` paragraph per panel with a true hanging
      indent shared across the legend) and a balanced DP line breaker (runt penalties: last line < 25 % width or ≤ 2
      words < 14 chars; numeric/operator/unit expressions atomic). All six legends rewritten: banners removed, joint
      paragraphs split per panel, ED Fig. 1 `Audits:`/`Arms:`/`Tests:` → `a)`–`d)` with matching margin letters on
      the diagram. Fig. 5 title now the triage wording ("Zero-tuning transfer … (descriptive; separate from the
      Willow 105-qubit results of Figs 2–4)."); "post-audit", "pre-registered", "pre-named" and PI-authorisation
      narration removed from Figs 1–5 (kept only in ED Fig. 1); Fig. 4d subtitle "Failed test: X vs Z agreement of
      three-body weights"; Fig. 3b subtitle "R4/3 per quad, 170-cycle test round"; cross-references `Fig. N`.
      Sycamore noise stated as ~2.1× Willow 105-qubit detection fraction (matches draft). No US spellings or
      e-notation in rendered text (only code). All six PNGs inspected; renders byte-identical on repeat;
      leak sweep 0 on Figs 1–5; `assert_literals()` ok; integrity 21/21, 0 sealed-vault filenames.
- **Open after M5 (see `manuscript/review_m5_opus.md`):** the draft's single-window wording (stratified LRT body
  7.62 % called "finite-sample variance"), the "across chip generations" framing, and the Sycamore control-family
  hit count need prose changes, not figure changes. Wagner et al. (*Quantum* 2022) is not cited in any figure; the
  steer-kind grouping in ED Fig. 1 is the author's reading and can be revised freely.

