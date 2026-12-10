# Mode C M4 Independent Manuscript Review (`review_m4_neon.md`) — `weft-qec`

**Target:** `manuscript/draft.md` (lines 1–316)  
**Audited Against:** `docs/MANUSCRIPT_PROTOCOL.md` (§2.1, §2.2), `AUDIT_STATE.md` (`[T12-S18](a)–(e)`), `manuscript/FIGURE_SPEC.md` §2, `scripts/figdata.py`, `scripts/plot_fig1.py`–`plot_fig4.py`, `scripts/plot_edfig1_governance.py`, and verified JSON artifacts in `results/`.

---

## 1. Overall Verdict & Big-Picture Assessment

**Verdict: REVISION REQUIRED (targeted parity, §2.2 prose/formatting, and QEC intuition fixes before M5/M6.5).**

### Big-Picture Scientific Sense & Logical Arc
The draft gets the hardest parts of the science and governance right. The logical arc lands cleanly for a combined QEC and statistics audience:
1. **Algebraic diagnosis (`Fig. 1`):** Exposing why modulo-2 XOR convolution makes primal log-linear three-way interactions explode on purely pairwise circuits, and why rotating into Walsh–Hadamard parity space isolates pure three- and four-body XOR weights.
2. **Statistical calibration under real-world traps (`Fig. 1`–`2`):** Resolving sparse $(1,1,1)$ Poisson skew, cosmic-ray bursts, Berkson collider bias, and fine-stratification Neyman–Scott inflation with constrained Schur-complement profile likelihood ratios over 60 fixed-width distant-witness strata.
3. **Hardware findings and honest negative result (`Fig. 3`–`4`):** Demonstrating on held-out Willow runs that circuit-forbidden triples replicate 18/18 (`10/10` final test), temporal hotspots persist at stabilizers 0 and 26, and $R_{4/3}$ leaves ~75%–78% of the circuit-forbidden cross-round excess unexplained by the tested four-detector term—while transparently reporting the pre-registered failure and withdrawal of `H2` cross-basis stability on distance-7 circuit-supported triples.

Governance compliance is also strong: Methods §4.1 is 95 words with the required transition to standalone core Methods (§4.2–§4.6), `Extended Data Note 1` houses the full provenance/anti-sandbagging record, both Main Tables (`Table 1`–`2`) and all six Supplementary Tables (`S1`–`S6`) are built, and all five `[T12-S18]` wording constraints are respected in substance.

### Why Revision Is Required Before M5/M6.5
Four concrete gaps prevent immediate sign-off:
1. **One factual rate-range conflation in Results §2.2 (line 37)** that quotes per-run global mean detection rates (`0.0680–0.0830`) as if they were the per-stabilizer rates plotted in `Fig. 2b` (`0.0350–0.1251`), plus an ambiguous forward-quad denominator on line 49 and an incomplete Gate 5 Order-4 FWER entry in `Supplementary Table S1` (line 201).
2. **Heavy §2.2 Rule 1 violations (over-parenthesized number dumps):** The Abstract (437 words total; ~312-word Results block) and Results §§2.1–2.4 pack 8–11 numbers across 3–4 parentheticals per sentence, duplicating matrices already cleanly offloaded into `Table 1`–`2` and `Supplementary Tables S1`–`S6`.
3. **§2.2 Rule 2/4 formatting and terminology leaks:** Broken hybrid math with literal `_` and `^` outside `$...$` in Methods; raw ASCII `<=`/`>=`; leaked internal manifest indices (`motif 668`, `motif 594`, `motifs 599–601`) and artifact jargon (`sidecar`) in Results §2.4; an internal M6 workflow note left in Discussion (line 67); and pervasive backtick spam plus unmapped code keys (`D2_mixed_SI>0`, `RL_DEM`, `A1`, `A4`, `VAL_DEV`, `VAULT_FINAL`) in Supplementary Tables S2–S6.
4. **Three missing QEC/statistical intuition bridges:** (i) *why* XOR addition produces $\theta_{123} = -9.48$ and *why* WEFT-QEC needs a constrained profile LRT rather than plug-in $\hat w_{123}$; (ii) plain definitions of *circuit-supported*, *circuit-forbidden* (and unexplained *"doubly circuit-forbidden"* on line 45), plus *why* three-round single-stabilizer correlations (`0`, `26`) indicate persistent multi-round faults unlike 1–2 round readout errors; and (iii) concrete hardware-characterization takeaways in Discussion.

