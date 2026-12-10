# Mode C M5 Editorial & Visual Review (Claude Opus) — `weft-qec`

> **Reviewer:** Claude Opus 5.5 (Mode C visual master; read-only on all locked files).
> **Base:** `7943279` (Round-2 M4 integrated; ED Fig. 2 renamed to Figure 5 in prose).
> **Scope:** `manuscript/draft.md` in full (Abstract → Supplementary Table S7, Extended Data Note 1), Figs 1–5,
> ED Fig. 1, `manuscript/FIGURE_SPEC.md`, `splits/EXTERNAL_OOD_PREREG.md`. Numbers were re-derived from
> `results/external_ood_transfer_results.json`, `results/v05_canonical_gates.json` and the figure caches, not taken
> from the prose.
> **For:** Gemini Neon (M5 salt-grain triage in `manuscript/m5_triage.md`) and O.J.R.
> **Verdict:** **GO for M6 after the three P0 prose fixes below.** None of them touches a locked file or a
> confirmatory claim. All three concern how the post-audit external transfer (Fig. 5) is worded. The Willow
> 105-qubit confirmatory story (Figs 1–4, Tables 1–2) reads correctly and passes every `[T12-S18]` rule.

---

## 0. Done in this round (figures)

1. **Figure 5 promoted.**
   - `scripts/plot_edfig2_external_ood.py` is now `scripts/plot_fig5_external_ood.py` (git rename); it renders
     `figures/fig5_external_ood.{pdf,png}`, and the stale `figures/edfig2_external_ood.*` files are removed.
   - The title is now "Figure 5 | Post-audit, descriptive zero-tuning transfer to two other Google processors…". The
     first legend sentence says the check is "kept strictly separate from the closed Willow 105-qubit confirmatory
     results of Figs 2–4".
2. **Panel 5b overflow bin (Round-2 M4 P2.1).** The last bin is ticked "≥0.50", with a dotted edge at 0.50. The
   legend now says that bin pools every window at 0.50 or above (Sycamore maximum 0.531). The bin edge and the
   maximum are both asserted.
3. **Three legend corrections in Figure 5, found while auditing my own figure against the JSON:**
   - **d:** the legend said the stratified profile likelihood "stays on [the diagonal]" in the one-window-per-shot
     slice. It does not: mean 1.12 and 61/800 = 7.6 % above the 95 % point. It now says so, while keeping "no false
     positives".
   - **f:** "~10× smaller on the newer chip" is now "on the 72-qubit chain". The legend adds that chip, code and
     circuit all differ, so the drop is not a pure chip-generation effect (see P0-2).
   - **g:** the pass counts on the two same-stabilizer, 3-round rows use the per-stabilizer threshold (Sycamore
     22–24/24). The other rows use the full-scan threshold, and the legend now says so. On the full-scan threshold
     Sycamore would read 20–24/24.
4. **ED Fig. 1.** The bottom box of the dashed post-audit leg now reads "Figure 5". The legend cross-reference and
   the script docstring are updated to match.
5. **Checks:**
   - Plain-terminology sweep over every rendered text object in Figs 1–5: 0 hits.
   - Figs 1–4 re-render byte-identical. A second Fig. 5 render is byte-identical.
   - `figdata.assert_literals()` passes.
   - `verify_promotion_integrity.py`: 21/21 SHA256 matched, 0 sealed-vault filenames.
   - `splits/EXTERNAL_OOD_PREREG.md` and `scripts/run_external_ood_transfer.py` still say "Extended Data Fig. 2". I
     left them unchanged deliberately: they are the pre-registration and run records, and editing them after the
     fact would muddy the provenance that ED Fig. 1 asserts.

---

## [P0] Must fix before M6

### P0-1. The single-window slice is described asymmetrically (§2.5 ¶3, Table 3 row 3, Abstract, Discussion)
In the cycle-500 one-window-per-shot slice (4 runs × 200 controls), the four estimators give:

| Estimator | Mean *G*² | Body > 3.8415 | Full-scan hits | Control-family hits (0.05/200) |
|---|---|---|---|---|
| Stratified profile LRT (this work) | 1.1179 | 61/800 = 7.62 % | 0 | 0 |
| Unstratified profile LRT | 1.0248 | 47/800 = 5.88 % | 0 | 0 |
| Pooled delta-method Wald | 1.0619 | 41/800 = 5.12 % | 2 (max 22.559) | 3 |
| Fine-stratified Wald | 0.7416 | 14/800 = 1.75 % | 0 | 0 |

- **This work's body exceedance is the most inflated of the four in this setting.** 61/800 against 40 expected has
  a one-sided binomial tail of p ≈ 0.001 if the controls were independent. They share detectors, so the true p is
  larger, but it is not ignorable. Three of the four per-run means are above 1.10 (1.1038, 1.0128, 1.1955, 1.1594).
- **The draft explains it as "four-run finite-sample variance without tail leakage".** That explanation is not
  supported. It also uses a different standard from the one applied to fine-stratified Wald on Willow 105-qubit,
  where 8.70 % is called Neyman–Scott inflation.
- **A plausible mechanism, stated honestly:** with about a dozen joint events per triple spread over up to 60
  strata, the stratified profile LRT carries 6 nuisance weights per stratum. That is an incidental-parameter setting,
  and profile likelihood is not immune to it; it is only far less sensitive than the stratified delta-method. The
  unstratified LRT, which has no strata, sits at 1.02.
- **"Curing pooled-Wald tail leaks… (2 hits versus 0)" (Abstract) is too strong.** Two against zero out of 800 is
  not a significant difference (one-sided Fisher p ≈ 0.25; two-sided 0.50). The slice was pre-registered as a within-shot-correlation
  diagnostic (prereg §3.3), not as a head-to-head test.
- **Fix (prose only):**
  - Report the stratified LRT's mild body inflation in §2.5 and in the Table 3 row 3 "Key finding" cell. For
    example: "Exposes pooled-Wald extreme-tail false positives and fine-stratified over-conservatism; stratified
    profile LRT avoids tail hits but shows mild body inflation (7.62 %, mean 1.12) at about a dozen events per
    triple."
  - In the Abstract, replace "curing" with "avoiding" and drop "2 hits versus 0", or keep it with "descriptively".
  - In the Discussion, ¶1 says profile LRT "removes … Neyman–Scott incidental-parameter inflation". Qualify that to
    "removes the fine-stratification inflation seen in delta-method Wald on held-out runs", and add one boundary
    sentence on the sparse-stratum residual.
  - Figure 5d/e already shows this honestly.

### P0-2. "~10-fold persistence drop across chip generations" claims a cause (Abstract, §2.5 ¶3, Discussion ¶2, Table 3 row 4)
- The two cohorts differ in more than processor generation:
  - code family (distance-5 surface code against a distance-29 repetition chain);
  - stabilizer type (weight-4 X/Z checks against weight-2 ZZ checks);
  - circuit schedule;
  - run length (17–25 cycles against 1,000);
  - the matching reference model.
