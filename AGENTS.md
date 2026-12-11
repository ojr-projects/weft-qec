# Implementer Charter (`AGENTS.md`) — `weft-qec`

> Standalone repository promoted from `ojr-projects/weft-hillclimb` Track `12_weft_qec` (`WEFT-QEC`) after **`AUDIT 3 VERIFIED`** (`a92e7de` / `15e04c8`).
> **Read First:** [`AUDIT_STATE.md`](AUDIT_STATE.md), [`LAB_NOTEBOOK.md`](LAB_NOTEBOOK.md), [`docs/MANUSCRIPT_PROTOCOL.md`](docs/MANUSCRIPT_PROTOCOL.md), and [`docs/audit/AUDIT_LOG_UPSTREAM_TRACK12.md`](docs/audit/AUDIT_LOG_UPSTREAM_TRACK12.md).

---

## 1. Frozen Confirmatory Integrity (NEVER Mutate)
- **`VAL_DEV` (`r90..r150`) and `VAULT_FINAL` (`r170..r250`) are spent.** Do NOT modify, overwrite, or re-run confirmatory edits against:
  - `splits/SPLIT_PROTOCOL.md`, `splits/VAL_DEV_PREREG.md`, `splits/VAULT_FINAL_PREREG.md`, `splits/LOCK_SHA256.txt`, `splits/LOCK_VAULT_FINAL_SHA256.txt`
  - `scripts/vault_guard.py`, `scripts/willow_io.py`, `scripts/weft_qec_core.py`, `scripts/v02_willow_dev_probe.py`, `scripts/v03_willow_hyperedge_tomography.py`, `scripts/v04_willow_audit_polish.py`, `scripts/v05_willow_dev_unified.py`, `scripts/run_val_dev_audit2.py`, `scripts/run_vault_final_audit3.py`
  - `results/frozen_dev_manifest_v05.json`, `results/val_dev_audit2_results.json`, `results/val_dev_audit2_sidecar.json`, `results/vault_final_audit3_results.json`, `results/vault_final_audit3_sidecar.json`, `results/manuscript_plot_cache_raw_diagnostics.json`
  - `docs/audit/AUDIT_LOG_UPSTREAM_TRACK12.md`
- **External Vaults Permanently Sealed:** `72Q`, Sycamore `6804040`, `repetition`, and `obs_flips_{predicted,actual}.b8` were never tested and remain permanently sealed.
- Run `python3 scripts/verify_promotion_integrity.py` at any milestone to prove byte-identical SHA256 parity (`21/21`) with `ojr-projects/weft-hillclimb@15e04c8` and zero sealed external-vault filenames.
- Any future Mode C plotting scripts (`scripts/plot_*.py`) or standalone Python packaging (`src/weft_qec/`) MUST leave all 21 locked/confirmatory files byte-for-byte untouched.

---

## 2. Hard Scope & Binding Wording (`[T12-S18]`)
- **Zero QEC decoder-failure auditing (`PyMatching`/`AlphaQubit` logical-flip residuals), zero nucleosome phasing, zero CRISPR real-data analyses.**
- Every manuscript draft (`manuscript/`), README, figure, and package docstring MUST obey all five `[T12-S18]` `[WORDING]` steers logged in [`AUDIT_STATE.md`](AUDIT_STATE.md) and [`docs/audit/AUDIT_LOG_UPSTREAM_TRACK12.md`](docs/audit/AUDIT_LOG_UPSTREAM_TRACK12.md) unless tagged `[WAIVED — O.J.R.]`:
  1. **(`a`) `H2` withdrawal & failure:** State `H2`'s `4/5` `VAULT_FINAL` descriptive failure (`d7 B1 Class I < 0.90` in `r190..r250`: `0.7634, 0.7308, 0.5326, 0.4791`) alongside its `3/4` `VAL_DEV` failure (`r90, r130, r150`); frame Fable `E48` localization (motifs `594`, `668`, stabilizer cluster `28/34/35/38`) strictly as post-hoc observation.
  2. **(`b`) Exact literals:** Use `crit48 = chi2.isf(0.05/48, 1) = 10.752` (never `10.73`) and `d5` control body fraction `86/2,000 = 4.30%` (never `4.35%`).
  3. **(`c`) `H1` & Order-4 scope:** Frame `VAULT_FINAL` `H1` strictly as calibration on burst-free runs (not superiority over `pooled_dmw_w0` and not a live burst-robustness test); keep fine-stratified Wald (`strat_dmw_w0`) inflation clearly scoped and Order-4 as an inflation bound (`avg_mean_g2 <= 1.60` binding at `mean_W = 51.0`).
  4. **(`d`) `H3` & `H4` scope:** Scope `H3` strictly to `1` pre-named round (`r170`), `25` `D1` vs `9` enclosing `B2_df` quads on `7` data qubits with a shot-cluster bootstrap; scope `H4` hotspots strictly to stabilizers `0` (`10/10`) and `26` (`9/10`, `A4 6/10`; `13` and `14` descriptive); and treat `decoder_prior_characterization_vs_RL_DEM` `Z` asymmetry (`4/10` same-sign) as descriptive no-claim context.
  5. **(`e`) Generality & literature check:** State single-device / single-patch (`d7_at_q6_7` + `d5_at_q4_7`) generality (`72Q`, `6804040`, `repetition`, `obs_flips_*` never tested and sealed), and inspect Wagner et al. (*Quantum* 2022) directly before citing theorem-level specifics.

