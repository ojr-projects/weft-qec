# Manuscript Narrative Outline — `weft-qec`

> **Stage:** Mode C — `M1` (`docs/MANUSCRIPT_PROTOCOL.md`, updated `1c691fe`)  
> **Scope & Wording Governance:** Strictly bound by all five `[T12-S18]` `[WORDING]` steers, `docs/MANUSCRIPT_PROTOCOL.md` §2.1 (ultra-brief ~1-paragraph Methods §4.1 lead-in + full `Extended Data Note 1`) and §2.2 (Minimap2 linear prose, Main + Supplementary Tables, single body typeface, zero bold-for-emphasis in body prose, plain scientific terminology).  
> **Zero Frozen-Confirmatory Edits:** Every number below traces directly to verified read-only outputs in `results/`.

---

## Working Title

**Exact pure higher-order syndrome tomography in superconducting surface codes via Walsh–Hadamard profile likelihood ratios**

*(Alternative concise title: **Isolating pure three- and four-body error mechanisms in quantum error correction syndromes via Walsh–Hadamard profile likelihood**)*

---

## Structured Abstract (~230 words; *Bioinformatics* / *Nature* linear prose, zero dev-term leaks)

- **Motivation:** Standard quantum error correction noise characterization models detection events via pairwise correlation graphs or uncalibrated three-point moment estimators. However, circuit-level Pauli detector error models are binary XOR convolutions rather than primal log-linear tables: primal three-way interactions explode on purely pairwise XOR circuits whenever physical error rates are miscalibrated. Simultaneously, rare multi-detector events break Gaussian Wald approximations, global cosmic-ray bursts inflate unstratified tests, conditioning on tested-window activity creates Berkson collider bias, and fine stratification inflates standard delta-method Wald tests.
- **Results:** We introduce WEFT-QEC, a decoder-free statistical framework built on Primal–Dual Möbius duality in Walsh–Hadamard parity space. By fitting constrained XOR-2 and XOR-3 profile likelihood-ratio tests stratified across time blocks and fixed-width distant-stabilizer activity (lattice distance at least 4), WEFT-QEC cancels arbitrary lower-order miscalibration and quarantines global bursts without collider or fine-stratification bias, complemented by a four-detector witness barrier and a ternary iterative-proportional-fitting extension for leakage cascades. Across seven synthetic oracle-fail gates, stratified profile likelihood controls family-wise error near 5% where primal, unstratified, collider, marginal Wald, and fine-stratified Wald baselines fail. Evaluated on strictly held-out surface-code runs from Google's 105-qubit Willow processor (distance-7 and distance-5 patches across 170–250 cycles, all burst-free), stratified profile likelihood achieves calibrated distant-control statistics (0/2,000 Bonferroni hits on both patches; distance-5 body exceedance 86/2,000 = 4.30%) while eliminating the fine-stratification inflation seen in delta-method Wald (3/2,000 and 2/2,000 hits), and satisfies tightened four-body control bounds (mean statistic 1.1223 <= 1.60). An exact four-to-three-body ratio separates expected four-body Y-error plaquettes (0.7628 and 0.7629 at 170 cycles) from circuit-forbidden cross-round motifs (0.2504 and 0.2165; difference +0.5124 and +0.5464). Frozen circuit-forbidden triples replicate 10/10 across all 10 held-out distance-7 runs alongside persistent temporal hotspots at stabilizers 0 (10/10) and 26 (9/10 against threshold 10.752), whereas cross-basis stability of circuit-supported weights fails below 0.90 in 3/4 validation-holdout and 4/5 final-test rounds and is explicitly withdrawn.
- **Availability and Implementation:** Source code, SHA256-locked validation manifests, and diagnostic plot caches are available at `https://github.com/ojr-projects/weft-qec`.

---

## 1. Introduction

