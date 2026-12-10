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

