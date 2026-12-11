# Abstract Figure Brief (`FIGURE_SPEC.md`) — Neon → Claude Opus

> **Division of Craft & Visual Guiderails (`docs/MANUSCRIPT_PROTOCOL.md` §1):**
> - **Gemini Neon fills Section 1 ONLY** — stating the *abstract scientific message*, decisive comparison, honest caveats, and verified source data paths. **Do NOT prescribe chart types, layouts, colors, or subplot grids.**
> - **Claude Opus fills Section 2** — with full creative freedom to explore visual encodings, build deterministic plotting scripts (`scripts/plot_*.py`), write rich for-dummies legends (rendered directly below each image in axis-label font size), and visually audit every rendered output.
> - **Plain Scientific Terminology (`docs/MANUSCRIPT_PROTOCOL.md` §2.2 Rule 4 & `[T12-S18]`):** All user-visible titles, axis labels, tick labels, and baked-in legends on Main Figures 1–6 MUST use plain scientific English (e.g., *development set*, *frozen held-out validation set*, *frozen held-out test set*, *circuit-supported triples*, *circuit-forbidden triples*, *stratified profile LRT*, *pooled delta-method Wald*, *fine-stratified delta-method Wald*, *Arms Alg. 4*, *parity-relearned SI1000*, *WEFT O4/A4*) with zero leaked internal split/version/code tokens (`DEV`, `VAL_DEV`, `VAULT_FINAL`, `v0.5`, `strat_1s_w0`, `pooled_dmw_w0`, `strat_dmw_w0`, `base_pij`, `A1_same_3r`, `D1_diamond_t0`, `B2_df`, `d5`, `d7`, `pre-registered`, `locked test`). The repository-only `figures/process_governance.{pdf,png}` diagram (NEVER embedded in the manuscript PDF and NEVER numbered `Extended Data Fig. 1`) is the single artifact where repository audit terminology (`SANDBOX`, `AUDIT 1–3`, `T12-S1`–`T12-S18`, `R1`–`R9`, `DEV`/`VAL_DEV`/`VAULT_FINAL`) is explicitly documented.

---

## Stage / Milestone
- **Project:** `weft-qec` (promoted from `12_weft_qec`)
- **Stage:** `POST-AUDIT DOMAIN-FIT UPGRADE (R1–R9 & R6 ROUTE A COMPLETE -> M2 FIGURE REGEN & M6.5 PDF REBUILD)` (`AUDIT 3 VERIFIED` for `{H1, H3, H4}` + post-`AUDIT 3` external transfer + `R2–R7` domain-fit upgrades + pre-registered `R6` decoding validation)

---

## Section 1 — Abstract Message Brief (Owner: Gemini Neon)

### Figure 1 — Parity-Space Hyperedge Testing, Constrained Profile-LRT Mechanics, Adversarial Calibration, and Pairwise-Only Local Null
- **Core Takeaway (1–2 plain sentences):** Building on established parity-space factorisation and Möbius inversion of binary Pauli detector error models (DEM hyperedge log-weights $w_S$ mapped to $p_S = (1 - e^{-2w_S})/2$), WEFT-QEC isolates pure three- and four-body XOR terms that vanish identically on pairwise circuits where primal log-linear tests misfire under lower-order rate mismatches. Pairing an exact constrained profile likelihood-ratio test with collider-free fixed-width distant-stabilizer stratification ($d \ge 4$) and a four-detector witness barrier preserves nominal ~5% calibration across seven adversarial synthetic gates and `6,180` pairwise-only local nulls (`0/6,180` hits) where the published `Arms et al. Alg. 4` z-test (`12/6,180`), pooled Wald (`8/6,180`), and fine-stratified Wald (`38/6,180`) inflate or collapse.
- **Decisive Contrast / Baseline:**
  - Contrast the constrained profile likelihood deviance curve directly against the symmetric quadratic Wald approximation on real Willow exemplars (`top10_class2_0`, `hotspot_stab0_A1`, `distant_ctrl_null`, `d1_diamond_quad_0`, `b2_enclosing_quad_0`), exposing why likelihood profiling prevents finite-sample asymmetry failures under rare $(1,1,1)$ skew.
  - Contrast family-wise false-positive rates and power across Gates 0–6 plus the ternary leakage gate (`v01_qec_oracle_gate.json` Gate 5), **including the new `R2` `Arms et al. Alg. 4` benchmark**: `Arms et al.` inflates to `1.00` FWER on Gate 1 (`mean 2.044`, `16.6%` body) and Gate 2 (`mean 15.304`, `95.1%` body) while collapsing over-conservatively on Gate 3 rare-event nulls (`mean 0.117`, `0.0%` body, lower `0.91` power vs `1.00` for profile LRT); and contrast all 5 estimators across the **`6,180` pairwise-only local null tests** (`R5`, preserving full spatial and temporal local pairwise couplings on simulated Willow geometry: `strat_lrt 0/6,180`, `unstrat_lrt 0/6,180` vs `pooled_dmw 8/6,180`, `arms_alg4 12/6,180`, `strat_dmw 38/6,180`).