1. **Physical noise characterization without decoder auditing:** Superconducting surface-code processors record millions of binary stabilizer detection events per run, enabling direct hardware noise characterization independent of logical-flip decoding (`GoogleQuantumAI2025_Willow`, `Fowler2012_SurfaceCodes`, `Arms2025_WillowDEM`, `Spitz2018_AdaptiveWeights`). Explicitly state our strict non-audit scope: we characterize physical multi-detector syndrome correlations against circuit-level detector error models (`Gidney2021_Stim`) without evaluating or auditing logical decoders.
2. **The primal log-linear vs. $\mathbb{F}_2$ XOR-DEM mismatch:** Circuit Pauli faults combine by modulo-2 addition (XOR convolution), not multiplicative log-linear Gibbs potentials. Consequently, the primal three-way log-linear interaction $\theta_{123}$ is strongly nonzero ($\approx -9.5$ at error rate $0.005$) even on a purely pairwise XOR triangle, causing massive false positives under any 1-body or 2-body rate mismatch.
3. **Three unresolved statistical gaps:**
   - **(a) Rare-event calibration:** At typical detection rates ($p \approx 0.005\text{–}0.08$), $(1,1,1)$ triple counts are sparse and Poisson-skewed, breaking unregularized marginal Wald variance estimates (`Arms2025_WillowDEM`).
   - **(b) Collider-free burst and drift quarantine without incidental-parameter inflation:** Cosmic-ray bursts (`McEwen2022_CosmicRays`) and temporal drift inflate unstratified tests; conditioning on total syndrome weight within the tested window introduces Berkson negative collider bias (`Berkson1946_Collider`); quantile-based stratification straddles bimodal valleys; and fine stratification across many empty or sparse cells inflates standard delta-method Wald tests (`NeymanScott1948_Incidental`).
   - **(c) Attribution of higher-order hardware excess:** Standard circuit $Y$-errors generate four-detector plaquette hyperedges whose three-body projections overlap with genuine three-body hardware excess or leakage cascades (`Miao2023_Leakage`), requiring joint Order-4/Order-3 separation.
4. **Overview of WEFT-QEC:** Four core contributions—(i) exact Primal–Dual Walsh–Hadamard Möbius parameterization ($w_{123}$, $w_{1234}$) invariant to lower-order miscalibration, (ii) Schur-complement constrained profile likelihood-ratio testing across `(time block x fixed-width distant-stabilizer activity)` strata, (iii) a four-detector witness barrier ($M_{\text{mix2}}$) and exact Order-4/Order-3 ratio ($R_{4/3}$), and (iv) a ternary $\{0, 1, \text{leaked}\}$ iterative proportional fitting extension ($2 \times 3^3$) for non-XOR leakage cascades.

---

## 2. Results

