# WEFT-QEC manuscript review: steers for the driver agent

Dec 10, 2026 · @Oliver Rimington

## Purpose and scope

This is a domain-fit review of the WEFT-QEC manuscript dated 10 December 2026, written as input for the driver agent. It asks whether the paper would stand up to a quantum error correction (QEC) readership, not whether the pipeline is internally sound.

- **Read:** the full 30-page manuscript text, tables and figure captions. Rendered figures were not inspected and no code was run.
- **Looked up:** the abstract of reference 6, three related arXiv abstracts, search excerpts of three more papers, and the public repository page.
- **Independence:** the reviewer is Claude Fable, the same model named as external auditor in Extended Data Fig. 1. Treat this as a further pass by the same reviewer. It does not replace review by a QEC specialist.
- **Numbering:** steers here are labelled R1 to R9 so they do not collide with audit steers T12-S1 to T12-S18.

## Verdict

The statistics look careful and the paper is honest about its limits, but it is not ready to post as a QEC paper in its current framing. Nothing found is wrong in a way that would embarrass the author. The risk is being read as an outsider renaming known algebra and beating baselines the field does not use.

The defensible contribution is narrower than the title: a calibrated, finite-sample hypothesis test for whether a given hyperedge is present beyond a reference detector error model (DEM).

## Findings

Four domain concerns were tested against the manuscript: three land in full and one in part. A fifth finding covers how the process will be received.

### F1. The baselines are not the field's methods

- The comparators are primal log-linear tests, marginal Wald, connected cumulants, and pooled and fine-stratified delta-method Wald. None is a published QEC estimator.
- On the 20 held-out runs, pooled Wald matches the stratified profile test: mean 0.9677 vs 0.9662 on distance 7, zero Bonferroni hits each. Section 2.2 states this.
- The baseline that fails on real data, fine-stratified Wald, is the paper's own 4 x 15 stratification applied to a Wald test. The paper fixes inflation that its own stratification introduces.
- Real-data advantage over pooled Wald is limited to 2/800 tail hits in the sparse single-window slice, where the stratified test itself has the highest body exceedance of the four (7.62%).

### F2. The burst model is far from the real data (lands in part)

- Burst robustness rests on synthetic bursts injected into 2% and 5% of shots (Fig. 2e, Gates 2 and 5).
- None of the 58 real acquisitions is burst-active. The 72-qubit spikes cover at most 0.006% of windows, roughly 300 times rarer than the 2% injection.
- The distant-witness stratification, the main statistical novelty, is therefore never exercised by real data. The paper says so, but a reader will ask why the machinery is needed.

### F3. The winning metric is not one the field weighs

- The paper wins on family-wise error calibration of a per-motif test. QEC work of this kind is judged on estimated hyperedge probabilities and on whether adding them to the DEM improves decoding.
- Logical-observable files are sealed throughout. That is sound anti-leakage practice in the harness, but it removes the validation a QEC reader will ask for first.
- With about 2.5 million windows per run, local test statistics sit in the hundreds to tens of thousands. Significance is not informative at that scale; effect sizes are, and they are reported only sparsely.

### F4. The core algebra and most physical findings are already known

- Parity-space factorisation and its inversion for hyperedges is the standard basis of DEM estimation. See the prior-art table below.
- The manuscript cites Wagner et al. and Arms et al. but not Blume-Kohout and Young, Takou and Brown, or the 2026 papers. "Primal-Dual Mobius duality" will read as a new name for known algebra.
- The primal log-linear model used as a foil is not something the field does, so showing it fails is not persuasive to this audience.
- Multi-round same-stabilizer persistence, adjacent-detector flipping and radiation spikes are attributed in the manuscript itself to reference 6. Run-to-run instability of individual weights is ordinary device drift to a hardware reader.

### F5. Process and vocabulary will colour reception

- Extended Data Fig. 1 dates the whole project to 7-10 December 2026, with one LLM developing and another auditing.
- The 18 audit steers cover held-out data, inference, controls, provenance and wording. None is a physics check.
- Methods 4.1 uses "Goodharting", "sandbagging" and "vault". These are harness terms and will read oddly in a physics paper.
- The abstract is too dense with numbers to be read by the target audience.

## What was checked and holds up