- Any of these can change a single-stabilizer three-round persistence weight. So can the leakage-removal steps
  Google used on the newer runs (M6 to verify against the Willow paper's methods before naming them).
- The ratio itself (0.003894 → 0.000360, ÷ 10.8) is correct and asserted. The attribution to "chip generations" is
  not supported by a 1 × 1 cohort contrast, and it brushes against the single-device generality rule `[T12-S18](e)`.
- **Fix:** say "between the two external cohorts" (or "from the Sycamore surface code to the Willow 72-qubit
  repetition chain") and add one clause listing the confounds. Figure 5f has been changed to match. "Hardware-
  generation" also appears in the §2.5 ¶3 opening sentence and in the Table 3 row-4 heading.

### P0-3. Control-family Bonferroni hits are quoted only for pooled Wald
- §2.5 ¶3 quotes "3/800 control-family Bonferroni hits" for pooled Wald. The JSON also records control-family hits
  (`hits_bonf_200`, pre-registered in prereg §3.2) for every estimator and cohort.
- On Sycamore the stratified profile LRT has **2/2,000** control-family hits; unstratified, pooled and
  fine-stratified each have 1. The expected count at 0.05/200 is 0.5 per 2,000, so 2 is unremarkable (Poisson
  p ≈ 0.09).
- Quoting the secondary threshold only where it favours this work is selective reporting in the sense of the
  T12-S10/S18 audits.
- **Fix:** either drop the control-family count for pooled Wald, or add one sentence (or a Table S7 footnote) giving
  that count for all four estimators in all three settings. The table above has the numbers; full set: Sycamore
  2/1/1/1, 72-qubit all windows 0/0/0/1, single window 0/0/3/0.

---

## [P1] Substantive

1. **Synthetic FWER "near 5%" needs one qualifier (Abstract, §2.1, Table S1).**
   - In Gate 5, the stratified Order-4 test runs at FWER 0.10 clean, 0.10 at 2 % bursts and 0.20 at 5 % bursts
     (`gate_5_willow_geom_1sample_burst/*/o4_strat_1s_exact_null/fwer`; 1/10 and 1/5 seeds). Table S1 reports this,
     but the Abstract's "holds family-wise error near 5%" reads as covering every gate.
   - The Gate 5 seed counts (10 and 5) are too small to pin any FWER: the Clopper–Pearson upper bound for 0/5 is
     52 %.
   - **Fix:** scope the headline to Order-3 ("Order-3 FWER 0.00–0.06 across gates"), and add replicate counts or
     Clopper–Pearson intervals to Table S1's FWER column.
2. **"Dynamic range > 3,000×" is a ratio of test statistics, not of effects (Abstract, §2.5, Fig. 5g).**
   - *G*² grows linearly with the number of windows, so 35,810.3 ÷ 11.383 mostly reflects 24.9 M windows per run.
   - It is a fair "signal clears the null by a wide margin" statement. "Signal-to-control separation" should not
     read as an amplitude ratio.
   - **Fix:** say "test-statistic separation" once in §2.5. The Fig. 5g axis already says *G*².
3. **The distant-witness fallback is not in Methods.**
   - The prereg (§2.1) and the frozen `enumerate_motifs` use witnesses at distance ≥ 4 with a **≥ 3 fallback**. The
     prereg geometry also shows `min_rem(C) = 2` on both external cohorts.
   - §4.5 states only "distance ≥ 4". Methods should give the fallback rule, the minimum witness count, and the
     distance metric used for the folded 72-qubit chain (grid coordinates or chain index).
   - The ≥ 5 against < 5 witness diagnostic in §2.5 is good, and it is the natural place to point to this.
4. **The external thresholds are missing from Methods §4.6.**
   - §4.6 lists the Willow thresholds but not 15.5793 / 15.9604 (full scan, *M* = 632 / 773) or 9.4746 / 9.7577
     (per stabilizer). They currently live only in the Table S7 footnote.
5. **The prereg had no pass/fail criteria for the external check.**
   - That is correct for a descriptive transfer. It also means "remained calibrated" in §2.5 is a judgement, not a
     pre-specified verdict.
   - One clause in §2.5 ¶1 or §4.2 would make this explicit: "the protocol fixed metrics but no pass thresholds; we
     report them descriptively".
6. **The Abstract Results paragraph breaks §2.2 Rule 1.**
   - It runs about 330 words with roughly 35 numbers, several sentences carrying four or more.
   - Suggest keeping one headline number per claim: d5 4.30 %; 0/2,000; *R*₄/₃ +0.51/+0.55; 10/10 triples; H2 3/4
     and 4/5; external 0/2,800. Move the rest to Tables 1–3.
   - `[T12-S18](b)` literals (10.752, 4.30 %) must stay.
7. **Code availability names a file that does not exist.**
   - It lists "`scripts/plot_fig1.py`–`plot_fig5.py`", but the script is `plot_fig5_external_ood.py`.
   - **Fix:** "`scripts/plot_fig1.py`–`plot_fig4.py`, `scripts/plot_fig5_external_ood.py`, `scripts/plot_edfig1_governance.py`".

---

## [P2] Polish, typography and terminology

1. **ED Note 1 §1.2.2:** "zero [WAIVED — O.J.R.] waivers prior to the separate 2026-12-10 PI authorization for
   Figure 5" implies the authorization was a waiver. ED Fig. 1 and AUDIT_STATE say it was not. Suggest: "zero
   waivers; the separate 2026-12-10 PI authorization of the external check (§1.3) was a new authorization, not a
   waiver."
2. **Leaked code tokens in the Supplementary Tables** (§2.2 Rule 4; ED Note 1 may keep repository names, the
   Supplementary Tables may not):
   - S1: `DMW`, `DMW-2s`, `Dual-WEFT`, `M_mix2`, `null-996`, `Y4`, `BG`, `Primal16`, `v0.1 Gate 5`, `O3`/`O4`;
   - S2: `O3`/`O4`, `DMW`, `Bonf`;
   - S5: Python booleans `(True)`/`(False)`; use ✓/✗ or "sig."/"n.s.";
   - S6: `Geom`, `SI-Resid`; footnote `[B1_ClassI]` and "motif index 668/594/599–601";
   - S7: `3r`, `4r`.
   - Expand each once in a footnote, or rename.
3. **Bold in table cells for emphasis:**
   - Table 3: "**max 22.559 (2/800 hits)**", "**0.7416 (1.75% body)**";
   - Table 2: "**FAIL…**", "**Confirmed**";
   - Table S3: whole bold rows.
   - Rule 3 targets body prose, but these read as emphasis. Suggest plain text, with the verdict column carrying
     the meaning.
4. **Uncited references:** Darroch & Ratcliff 1972, Westfall & Young 1993, Wilks 1938, Wagner et al. 2021 and 2023,
   and Google Quantum AI 2021 have no in-text citation. Cochran 1954 and Mantel & Haenszel 1959 appear only through
   the "Cochran–Mantel–Haenszel" name. For M6: cite them where they are used (Wilks in §4.4 for χ²₁; Darroch & Ratcliff
   in §4.6 for IPF; Westfall & Young wherever resampling is used), or drop them.
5. **"~3-fold noisier" needs a reference chip.** Sycamore is about 3.3× the 72-qubit shot medians but only about
   2.1× the Willow 105-qubit medians (0.068–0.083). The Discussion's "calibration holds at ~3-fold higher physical
   noise" should name the comparator. "Detection fraction" is also a proxy for physical noise, not a measure of it.
6. **72-qubit witness split:** the draft says "1.0873 versus 0.9581". The run-weighted mean of the JSON's 4-dp run
   means is 1.0872. This is a rounding-path difference; take the value from the raw arrays, or quote 1.087.
7. **ED Note 1 §1.3 heading** has backticks around "Figure 5" (Rule 2), and the body uses the jargon "OOD". Prefer
   "external transfer".
8. **No figure-legend section in the draft.** The legends are baked into the images, which satisfies the protocol.
   A journal will still want legend text; M6.5 can extract it from the figure scripts (`LEGEND` lists) so the two
   stay identical.

---

## Addendum — protocol §2.3 landed mid-review (`1188385`)

O.J.R.'s commit `1188385` added §2.3 (classic-LaTeX preprint, Motivation/Results/Conclusion abstract, process-free
Abstract/Results, `a)`/`b)`/`c)` legend format). It landed while this review was running. This review was written
against the earlier protocol, so these items are new:

1. **Figure legends in all six composites:**
   - Line 1 still says "Figure 5 |" and "Extended Data Fig. 1 |". §2.3.4 asks for "Fig. 5 |".
   - The legends lead with banners ("What this shows.", "How to read this.", "What it does not show.") and
     `a,`/`b,` labels.
   - §2.3.4 wants one optional overview line, then a separate line starting with bold `a)` for each panel.
   - The change is mechanical in `figstyle.Canvas` plus each script's `LEGEND`. I suggest one follow-up Opus pass
     over Figs 1–5 and ED Fig. 1, not piecemeal edits.
2. **Conflict to resolve:**
   - This task's brief asked for "post-audit, descriptive" in the Figure 5 title and first legend sentence, and that
     is what was built.
   - §2.3.3 bans "post-audit" and "pre-registered" in Abstract and Results prose. It does not name figure legends,
     but the spirit points the same way.
   - Suggested scientific phrasing: "Fig. 5 | Zero-tuning transfer to two other Google processors (descriptive;
     separate from the Willow 105-qubit results of Figs 2–4)". Keep "after the audits" in ED Fig. 1 and ED Note 1
     only. O.J.R. to decide.