### §2.1 Primal–Dual Möbius duality and adversarial synthetic calibration
- **Mathematical engine (`v05_canonical_gates.json` Gate 0):** Exact Walsh–Hadamard parity transformation $C = H_{2^k} p$ recovers pure $k$-body XOR weights to machine precision (`1.25e-16` at Order 3; `1.56e-16` at Order 4), C99 bitplane `POPCNT` counting matches NumPy exactly (`0` diff), and batched Schur-complement constrained profile MLE agrees with SciPy L-BFGS-B (`1.02e-10` and `8.73e-11`).
- **Seven synthetic oracle-fail and power gates (`Supplementary Table S1`, `Figure 1`):**
  - *Gate 1 (Pairwise miscalibration):* Primal log-linear fails (`FWER = 1.00`, median max $|Z| = 6.02$), while Dual-WEFT 1-sample (`0.06`), 2-sample (`0.04`), and delta-method Wald (`0.04`) remain calibrated.
  - *Gate 2 (Drift + `0.3%` bursts + collider trap):* Unstratified 2-sample (`1.00`), pooled 1-sample (`1.00`), in-window weight conditioning (`1.00`, `99.03%` negative collider bias), and quantile disjoint stratification (`0.98`) fail; fixed-width distant-witness stratification controls FWER (`0.02` 1-sample, `0.06` 2-sample).
  - *Gate 3 (Rare-event $(1,1,1)$ skew at $p = 0.005, N = 100\text{k}$):* Marginal Wald (`1.00`, median max $|Z| = 22.29$) and unregularized DMW (`1.00`) explode; constrained profile LRT holds `0.00` FWER and outperforms pseudocount-0.5 DMW on rare-signal power (`1.00` vs `0.89` 1-sample; `0.90` vs `0.73` 2-sample).
  - *Gate 4 ($Y$-error cancellation & 4-detector witness barrier):* Under matched $Y$-error plaquettes, profile LRT holds `0.00` background FWER with `0.92` power (vs connected cumulant $k_{ijk}$ `1.00` background FWER, `0.16` matched power); $M_{\text{mix2}}$ clears `100%` of planted 3-body terms (median $\Delta\text{LL} = +36.08$) and rejects `100%` of patch-burst decoys ($-125.77$).
  - *Gate 5 & Gate 6 (Willow geometry `2%`/`5%` synthetic bursts & formal Order-4):* On Willow geometry with `2%` bursts, pooled LRT (`1.00`), pooled DMW (`1.00`), and fine-stratified DMW (`0.50`) fail while stratified profile LRT holds `0.00` (`mean G2 = 1.0256`). At Order 4 (`N = 550k`, 275 quads), stratified profile LRT holds `0.05` FWER where fine-stratified DMW inflates to `0.35` (`Neyman–Scott` bias) and primal 16-cell / pooled burst tests fail (`1.00`), while recovering planted four-body weight cleanly (`1.00` power, $\hat w_4 = 0.000656$ vs $0.000650$).
  - *Ternary leakage cascade (`v01_qec_oracle_gate.json` Gate 5):* Exact $2 \times 3^3$ IPF + 1-df `(2,1,1)` leakage-synergy contrast achieves `1.00` power (`0.98` CMH-8df; `0.00`/`0.04` null FPR) vs `0.52` (`leaked -> 1`) and `0.10` (`leaked -> 0`) under binarized testing.

### §2.2 Held-out burst-free calibration, real-data baseline contrast, and Order-4 inflation bounds (`H1`)
- **Landscape breadth (`Figure 2` Panorama, `44` Willow 105Q runs):** Summarize the full permitted acquisition landscape across distance-7 (`48` bulk stabilizers) and distance-5 (`24` bulk stabilizers) patches, `X`/`Z` memory bases, and cycle counts (`r50`–`r250`), noting that all 44 real Willow runs are pre-cleaned/burst-free (`frac > 2x median = 0.0`, drift ratio `1.003–1.039`).
- **Held-out distant-control calibration (`Table 1`, `Supplementary Table S2`):** On the 20 locked final-test runs (`r170`–`r250`, `200` distant-control triples per run at lattice distance $\ge 4$), stratified 1-sample profile LRT (`strat_1s_w0`) achieves `mean G2 = 0.9662` (`max = 1.0421`, `0/2,000` Bonferroni hits vs `0.08` expected, `85/2,000 = 4.25% > 3.84`) on distance-7 and `mean G2 = 0.9715` (`max = 1.0970`, `0/2,000` hits vs `0.16` expected, **`86/2,000 = 4.30% > 3.84`**) on distance-5 (strictly enforcing `[T12-S18](b)`).
- **Real-data competitor contrast (`Figure 2`, strictly enforcing `[T12-S18](c)`):**
  - Across the exact same 20 held-out final-test runs, fine-stratified delta-method Wald (`strat_dmw_w0`) suffers Neyman–Scott inflation (`d7 avg = 1.3890`, `3/2,000` Bonferroni hits, `8.70% > 3.84`, max `24.567`; `d5 avg = 1.1917`, `2/2,000` hits, `7.30% > 3.84`, max `20.390`), which stratified profile LRT completely eliminates.
  - Conversely, pooled delta-method Wald (`pooled_dmw_w0`) is equally well calibrated on these burst-free held-out runs (`d7 avg = 0.9677`, `0/2,000`; `d5 avg = 0.9697`, `0/2,000`). State explicitly per `[T12-S18](c)` that because all 20 held-out runs had zero burst-active shots, the final-test runs confirm calibration on burst-free data (neither superiority over `pooled_dmw_w0` nor a live burst-robustness test); burst resilience is instead established in the real-Willow `2%`/`5%` burst-injection stress test (`v05_willow_dev_unified.json`), where `pooled_dmw_w0` explodes (`100/200` at `2%`, `198/200` at `5%`) while stratified profile LRT remains at `0/200`.