---

## 2. Section-by-Section Findings

### Abstract (Lines 3–9)
1. **Lines 5–9 — `[STYLE]` Abstract length & Rule 1 number-stacking; raw `<=`.**  
   - *Evidence:* The Abstract is ~437 words (~312 words in **Results** alone), with sentences carrying four parentheticals and 8–10 numbers (e.g., `Evaluated on held-out surface-code runs... (distance-7...) ... (0/2,000...) ... (3/2,000...) ... (mean statistic 1.1223 <= 1.60)`), plus raw ASCII `<=` on line 7.  
   - *Fix:* Condense the Abstract to ~230–260 words matching *Bioinformatics* / `manuscript/outline.md` density (keep headline counts `0/2,000`, `86/2,000 = 4.30%`, `1.1223 ≤ 1.60`, `R_{4/3}` separation, `10/10` replication, `10.752` hotspots, and `H2` `3/4` + `4/5` failure, dropping redundant inline comparators already in `Table 1`–`2`), and replace `<=` with `≤`.

### 1. Introduction (Lines 13–21)
2. **Lines 17–21 — `[SUBSTANTIVE]` Missing upfront definition of *circuit-supported* vs. *circuit-forbidden* motifs.**  
   - *Evidence:* Introduction introduces XOR convolution and $Y$-plaquettes, then Results §2.3 (line 45) drops *"doubly circuit-forbidden"* and §2.4 (line 55) drops *"circuit-supported"* without a prior definition in plain scientific terms.  
   - *Fix:* Add one concise sentence at the end of line 21 defining the partition: *circuit-supported* motifs are predicted to have nonzero weight by the standard Pauli circuit model, whereas *circuit-forbidden* motifs have exact weight zero under that model and therefore isolate unmodeled hardware correlations.

### 2. Results — §2.1 Primal–Dual Möbius Duality & Synthetic Calibration (Lines 27–33)
3. **Lines 29–31 — `[SUBSTANTIVE]` Missing physical and statistical intuition bridges.**  
   - *Evidence:* Line 29 states $\theta_{123} = -9.48$ as a bare fact without explaining *why* XOR addition breaks multiplicative Gibbs factorization, and line 31 jumps straight to comparing profile-LRT vs. Wald curves without explaining *why* plug-in Möbius weights $\hat w_{123}$ cannot simply be tested directly.  
   - *Fix:* Add 1–2 intuitive sentences: (i) two pairwise XOR flips `(1,2)` and `(2,3)` cancel detector 2 to populate `(1,0,1)`, generating non-multiplicative cell ratios that drive $\theta_{123} \ne 0$; (ii) direct plug-in estimates fail under sparse `(1,1,1)` counts and 60-stratum nuisance sparsity, motivating constrained profile likelihood over the lower-order XOR weights.
4. **Line 33 — `[STYLE]` Severe §2.2 Rule 1 violation (prose dumping `Supplementary Table S1`).**  
   - *Evidence:* Line 33 consists of three 60–74 word sentences carrying 11 numbers each (`188/2,024`, `18/2,024`, `99.03%`, `3/2,024`, `0.98–1.00`, `0/2,024`, `0.02–0.06`, etc.), duplicating every row of `Supplementary Table S1`.  
   - *Fix:* Trim each sentence to the qualitative failure/recovery contrast and 1–2 headline numbers (e.g., contrasting FWER `0.98–1.00` for competing stratifications against `0.02–0.06` for fixed-width distant stratification, and `1.00` ternary leakage power vs. `0.52`/`0.10` binarized), citing `(Fig. 1d–f; Supplementary Table S1)` for the full gate-by-gate numbers.