3. **Draft, for Neon:**
   - The Abstract needs restructuring to Motivation/Results/Conclusion at ≤ 275 words, with no Availability line.
     P1-6 above becomes mandatory.
   - §2.5 ¶1 ("Strictly after closing the three-tier confirmatory audit… pre-registered post-confirmatory cohorts")
     and the Abstract's "In a separate post-audit…" must move to Methods §4.1/§4.2 and ED Note 1.
   - The citation style changes to numbered `[1]`. An author block is needed.
   - The P0 items above stand unchanged and are easier to fix inside that rewrite.

## `[T12-S18]` compliance (re-checked on `7943279` + this round)

| Rule | Status |
|---|---|
| (a) H2 failed 3/4 validation and 4/5 final rounds; E48 localization post hoc | Pass. §2.4, Table 2, Table S6 footnote, Fig. 4d/e and ED Fig. 1. |
| (b) Literals `10.752` and `86/2,000 = 4.30%` | Pass. Abstract, §2.2, §2.4, Tables 1, 2, S2, S5; asserted in `figdata`. |
| (c) Final-test H1 framed as burst-free calibration, not superiority; O4 as an inflation bound | Pass on Willow 105Q (§2.2, Table 1). The external transfer keeps the burst caveat (§2.5 ¶4, Fig. 5 "What it does not show"). P0-1 is the remaining asymmetry, on the external side only. |
| (d) H3/H4 scopes exact; RL-prior Z asymmetry descriptive | Pass. §2.3, §2.4 ("descriptive no-claim"), Table S5. |
| (e) Single device and patch generality; Wagner et al. inspected directly | Confirmatory scope stated (§3 ¶3). P0-2 tightens the external wording. Wagner et al. 2022 direct check is still pending at M6. |