- **Tightened Order-4 inflation bound (`T12-S18(c)`):** Across `1,000` distant Order-4 control quads (`100` per distance-7 run), the binding clause `avg_mean_g2 <= 1.60` (at mean window count `W = 51.0`, where `excess/W <= 0.040` allows `3.04`) is satisfied at `1.1223` (`per-run 0.8379–1.3477`), `excess/W = 0.002398`, `max |mean w4_hat| = 1.20e-6 <= 1.5e-5`, with `1/1,000` Bonferroni hit (`Z/r210`, `G2 = 14.404 < 20`, `0/1,000` with `G2 >= 20`). Present strictly as a bounded inflation test rather than nominal $\chi^2_1$ calibration.

### §2.3 Order-4 to Order-3 ratio ($R_{4/3}$) separates four-body $Y$-error plaquettes from circuit-forbidden cross-round motifs (`H3`)
- **Physical geometry & mid-cycle Hadamard split (`v04_willow_audit_polish.json`, `Figure 3`):** Simultaneous `CZ` layers with mid-cycle global data Hadamards (`H_data` between `CZ` layers 1 and 2) create 25 same-round `[X, X, Z, Z]` data-qubit diamonds (`D1`) and 25 circuit-supported mixed cross-round diamonds (`D2_mixed_SI>0`), versus 75 circuit-forbidden mixed cross-round (`D2_mixed_SI=0`) and 50 forward cross-round (`D2_fwd`) quads.
- **Confirmed `H3` separation (`Table 1`, strictly enforcing `[T12-S18](d)`):** Evaluated on the pre-named primary round (`r170`), `25` `D1` plaquettes vs `9` unique enclosing `B2_df` quads on `7` distinct data qubits (`B = 200` shot-cluster bootstrap):
  - `X/r170`: `D1 = 0.7628` (boot `0.7628 [0.7612, 0.7645]`) vs `B2_df = 0.2504` (boot `0.2491 [0.2273, 0.2703]`), difference `+0.5124` (`[+0.4918, +0.5348]`).
  - `Z/r170`: `D1 = 0.7629` (boot `0.7627 [0.7611, 0.7647]`) vs `B2_df = 0.2165` (boot `0.2165 [0.1952, 0.2383]`), difference `+0.5464` (`[+0.5237, +0.5671]`).
  - Consistent with development (`r50`: `+0.5177`/`+0.4757`) and validation holdout (`r90`: `+0.5140`/`+0.5212`) (`Supplementary Table S3`).
- **Exact Order-4 excess & first-order algebra caveat (`T12-S6`, `T12-S7`):** Circuit-supported `D1` and `D2_mixed_SI>0` clear `G2 >= 20` on `25/25` quads across all `10` runs, while circuit-forbidden `D2_mixed_SI=0` (`49–58/75` at `G2 >= 20`) and `D2_fwd` (`12–18/25`) exceed `D4` controls (`0/1,000 >= 20`) (`Supplementary Table S4`). Present $R_{4/3} = q + O(\epsilon)$ strictly as exact first-order conditional-independence algebra explaining why ~75% of the `B2_df` three-body excess is not explained by the tested four-detector term (without claiming a single physical leakage-only mechanism).

