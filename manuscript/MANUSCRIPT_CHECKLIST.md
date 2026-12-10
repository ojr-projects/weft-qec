# Mode C — Manuscript Creation & Release Checklist (`MANUSCRIPT_CHECKLIST.md`)

> Copied from `docs/templates/MANUSCRIPT_CHECKLIST.md` (`1c691fe`) after `AUDIT 3 VERIFIED` (`a92e7de` / `15e04c8`). Governed by [`docs/MANUSCRIPT_PROTOCOL.md`](../docs/MANUSCRIPT_PROTOCOL.md) and [`[T12-S18]` `[WORDING]`](../AUDIT_STATE.md).

---

## Stage Tracker (`M1`–`M7`)

- [x] **M1 — Literature Seed, Narrative Outline & Abstract Figure Briefs (Gemini Neon)**
  - Seed reference papers gathered (`manuscript/references_seed.md`).
  - First-draft narrative outline completed (`manuscript/outline.md`), including explicit placeholder for the **ultra-brief (~1-paragraph) Methods §4.1 lead-in** plus dedicated **`Extended Data Note 1`** (full procedural AI-hillclimbing & anti-leakage record).
  - Abstract figure purposes/messages written (`manuscript/FIGURE_SPEC.md`, Section 1 only — zero chart-type prescriptions), specifying the mandatory **"shape of the data" panorama panel**, the mandatory **real-data competitor-improvement / head-to-head contrast plot**, which **inner statistical/numerical mechanism workings** must be exposed visually, any **remaining interesting verified physics** worthy of figure representation, and source audit logs and confirmatory JSON paths for mandatory `Extended Data Fig. 1` (`edfig1_governance`).
- [x] **M2 — Visual Exploration, Main Figures, Governance ED Fig & Legends (Claude Opus)**
  - Main publication composites designed, built, and visually audited (`figures/`) following the `WEFT v1` composite density, chart-type variety, and CVD-safe semantic color guiderails.
  - **Mandatory "Shape of the Data" Panorama Panel:** At least one major panel displays the full permitted breadth/topography of the underlying dataset or full results-set—not just test summaries—with confirmed findings peppered/contextualized directly onto it.
  - **Mandatory Competitor-Improvement / Real-Data Contrast Plot (Whenever Applicable):** At least one main panel shows concrete improvement and/or head-to-head contrast directly on the actual held-out data (with honest uncertainty/deltas).
  - **Inner-Mechanism Exposure & Unrepresented-Physics Audit:** Verify the figure suite exposes enough of the method's **inner statistical/numerical mechanism** (beyond black-box headline scores) and audit verified tables/JSONs so no **remaining interesting verified physics** falls out unrepresented in images.
  - **Mandatory `Extended Data Fig. 1` (`figures/edfig1_governance.pdf` + `.png` via `scripts/plot_edfig1_governance.py`)** built in round 1: swim-lane timeline (`SANDBOX/DEV → AUDIT 1 → VAL_DEV → VAULT_FINAL → post-promotion`), programmatically parsed audit passes & steer waffles (`assert`-verified against `docs/audit/AUDIT_LOG_UPSTREAM_TRACK12.md`), branching arms & closed-claim comb, pre-registered test dot ledgers, SHA256 padlocks, and data-tier seal lanes.
  - All display labels, axis titles, and legend text on main figures use **plain scientific terminology** (zero leaked `DEV`/`VAL_DEV`/`VAULT_FINAL`/code tokens per `docs/MANUSCRIPT_PROTOCOL.md` §2.2).
  - Rich, slightly for-dummies legend rendered directly below every image in axis-label font size.
  - Figure descriptions + legends delivered in `manuscript/FIGURE_SPEC.md` (Section 2).
