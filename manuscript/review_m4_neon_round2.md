# Mode C M4 Big-Picture Review Report (Round 2) — `weft-qec`

> **Reviewer:** Clean-Context Independent Neon Subagent (`ff941838-07b0-4eaf-a06d-1cbaf6eaa320`)  
> **Scope:** Full updated narrative (`manuscript/draft.md`, `Abstract` through `Supplementary Table S7`), `manuscript/FIGURE_SPEC.md`, `figures/edfig1_governance.png`, `figures/edfig2_external_ood.png`, `figures/fig1–fig4`, `AUDIT_STATE.md`, and `splits/EXTERNAL_OOD_PREREG.md` cross-checked against `results/*.json`.  
> **Verdict:** **CONDITIONAL-GO for `M5` sparring** (cleared upon resolving all 4 `[P0]` items).

---

## [P0 / Must-Fix]

1. **Willow 72-qubit `A1` test-statistic range conflates per-run maxima with per-stabilizer range (`manuscript/draft.md` §2.5, Table 3; `manuscript/FIGURE_SPEC.md` §1):**
   - `23,705.4` to `33,043.5` are only the **4 per-run maxima**; across all `112` stabilizer-runs (`28 × 4`), individual statistics span **`594.8` to `33,043.5`** (matching `Extended Data Fig. 2f` and Opus's M5 wording flag in `FIGURE_SPEC.md` §2).
2. **Missing `Extended Data Fig. 2a–g` panel-letter citations throughout `draft.md` (`§2.5`, `§3`, `§4.1`, `§4.2`):**
   - Anchor each external finding to its exact rendered panel (`2a`, `2b`, `2b–e`, `2d,e`, `2f`, `2g`, `2d–g`).
3. **Missing plotting script `scripts/plot_edfig2_external_ood.py` in `Code and Data Availability` (`manuscript/draft.md`):**
   - Add `scripts/plot_edfig2_external_ood.py` alongside `plot_edfig1_governance.py` and keep the artifact-key mapping synced (`A2_same_gap`, `A3_nbr_3r`).
4. **`Supplementary Table S7` (`manuscript/draft.md`) leaked internal motif tokens (`A1`, `A3`, `B1 Supp`, `B2 Forb`, `B1`) and omitted §2.5 data:**
   - Replace internal abbreviations with plain scientific descriptors (`3r persist.`, `gap persist.`, `nbr 3r`, `spatial supp.`, `cross-rd forb.`, `chain same-rd`, `chain cross-rd`) and include Sycamore per-family max `G²` plus Willow 72-qubit gap persistence (`28/28`) and cross-round chain (`70–78/204`) counts.

---

## [P1 / Substantive Narrative & Clarity]

1. **Over-parenthesized number dumping in `§2.5` and `§4.2` (`MANUSCRIPT_PROTOCOL.md` §2.2 Rule 1):** Trim `§2.5` to 1–2 headline numbers per sentence (offloading per-metric lists to `Table 3` / `Table S7`) and split the long `§4.2` external sentence cleanly.
2. **Sharpen the two-tier governance boundary in Abstract and opening of `§2.5`:** Make unmistakable that `AUDIT 3` closed on Willow 105-qubit first, followed by a separate PI-authorized external check without changing locked files or unsealing 72-qubit surface-code / logical-flip files.
3. **Clarify the dual rationale for the cycle-500 single-window slice in `§2.5` & `§4.2`:** Explicitly note elimination of within-shot temporal correlation across the 249 windows alongside rare-count stress on `100,000` independent shots, and add `body 7.62% (61/800)` to `Table 3` matching `Extended Data Fig. 2e`.
4. **Lead with the amplitude-vs-power takeaway in `§2.5` and bridge repetition-code matching DEMs:** Highlight that physical three-round persistence dropped ~10× (`0.003894 -> 0.000360`) yet `24.9M` windows/run still resolved `28/28` stabilizers, and explain why the pairwise matching DEM gives exact reference weight `0` to all three-body chain correlations.
5. **Close the ternary-IPF real-data question proactively (`§3`):** Note explicitly that public Willow and Sycamore releases binarize detections to `{0, 1}`, so ternary IPF awaits three-state `{0, 1, leaked}` hardware logs.

---

## [P2 / Polish & Figure Notes for Opus `M5`]

1. **`Extended Data Fig. 2b` (`figures/edfig2_external_ood.png`):** Consider noting in the panel `2b` legend or rightmost tick (`>= 0.50`) that the final bin pools `>= 0.50` overflow windows (`max = 0.5313`).
2. **Typography & consistency in `draft.md`:** Remove backticks around bare URLs/DOIs in Abstract and `Code and Data Availability`, harmonize `Gemini 4 Neon` -> `Gemini Neon` and `0.000e+00 DEV` -> `exact zero-difference DEV` in `Extended Data Note 1`, and harmonize `15.5793` / `15.9604` precision in `Table S7`'s footnote.

---

## Resolution Summary (2026-12-10, Post-Round-2 Fixes)

- **All 4 `[P0]` items resolved:**
  1. Corrected `72-qubit A1` statistics in `manuscript/draft.md` (`§2.5`, `Table 3`, `Supplementary Table S7`) and `manuscript/FIGURE_SPEC.md` §1 to state the true per-stabilizer range **`594.8 to 33,043.5`** alongside per-run maxima **`23,705.4 to 33,043.5`**.
  2. Anchored exact **`Extended Data Fig. 2a–g`** panel citations across `§2.5`, `§3`, `§4.1`, and `§4.2`.
  3. Added `scripts/plot_edfig2_external_ood.py` and updated the artifact-key mapping in `Code and Data Availability`.
  4. Translated `Supplementary Table S7` completely into plain scientific English and added Willow 72-qubit gap persistence (`28/28`), cross-round chain (`70–78/204`), and Sycamore per-family max `G²`.
- **All 5 `[P1]` items integrated:** Condensed `§2.5` to linear Minimap2 flow, split the `§4.2` external sentence, sharpened the two-tier governance boundary (`Abstract` + `§2.5`), stated both within-shot decorrelation and rare-count stress for the cycle-500 slice (plus `7.62%` `61/800` in `Table 3`), explained the pairwise matching DEM baseline on repetition codes, and added the proactive ternary `{0, 1, leaked}` readout availability boundary in `§3`.
- **All `[P2]` prose/typography fixes applied** (bare URLs/DOIs, `Gemini Neon`, `exact zero-difference`, `15.5793`/`15.9604` decimal alignment); **`Extended Data Fig. 2b` `>= 0.50` bin-label note queued for Opus `M5` sparring alongside `Wagner et al. (2022)` full-PDF check at `M6`.**