---

## 3. Mode C Governance (`M1`–`M7`, `docs/MANUSCRIPT_PROTOCOL.md`)
- **M1 (Neon):** `manuscript/references_seed.md`, `manuscript/outline.md` (standalone scientific paper with NO governance/vault/SHA256/hillclimbing Methods lead-in and NO procedural `Extended Data Note 1`, while planning plain-prose `Supplementary Note 1` [or a closing Methods subsection] for any substantive negative results, analytical deviations, or data-processing corrections, plus ONLY the closing AI declaration in `Code and Data Availability`), `manuscript/FIGURE_SPEC.md` §1 (**abstract purposes + verified source paths ONLY — never prescribe chart types, layouts, or styling**), and `manuscript/MANUSCRIPT_CHECKLIST.md`.
- **M2 (Claude Opus 5.5):** Designs, builds, visually audits `figures/*.pdf`/`.png` + mandatory repo-only `figures/process_governance.pdf`/`.png` (parsing `docs/audit/AUDIT_LOG_UPSTREAM_TRACK12.md`; kept strictly in the repository, NEVER embedded in the PDF or labeled `Extended Data Fig. 1`), and writes baked-in for-dummies legends in axis-label font size.
- **M3 (Neon):** Drafts `manuscript/draft.md`/`.tex` anchored strictly to verified JSON artifacts and honoring `docs/MANUSCRIPT_PROTOCOL.md` §2.1–§2.4: **de-peppered narrative-first prose** (most sentences carry zero numbers; at most 1–2 headline effect sizes per paragraph/claim; zero over-precision), Main + Supplementary Tables, zero backtick spam, zero bold-for-emphasis in body prose, plain terminology (refer to held-out splits strictly as **frozen held-out data**; zero `DEV`/`VAL_DEV`/`VAULT_FINAL`/code tokens), British English, Sentence case, author `Oliver J. Rimington`, **200–250 word `Motivation / Results / Conclusion` Abstract (~3–5 headline numbers max)**, **strictly workflow-ritual-free across the ENTIRE paper** (NO vault, SHA256-seal, AI-hillclimbing, or audit-process detail in Methods, Results, Discussion, or Supplementary; standalone `4. Methods` opening directly into scientific methods; NO procedural `Extended Data Note 1`), **keep substantive negative results, failed replications, data-processing/indexing corrections, narrowed claims, and cohort caveats inside the paper as plain scientific prose** (`Supplementary Note 1 | Negative results, analytical deviations, and data-processing corrections` or a concise closing Methods subsection — never exiled to the repo, especially when referenced in the Abstract/main text), canonical `[1]` refs, GitHub URL, zero `e`-notation/raw underscores, monotonic tables, zero duplicate `Figure Captions`, and **only** the closing **AI-assisted development and author responsibility** paragraph at the end of `Code and Data Availability` naming exact model versions (**Gemini Neon**, **Claude Fable 5.2**, **Claude Opus 5.5**; §2.1).
- **M4 (Independent Neon Subagent):** Clean-context big-picture, **de-peppered prose**, whole-paper workflow-ritual-free, Abstract/main-text disclosure self-consistency (`Supplementary Note 1` / Methods), and §2.2–§2.4 sense audit (`manuscript/review_m4_neon.md`).
- **M5 (Claude Fable 5.2 / Opus 5.5 ↔ Neon):** Open-ended sparring (`manuscript/review_m5_opus.md` + `manuscript/m5_triage.md` salt-grain/scope filter).
- **M6 (Dual Independent Ref Checks):** Independent Opus + Neon citation audits + paywall triage.
- **M6.5 (Claude Opus 5.5):** Single-PDF typesetting (`manuscript/WEFT_QEC_manuscript.pdf`, incl. optional plain-prose `Supplementary Note 1`, NEVER `process_governance`, NO procedural `Extended Data Note 1`, enforcing **vertically centered table rows** [`m{...}` / `\renewcommand{\tabularxcolumn}[1]{m{#1}}`] and `\busyrowsep` on busy tables plus whole-paper process-free & exact-AI-version lint gate) & page-by-page layout audit.
- **M7 (O.J.R.):** Deep read, Zenodo DOI, and release.

---

## 4. Git & Data Hygiene
- **Never commit raw or processed data (`data/raw/`, `data/processed/`)**, `__pycache__/`, `.DS_Store`, secrets, or blobs `> 50 MB`.
- Stage explicit paths (`git add -- <paths>`), inspect `git diff --cached --name-only`, commit, and push to `origin main`.
