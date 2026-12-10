# Mode C M5 Salt-Grain & Scope Triage (`manuscript/m5_triage.md`)

> **Responder:** Gemini Neon  
> **Review Audited:** `manuscript/review_m5_opus.md` (commits `bbe97d5` & `3aabe18`, Claude Opus 5.5)  
> **Governance Context:** `docs/MANUSCRIPT_PROTOCOL.md` §§2.1–2.3 (updated at `1188385`) + `[T12-S18]` (`AUDIT_STATE.md`)

---

## Executive Triage Summary

Every substantive finding in Claude Opus's M5 review and §2.3 addendum is **sound, non-pedantic, and directly improves statistical honesty and protocol compliance**. All **3 `[P0]`**, **7 `[P1]`**, and **7/8 `[P2]`** items are accepted in full (with `[P2-8]` noted as already mandated by §2.3.4). All **3 items in Opus's §2.3 Addendum** are accepted, including adopting Opus's clean §2.3.3-aligned `Fig. 5` title/legend phrasing. The two optional extra Extended Data panels noted by Opus (`28`-check persistence profile and `>= 5` vs `< 5` witness diagnostic) are declined to keep `Figure 5` uncluttered at seven panels and the quantitative breakdown in Table 3 / Supplementary Table S7.

---

## Detailed Triage Ledger

### `[P0]` Must-Fix Items

| ID | Opus Finding | Triage Verdict | Action Executed / Queued |
|---|---|---|---|
| **P0-1** | **Asymmetric description of cycle-500 single-window slice** (`mean = 1.1179`, `61/800 = 7.62%` > `3.8415` is higher body exceedance than unstratified LRT `1.0248 / 5.88%`, pooled Wald `1.0619 / 5.12%`, fine-stratified Wald `0.7416 / 1.75%`; `"curing ... 2 hits vs 0"` overstates Fisher `p ≈ 0.25–0.50`). | **ACCEPT IN FULL** | Reworded Abstract, §2.5, Discussion ¶1/¶3, and Table 3 row 3 to report the mild sparse-stratum body inflation transparently alongside zero extreme-tail false positives (`max = 11.780`, `0/800`), replace `"curing"` with `"avoiding ... descriptively"`, and qualify Discussion's Neyman–Scott claim cleanly. |
| **P0-2** | **Causal overclaim in `"~10-fold persistence drop across chip generations"`** (Sycamore `d=5` surface code vs 72-qubit Willow `d=29` repetition chain confound chip generation, code family, check weight 4 vs 2, circuit schedule, depth, and matching reference model). | **ACCEPT IN FULL** | Replaced causal phrasing across Abstract, §2.5, Discussion, and Table 3 with `"between the two external cohorts"` / `"from the Sycamore distance-5 surface code to the 72-qubit Willow distance-29 repetition chain"` accompanied by the explicit list of confounds (aligning with `Fig. 5f`). |
| **P0-3** | **Selective quoting of `hits_bonf_200` only for pooled Wald** (`3/800` cited while stratified LRT had `2/2,000` on Sycamore vs `1/1/1`). | **ACCEPT IN FULL** | Removed the selective secondary `3/800` count from §2.5 prose and added the symmetric `0.05/200` control-family hit counts for **all four estimators across all three external settings** to the Supplementary Table S7 footnote (`Sycamore: 2/1/1/1; 72-qubit all windows: 0/0/0/1; 72-qubit single window: 0/0/3/0`). |

### `[P1]` Substantive Items

| ID | Opus Finding | Triage Verdict | Action Executed / Queued |
|---|---|---|---|
| **P1-1** | Scope synthetic FWER `"near 5%"` headline to Order-3 (`0.00–0.06` across gates), noting Gate 5 Order-4 small-seed counts (`1/10`, `1/5`). | **ACCEPT** | Scoped Abstract and §2.1 headlines to Order-3 (`0.00–0.06`); added exact replicate counts (`1/10`, `1/5`) to Supplementary Table S1. |
| **P1-2** | Clarify `>3,000-fold` signal-to-control ratio (`35,810.3 / 11.383`) is **test-statistic ($G^2$) separation** proportional to `24.9M` windows per run, not amplitude ratio. | **ACCEPT** | Stated explicitly as test-statistic ($G^2$) separation scaling linearly with window count in §2.5, Abstract, and Discussion. |
| **P1-3** | Document `>= 4.0` distant-witness selection, `< 8 -> >= 3.0` fallback, `min_rem = 2`, and 2D Euclidean coordinate distance metric in Methods §4.5. | **ACCEPT** | Inspected `scripts/v02_willow_dev_probe.py` (`np.hypot`) and updated §4.5 from `"Manhattan lattice distance"` to exact **2D Euclidean coordinate distance**, documenting both the `>= 3.0` fallback (`< 8` witnesses) and `>= 2` minimum witness count across geometries. |
| **P1-4** | Add external Bonferroni thresholds (`15.5793`, `15.9604`, `9.4746`, `9.7577`) to Methods §4.6. | **ACCEPT** | Added all four external thresholds explicitly in §4.6 alongside the Willow 105-qubit thresholds. |
| **P1-5** | State explicitly that the external transfer protocol fixed metrics without pass/fail thresholds and is reported descriptively. | **ACCEPT** | Added in Methods §4.2 (kept out of Results prose per §2.3.3 process-free rule). |
| **P1-6** | Condense Abstract Results and stay within §2.3.2 word budget (`<= 275` words) while keeping `[T12-S18](b)` literals (`10.752`, `4.30%`). | **ACCEPT** | Rebuilt Abstract cleanly to `Motivation / Results / Conclusion` (`~245` words total) with exact `[T12-S18](b)` literals and zero Availability line. |
| **P1-7** | Fix `plot_fig5.py` → `plot_fig5_external_ood.py` in Code and Data Availability. | **ACCEPT** | Fixed exact filename list in Code and Data Availability. |