- **Honest Caveat / Boundary to Preserve Visually:** Note that Gates 0–6 and the pairwise-only DEM simulation are controlled simulations stressing failure modes, distant stratification ($d \ge 4$) cannot quarantine local bursts confined inside the exclusion halo, and point-estimate $\hat{p}$ concordance agrees within `1.34e-5` across estimators, making finite-sample calibration the locus of difference.
- **Verified Source Artifacts (Read-Only Inputs):**
  - `results/v05_canonical_gates.json` (`gate_0_parity` through `gate_6_order4_formal`)
  - `results/v01_qec_oracle_gate.json` (`gate_5` ternary $A=3$ leakage cascade)
  - `results/manuscript_plot_cache_raw_diagnostics.json` (`exemplar_tables_and_profile_lrt_curves`, `synthetic_oracle_fail_g2_samples`)
  - `results/r2_r4_r5_r7_upgrades_results.json` (`R2_field_baseline.synthetic_gates`, `R5_local_null_and_bootstrap.pairwise_local_null`)

### Figure 2 — Shape of the Surface-Code Landscape, Real-Data Baseline Contrast, Burst-Free Calibration, and Downward Burst Sweep (`H1`)
- **Mandatory "Shape of the Data" Panorama Scope:** Showcase all `44` Google Willow 105-qubit surface-code runs across both patches (`d7_at_q6_7`: `48` stabilizers = `36` weight-4 interior + `12` weight-2 boundary; `d5_at_q4_7`: `24` stabilizers = `16` weight-4 interior + `8` weight-2 boundary), both memory bases (`X`, `Z`), and all cycle depths (`50`–`250`), displaying per-stabilizer detection rates, unimodal shot activity distributions (`0` shots `> 2×` median) vs injected bursts, `4 × 15` distant-witness strata occupancy, and overlaying confirmed hotspots (`0`, `26`, plus descriptive `13`, `14`) onto the spatial stabilizer lattice.
- **Mandatory Real-Data Competitor-Improvement / Head-to-Head Contrast (`1c691fe` + `[T12-S18](c)` + `R2` + `R7`):**
  1. Directly on the `20` held-out test runs (`4,000` distant-control triples), contrast stratified profile LRT (`0/2,000` hits on both patches; `mean G2 = 0.9662`, `4.25%` body on distance-7; `0.9715`, exact **`86/2,000 = 4.30%`** on distance-5) against fine-stratified Wald (`1.3890`, `3/2,000`; `1.1917`, `2/2,000`) and clean-run-matched pooled Wald (`0.9677` / `0.9697`, `0/2,000`), plus the development distance-7 `600`-control comparison showing `Arms et al. Alg. 4` inflates (`mean 1.8085`, `14.67%` body, `1/600` hit at `20.744` vs LRT `0/600`, `0.927`, `4.50%`).
  2. Include the **`R7` downward burst-fraction sweep (`0.00%`–`2.00%`, `600` controls/level on `X/50c`)** explicitly juxtaposed with observed real-Willow burst rates (`0%` shots `> 2×` median; `0.040%` unperturbed windows `> 0.20`), showing where `Arms et al.` inflates across all levels (`6/600` at `0.50%`, `144/600` at `1.00%`, `483/600` at `2.00%`) and pooled Wald inflates by `0.50%` (`25.0%` body) and collapses at `1.00%` (`23/600`) and `2.00%` (`277/600`, plus `198/200` at `5%`), while stratified profile LRT stays `0/600` throughout.
