# Kill Report — `weft-qec` (`ojr-projects/weft-qec`)

> **Status:** **PARKED / ARCHIVED TECHNICAL NOTE** *(PI decision: Oliver J. Rimington, 2026-12-11)*  
> **Repository:** [`ojr-projects/weft-qec`](https://github.com/ojr-projects/weft-qec) (promoted from [`ojr-projects/weft-hillclimb`](https://github.com/ojr-projects/weft-hillclimb) Track `12_weft_qec`)  
> **Integrity:** `21/21` SHA256 confirmatory lock checks intact (`scripts/verify_promotion_integrity.py`); `72Q` surface-code archives (`set1`, `set2`) remain 100% sealed (`0` files).

---

## 1. Executive Decision & Rationale

Following full confirmatory execution (`AUDIT 1–3`), zero-tuning external transfer (`results/external_ood_transfer_results.json`), and a comprehensive QEC domain-fit remediation (`R1`–`R9`, including pre-registered `R6 Route A` logical decoding in `results/r6_decoding_validation_results.json`), the PI elected on 2026-12-11 to **park `weft-qec` as an archived technical note** rather than pursue a standalone QEC preprint or fold QEC analyses into the active mutagenesis paper [`weft-repair`](https://github.com/ojr-projects/weft-repair).

The project was **not** killed for statistical error or pipeline failure—all confirmatory audits (`H1`, `H3`, `H4`), external transfer calibration checks, `R2`/`R3`/`R4`/`R5`/`R7` statistical upgrades, and the `R6` cross-validated decoding test executed cleanly and reproducibly. Rather, it was parked for four strategic domain-fit reasons surfaced during the independent QEC review ([`docs/audit/WEFT-QEC manuscript review steers for the driver agent.md`](docs/audit/WEFT-QEC%20manuscript%20review%20steers%20for%20the%20driver%20agent.md)):

1. **Core parity-space algebra independently exists in the QEC literature (`R1`):** When primal multiplicative $4^k$ log-linear testing from `weft-repair` failed on Pauli XOR circuits (`Gate 1 FWER = 1.00`), our pivot to Walsh–Hadamard parity-moment inversion rediscovered the exact algebraic framework already established across QEC syndrome-tomography papers from 2022–2026 (Wagner et al. 2022; Blume-Kohout & Young 2025; Takou & Brown 2025; Arms et al. 2025; Takou et al. 2026; Ye & Zhang 2026; Schwartzman-Nowik et al. 2026). Point estimates $\hat{p}$ from `WEFT-QEC`, `Arms et al.`, and `Takou & Brown` agree to 4–5 decimal places (`max |Δp̂| = 1.34 × 10⁻⁵`).
2. **Real hardware acquisitions are burst-sparse (`R7`):** The main statistical novelty—collider-free fixed-width distant-witness stratification—prevents catastrophic burst inflation above ~0.5%–2.0% injected burst rates (`0/600` hits vs `277/600` pooled Wald and `483/600` Arms et al. at 2.0%), yet all 58 real Willow 105Q, Willow 72Q repetition, and Sycamore 2023 acquisitions contain zero >2× median shots (`≤ 0.006%` transient windows > 0.20). Consequently, on unperturbed real 105Q runs, pooled Wald matches stratified LRT (`0/2,000` hits each).
3. **Modest incremental decoding margin (`R6`):** In strict two-fold cross-validation across `500,000` held-out distance-7 shots (`PyMatching 2.4.0`), adding WEFT-confirmed Order-4 and four-round temporal hyperedges (`O4/A4`) achieves a genuine, statistically significant logical error reduction across `9/10` runs and both bases (`0.294582 → 0.293902`, −340 errors, McNemar $p = 1.85 \times 10^{-4}$; and −267 atop `RL`, $p = 2.00 \times 10^{-3}$), while composable Order-3 triples help `X` yet hurt `Z` across every selector. However, a −0.23% selective margin over parity-relearned `SI1000` is a minor quantitative refinement rather than a field-changing decoding advance.
4. **Portfolio focus (`weft-repair` isolation):** Folding a niche QEC calibration benchmark into `weft-repair` risks distracting biology/genomics reviewers from `weft-repair`'s primary contribution (reverse-complement symmetry separating B-DNA duplex mechanics from post-lesion repair). Keeping `weft-repair` 100% focused on mutagenesis and archiving `weft-qec` cleanly preserves full value in both repositories.

---

## 2. Verified Findings & Preserved Assets

Everything below remains verified on committed, deterministic artifacts in this repository:

### A. Closed Confirmatory Surface-Code Ledger (`AUDIT 1–3`, Willow 105Q)
- **`H1` (Burst-free calibration + Order-4 bound):** On `20` burst-free held-out test runs (`r170..r250`), stratified profile LRT (`strat_1s_w0`) held `0/2,000` Bonferroni hits on `d7` (`mean G² = 0.9662`, `4.25%` > `3.8415`) and `0/2,000` on `d5` (`mean 0.9715`, exact body exceedance `86/2,000 = 4.30%`), removing fine-stratified Wald (`strat_dmw_w0`) inflation (`1.3890`, `3/2,000` on `d7`; `1.1917`, `2/2,000` on `d5`) while matching `pooled_dmw_w0` (`0.9677` / `0.9697`, `0/2,000`). Four-body distant controls met the `≤ 1.60` bound at `mean_W = 51.0` (`mean G² = 1.1223`, `0/1,000 ≥ 20`, `1/1,000` at `14.404`).
- **`H2` (Withdrawn & failed cross-basis Pearson `r >= 0.90`):** Failed on `d7 B1 Class I` in `3/4` `VAL_DEV` rounds (`r90, r130, r150`) and failed descriptively in `4/5` `VAULT_FINAL` rounds (`r190..r250`: `0.7634, 0.7308, 0.5326, 0.4791`; only `r170` passed at `0.9584`). Post-hoc `E48` localization (`594`, `668`, cluster `28/34/35/38`) is descriptive only.
- **`H3` ($R_{4/3}$ separation on `r170`):** Across `25` same-round `D1` plaquettes vs `9` enclosing `B2_df` quads on `7` data qubits (`B = 200` shot-cluster bootstrap), `X/r170` yielded `0.7628 vs 0.2504` (`+0.5124 [0.4918, 0.5348]`, physical $\hat{p} = 0.00527$ vs `0.000225`) and `Z/r170` yielded `0.7629 vs 0.2165` (`+0.5464 [0.5237, 0.5671]`, $\hat{p} = 0.00505$ vs `0.000190`).
- **`H4` (Top-10 `Class II` & hotspots):** Frozen top-10 circuit-forbidden triples replicated `10/10` same-sign and Bonferroni-significant across all `18/18` held-out `d7` runs (`min G² = 281.5`, median $\hat{p} = 0.000729$–`0.001690` vs `0` DEM); confirmed temporal hotspots at weight-2 boundary stabilizer `0` (`10/10`, $\hat{p} = 0.000375$) and weight-4 interior stabilizer `26` (`9/10` at exact `crit48 = 10.752`, `Z/r170 = 9.95`, `A4 6/10`, $\hat{p} = 0.000219$), with `13`/`14` and `RL_DEM` `Z` asymmetry (`4/10`) descriptive only.

### B. External Zero-Tuning Transfer (`results/external_ood_transfer_results.json`)
- Applied without retuning to `10` Sycamore 2023 `d5` runs (`2,000` controls: `strat_1s_w0` `mean 1.0338`, `5.10%`, `0/2,000` hits) and `4` Willow 72Q `d29` repetition runs (`24.9M` windows/run, `800` controls: `mean 1.0614`, `5.50%`, `0/800`; cycle-500 independent slice `0/800`, avoiding `pooled_dmw_w0` `2/800` tail hits while exposing mild `7.62%` sparse-stratum body inflation). Three-round persistence median $\hat{p}$ fell ~10-fold between cohorts (`0.00388` Sycamore vs `0.000360` Willow 72Q).

### C. `R2`–`R7` Calibration, Physical-Support & Bootstrap Upgrades (`results/r2_r4_r5_r7_upgrades_results.json`)
- **Published baseline contrast (`R2`):** `Arms et al. Alg. 4` inflated to `1.00` FWER on synthetic Gates 1–2, collapsed to `0.00` (`mean 0.117`, power `0.91` vs `1.00`) on Gate 3 rare nulls, and fired `1/600` hits on `DEV d7` controls, `197/2,000` hits on Sycamore controls (`mean 5.8007`, `39.90%` body, `max 73.588`), `2/800` on 72Q full windows, and `9/800` on 72Q cycle-500 (`max 43.582`), versus `0` hits everywhere for `strat_lrt`.
- **Harder local null & bootstrap (`R5`):** Across `6,180` motif tests simulated from a pairwise-only local Willow DEM, `strat_lrt` (`0/6,180`, `mean 1.0197`, `max 16.667`) and `unstrat_lrt` (`0/6,180`) held exact FWER control against `pooled_dmw` (`8/6,180`, `max 37.91`), `arms_alg4` (`12/6,180`, `max 49.35`), and `strat_dmw` (`38/6,180`, `max 61.24`). `200`-replicate shot-block bootstrapping yielded median VIF `1.453` (`50c`) / `1.271` (`70c`) on top-10 triples (identifying transient outliers `motif 785` / `908`), with `10/10` remaining Bonferroni-significant post-VIF.
- **Undecomposed full-Pauli DEM check (`R4`):** Rebuilding ideal Stim circuits without edge decomposition (`15`-term `DEPOLARIZE2`) reproduced exact `240/1,236` support (`0` newly supported, `top10_max = 0.0`, `10/10` covered enclosing triples zero).

### D. `R6 Route A` Pre-Registered Decoding Validation (`results/r6_decoding_validation_results.json`)

| Decoder Arm (2-Fold CV, `PyMatching 2.4.0`, `500k` shots) | Templates (Edges) | Pooled LER (Errors) | Net Δ vs `base_pij` (*p*) | `X` LER (Δ) | `Z` LER (Δ) |
|---|---|---|---|---|---|
| `base_si1000` (Reference circuit DEM) | 0.0 (0) | 0.307728 (153,864) | +6,573 (1.64 × 10⁻⁸⁵) | 0.316860 (+2,028) | 0.298596 (+4,545) |
| `base_rl` (Reference RL DEM) | 0.0 (0) | 0.298296 (149,148) | +1,857 (2.00 × 10⁻⁹) | 0.307688 (−265) | 0.288904 (+2,122) |
| `base_pij` (Parity-relearned SI1000) | 0.0 (0) | 0.294582 (147,291) | Baseline | 0.308748 (Baseline) | 0.280416 (Baseline) |
| `rl_plus_weft_o4_a4` | 36.0 (7,512) | 0.297762 (148,881) | +1,590 (*−267 vs RL, p=0.0020*) | 0.307368 (−345) | 0.288156 (+1,935) |
| `rl_plus_weft_o3_o4_a4` | 97.7 (23,176) | 0.299064 (149,532) | +2,241 (*+384 vs RL, p=0.0145*) | 0.307092 (−414) | 0.291036 (+2,655) |
| **`pij_plus_weft_o4_a4`** | **36.0 (7,512)** | **0.293902 (146,951)** | **−340 (1.85 × 10⁻⁴)** | **0.308056 (−173, p=0.0120)** | **0.279748 (−167, p=0.0052)** |
| `pij_plus_weft_o3_o4_a4` | 97.7 (23,176) | 0.294336 (147,168) | −123 (0.466) | 0.307256 (−373) | 0.281416 (+250) |
| `pij_plus_arms_o3_o4_a4` | 128.6 (30,378) | 0.294312 (147,156) | −135 (0.435) | 0.307108 (−410) | 0.281516 (+275) |
| `pij_plus_loose_o3_o4_a4` | 147.9 (35,043) | 0.294358 (147,179) | −112 (0.521) | 0.307236 (−378) | 0.281480 (+266) |

---

## 3. Lessons Learned (For Future Cross-Domain Transfers)

1. **Audit target-field prior art deeply before scaling:** Had we searched 2025–2026 QEC parity-inversion arXiv preprints at the same depth as `Arms et al.`, we would have recognised earlier that algebraic syndrome inversion was already crowded and focused strictly on whether finite-sample calibration + burst control alone moved decoder accuracy enough to justify a paper.
2. **Test the field's end-task metric early when safe to do so:** Sealing logical-flip files prevented overfitting, yet waiting until `M6.5` to test decoding meant spending multiple days optimizing calibration metrics before learning the selective decoding margin is ~0.23%.
3. **Check whether real datasets actually trigger the targeted confounder:** Real Willow and Sycamore public archives turned out to be burst-sparse (`≤ 0.006%`), limiting live burst separation over unstratified likelihood ratios.
4. **Do not dilute strong primary papers with tangential cross-field add-ons:** Keeping `weft-qec` archived cleanly avoids pulling QEC referee overhead into `weft-repair`.