### §2.4 Persistent circuit-forbidden triples, temporal stabilizer hotspots (`H4`), and honest failure of cross-basis stability (`H2` withdrawn)
- **Confirmed `H4` (`Table 2`, `Figure 4`):**
  - Frozen development (`r50`) top-10 circuit-forbidden (`Class II`) triples replicate `10/10` same-sign AND `10/10` Bonferroni significant (`min G2 = 281.5` vs `16.850`) in every single held-out distance-7 run (`10/10` runs across `X/Z`, `r170`–`r250`).
  - Persistent single-stabilizer 3-round temporal (`A1`) hotspots evaluated against exact 48-test threshold **`crit48 = chi2.isf(0.05/48, 1) = 10.752`** (`[T12-S18](b),(d)`): stabilizer `0` `(0, 8)` clears in `10/10` runs (`G2 = 116.28–413.43`, 4-round `A4 10/10`) and stabilizer `26` `(6, 12)` clears in `9/10` runs (`Z/r170 G2 = 9.95 < 10.752`, remaining 9 runs `14.66–444.58`, `A4 6/10`). Stabilizers `13` (`6/10`, `A4 8/10`) and `14` (`8/10`, `A4 6/10`) and the `RL_DEM` `Z`-basis asymmetry (`4/10` same-sign vs `10/10` in `X`) are reported strictly as descriptive, non-claim context (`[T12-S18](d)`, `Supplementary Table S5`).
- **Honest failure and withdrawal of `H2` (`[T12-S18](a)`, `Table 2`, `Supplementary Table S6`, `Figure 4`):**
  - Pre-registered `H2` (`X` vs `Z` cross-basis Pearson $r \ge 0.90$ on circuit-supported `Class I` weights) failed on the validation holdout in `3/4` distance-7 `Class I` rounds (`r90: 0.7007/0.6652`, `r130: 0.6904/0.6721`, `r150: 0.4723/0.4160`) and was permanently withdrawn before unsealing the final test set.
  - Descriptively on the final test set, `d7 B1 Class I` cross-basis agreement again falls below `0.90` in `4/5` rounds (`r190: 0.7634`, `r210: 0.7308`, `r230: 0.5326`, `r250: 0.4791`; only `r170` passes at `0.9584`), with connected cumulant `naive_k3` failing identically (`0.4558–0.7346`). Individual `Class I` weights are therefore not stable between separate `d7` acquisitions, whereas Spearman rank correlation stays high (`0.8681–0.9800`), `d5` stays `0.9366–0.9976`, and `d7 B1 Class II` stays `0.9293–0.9503` (clearly outperforming `naive_k3` `0.7028–0.8110` on `r210–r250`).
  - Frame post-hoc outlier localization (`E48`: single motif `594` driving `r210`/`r230`, motif `668` driving `r190`, and stabilizer cluster `28/34/35/38` recurring in `r250` as in validation `r150`) explicitly as post-hoc observation rather than a confirmed finding.

---

## 3. Discussion & Limitations (`[T12-S18](e)`)

1. **Single-device / single-patch generality:** Results establish calibration and localized multi-body tomography on one device (`105Q` Willow) and two surface-code patches (`d7_at_q6_7`, `d5_at_q4_7`). The `72Q`, Sycamore `6804040`, and `repetition` archives were never tested and remain permanently sealed.
2. **Burst-regime and exclusion-halo scope limits:** Willow `105Q` public acquisitions contain zero global burst-active shots, so burst immunity is demonstrated via calibrated synthetic and real-data burst injections; moreover, distant-stabilizer stratification ($d \ge 4$) cannot quarantine purely local bursts confined inside the $d < 4$ halo (`VAULT_FINAL_PREREG` §4).
3. **Relationship to direct DEM estimation & Pauli-channel Fourier theory:** Contrast WEFT-QEC's exact constrained profile-LRT inference against direct syndrome moment inversion (`Arms2025_WillowDEM`) and hypercube Fourier estimation (`Wagner2022_SyndromePauli`, noting exact theorem-level comparison pending `M6` full-text check), highlighting the non-audit physical characterization role.