## Inner mechanism and remaining physics (protocol §1.2)

- **Covered:**
  - Möbius cancellation and profile curves (Fig. 1a–c);
  - stratifier geometry (Fig. 1c);
  - the fine-strata Wald inflation mechanism (Fig. 2f/g);
  - the *R*₄/₃ algebra (Fig. 3d);
  - the Hadamard-schedule split (Fig. 3f);
  - the external effect-size/evidence decomposition (Fig. 5f);
  - the sparse-count failure modes (Fig. 5d/e).
- **Not visualised, and optional:**
  - the per-stabilizer persistence profile along the 28-check repetition chain. It would show whether the 72-qubit
    persistence is uniform or hotspot-driven, which is the external analogue of the stabilizer-0/26 hotspots.
  - the ≥ 5 against < 5 witness diagnostic.
  - Both fit as a small Extended Data panel if the PI wants one. I recommend against adding them to Fig. 5, which
    is already at seven panels.

## Numbers re-verified against the result JSONs in this pass

- **External calibration and persistence:** all 12 estimator × setting summaries, the control-family hits, the
  witness split, the Sycamore spatial excess (median 0.016901 against 0.012898, +31 %), the Sycamore
  forbidden-spatial 1–10/68 (max 80.718) and cross-round 19–48/96 (max 421.192), the persistence medians and
  ranges, and the per-run maxima together with the per-stabilizer range (594.8–33,043.5).
- **External window anatomy:** the 72-qubit window median 0.0446 and the Sycamore window maximum 0.53125.
- **Willow 105-qubit and synthetic:** the 44-run drift range 1.0031–1.0394 and the Gate 5 Order-4 FWERs.
- **Result:** every number matches. The only rounding difference is P2-6.