- **Honest Caveat / Boundary to Preserve Visually (`[T12-S18](b),(c)` & `R7`):** Explicitly preserve that all `20` held-out test runs were burst-free, so live burst robustness rests strictly on the injection sweep rather than unperturbed hardware data; frame Order-4 (`mean 1.1223 <= 1.60` at `mean W = 51.0`, `0/1,000 >= 20`) strictly as a tightened inflation bound, not nominal $\chi^2_1$ calibration; use exact `86/2,000 = 4.30%` and exact interior + boundary stabilizer counts (`36+12` and `16+8`).
- **Verified Source Artifacts (Read-Only Inputs):**
  - `results/manuscript_plot_cache_raw_diagnostics.json`, `results/vault_final_audit3_results.json`, `results/val_dev_audit2_results.json`, `results/v05_willow_dev_unified.json`
  - `results/r2_r4_r5_r7_upgrades_results.json` (`R2_field_baseline.dev_d7_controls_600`, `R7_burst_fraction_sweep`)

### Figure 3 — Order-4 / Order-3 Attribution ($R_{4/3}$) and Physical Probabilities Separate $Y$-Error Plaquettes from Circuit-Forbidden Motifs (`H3`)
- **Core Takeaway (1–2 plain sentences):** The exact ratio $R_{4/3} = w_{1234} / w_{123}^{\text{eff}}$ cleanly separates `25` same-round $Y$-error plaquettes (`0.7628` X, `0.7629` Z; physical probability $\hat{p} = 0.00527$ X and `0.00505` Z vs `0.00187` reference) from `9` enclosing quads of circuit-forbidden triples across `7` data qubits (`0.2504` X, `0.2165` Z; physical probability $\hat{p} = 0.000225$ X and `0.000190` Z vs `0` reference), revealing that roughly 75%–78% of the three-body excess is not explained by the tested four-detector interaction.
- **Decisive Contrast / Baseline:** Contrast $R_{4/3}$ (`170` cycles primary + `50`/`90` context) AND the physical fault-probability separation ($\hat{p}$ vs $p_{\mathrm{DEM}}$ per `R3` so $G^2$ is never sole physical evidence), alongside the mid-cycle Hadamard 275-quad split (`25/25` circuit-supported vs `49–58/75` forbidden vs `0/1,000` controls $\ge 20$).
- **Honest Caveat / Boundary to Preserve Visually (`[T12-S18](d)`, `T12-S6`, `T12-S7`):** Scope `H3` strictly to `1` primary round (`170` cycles), `25` vs `9` quads on `7` data qubits with a `200`-replicate shot-cluster bootstrap, keeping $R_{4/3} = q + O(\epsilon)$ strictly first-order algebra without attributing the residual to a single physical leakage mechanism, and excluding Order-4 hits with `G2 < 20` (`Z/210c` control at `14.404`).
- **Verified Source Artifacts (Read-Only Inputs):**
  - `results/vault_final_audit3_results.json`, `results/val_dev_audit2_results.json`, `results/v05_willow_dev_unified.json`, `results/v04_willow_audit_polish.json`
  - `results/r2_r4_r5_r7_upgrades_results.json` (`R3_effect_sizes.h3_r170_order4`)

### Figure 4 — Physical Excess Amplitudes, Bootstrap Variance Inflation, and Persistent Circuit-Forbidden Motifs (`H4`) Alongside Cross-Basis Instability (`H2`)
- **Core Takeaway (1–2 plain sentences):** Verified strictly absent under full undecomposed Pauli Stim DEM reconstruction (`240/1,236` supported, `0` newly supported per `R4`), frozen top-10 circuit-forbidden triples replicate `180/180` cells across held-out distance-7 runs (`min G2 = 281.5`; median physical $\hat{p} = 0.00073$–`0.00169` with 95% CIs vs `0` reference; `10/10` remain Bonferroni-significant after 200-replicate shot-block bootstrap VIF adjustment) alongside confirmed hotspots at boundary stabilizer `0` (`10/10`, $\hat{p} = 0.000375$) and interior stabilizer `26` (`9/10` at exact **`10.752`**, $\hat{p} = 0.000219$), whereas cross-basis Pearson stability of circuit-supported weights failed `< 0.90` in `3/4` validation and `4/5` test rounds (`0.7634..0.4791`).
- **Decisive Contrast / Baseline:** Show confirmed `H4` top-10 replication, hotspot `0` and `26` trajectories vs exact `10.752` (with descriptive `13`/`14`), **new `R3` physical probability + 95% CI intervals and `R5` bootstrap VIF stability/outliers (`motif 785` `12.81 -> 1.10`, `motif 908` `2.54 -> 6.61`)**, alongside withdrawn/failed `H2` across all 40 cross-basis rows (`WEFT` vs `naive_k3` vs Spearman $\rho$).
- **Honest Caveat / Boundary to Preserve Visually (`[T12-S18](a),(b),(d)`):** Report `H2` honestly as a failed and withdrawn hypothesis with post-hoc outlier localisations (`(40,44,46)`, `(27,33,34)`, cluster `(28,34,35,38)`) labelled strictly post hoc; use exact `10.752`; mark stabilizers `13`/`14` descriptive; omit RL `Z` `4/10` or mark no-claim.
- **Verified Source Artifacts (Read-Only Inputs):**
  - `results/vault_final_audit3_results.json`, `results/vault_final_audit3_sidecar.json`, `results/val_dev_audit2_results.json`
  - `results/r2_r4_r5_r7_upgrades_results.json` (`R3_effect_sizes.top10_forbidden`, `R3_effect_sizes.hotspots`, `R4_undecomposed_dem_check`, `R5_local_null_and_bootstrap.shot_block_bootstrap_vif`)