---

## 4. Methods

### §4.1 Discovery Provenance and Anti-Leakage Governance *(Ultra-Brief ~1 Paragraph, ~95 words, per `MANUSCRIPT_PROTOCOL.md` §2.1)*
- **Draft Plan:** One concise paragraph explaining that initial problem framing and prototypes from the human PI underwent iterative statistical refinement by an AI implementer strictly inside isolated synthetic and development (`r50`, `r70`) splits, followed by six antagonistic read-only audits across validation (`r90`–`r150`) and final-test (`r170`–`r250`) splits by an independent model family. Single-shot vault locks, SHA256-pinned scripts, and verbatim failure/bug records guard against adaptive overfitting, Goodharting, and sandbagging; full procedural governance and the complete audit/withdrawal ledger appear in `Extended Data Fig. 1` and `Extended Data Note 1`. End with the exact handoff sentence: *"Having bounded discovery provenance above, Sections 4.2–4.7 present the mathematical, statistical, and empirical specifications in standard standalone form."*

### §4.2 Dataset, Disjoint Split Architecture & Non-Audit Exclusion
- Willow `105Q` `.b8` bit-packed syndromes, ideal Stim circuits, `SI1000` / `RL` DEMs, disjoint cycle-count splits (`r50, r70` development; `r90`–`r150` validation; `r170`–`r250` final test; `44` total runs), and permanent exclusion of logical observable flips and external chips.

### §4.3 Primal–Dual Möbius Duality on $\{0, 1\}^3$ and $\{0, 1\}^4$
- Exact derivation of $C = H_{2^k} p$, alternating-sign dual log-ratios $w_{123}$ and $w_{1234}$, identical vanishing under arbitrary lower-order XOR-DEM miscalibration, and first-order $R_{4/3} = q + O(\epsilon)$ conditional-independence identity.

### §4.4 Constrained XOR Profile Likelihood Ratio Tests & SOTA Baselines
- 6-parameter (Order-3) and 14-parameter (Order-4) Schur-complement Newton solvers, boundary regularization (`boundary_eps = 1e-4`), C99 `u64` bitplane scanner (`bitplane_popcnt.c`), and exact definitions of `pooled_dmw_w0`, `strat_dmw_w0`, `naive_k3`, and `primal_2x2x2` baselines.

### §4.5 Collider-Free Distant-Witness Stratification & 4-Detector Witness Barrier (`M_mix2`)
- `(4 time blocks x 15 fixed-width distant-activity bins)` over $d \ge 4$ remote stabilizers (`min_stratum_n = 500`), explanation of why in-window conditioning fails (`Berkson1946_Collider`) and fine-stratified Wald inflates (`NeymanScott1948_Incidental`), plus 16-cell `M_mix2` likelihood-ratio test.

### §4.6 Ternary $\{0, 1, \text{leaked}\}$ Iterative Proportional Fitting ($2 \times 3^3$)
- Exact 4-marginal e-flat IPF `[ijk][Yij][Yik][Yjk]` and 1-df `(2,1,1)` leakage-synergy Generalized CMH test.

### §4.7 Planned Two-Tier Table Architecture (`MANUSCRIPT_PROTOCOL.md` §2.2 Rule 1)
- **Main Tables:**
  - **Table 1:** Held-out final-test summary (`H1` Order-3 calibration & baseline contrast, Order-4 inflation bound, and `H3` $R_{4/3}$ separation on `r170`).
  - **Table 2:** Held-out `H4` replication (top-10 circuit-forbidden triples & hotspots `0`, `26` vs `10.752`) alongside withdrawn `H2` summary (`3/4` validation-holdout + `4/5` final-test failures).
