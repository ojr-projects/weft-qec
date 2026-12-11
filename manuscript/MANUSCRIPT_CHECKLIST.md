# Mode C — Manuscript Creation & Release Checklist (`MANUSCRIPT_CHECKLIST.md`)

> Synced with `docs/templates/MANUSCRIPT_CHECKLIST.md` (`243aa6f`) and post-`AUDIT 3` `R1`–`R9` domain-fit upgrades (`13933e4`, `98d190e`). Governed by [`docs/MANUSCRIPT_PROTOCOL.md`](../docs/MANUSCRIPT_PROTOCOL.md) and [`[T12-S18]` `[WORDING]`](../AUDIT_STATE.md).

---

## Stage Tracker (`M1`–`M7`)

- [x] **M1 — Literature Seed, Narrative Outline & Abstract Figure Briefs (Gemini Neon)**
  - Seed reference papers updated with 2025–2026 QEC correlation/hyperedge prior art and PyMatching Sparse Blossom (`manuscript/references_seed.md`, 24 verified citations).
  - First-draft narrative outline and updated `R1`–`R9` + `243aa6f` section plan completed cleanly (standalone scientific paper with NO governance/vault/SHA256/hillclimbing Methods lead-in and NO `Extended Data Note 1`).
  - Updated `manuscript/FIGURE_SPEC.md` Section 1 ONLY (abstract briefs + verified JSON inputs, zero chart prescriptions) covering updated `Figures 1–5`, new `Figure 6` (`fig6_decoding_validation`, `results/r6_decoding_validation_results.json`), and repo-only `figures/process_governance.{pdf,png}`.
- [ ] **M2 — Visual Exploration, Main Figures, Repo Process Diagram & Legends (Claude Opus 5.5)** *(Initial `Figs 1–5` & `edfig1_governance` done; **re-gen queued for Opus**: update `Figs 1–5` with `R2`/`R3`/`R5`/`R7` results, create `Figure 6`, and convert `edfig1_governance` → repo-only `figures/process_governance.{pdf,png}`)*
  - Plain scientific terminology only across Main `Figures 1–6`, §2.4 baked-in hanging-indent legends (`#BDBDBD` hairline, balanced DP wrapper, British English, Sentence case, zero `pre-registered`/`locked test` labels).
  - Mandatory repo-only `figures/process_governance.{pdf,png}` (`scripts/plot_process_governance.py`) kept strictly in the repository (NEVER embedded in PDF).
- [x] **M3 — Full Manuscript Draft Anchored to Verified Results (Gemini Neon)**
  - `manuscript/draft.md` completely overhauled for `R1`–`R9` and `MANUSCRIPT_PROTOCOL.md` §§2.1–2.4 (`243aa6f`):
    - Sentence-case domain-calibrated title (`R8`) + `Oliver J. Rimington` + `11 December 2026`.
    - 206-word `Motivation / Results / Conclusion` Abstract with 4 numbers (`<= 5`), strictly process-free.
    - Explicit prior-art attribution (`R1`), published `Arms et al. Alg. 4` & `Takou & Brown Eq. 24` benchmarks (`R2`), physical probabilities $\hat{p}$ with 95% CIs (`R3`), undecomposed full-Pauli Stim DEM verification (`R4`), pairwise-only local null `6,180` tests & shot-block bootstrap VIF (`R5`), `R6 Route A` 9-arm decoding validation on `500,000` held-out shots (`Table 4`, `Supplementary Table S10`), `R7` downward burst sweep, exact interior/boundary stabilizer counts (`R8`), and TLS/Arms/leakage attribution separation (`R9`).
    - Whole-paper process-free narrative (`Extended Data Note 1` and `Extended Data Fig. 1` removed cleanly from paper; closing AI declaration naming `Gemini Neon`, `Claude Fable 5.2`, `Claude Opus 5.5`; `Table 1..4` and `Supplementary Table S1..S10` monotonic; zero `e`-notation, zero raw `_`, British English everywhere).
- [x] **M4 — Independent Big-Picture Sense & De-Peppering Check** *(Previous Round 1 & Round 2 complete; optional post-Opus check before M7 if needed)*
- [x] **M5 — Open-Ended Editorial & Visual Back-and-Forth** *(Previous round complete; Figure 6 visual check queued with Opus)*
- [x] **M6 — Dual Independent Reference Verification** *(Original 18 DOIs verified by Opus + Neon; 7 new 2025–2026 DOIs verified via arXiv API & Crossref)*
- [ ] **M6.5 — Single-PDF Typesetting, Rendering & Visual Layout Audit (Claude Opus 5.5)** *(Lint gate updated in `scripts/build_manuscript_pdf.py` and passing `--lint-only`; awaiting Opus figure regeneration + `tectonic` PDF rebuild & page-by-page visual audit -> `manuscript/WEFT_QEC_manuscript.pdf`)*
- [ ] **M7 — O.J.R. Deep Read, Sign-Off & Asset Release**
  - [ ] Final Main Figures `1–6` (`PNG` + `PDF`) + Repository-Only Process Diagram (`figures/process_governance.{pdf,png}`)
  - [ ] Single Typeset Manuscript PDF (`manuscript/WEFT_QEC_manuscript.pdf`)
  - [ ] Zenodo DOI minted & released