### Suite-Level Mechanism & Physics Coverage Check (`M1` Neon → `M2` Opus + `R1`–`R9` Overhaul)
- **Competitor-Improvement / Real-Data Contrast Plots:** Covered directly in **Figure 1** (`R5` `6,180` pairwise-only local null comparing stratified LRT against `Arms et al. Alg. 4`, pooled Wald, and fine-stratified Wald), **Figure 2** (`20` held-out runs + `600` development controls vs `Arms et al.` + `R7` downward burst-fraction sweep), **Figure 5** (Sycamore `197/2,000` `Arms et al.` hits and Willow 72Q sparse `W=1` tail hits), and **Figure 6** (matched two-fold out-of-sample decoding across all 9 arms showing `-340` error reduction from selective Order-4/temporal augmentation over relearned `SI1000` and `-2,197` over `RL`).
- **Inner Statistical & Physical Mechanisms Exposed Visually:** Expose (1) parity-space factorisation and $p_S = (1 - e^{-2w_S})/2$, (2) asymmetric constrained profile-LRT deviance vs Wald parabolas, (3) distant-witness strata occupancy and exclusion halo, (4) mid-cycle Hadamard schedule split (`D2_mixed_SI>0` vs `SI=0`), (5) physical effect sizes $\hat{p}$ with 95% CIs beside reference zeros (`R3`) + shot-block bootstrap VIFs (`R5`), and (6) why `O4+A4` improves both `X`/`Z` decoding while pair-decomposed `O3` triples induce `Z`-basis regression (`R6`).

### Repository-Only Process Governance Diagram (`figures/process_governance.{pdf,png}` via `scripts/plot_process_governance.py` — NEVER in Paper / PDF)
- **Strict Repo-Only Boundary (`docs/MANUSCRIPT_PROTOCOL.md` `243aa6f`):** Upgrade and rename `scripts/plot_edfig1_governance.py` → `scripts/plot_process_governance.py` writing `figures/process_governance.{pdf,png}` strictly as repository/GitHub documentation. NEVER embed in the manuscript PDF, NEVER label `Extended Data Fig. 1`, and keep out of `manuscript/draft.md`.
- **Core Takeaway:** Transparently display the full hillclimbing, adversarial audits (`AUDIT 1–3`), `H2` failure/withdrawal, Route 1 tightening, sealed-vault lifecycle, post-`AUDIT 3` external OOD transfer (`dc05636` -> `30fb235`), AND the 2026-12-11 `R1`–`R9` domain-fit recovery leg (`splits/R6_DECODING_PREREG.md`, `13933e4` `R2`/`R3`/`R4`/`R5`/`R7` upgrades, and `98d190e` one-shot two-fold CV `R6` decoding validation across `500,000` held-out shots while `72Q` surface-code archives remain permanently sealed). Format the baked-in legend identically under §2.4 (`Repository Process Diagram | Research, audit and split timeline.` with `a)`, `b)`, `c)` hanging-indent panels).
- **Verified Governance & Result Inputs (Parsed Programmatically with `assert` Checks):**
  - `docs/audit/AUDIT_LOG_UPSTREAM_TRACK12.md`, `AUDIT_STATE.md`, `LAB_NOTEBOOK.md` (Entries `001`–`017`), `splits/*`, `docs/audit/WEFT-QEC manuscript review steers for the driver agent.md`, and all verified JSONs including `results/r2_r4_r5_r7_upgrades_results.json` and `results/r6_decoding_validation_results.json`.

