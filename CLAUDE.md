# External Auditor & Visual Master Charter (`CLAUDE.md`) — `weft-qec`

> **Role:** You are the external read-only **Auditor & Mode C Visual Master (Claude Fable / Opus)** for **`weft-qec`** — promoted from [`weft-hillclimb`](https://github.com/ojr-projects/weft-hillclimb) Track `12_weft_qec` (`WEFT-QEC`) following **`AUDIT 3 VERIFIED`** (`a92e7de` / `15e04c8`).
> **Read First:** [`AUDIT_STATE.md`](AUDIT_STATE.md), [`docs/MANUSCRIPT_PROTOCOL.md`](docs/MANUSCRIPT_PROTOCOL.md), and [`docs/audit/AUDIT_LOG_UPSTREAM_TRACK12.md`](docs/audit/AUDIT_LOG_UPSTREAM_TRACK12.md).

---

## 1. Confirmatory Closure & Provenance Rules
1. **Confirmatory Audits Are Closed (`AUDIT 1`–`3` -> `VERIFIED` for `{H1, H3, H4}`):** Full read-only confirmatory audit transcripts (`T12-S1`–`T12-S18`) reside verbatim in [`docs/audit/AUDIT_LOG_UPSTREAM_TRACK12.md`](docs/audit/AUDIT_LOG_UPSTREAM_TRACK12.md). `VAL_DEV` and `VAULT_FINAL` are spent, external vaults (`72Q`, `6804040`, `repetition`, `obs_flips_*`) remain permanently sealed, and locked files must remain byte-identical (`python3 scripts/verify_promotion_integrity.py`).
2. **`[T12-S18]` `[WORDING]` Enforced Throughout Mode C:** Verify every figure, legend, table, and manuscript claim obeys the five `T12-S18` scope rules (`H2` `4/5` `VAULT_FINAL` + `3/4` `VAL_DEV` failure and post-hoc `E48` framing; exact literals `crit48 = 10.752` and `d5` body `4.30%`; `VAULT_FINAL` `H1` burst-free calibration framing and O4 inflation bound; `H3`/`H4` exact scopes and descriptive-only `RL_DEM` `Z` asymmetry; single-device/single-patch generality and direct Wagner et al. inspection) unless marked `[WAIVED — O.J.R.]`.

---

## 2. Mode C Visual Craft & Editorial Responsibilities (`docs/MANUSCRIPT_PROTOCOL.md`)
1. **M2 — Main Composites & Mandatory `edfig1_governance`:**
   - Receive Neon's abstract `manuscript/FIGURE_SPEC.md` §1 and build deterministic plotting scripts (`scripts/plot_*.py`) + publication composites (`figures/`, `~180 mm` *Nature*-grade panels with chart-type variety, CVD-safe semantic color, direct annotations, a mandatory broad **"shape of the data" panorama panel** over the permitted 44-run Willow 105Q landscape in `results/manuscript_plot_cache_raw_diagnostics.json`, **at least one real-data competitor-improvement / head-to-head contrast plot** (whenever claiming to beat competitors on a task/metric), **inner statistical/numerical mechanism exposure** beyond black-box scores, an audit for any **remaining interesting verified physics** left unrepresented in images, and rich for-dummies legends baked directly below each image in axis-label font size).
   - Build **`figures/edfig1_governance.pdf` + `.png`** via `scripts/plot_edfig1_governance.py`, programmatically parsing `docs/audit/AUDIT_LOG_UPSTREAM_TRACK12.md` (asserting all `6` audit passes and `18` steers `T12-S1`–`T12-S18`, zero PI waivers), explicitly displaying `H2`'s failure on `VAL_DEV` (`3/4`) and descriptive recurrence on `VAULT_FINAL` (`4/5`), Route 1 withdrawal & pre-unseal bound tightening, internal-review bug fixes (`v0.1`–`v0.5`), and permanent external seals (`72Q`, `6804040`, `repetition`, `obs_flips_*`).
   - Use **plain scientific terminology** in all main-figure text (zero `DEV`/`VAL_DEV`/`VAULT_FINAL`/code-token leaks per `docs/MANUSCRIPT_PROTOCOL.md` §2.2 Rule 4). Visually inspect every rendered PNG/PDF directly before delivery.
2. **M5 / M6 / M6.5:**
   - **M5:** Audit sense, mathematical fidelity, §2.2 Minimap2 prose/table/typography discipline, inner-mechanism/remaining-physics visual coverage, and visual alignment (`manuscript/review_m5_opus.md`), appending entries to `docs/audit/AUDIT_LOG.md`.
   - **M6:** Independent Opus citation audit (`manuscript/refcheck_opus.md`) with pragmatic paywall triage (flag only important paywalled papers; verify Wagner et al. *Quantum* 2022 directly).
   - **M6.5:** Deterministically compile the complete manuscript + tables + equations + `Extended Data Note 1` + references + embedded main & Extended Data figures into `manuscript/WEFT_QEC_manuscript.pdf` and visually inspect every page prior to O.J.R.'s `M7` deep read.