### 2. Results — §2.2 Surface-Code Landscape & Calibration (Lines 35–41)
5. **Line 37 — `[PARITY]` Factual conflation of per-run mean rates (`0.0680–0.0830`) with per-stabilizer rates (`0.0350–0.1251`).**  
   - *Evidence:* Line 37 writes: *"Averaged marginal detection rates ranged smoothly across stabilizers from 0.0680 to 0.0830, with elevated activity localized to persistent temporal hotspots on the distance-7 array (Fig. 2b)."* Verified against `results/manuscript_plot_cache_raw_diagnostics.json` (`per_stabilizer_marginal_rates`) and `burst_anatomies` across all 44 runs: `0.0680` (`d5 X/r250`) to `0.0830` (`d7 Z/r90`) is the range of **per-run global mean rates** averaged across stabilizers. By contrast, time-averaged **per-stabilizer rates** plotted in `Fig. 2b` span `0.0396` to `0.1251` on distance-7 and `0.0350` to `0.1199` on distance-5 (and individual run–stabilizer cells in `Fig. 2a` span `0.0335` to `0.1510`).  
   - *Fix:* Rewrite line 37 as: *"Per-run global detection rates spanned 0.0680 to 0.0830 across all 44 acquisitions, while time-averaged per-stabilizer rates ranged from 0.0350 to 0.1251 with elevated rates at persistent distance-7 hotspots (Fig. 2a,b)."*
6. **Line 41 — `[STYLE]` §2.2 Rule 1 parenthetical overload + raw `<=`.**  
   - *Evidence:* Three consecutive sentences stack 8–10 metrics inside parentheticals that duplicate `Table 1` verbatim, and line 41 uses `<= 1.60`.  
   - *Fix:* Keep only the headline calibration counts (`0/2,000` hits; distance-5 body `86/2,000 = 4.30%`), fine-stratified Wald inflation means (`1.3890` and `1.1917`), pooled-Wald burst-free parity (`0.9677` and `0.9697`), and four-body bound (`1.1223 ≤ 1.60`, `0/1,000` at `G² ≥ 20`) in clean linear sentences pointing to `(Fig. 2f–h; Table 1; Supplementary Table S2)`. Replace `<=` with `≤`.

### 2. Results — §2.3 Order-4 / Order-3 Attribution (Lines 43–49)
7. **Line 45 — `[SUBSTANTIVE]` Unexplained *"doubly circuit-forbidden"* and notation `[X, X, Z, Z]`.**  
   - *Evidence:* Line 45 writes `same-round [X, X, Z, Z] four-detector plaquettes` and `10 of the top 15 doubly circuit-forbidden cross-round triples` without explaining what *"doubly"* means (forbidden under both simulated and reinforcement-learning DEMs, or simply cross-round circuit-forbidden triples) and before §2.4 introduces those top triples.  
   - *Fix:* Write `same-round (X, X, Z, Z) four-detector plaquettes`, drop *"doubly"* (or gloss it in four words as *absent from both reference models*), and add a brief clause explaining that testing their enclosing quads determines whether cross-round three-body excesses are mere shadows of four-body hardware faults.
8. **Line 49 — `[PARITY]` Ambiguous forward-quad denominator (`12–18/25` vs. `50` total forward quads).**  
   - *Evidence:* Line 45 states there are `50 forward cross-round quads`, whereas line 49 states `49–58/75 (mixed) and 12–18/25 (forward) quads` cleared `G² ≥ 20`. In `vault_final_audit3_sidecar.json`, the 50 forward quads comprise two 25-quad directional sub-families (`D2_fwd_XZ_0011`: 12–18/25; `D2_fwd_ZX_0011`: 12–16/25; combined 24–33/50).  
   - *Fix:* Clarify as *"12–18/25 in each forward direction"* (or *"24–33/50 forward quads"*).