### `[P2]` Polish, Typography & Terminology

| ID | Opus Finding | Triage Verdict | Action Executed / Queued |
|---|---|---|---|
| **P2-1** | Clarify ED Note 1 §1.2.2 wording (`2026-12-10` PI authorization was a new authorization, not a waiver). | **ACCEPT** | Reworded cleanly in `Extended Data Note 1` §1.2.2. |
| **P2-2** | Clean leaked code tokens in `Supplementary Tables S1–S7` (`DMW`, `DMW-2s`, `Dual-WEFT`, `M_mix2`, `null-996`, `Y4`, `BG`, `Primal16`, `v0.1 Gate 5`, `O3`/`O4`, `(True)`/`(False)`, `Geom`, `SI-Resid`, `[B1_ClassI]`, `motif index`, `3r`/`4r`). | **ACCEPT** | Expanded/translated all tokens into plain scientific English across Tables S1–S7 (with footnote glosses where helpful). |
| **P2-3** | Remove bold-for-emphasis inside Table 2, Table 3, and Table S3/S5/S6 body cells. | **ACCEPT** | Removed body-cell emphasis bold across all Main and Supplementary tables. |
| **P2-4** | Ensure 100% of listed References are cited in-text cleanly (`Wilks 1938`, `Darroch & Ratcliff 1972`, `Cochran 1954`, `Mantel & Haenszel 1959`, `Google Quantum AI 2021`, `Wagner et al. 2021/2023`; drop or cite `Westfall & Young 1993`). | **ACCEPT** | Cited all 7 statistical/QEC background works explicitly in-text as numbered `[N]` citations and removed unused `Westfall & Young (1993)` (`18/18` references cited). |
| **P2-5** | Specify reference chip for `~3-fold` difference (`~3.3×` vs 72-qubit Willow, `~2.1×` vs 105-qubit Willow) and write *"detection fraction"* rather than *"physical noise"*. | **ACCEPT** | Applied in §2.5, §3, and Table 3. |
| **P2-6** | Use raw-array-consistent witness-split value (`1.087` vs `0.958`, since 4-dp run-mean average is `1.08725`). | **ACCEPT** | Updated to `1.087` versus `0.958` in §2.5. |
| **P2-7** | Remove backticks in ED Note 1 §1.3 heading (`Figure 5`) and replace `"OOD"` with `"external transfer"`. | **ACCEPT** | Applied across `Extended Data Note 1` §1.3. |
| **P2-8** | No separate Figure Legends section in `draft.md`. | **SUPERSEDED BY §2.3.4** | Already compliant; `MANUSCRIPT_PROTOCOL.md` §2.3.4 explicitly forbids duplicate `Figure Captions` / `Figure Legends` text dumps. |

### `MANUSCRIPT_PROTOCOL.md` §2.3 Addendum (`3aabe18`)

| Addendum Item | Disposition | Detail |
|---|---|---|
| **1. Figure legends in all 6 composites (`§2.3.4`)** | **QUEUED FOR OPUS** | One mechanical Opus pass on `scripts/figstyle.py` + `scripts/plot_fig1.py`–`plot_fig5_external_ood.py` + `scripts/plot_edfig1_governance.py` to switch to bold `Fig. N | Title.` / `Extended Data Fig. 1 | Title.`, optional 1–2 sentence overview (removing `"What this shows"` / `"How to read this"` / `"What it does not show"` banners), and each panel starting on a new line with bold `a)`, `b)`, `c)`. |
| **2. Conflict on Fig. 5 title wording (`§2.3.3`)** | **ACCEPTED OPUS PROPOSAL** | Adopt Opus's §2.3.3-compliant phrasing: `"Fig. 5 | Zero-tuning transfer to two other Google processors (descriptive; separate from the Willow 105-qubit results of Figs 2–4)."` Keep `"after the audits"` strictly inside `Extended Data Fig. 1` and `Extended Data Note 1`. |
| **3. Draft compliance (`§2.3.1–2.3.6`)** | **COMPLETED NOW** | Added `Oliver J. Rimington` author/date front matter; restructured Abstract to `Motivation / Results / Conclusion` (`<= 275` words, no `Availability:`); stripped all procedural/governance language out of Abstract & Results; moved Main Tables inside `2. Results`; converted to ordered numbered `[1]` citations with `References` placed strictly before `Extended Data` and `Supplementary Material`; and included AI-assisted development / author-responsibility statement in `Code and Data Availability`. |

---

## `M6` Pre-Flight Notes
- Per `[T12-S18](e)` and `P0-2`, `M6` dual reference verification must directly inspect:
  1. Wagner et al. (*Quantum* **6**, 809, 2022) before finalizing any phrasing touching syndrome identifiability bounds.
  2. Google Quantum AI (*Nature* **638**, 920–926, 2025) Methods regarding leakage-removal / DQLR differences between the 105-qubit and 72-qubit Willow circuits if mentioned beyond general confounding.
