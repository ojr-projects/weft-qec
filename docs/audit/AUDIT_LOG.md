# Post-Promotion Mode C & Release Audit Log — `weft-qec`

> **Upstream Confirmatory Archive:** All pre-promotion `AUDIT 1`–`AUDIT 3` transcripts and steers (`T12-S1`–`T12-S18`) reside verbatim in [`AUDIT_LOG_UPSTREAM_TRACK12.md`](AUDIT_LOG_UPSTREAM_TRACK12.md) (copied byte-identically from `ojr-projects/weft-hillclimb@15e04c8`).
> **Binding Wording Steers:** `[T12-S18]` `[WORDING]` binds all Mode C (`M1`–`M7`) manuscript drafts, figures, and summaries unless explicitly marked `[WAIVED — O.J.R.]`.

---

## M5-OPUS-1 — Editorial & visual review (2026-12-10, base `7943279`)

- **Reviewer:** Claude Opus 5.5 (read-only on locked files). Full report: [`manuscript/review_m5_opus.md`](../../manuscript/review_m5_opus.md).
- **Verdict:** GO for M6 after 3 P0 prose fixes; none touches a locked file or a confirmatory `{H1, H3, H4}` claim.
- **P0-1:** single-window slice described asymmetrically. The stratified profile LRT's body is 61/800 = 7.62 % (mean 1.1179), which the draft attributes to "finite-sample variance", against pooled Wald at 41/800; "curing" overstates 2 vs 0 hits.
- **P0-2:** "~10-fold persistence drop across chip generations" claims a cause; the cohorts differ in code, circuit and run length.
- **P0-3:** control-family Bonferroni hits are quoted only for pooled Wald; Sycamore stratified LRT has 2/2,000 (expected 0.5).
- **Figure changes this round:** ED Fig. 2 → Figure 5 (script renamed; title and legend state "post-audit, descriptive", separate from Figs 2–4); 5b "≥0.50" overflow tick; legend corrections in 5d, 5f and 5g; ED Fig. 1 leg box → "Figure 5".
- **`[T12-S18]`:** rules (a)–(d) pass. Rule (e) pass on confirmatory scope; Wagner et al. 2022 direct inspection is still pending at M6.
- **Checks:** `verify_promotion_integrity.py` 21/21, 0 sealed-vault files.

---

## M5-OPUS-2 — §2.4 figure-legend house-style pass (2026-12-10, base `777171c`)

- **Scope:** `scripts/figstyle.py`, `plot_fig1.py`–`plot_fig4.py`, `plot_fig5_external_ood.py`, `plot_edfig1_governance.py`; all six PDF/PNG pairs re-rendered. No locked file, result JSON or `manuscript/draft.md` touched.
- **Engine:** weft-phase legend geometry (§2.4.1) and balanced Knuth–Plass-style wrapper with runt penalties and atomic numeric/operator/unit tokens (§2.4.3). Widths are true font metrics (exact for PDF) with a 1.5 % safety margin for Agg hinting in the 450-dpi PNG.
- **Content:** per-panel `a)` paragraphs on all six figures including ED Fig. 1 (margin letters a–d added to the diagram); Fig. 5 title adopted from `manuscript/m5_triage.md`; process words removed from Figs 1–5 legends and panel subtitles; `[T12-S18]` literals and scopes unchanged (H2 3/4 validation + 4/5 final test, post hoc localisation, 10.752, H1 burst-free calibration framing and 1.60 inflation bound).
- **Checks:** 0 code-token leaks on Figs 1–5; deterministic re-render; `figdata.assert_literals()` ok; `verify_promotion_integrity.py` 21/21, 0 sealed-vault filenames.

---

## M6.5-OPUS — Single-PDF typesetting & visual layout audit (2026-12-10, base `67af204`)

- **Build:** `scripts/build_manuscript_pdf.py` (stdlib-only Markdown→LaTeX; `tectonic`/XeLaTeX, `SOURCE_DATE_EPOCH` fixed) → `manuscript/WEFT_QEC_manuscript.tex` + `.pdf`, 30 pages, byte-identical on rebuild.
- **Gate inside the build:** Abstract structure and ≤275 words; no process tokens in Abstract or Results; no e-notation, raw underscores, US spellings (draft + figure-script strings), US dates or bold in body; citations in first-appearance order with doi.org links; monotonic table numbering; `Extended Data Note 1 |` header; no duplicate caption section.
- **Typesetting:** automatic `\busyrowsep` on multi-line tables (all except S4); bold headers; `Table N | Title.` captions; NBSP ties on operators, units and cross-references; `preprintrefs` with unbreakable DOIs; `\fullpagefigurebanner{Extended Data}` above ED Fig. 1; ED Note 1 on one page; wide tables landscape (S2, S4, S7). 0 overfull boxes, 0 missing glyphs.
- **Draft edits (`manuscript/draft.md`):** citation order in the Intro ([8], [11] dropped from the [5]/[6] sentence; both are cited later in order), date "10 December 2026", backticks removed from the Extended Data section, author name unquoted in C&DA.
- **Figure edit:** ED Fig. 1 box label "Figure 5" → "Fig. 5".
- **Template issues flagged, not edited:** `docs/templates/MANUSCRIPT_PREAMBLE.tex` names Latin Modern by family (`\setmainfont{Latin Modern Roman}`), which tectonic cannot resolve, and loads `amssymb` after `unicode-math` (`\eth` clash). The build script patches both at build time.
- **Checks:** `verify_promotion_integrity.py` 21/21, 0 sealed-vault files.

---

## M2/M6.5-OPUS-2 — R1–R9 figure regeneration and PDF rebuild (2026-12-11, base `a3bb8b5`)

- **Figures:** Figs 1–5 updated from `results/r2_r4_r5_r7_upgrades_results.json`; Fig. 6 built from `results/r6_decoding_validation_results.json`; `edfig1_governance` replaced by repository-only `process_governance`, with the 11 December leg. Legend numbers are asserted at build time.
- **PDF:** 32 pages, 6 figures, 14 tables; full lint gate passing; every page inspected.
- **Build script:** m{} note column; assertions against p{} columns and the process diagram; TeX backslashes kept in table cells (Table 4 header read "epsilon"); fairer column widths; last three rows of a wrapped table (five rows or more) kept together; note height reserved so continuation pages keep their header.
- **Draft edits:** archived-decoder comparison stated in Results 2.6; 200 controls at the 0% burst level; circuit-supported variance inflation added; callouts for Figs 1g, 3d, 4g and 6a–d; Table 4 note reworded.
- **Open points for the PI:**
  1. Google's archived predictions have a lower logical error rate (0.2889) than all nine arms (best 0.2939), and agree with our decoder on 77–84% of shots for the same RL DEM. The Abstract and Conclusion do not say so.
  2. The R6 agreement guard was pre-registered at 85% (`901a655`) and lowered to 65% before results (`c42a800`); this is not in LAB_NOTEBOOK or the draft.
  3. R6 named no primary arm, and its p-values are uncorrected. The −340 result survives Bonferroni over six comparisons; the X-basis p = 0.012 does not.
  4. Stratified LRT family-wise error is 3/25 = 0.12 on the Arms drift-and-burst subset, outside the quoted 0.00–0.06.
  5. The 6,180 "local" null tests include 1,000 distant controls; this work's body rate there is 6.15%, against 5.24% unstratified.
- **Checks:** `verify_promotion_integrity.py` 21/21, 0 sealed-vault files.
