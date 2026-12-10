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