- **Algebra:** the three-body identity in Methods 4.3 was re-derived by hand and is correct. The marginal three-body weight equals the summed weight of every mechanism whose overlap with the triple is all three detectors.
- **Thresholds:** the Bonferroni critical values 16.850, 15.579, 14.010, 10.752, 15.5793 and 15.9604 are consistent with test counts of 1,236, 632, 275, 48, 632 and 773.
- **Table arithmetic:** per-run counts in Table S2 sum to 85/2,000 and 86/2,000. Per-run means average to 0.9662 (three-body) and 1.1223 (four-body). Table S4 sums to 527/750, 152/250 and 142/250, matching Fig. 3.
- **Hotspot tallies:** Table S5 gives 10/10, 9/10, 6/10 and 8/10 for stabilizers 0, 26, 13 and 14, matching the text.
- **References:** reference 6 exists on arXiv with the stated authors and title. References 1-5 and 7-14 match the reviewer's knowledge of those papers and were not re-fetched.
- **Repository:** `ojr-projects/weft-qec` is public under an MIT licence.

One citation needs checking. The manuscript attributes "TLS-like events lasting about 200 microseconds" to reference 6. Its abstract describes adjacent detector pairs flipping over many rounds and frequent radiation events, without the terms TLS or leakage. Only the abstract was read.

## Steers

Nine steers follow: six BLOCKING for a standalone QEC preprint, three WORDING. Tags follow the audit log convention. All new analysis on VAL\_DEV or VAULT\_FINAL data is post hoc and must be labelled descriptive, because both tiers are spent.

1. **R1 (BLOCKING): prior-art pass.** Read the full text of every paper in the prior-art table.
   - State in the Introduction which parts are known (parity-space inversion for hyperedges) and which are new (calibrated profile test, distant-witness stratification).
   - Add the mapping from weight to probability, p = (1 - exp(-2w)) / 2, and call the weights DEM hyperedge weights.
   - Done when: each listed paper is cited or excluded with a written reason, and no sentence claims the algebra as new.
2. **R2 (BLOCKING): one field baseline.** Implement at least one published estimator, for example the multi-point correlator hyperedge estimate of Takou and Brown or the rate estimation of Arms et al.
   - Run it on the same distant controls, the same planted-signal gates and the same top-10 triples.
   - Done when: a table reports mean statistic, body exceedance, Bonferroni hits and power for that estimator beside the stratified profile test.
3. **R3 (BLOCKING): effect sizes.** Report every headline motif as a probability with an interval, beside its reference-DEM value.
   - Covers the top-10 triples, hotspot stabilizers 0 and 26, the plaquette and enclosing quads, and the external persistence weights.
   - Done when: G-squared never appears as the only evidence for a physical claim.
4. **R4 (BLOCKING): define "circuit-forbidden" precisely.** Document which DEM files define support, whether they are decomposed for matching, and which noise channels they include.
   - Regenerate support from the Stim circuits with an undecomposed DEM and full two-qubit Pauli noise, then recount forbidden motifs.
   - Done when: Methods states the exact construction and the top-10 triples are confirmed absent under it, or the list is revised.
5. **R5 (BLOCKING): a harder null.** Real-data calibration is shown only on distant controls, where pairwise structure is also absent.
   - Sample syndromes from a pairwise-only DEM fitted on DEV at Willow geometry and test local triples with strong pairwise edges.
   - Check the independence assumption for windows within a shot, for example with a shot-level block bootstrap on a sample of local motifs.
   - Done when: local-null error rates and the bootstrap comparison are reported.
6. **R6 (BLOCKING, PI decision): decoding relevance.** Choose one route and record it.
   - Route A: the PI authorises a pre-registered, one-shot test that adds the confirmed forbidden hyperedges to the DEM and measures logical error.
   - Route B: hand that test to a QEC collaborator.
   - Route C: keep the seal and state in the abstract that decoding impact is untested.
   - Done when: the chosen route is logged with the PI's authorisation. The agent does not choose.
7. **R7 (WORDING): burst claims.** State the observed spike rate next to the injected rates wherever burst robustness is claimed.
   - Optional analysis on DEV or synthetic data: sweep the injected burst fraction downward from 2% to find where pooled tests begin to fail.
   - Done when: no sentence implies burst protection was shown on real hardware data.