9. **Lines 47, 49 — `[STYLE]` Rule 1 nested-bracket overload + raw `>=`.**  
   - *Evidence:* Line 47 embeds bootstrap means and CIs inside multiple parentheticals already in `Table 1`; line 49 uses `*G*² >= 20` twice.  
   - *Fix:* State `0.7628 vs. 0.2504 (+0.5124)` in X and `0.7629 vs. 0.2165 (+0.5464)` in Z, citing `(Fig. 3b,c; Table 1; Supplementary Table S3)` for the 200-replicate shot-cluster bootstrap CIs; replace `>=` with `≥`.

### 2. Results — §2.4 Persistent Hotspots & `H2` Withdrawal (Lines 51–57)
10. **Line 53 — `[SUBSTANTIVE]` Missing physical QEC interpretation of three-round temporal hotspots; mixed cycle/round terminology.**  
    - *Evidence:* Line 53 jumps into `Over three consecutive cycles, pre-registered hotspot stabilizer 0 exceeded...` without explaining *why* a three-round same-stabilizer correlation is physically notable (standard Pauli measurement errors correlate at most two adjacent rounds, whereas three- and four-round self-correlations indicate persistent multi-round faults such as leakage or slow defects). Also mixes `three consecutive cycles` with `four-round persistence`.  
    - *Fix:* Add a 1-sentence physical gloss before the hotspot counts and standardize on *three-round* / *four-round* throughout.
11. **Line 57 — `[STYLE]` / `[PARITY]` Leaked internal IDs (`motif 668`, `motif 594`, `motifs 599–601`, `sidecar`) and unprinted figure claim (`0.64 (Fig. 4e)`).**  
    - *Evidence:* Line 57 uses internal artifact jargon (`final-test sidecar`) and 0-based manifest indices (`motif 668`, `motif 594`, `motifs 599–601`), which `plot_fig4.py` deliberately omitted in favor of physical stabilizer coordinates. Furthermore, `"where dropping two motifs left correlation at 0.64 (Fig. 4e)"` cites `(Fig. 4e)`, even though `Fig. 4e` only prints `"cluster, not one motif"` (`0.64` is in `AUDIT_LOG_UPSTREAM_TRACK12.md` E48, not on the figure or in `Table S6`).  
    - *Fix:* Replace `the final-test sidecar` with `per-motif final-test estimates`; identify the outliers by their physical stabilizer indices `(40, 44, 46)`, `(27, 33, 34)`, and cluster `(28, 34, 35, 38)` (recording manifest indices `668`, `594`, `599–601` and the `0.64` two-motif sensitivity in `Supplementary Table S6` if desired); and cite `Supplementary Table S6` rather than `(Fig. 4e)` for `0.64`.