- **Supplementary Tables:**
  - **Supplementary Table S1:** Complete 7-gate + ternary Gate 5 synthetic adversarial calibration & power matrix.
  - **Supplementary Table S2:** Per-run (`20` final-test + `16` validation-holdout runs) Order-3 & Order-4 distant-control metrics and burst anatomies across all baselines.
  - **Supplementary Table S3:** Cross-split $R_{4/3}$ replication (`r50`, `r90`, `r170`) with full bootstrap intervals.
  - **Supplementary Table S4:** Complete 10-run Order-4 quad classification (`D4`, `D1`, `D2_fwd`, `D2_mixed_SI>0`, `D2_mixed_SI=0`) with Bonferroni and `G2 >= 20` counts.
  - **Supplementary Table S5:** Complete 10-run `H4` hotspot margin matrix (stabilizers `0`, `26`, descriptive `13`, `14`) and descriptive `RL_DEM` cross-basis counts.
  - **Supplementary Table S6:** Complete 40-row descriptive cross-basis table (`d7` & `d5`, `r170`–`r250`) + post-hoc `E48` outlier sensitivity and plain-language-to-repository artifact key mapping.

---

## Extended Data Note 1 — Full Procedural Derivation, Adversarial Audit & Anti-Leakage Record *(Compiled into Single PDF at `M6.5`)*

- **Full Procedural Arc:** Human PI's initial ideation & prototypes (`IDEATION_INTAKE_2026-12-07_BILINEAR_QEC.md`, `BRIEF.md`, `PRE_EXEC_EVAL.md`) -> iterative `v0.1`–`v0.5` hillclimbing by Gemini Neon strictly inside synthetic and `DEV` (`r50`, `r70`) splits -> six read-only adversarial audits by Claude Fable (`AUDIT 1` Pass 1 `NO-GO`, Pass 2 `NO-GO`, Pass 3 `GO`; `AUDIT 2` `overall_go = False` / `VAULT_FINAL NO-GO`; `AUDIT 3` Pre-Unseal `GO`; `AUDIT 3` Final `VERIFIED` for `{H1, H3, H4}`).
- **Four Auditable Controls Against AI Slop, Goodharting & Sandbagging:**
  1. *Physical single-shot vaults & cryptographic freezes:* `VAL_DEV` (`r90`–`r150`), `VAULT_FINAL` (`r170`–`r250`), `LOCK_SHA256.txt` (`6852431f...`), `LOCK_VAULT_FINAL_SHA256.txt` (`2c022d56...`, `11/11 OK`), and permanently sealed external archives (`72Q`, `6804040`, `repetition`, `obs_flips_*`).
  2. *Cross-family read-only auditing:* `6` passes, `18` numbered steers (`T12-S1`–`T12-S18`), `0` PI waivers (`[WAIVED — O.J.R.]`), independent sidecar reproductions (`0` mismatches), and `verify_promotion_integrity.py` (`21/21` SHA256 parity).
  3. *Anti-sandbagging ledger:* Explicit documentation of `H2`'s `3/4` `VAL_DEV` failure & permanent withdrawal, `4/5` `VAULT_FINAL` descriptive failure, `T12-S6`/`T12-S7` withdrawal of physical leakage mechanism claims for $R_{4/3}$, Route 1 pre-unseal bound tightening (`avg_mean_g2 <= 1.60`), `v0.1`–`v0.5` internal-review optimizer/loader bug fixes (`boundary_eps`, `jac=True` BFGS fix, `allow_val_dev` propagation, `D2_rev` deduplication), and `T12-S18(b)` literal corrections (`10.752`, `4.30%`).
  4. *Calibration, oracle-fail & deterministic parity:* 7 synthetic oracle-fail gates + `0.000e+00` `DEV` round-trip parity + zero unverified prose numbers.