8. **R8 (WORDING): title, terms and abstract.** Replace the title with one naming a calibrated test for hyperedges beyond the DEM.
   - Drop "Primal-Dual Mobius duality" and "exact pure tomography" as headline terms. Move harness vocabulary out of Methods 4.1 into the Extended Data note.
   - Check the use of "bulk stabilizers" for all 48 distance-7 stabilizers, since some are weight-2 boundary checks.
   - Rewrite the abstract with at most five numbers.
   - Done when: a physicist can read the abstract and Methods without a glossary.
9. **R9 (WORDING): reference 6 attribution.** Check the "TLS-like, about 200 microseconds" and leakage statements against the full text of Arms et al.
   - Done when: each attributed claim is matched to a section of that paper or removed.

## Open questions for a QEC specialist

These cannot be settled by the agent or by further audit passes. They go to a human with hardware or decoding experience.

- Are the circuit-forbidden triples unmodelled physics, or mechanisms a fuller circuit model would contain, such as leakage-removal steps, CZ crosstalk or correlated measurement error? Replication in 180/180 cells shows the signal is real, not what causes it.
- Why do same-round Y-error plaquettes give a four-to-three-body ratio near 0.76 and not near 1? What supplies the other quarter of the three-body weight?
- Would an experimentalist use a per-motif significance test, or only estimated hyperedge probabilities and their decoding impact?
- Which published estimator counts as the fair baseline for R2?
- Is run-to-run instability of circuit-supported weights (the failed H2) worth reporting, or expected drift?

## Guardrails

- Do not open logical-observable files or the 72-qubit surface-code archives. Only a new, logged PI authorisation changes this (R6).
- Do not rerun or re-tune anything on VAL\_DEV or VAULT\_FINAL and report it as confirmatory. Both tiers are spent.
- Do not modify the 21 SHA256-locked files. New work goes in new files.
- Do not strengthen any claim in response to this review. Every steer narrows or supports existing claims.
- Do not post to arXiv, bioRxiv or the blog, and do not email external groups. Those are the PI's actions.
- Treat the findings here as reviewer opinion to verify against the full papers, not as established fact.

## Prior art to read and cite

Six papers bear directly on the method. Only the first is cited in the manuscript. "How read" records the depth of this review's reading, so R1 must go to the full texts.

| Paper | Why it matters | How read |
| --- | --- | --- |
| [Arms et al., Estimating Detector Error Models on Google's Willow (arXiv:2512.10814)](https://arxiv.org/abs/2512.10814) | Decoder-free DEM estimation on the same 72- and 105-qubit data. Attributes long-range correlations to correlated measurement errors. Already reference 6. | Abstract |
| [Blume-Kohout and Young, Estimating detector error models from syndrome data (arXiv:2504.14643)](https://arxiv.org/abs/2504.14643) | Estimates DEM event probabilities from syndrome data. Arms et al. credit recent work with the move to detector parities. | Abstract |
| [Takou and Brown, Estimating decoding graphs and hypergraphs of memory QEC experiments (arXiv:2504.20212)](https://arxiv.org/abs/2504.20212) | Extends correlation-based estimation to multi-point correlators and hyperedge rates. Candidate baseline for R2. | Search excerpt |
| [Takou et al., Logical error estimation from syndrome data of surface-code experiments (arXiv:2606.11496)](https://arxiv.org/abs/2606.11496) | Syndrome-estimated DEMs used as decoder priors on Willow and IBM data, with hyperedge formulas. | Search excerpt |
| [Reconstruction of detector error model for quantum error correction (arXiv:2606.16288)](https://arxiv.org/abs/2606.16288) | Analytical solution for arbitrary-order correlations in plus-or-minus-one detector variables, the same algebra as Methods 4.3. Authors not captured. | Search excerpt |
| [Schwartzman-Nowik et al., Discovering correlated error mechanisms (arXiv:2611.06605)](https://arxiv.org/abs/2611.06605) | Adds data-driven correlated mechanisms to the DEM and reports a 14% lower logical error rate at distance 7 on Google data. Closest work to the decoding test in R6. | Abstract |

Manuscript repository: [ojr-projects/weft-qec](https://github.com/ojr-projects/weft-qec).