### 3. Discussion (Lines 61–67)
12. **Lines 63–67 — `[SUBSTANTIVE]` Internal M6 stage note leaked in prose + underdeveloped practical QEC payoff.**  
    - *Evidence:* Line 67 concludes: *"Finally, direct theorem-level comparison with Wagner et al. (2022) awaits full-text verification during citation audit."* That is an internal `M6` todo note (`AUDIT_STATE.md`), not publishable scientific prose. In addition, the Discussion does not spell out how QEC experimentalists can act on WEFT-QEC outputs (e.g., flagging persistent hotspot stabilizers and circuit-forbidden cross-round neighborhoods for targeted gate/leakage calibration, and avoiding linear cross-basis extrapolation across separate distance-7 acquisitions).  
    - *Fix:* Add 2 sentences on practical hardware diagnostics in §3 paragraph 2, and replace the M6 todo phrase in line 67 with an exact scope boundary (noting that WEFT-QEC empirically tests finite-sample spacetime interactions without claiming formal theorem-level equivalence with Wagner et al.'s syndrome Pauli-channel identifiability framework; finalize exact theorem comparison after M6).

### 4. Methods & Code/Data Availability (Lines 71–110)
13. **Line 75 (§4.1) — `[STYLE]` Minor wording polish (`six read-only adversarial audits`).**  
    - *Evidence:* §4.1 is 95 words, obeys §2.1 strictly, and links cleanly to `Extended Data Fig. 1` and `Extended Data Note 1` (`Sections 4.2–4.6` match exactly). Technically there were *three* external audit stages (`AUDIT 1`–`3`) executed across *six* audit passes (`A1-1`, `A1-2`, `A1-3`, `A2`, `Pre-Unseal`, `A3`).  
    - *Fix:* Change `six read-only adversarial audits` to `six read-only audit passes across three independent validation gates` (keeping total length ~95–100 words).
14. **Lines 83, 87, 91, 95, 99 — `[STYLE]` Broken hybrid math syntax (`_`, `^` outside `$...$`).**  
    - *Evidence:* Inline formulas mix LaTeX (`$D = \bigoplus_e ...$`) with unrendered Markdown underscores and carets: `(*H*₂*ᵏ*)_*b*,*a* = (−1)^pop(*b* & *a*)` (line 83), `*w*_*S*` and `*p*_*S*` (line 87), `*w*₁₂₃_eff = *w*₁₂₃_pure + *w*₁₂₃₄` (line 91), `*p*_*b*(*u*_*s*, *w*₀ + *w*_ref,*s*)` (line 95), and `*D*_ℓ` (line 99). At M6.5 PDF compilation these will render as literal `_` and `^` characters.  
    - *Fix:* Convert all inline mathematical expressions in Methods (and `R_{4/3}` / `w_{123}^{\text{eff}}` in Results) consistently to clean `$...$` LaTeX (or clean Unicode subscripts without raw `_`/`^`).
15. **Line 109 (Code and Data Availability) — `[PARITY]` Incomplete artifact-key mapping for Supplementary Tables.**  
    - *Evidence:* Line 109 maps `DEV`, `VAL_DEV`, `VAULT_FINAL`, `strat_1s_w0`, `pooled_dmw_w0`, `strat_dmw_w0`, `A1_same_3r`, `A4`, `B1`, `B2`, `ClassI`/`ClassII`, `D1_diamond_t0`, `C_distant_ctrl`, and `D4_distant_ctrl4`, but `Supplementary Tables S2`–`S6` also use unmapped keys `D2_mixed_SI>0`, `D2_mixed_SI=0`, `D2_fwd_XZ`, `D2_fwd_ZX`, `B2_df`, `RL_DEM`, and `H2`/`H4`.  
    - *Fix:* Complete the mapping either in line 109 or in a compact key block at the top of Supplementary Tables.

### Main Tables, Extended Data Note 1, and Supplementary Tables (Lines 113–316)
16. **Line 201 (`Supplementary Table S1`, Gate 5) — `[PARITY]` Incomplete Order-4 FWER entry.**  
    - *Evidence:* Cell reads `O3 Stratified 1s FWER = 0.00 (2% & 5%); O4 = 0.10`. Verified against `results/v05_canonical_gates.json`: `o4_strat_1s_exact_null.fwer` is `0.10` at 2% bursts (`1/10`) and **`0.20` at 5% bursts** (`1/5`, line 834).  
    - *Fix:* Change to `O4 = 0.10 (2%), 0.20 (5%)`.
17. **Lines 124, 132–136, 181, 203–316 — `[STYLE]` Backtick spam, bold-in-prose, raw ASCII `<=`/`>=`, and raw code keys.**  
    - *Evidence:*  
      - `Table 1`–`2` (lines 124, 132–136) use `<=`, `>=`, and `Bonf sig`.  
      - `Extended Data Note 1` line 181 uses `**zero**` (bold-for-emphasis inside prose) and lines 166–186 wrap ~26 plain integers/fractions/phrases in backticks (`` `6` ``, `` `18` ``, `` `8` ``, `` `10` ``, `` `0` ``, `` `3/4` ``, `` `4/5` ``, `` `100/100` ``).  
      - `Supplementary Tables S1`–`S6` contain ~90 inline backticks wrapping run names (`` `X/r170` ``), split names (`` `VAL_DEV` ``, `` `VAULT_FINAL` ``), round tags (`` `r50` ``), and contrast labels (`` `->1` ``, `` `(2,1,1)` ``), and `S2`–`S5` use raw split/code identifiers (`VAL_DEV`, `VAULT_FINAL`, `D2_mixed_SI>0`, `RL_DEM`) as primary column headers.  
    - *Fix:* Strip backticks from all non-command/non-path tokens in `Extended Data Note 1` and `Supplementary Tables S1`–`S6`; remove `**zero**` bolding on line 181; replace `<=`/`>=` with `≤`/`≥`; and use plain headers in `S2`–`S6` (with parenthetical repo keys mapped once).
18. **Lines 185–186 (`Extended Data Note 1`) — `[STYLE]` Minor precision clarifications.**  
    - *Evidence:* Line 185 (`corrected the 48-test hotspot threshold crit48 auditor typo to 10.752`) is clearer if it states `10.73 -> 10.752`; line 186 (`0.000e+00 DEV round-trip parity`) should briefly name what matched (validation and final-test runners re-executed on development runs matching `v05_willow_dev_unified.json`).  
    - *Fix:* Add those brief parenthetical clarifications.

---

## 3. Compliance Checklist

| Requirement | Status | Notes |
|---|---|---|
| **Protocol §2.1:** Ultra-brief (~80–120 w) Methods §4.1 + transition | **PASS** | 95 words (line 75); cites `Extended Data Fig. 1` & `Extended Data Note 1`; exact handoff sentence present. |
| **Protocol §2.1:** Dedicated `Extended Data Note 1` (arc + 4 controls) | **PASS (minor style)** | All 4 structural controls and anti-sandbagging ledger complete; strip backticked integers & `**zero**` bolding. |
| **Protocol §2.2 Rule 1:** Linear Minimap2 prose (≤1–2 nums/sentence) | **FAIL** | Abstract (~312-word Results) and Results §§2.1–2.4 dump multi-comparator number triplets into prose. |
| **Protocol §2.2 Rule 1:** Explicit Two-Tier Tables (`Table 1–2` + `S1–S6`) | **PASS** | All 2 Main and 6 Supplementary Tables are fully populated (no skipped tables). |
| **Protocol §2.2 Rule 2:** Single typeface / zero backtick spam | **FAIL** | ~90 backticks in `S1`–`S6` & ~26 non-path backticks in `ED Note 1`; broken `_`/`^` inline math in Methods. |
| **Protocol §2.2 Rule 3:** Zero bold-for-emphasis in body prose | **PASS (main) / FAIL (ED Note 1)** | Zero bolding in main body paragraphs (lines 13–105); `**zero**` appears on line 181 (`ED Note 1`). |
| **Protocol §2.2 Rule 4:** Plain terminology (zero dev-term leaks) | **FAIL** | Leaks `motif 668/594/599–601`, `sidecar`, `<=`/`>=`, and unmapped code keys in `S2`–`S5`. |
| **`[T12-S18](a)`:** `H2` `3/4` val + `4/5` final fail (`0.7634..0.4791`) + post-hoc `E48` | **PASS** | Accurately reported in Abstract, §2.4, Discussion, Table 2, and Table S6 (fix `sidecar`/`motif 594` wording). |
| **`[T12-S18](b)`:** Exact literals `10.752` and `d5` body `86/2,000 = 4.30%` | **PASS** | Exact everywhere (`draft.md`, `Table 1`, `Table 2`, `ED Note 1`, `figdata.py`). |
| **`[T12-S18](c)`:** `H1` burst-free calibration, `pooled_dmw_w0` parity, `strat_dmw_w0` inflation, O4 bound `≤ 1.60` at `mean W = 51.0` | **PASS** | Framed rigorously in §2.2, `Table 1`, and `S2`. |
| **`[T12-S18](d)`:** `H3` `r170` 25 vs 9 on 7 qubits; `H4` hotspots `0` & `26` (`13`/`14` desc.); `RL_DEM` `Z` `4/10` no-claim | **PASS** | All scopes and descriptive boundaries strictly honored (`RL_DEM` kept descriptive no-claim in §2.4 & S5). |
| **`[T12-S18](e)`:** Single-device/patch generality; sealed external vaults; Wagner et al. 2022 pending `M6` | **PARTIAL** | Single-device/patch and sealed vaults clearly stated; remove internal `"awaits... citation audit"` M6 phrasing from line 67. |
| **Figure & JSON Parity:** `Fig. 1a–f`, `2a–h`, `3a–f`, `4a–f`, `ED Fig. 1` & `results/*.json` | **FAIL (3 items)** | All 26 panel letters match `plot_fig1–4.py`, but fix: (1) line 37 per-run vs per-stab rate conflation (`0.0680–0.0830` vs `0.0350–0.1251`), (2) line 49 `12–18/25` forward denominator, (3) `S1` Gate 5 missing `O4 = 0.20` at 5% bursts (and line 57 `0.64` attribution to `Fig. 4e`). |


---

## 4. M4 Resolution Summary (All 18 Findings Addressed in `manuscript/draft.md`)

- **Parity Fixes (#1, #5, #8, #11, #16):** Fixed §2.2 per-run (`0.0680–0.0830`) vs time-averaged per-stabilizer (`0.0350–0.1251`) detection rates; clarified forward-quad denominator (`12–18/25 in each forward direction`); removed unprinted `(Fig. 4e)` attribution for `0.64` (now citing `Supplementary Table S6`); and added `0.20 (5%)` to `Supplementary Table S1` Gate 5 Order-4 FWER.
- **§2.2 Linear Prose, Typography & Plain Terminology (#1, #4, #6, #9, #11, #13–#15, #17, #18):** Condensed the Abstract (~254 words total) and Results §§2.1–2.4 to linear prose offloading dense numbers to `Tables 1–2` and `S1–S6`; converted all hybrid inline math in §4.3–§4.6 to clean `$...$` LaTeX; replaced all ASCII `<=`/`>=` with `≤`/`≥`; removed `sidecar` and internal manifest indices (`motif 668/594/599–601`) from main prose; completed the Code & Data Availability artifact-key mapping; stripped all non-path backticks and `**zero**` bolding from `Extended Data Note 1` and `Supplementary Tables S1–S6`; replaced raw code headers in `S2`–`S6` with plain scientific headers; and refined `§4.1` (95 words, 1 paragraph) and `ED Note 1` precision notes.
- **QEC & Statistical Intuition Bridges + Discussion Polish (#2, #3, #7, #10, #12):** Defined *circuit-supported* vs *circuit-forbidden* motifs upfront in §1; added physical/statistical intuition bridges for pairwise XOR cancellation causing $\theta_{123} = -9.48$, sparse-table breakdown of plug-in $\hat w_{123}$, and multi-round physical meaning of three-/four-round hotspot correlations; clarified `(X, X, Z, Z)` plaquettes; added actionable hardware-calibration guidance in Discussion; and replaced the internal M6 todo phrase in Discussion with a clean empirical scope boundary.