- [x] **M3 — Full Manuscript Draft Anchored to Figures (Gemini Neon)**
  - Complete draft (`manuscript/draft.md` or `.tex`) explicitly referencing the constructed figures and verified result artifacts (zero hard-coded stale numbers).
  - **Prose, Tables, Typography & Terminology (`docs/MANUSCRIPT_PROTOCOL.md` §2.2):** Linear Minimap2-style prose with explicit **Main Tables + Extended/Supplementary Tables** (never peppering exhaustive matrices into body paragraphs), single body typeface (zero backtick spam), zero bold-for-emphasis in body paragraphs, and plain scientific terminology (zero leaked `DEV`/`VAL_DEV`/`VAULT_FINAL`/code tokens in prose or main figures).
  - **Brief Methods §4.1 Lead-In + `Extended Data Note 1`:** Methods opens with ~1 crisp paragraph (~80–120 words) pointing to `Extended Data Fig. 1` and `Extended Data Note 1`, while the full procedural AI-hillclimbing, adversarial audit, and anti-slop/Goodharting/sandbagging record lives cleanly in `Extended Data Note 1` so core Methods (§4.2+) read like a standard standalone paper.
- [x] **M4 — Independent Big-Picture Sense Check (Independent Neon Review Subagent)**
  - Fresh, clean-context Neon subagent reviews `manuscript/draft.md` for big-picture scientific sense, logical coherence, methodological/experimental payoff, ultra-brief Methods §4.1 + complete `Extended Data Note 1` separation, and §2.2 prose/table/terminology compliance (`manuscript/review_m4_neon.md`).
  - Substantive structural fixes integrated.
  - *Post-OOD Follow-Up (`dc05636` -> `30fb235` -> `2af769e`):* Opus delivered `Extended Data Fig. 2` (`figures/edfig2_external_ood.{pdf,png}`) and updated `Extended Data Fig. 1` (`figures/edfig1_governance.{pdf,png}`). Fresh clean-context Round-2 M4 review (`ff941838`) completed (`manuscript/review_m4_neon_round2.md`); all `[P0]`, `[P1]`, and prose `[P2]` fixes integrated across `draft.md` and `FIGURE_SPEC.md`, and per PI decision the external OOD figure is promoted to **Main `Figure 5` (`figures/fig5_external_ood.{pdf,png}`)** alongside `M5` sparring.
- [x] **M5 — Open-Ended Editorial & Visual Back-and-Forth (Claude Fable/Opus ↔ Gemini Neon)**
  - [x] Fable/Opus audits sense, meaning, rigor, and visual alignment (`manuscript/review_m5_opus.md`), promotes `Figure 5` (`figures/fig5_external_ood.{pdf,png}`), and logs §2.3 addendum (`3aabe18`).
  - [x] **Neon Salt-Grain & Scope Filter + §§2.3–2.4 Draft Compliance:** `manuscript/m5_triage.md` completed (all 3 P0, 7 P1, 7/8 P2 + §2.3 Addendum accepted); `manuscript/draft.md` updated to full `MANUSCRIPT_PROTOCOL.md` §§2.3–2.4 compliance (`Oliver J. Rimington` front matter, 244-word `Motivation/Results/Conclusion` Abstract, process-free Abstract & Results, Main Tables in Results with trailing-period titles, British English, Sentence case, canonical `[1]` + `https://doi.org/` refs before ED/Supp, zero `e`-notation / raw underscores, uniform `Methods 4.x` / `Fig. Xa` cross-refs, 497-word `Extended Data Note 1 |`, clean Supplementary Tables).
  - [x] **Claude Opus §2.4 Figure-Legend Pass (`62e04f1`):** Upgraded `scripts/figstyle.py` + `scripts/plot_fig1.py`–`plot_fig5_external_ood.py` + `scripts/plot_edfig1_governance.py` to §2.4 gold-standard (`#BDBDBD` hairline, `6.5–7.0 pt` axis-matched sans-serif, bold `Fig. N | Title.` / `Extended Data Fig. 1 | Title.`, true hanging-indent `a)`/`b)`/`c)` paragraphs, Knuth–Plass balanced wrapper, British English everywhere, process-free main-figure labels, and updated `Fig. 5` §2.3.3 title).