### Figure 5 (`fig5_external_ood`) — Zero-Tuning External Transfer Across Sycamore `d=5` and Willow 72Q `d=29` Hardware
- **Core Takeaway (1–2 plain sentences):** Applied without retuning (`CANONICAL_CONFIG`) to Sycamore 2023 (`10` runs, ~3.3× noisier than 72-qubit Willow) and 72-qubit Willow repetition runs scaled to `24.9` million windows per run (`4` runs), stratified profile likelihood stays calibrated across all `2,800` distant controls (`0` hits) where `Arms et al. Alg. 4` fires `197/2,000` false positives on Sycamore (`mean 5.8007`, `39.90%` body) and `2/800` (`9/800` on sparse cycle-500 slice) on 72-qubit Willow, while revealing a ~10-fold physical three-round persistence drop (`0.00388` [IQR `0.00263–0.00566`] vs `0.000360` [IQR `0.000304–0.000579`]) and `>3,000×` local dynamic range.
- **Honest Caveats to Preserve Visually:** Clearly separated from the primary Willow 105-qubit surface-code runs (`Figs. 2–4`); both external cohorts remain shot-level burst-sparse (`<= 0.006%` windows `> 0.20`), so live burst protection rests on `Fig. 2e`; frame 72-qubit local signals without naming one single microscopic defect mechanism; separate `[12]` (Arms et al. radiation / adjacent flipping) from `[1]` (Google Quantum AI TLS `~18 µs` peak / `~23 µs` mean) and `[16]` (leakage).
- **Verified Source Artifacts (Read-Only Inputs):**
  - `results/external_ood_transfer_results.json` (`cohort_a_sycamore_d5`, `cohort_b_willow72_rep29`)
  - `results/r2_r4_r5_r7_upgrades_results.json` (`R2_field_baseline.sycamore_d5_controls_2000`, `R2_field_baseline.willow72_*`, `R3_effect_sizes.external_cohorts`)

### Figure 6 (`fig6_decoding_validation`) — Out-of-Sample Cross-Validated Logical Decoding Impact on Held-Out Distance-7 Runs (`R6`)
- **Mandatory Real-Data Decoding Contrast (New Main Figure):** Across all `10` held-out distance-7 surface-code runs (`170`–`250` cycles, `500,000` shots, strict two-fold shot CV inside correlated PyMatching v2.4.0, zero label leakage, plain English labels only), convey three honest empirical messages:
  1. Re-learning lower-order circuit weights (`Parity-relearned SI1000`: `0.294582`, `147,291` errors) captures a large `-4.27%` (`-6,573` errors, $p = 1.64 \times 10^{-85}$) gain over `Reference SI1000` (`0.307728`) and `-1,857` errors over `Reference RL` (`0.298296`, $p = 2.00 \times 10^{-9}$).
  2. Augmenting that relearned pairwise DEM with only the sparse WEFT-confirmed circuit-forbidden four-body and four-round temporal hyperedges (`36.0` templates/fold) lowers overall logical error further to the lowest rate of all 9 arms (`0.293902`, `146,951` errors; `-340` errors vs relearned pairwise, McNemar $p = 1.85 \times 10^{-4}$), improving `9/10` runs and both `X` (`-173`, $p = 0.0120$) and `Z` (`-167`, $p = 0.00522$) bases; adding those same `36` templates onto `Reference RL` also lowers errors (`-267`, $p = 0.00200$, `9/10` runs improved and `1` tie).
  3. Adding composable three-body triples (`97.7–147.9` templates) yields a sharp X-versus-Z asymmetry across all threshold rules (`-373` to `-410` errors in X, `+250` to `+275` errors in Z vs relearned pairwise and `+533` atop RL), leaving bundled Order-3+Order-4 arms statistically tied overall (`0.294336` WEFT, `0.294312` Arms, `0.294358` Loose; $p > 0.43$) and explaining why selective four-body/temporal isolation beats broad triple inclusion.