- [x] **M6 — Dual Independent Reference Verification (Independent Opus Agent + Independent Neon Agent)**
  - [x] Independent Opus reference-check report (`manuscript/refcheck_opus.md` — `GO`; 18/18 DOIs and metadata verified via Crossref/arXiv, datasets via DataCite metadata only; [13] and [6] read in full; new P1 fixes folded in: [6] cited for radiation/TLS-like events on the same 72-qubit release (Results 2.5, Discussion, Fig. 5 overview), [13] credited for the Walsh–Hadamard/Boolean Fourier representation; [5]/[6]/[14]/[16] wording and [8]/[11] issue numbers fixed).
  - [x] Independent Neon reference-check report (`manuscript/refcheck_neon.md` — `PASS WITH MINOR FIXES`; `18/18` DOIs & metadata verified; `[13]` Wagner et al. 2022 & `[6]` Arms et al. 2025 & `[1]`–`[3]` Nature OA inspected directly; `[5]`/`[12]`/`[4]`/`[14]`/`[6]`/`[16]` precision fixes integrated into `manuscript/draft.md`).
  - **Paywall Triage List for O.J.R.:**
    - *Important paywalled papers needing O.J.R. gathering (core methods, numbers, or claims relied upon):* **`NONE`** (`[1]`–`[8]`, `[11]`–`[14]` all inspected directly via Nature/Quantum OA or arXiv full sources).
    - *Unaccessed paywalled papers explicitly accepted as low-consequence field-obvious citations (e.g., standard intro background):* `[9]` (Berkson 1946), `[10]` (Neyman & Scott 1948), `[15]` (Wilks 1938), `[16]` (Darroch & Ratcliff 1972), `[17]` (Cochran 1954), `[18]` (Mantel & Haenszel 1959).
- [x] **M6.5 — Single-PDF Typesetting, Rendering & Visual Layout Audit (Claude Opus)** → `manuscript/WEFT_QEC_manuscript.pdf` (30 pp.; lint gate pass; 0 overfull boxes; 0 missing glyphs; byte-deterministic rebuild; all 30 pages visually audited)
  - Any M6 citation/wording fixes folded into the converged manuscript source first.
  - Deterministic build script (`scripts/build_manuscript_pdf.py`) using `tectonic` + `docs/templates/MANUSCRIPT_PREAMBLE.tex` compiles converged text + equations + tables (with automatic `\busyrowsep` on multi-line tables) + `Extended Data Note 1` (1 page) + `preprintrefs` `[1]` references + embedded main & Extended Data figures (`\fullpagefigurebanner` for `Extended Data Fig. 1`) into one single PDF (`manuscript/WEFT_QEC_manuscript.pdf`), passing all §§2.3.6 & 2.4.8 automated lint assertions.
  - Claude Opus enforces §§2.2–2.4 typography (`microtype`, anti-runt non-breaking spaces, zero `e`-notation, zero raw underscores, British English) and visually audits every rendered page (zero orphan words, zero split DOIs, crisp hanging-indent legends, clean grey busy-table rules, zero short spillover pages).
- [ ] **M7 — O.J.R. Deep Read, Sign-Off & Asset Release**
  - Final package assembled:
    - [ ] Final Main Figures + `Extended Data Fig. 1` (`edfig1_governance`) (`PNG` + `PDF`/`SVG`, with baked-in for-dummies legends in axis-label font size)
    - [ ] Single Typeset Manuscript PDF (`M6.5`) + source (`Markdown`/`TeX`/`Typst`) with brief Methods §4.1 lead-in + full `Extended Data Note 1`
    - [ ] Tool / Data / Database Packaging (if applicable)
    - [ ] Resource Website *(N/A — skipped by default)*
  - O.J.R. completes full read & approval → Zenodo DOI minted → Assets released!