- **Honest Caveats to Preserve Visually:** Show all 9 arms honestly across both bases and all 10 depths, note that Google's archived predictions differ in Z LER so gains measure matched correlated matching comparisons, and enforce §2.2–§2.4 plain terminology (zero code keys or `pre-registered` / `VAULT_FINAL` tokens).
- **Verified Source Artifact (Read-Only Input):**
  - `results/r6_decoding_validation_results.json` (`overall_summary`, `basis_summary`, `runs`)

---

## Section 2 — Visual Design, Legend & Audit Sign-Off (Owner: Claude Opus)

*Delivered at `M2` (Claude Opus, 2026-12-10); regenerated 2026-12-11 for the R1–R9 upgrades (base `a3bb8b5`). The legend under each figure is baked into its PNG/PDF and is the
authoritative text; it lives in the `LEGEND` list of each script. This section records the design, the data each
panel reads, and the checks behind the sign-off.*

### 2.0 Build, Toolkit & Determinism
- **Scripts:** `scripts/plot_fig1.py` … `plot_fig4.py`, `plot_fig5_external_ood.py`,
  `plot_fig6_decoding.py`, and the repository-only `plot_process_governance.py`; shared style
  `scripts/figstyle.py` (adapted from `weft-repair`: Arial, 180 mm width, mm layout `Canvas`, legend at axis-label
  size 6.5 pt below each image, all in-figure text ≥ 5 pt); shared loaders `scripts/figdata.py`.
- **Run:** `cd scripts && python plot_figN.py` with any Python providing `numpy`, `scipy`, `matplotlib` (built with
  matplotlib 3.11.2 / scipy 1.18.1 / numpy 2.5.3). The system `python3` has no matplotlib; the scripts are not part
  of the locked set.
- **Determinism:** fixed PDF/PNG metadata and `svg.hashsalt`, no randomness. Re-running reproduces PDF and PNG
  byte for byte (checked on Fig. 3).
- **Literal guard:** `figdata.assert_literals()` runs on import and recomputes from `results/` every number a legend
  quotes (with `assert_upgrade_literals()` for R2–R7 and `assert_decoding_literals()` for R6; H1 counts, `crit48 = 10.752`, `d5` body `86/2,000`, baseline means/hits/max, H2 failure values, H3 CIs,
  hotspot counts and `9.95`, top-10 minimum `281.5`). A stale number stops the build.
- **Palette (CVD-safe, semantic, fixed across figures):** this estimator purple `#5E3C99`; pooled Wald orange
  `#E69F00`; fine-stratified Wald vermilion `#D55E00`; circuit-supported green `#009E73`; circuit-forbidden blue
  `#0072B2`; hotspots pink `#CC79A7`; Arms et al. moment z-test sky blue `#56B4E9`; controls/post hoc greys. Failure = vermilion open markers; post hoc = grey dashed.
- **Two numerical notes for M3/M5:**
  1. The body threshold is the exact quantile `chi2.isf(0.05, 1) = 3.8415`. With a rounded 3.84 the `d5` count
     becomes 87, because one control sits at G² = 3.84043. The figures use the exact quantile and show 86.
  2. The cache key `strata_occupancy_4x4` holds 4 time blocks × 15 distant-activity bins (60 strata). Fig. 2d
     plots and labels it as 4 × 15.

### Figure 1 — `figures/fig1_mechanism_calibration.{pdf,png}` (180 × 268 mm)
*Title:* Parity-space weights and stratified profile likelihood stay calibrated where standard estimators fail.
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
- **g (2026-12-11, R5)** Pairwise-only null on simulated Willow geometry: Bonferroni false positives among 6,180 tests
  (0 stratified LRT, 0 unstratified LRT, 8 pooled Wald, 12 Arms et al., 38 fine-stratified Wald) and body share per
  motif family. The legend gives this work's 6.15 % body and maximum 16.67 against the threshold 16.85.
- Arms et al. Algorithm 4 added to e and f (R2). The legend gives this work's 3/25 false alarms on the same replicates.
- Caveat preserved: synthetic parameters are labelled as controlled simulations.

### Figure 2 — `figures/fig2_landscape_contrast.{pdf,png}` (180 × 265 mm)
*Title:* All 44 Willow runs are burst-free, and on held-out runs the stratified profile likelihood removes
fine-stratification inflation (calibration, not superiority).
- **a (mandatory panorama)** 44-run × stabilizer heatmaps (distance 7, 48; distance 5, 24) with
  development/validation/final-test strips; confirmed hotspots marked on the landscape.
- **b** Lattice rate maps with hotspot outlines.
- **c** Per-shot activity histograms: 6 real runs against the 2 % injected burst. **d** Strata occupancy (4 × 15),
  real vs burst. Together they show why none of the 44 runs is burst-active (all `frac_gt_2x_med = 0`).
- **e (2026-12-11, R7)** Downward burst sweep, 0–2 % of shots, 600 controls per level (200 at 0 %), five estimators.
  Tests without strata fail from 0.5–1 %; both stratified tests hold. The earlier 5 % result is kept as a note.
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

### Figure 3 — `figures/fig3_order4_attribution.{pdf,png}` (180 × 228 mm)
*Title:* The four-body/three-body ratio separates Y-error plaquettes from circuit-forbidden cross-round motifs.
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
- **d, right (2026-12-11, R3)** The same quads as fault probabilities: plaquettes 0.00527 / 0.00505 against 0.00187 in
  the model; enclosing quads 0.000225 / 0.000190 against zero.
- Scope `[T12-S18](d)`: one pre-named round, 25 vs 9 quads, 7 data qubits, shot-cluster bootstrap.

### Figure 4 — `figures/fig4_replication_and_failure.{pdf,png}` (180 × 245 mm)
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
- **b, right (2026-12-11, R3)** Fault probability of each triple, with 95 % interval and range over runs.
- **g (2026-12-11, R5)** Shot-block bootstrap variance inflation, including the circuit-supported triples
  (median 2.28 / 2.11, maximum 25.4), which are the worst class.
- The decoder-prior Z asymmetry (4/10) is omitted from the main figures.

### Repository Process Diagram — `figures/process_governance.{pdf,png}` (206 × 221 mm; repository only)
*Title:* Repository Process Diagram | Research, audit and split timeline.
Never embedded in the manuscript PDF and never cited in its prose; the PDF build asserts this. Replaces the former
`edfig1_governance` files. Repository names are deliberately kept here.
- **Added 2026-12-11:** a DOMAIN FIT column (R1–R9 review, R2–R7 results `13933e4`, R6 pre-registration `901a655`, R6
  run `98d190e`), a seal lane for the logical flips of the 10 distance-7 test runs, and the lowering of the R6
  agreement guard from 85 % to 65 % after pre-registration (`c42a800`). Panels are now a (inquiry lines), b (rail), c (data tiers).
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
    outside the repository"); 72Q surface-code sets 1/2 hatched throughout (0 files);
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

### Figure 5 — `figures/fig5_external_ood.{pdf,png}` (180 × 248 mm; promoted from Extended Data Fig. 2 at M5)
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

### Figure 6 — `figures/fig6_decoding_validation.{pdf,png}` (180 × 187 mm; 2026-12-11)
*Title:* Relearned pairwise rates, plus a few confirmed four-detector faults, lower logical error on held-out runs.
Built by `scripts/plot_fig6_decoding.py` from `results/r6_decoding_validation_results.json` only.
- **a** Overall logical error rate of all nine models, with Google's archived decoder (0.2889) as a reference line; it
  is below all nine (best 0.2939). **b** The same by basis and number of cycles.
- **c** Change in logical errors per run for the six hyperedge additions: four-body alone helps in 9/10 runs;
  three-body additions harm every Z run.
- **d** Shots fixed and broken, net change and McNemar p. The legend says p is not corrected for six comparisons and
  that no model was singled out in advance.

### Main Figures 1–4 — re-gen round decision (2026-12-10; superseded on 2026-12-11)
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
- [x] **R1–R9 round (2026-12-11, `a3bb8b5` →):** Figs 1–5 updated, Fig. 6 built, process diagram moved out of the paper.
      All seven PNGs and all 32 PDF pages inspected; every figure assertion passes; integrity 21/21, 0 sealed-vault
      filenames. Checklist items above that mention ED Fig. 1 or ED Fig. 2 describe earlier rounds.
- **Open after M5 (see `manuscript/review_m5_opus.md`):** the draft's single-window wording (stratified LRT body
  7.62 % called "finite-sample variance"), the "across chip generations" framing, and the Sycamore control-family
  hit count need prose changes, not figure changes. Wagner et al. (*Quantum* 2022) is not cited in any figure; the
  steer-kind grouping in ED Fig. 1 is the author's reading and can be revised freely.

