# M6 — Independent reference verification (Claude Opus 5.5)

**Scope.** All 18 entries in `manuscript/draft.md` § References (base `87b6c4e`) were checked for existence, exact metadata, DOI resolution, house format (§2.4.4) and fidelity of every in-text claim that cites them. This report was written **before** `manuscript/refcheck_neon.md` was opened. A comparison with Neon's report follows in a clearly separated section at the end.

**Method.**
- **Metadata.** Every DOI was resolved through the Crossref REST API, and the arXiv DOI through the arXiv API. Title, authors, journal, volume, issue, pages and year were compared field by field. The two Zenodo dataset DOIs cited in Methods 4.2 were checked through DataCite **metadata only**. No Zenodo record page or data file was opened, so the sealed archives remain sealed.
- **Full-text reading.**
  - Wagner et al. 2022 [13] was read in full: the journal PDF, open access under CC-BY 4.0, 12 pages. This is required by `[T12-S18](e)`.
  - Arms et al. 2025 [6] was read in full: the arXiv HTML, v2, dated 11 March 2026.
  - For [12] and [14], the arXiv abstracts were read.
  - Every other claim was checked against the paper's abstract or its standard, well-known content. The triage list says which.

**Verdict.**
- All 18 references exist, and all 17 DOIs and the arXiv identifier resolve to the cited work.
- There are no metadata errors.
- Citation order is monotonic by first appearance. All 18 references are cited, and nothing is cited that is missing from the list.
- In-text fidelity is good, with one substantive gap (**R-P1-1**) and three wording fixes.
- **GO for M6.5** once R-P1-1 and R-P1-2 are folded into the draft.

---

## 1. Metadata and DOI resolution

| Ref | DOI resolves | Title | Authors | Journal, volume (issue), pages | Year | Notes |
|---|---|---|---|---|---|---|
| [1] | yes | exact | group author "Google Quantum AI and Collaborators" (Crossref: group plus 256 named) | *Nature* **638**(8052), 920–926 | 2025 | Published online 9 December 2024; the 2025 issue year is correct. |
| [2] | yes | exact | group author "Google Quantum AI" (plus 158 named) | *Nature* **614**(7949), 676–681 | 2023 | — |
| [3] | yes | exact | group author "Google Quantum AI" (plus 97 named, first named Chen, Z.) | *Nature* **595**(7867), 383–387 | 2021 | Many style guides list this as "Chen, Z. et al."; the group form is acceptable. |
| [4] | yes | exact | 4/4 | *Phys. Rev. A* **86**(3), 032324 | 2012 | — |
| [5] | yes | exact (Crossref uses Title Case) | 4/4 | *Adv. Quantum Technol.* **1**(1), 1800012 | 2018 | Online 30 July 2018. |
| [6] | arXiv yes | exact | 5/5 | arXiv:2512.10814 | 2025 | v1 11 December 2025; v2 11 March 2026. The year should stay 2025 (v1). |
| [7] | yes | exact | 1/1 | *Quantum* **5**, 497 | 2021 | — |
| [8] | yes | exact | first author plus "et al." (53) | *Nat. Phys.* **18**(1), 107–111 | 2022 | Online December 2021; the issue year is correct. The issue number (1) could be added. |
| [9] | yes | exact | 1/1 | *Biometrics Bulletin* **2**(3), 47–53 | 1946 | Crossref gives only the first page; 47–53 is the standard range. |
| [10] | yes | exact | 2/2 | *Econometrica* **16**(1), 1–32 | 1948 | Crossref gives only the first page; 1–32 is correct. |
| [11] | yes | exact | first author plus "et al." (118) | *Nat. Phys.* **19**(12), 1780–1786 | 2023 | The issue number (12) could be added. |
| [12] | yes | exact | 4/4 | *Phys. Rev. Research* **3**(1), 013292 | 2021 | — |
| [13] | yes | exact | 4/4 | *Quantum* **6**, 809 | 2022 | Accepted 12 September 2022; published 19 September 2022 (arXiv:2107.14252v2). |
| [14] | yes | exact (Crossref uses Title Case) | 4/4 | *Phys. Rev. Lett.* **130**(20), 200601 | 2023 | arXiv:2209.09267. |
| [15] | yes | exact | 1/1 | *Ann. Math. Statist.* **9**(1), 60–62 | 1938 | — |
| [16] | yes | exact | 2/2 | *Ann. Math. Statist.* **43**(5), 1470–1480 | 1972 | — |
| [17] | yes | exact | 1/1 | *Biometrics* **10**(4), 417–451 | 1954 | Crossref gives only the first page; 417–451 is correct. |
| [18] | yes | exact | 2/2 (Crossref has no author field) | *J. Natl Cancer Inst.* **22**(4), 719–748 | 1959 | Crossref lacks volume and pages; 22(4), 719–748 is the standard citation. |

**Dataset DOIs (Methods 4.2), checked through DataCite metadata:**
- `10.5281/zenodo.13273331` is "Data for 'Quantum error correction below the surface code threshold'" (Google Quantum AI, 2024). That matches [1], and it is the source of both the 105-qubit and the 72-qubit Willow cohorts.
- `10.5281/zenodo.6804040` is "Data for 'Suppressing quantum errors by scaling a surface code logical qubit'" (Google Quantum AI Team, 2022). That matches [2].

**House format (§2.4.4).**
- All entries use the `[n] Last, F. M. … (Year). Title. *Journal* **vol**(issue), pages. https://doi.org/…` pattern, with sentence-case titles and clickable `https://doi.org/` links.
- **R-P2-1 (optional):** add the issue numbers for [8] (1) and [11] (12) to match the other entries.

## 2. In-text claim fidelity

| Citing passage (abridged) | Ref | Finding |
|---|---|---|
| Processors "near or below the surface-code … threshold … memory experiments [1–3]" | [1–3] | **Faithful.** [3] is the repetition-code result, [2] the distance-5/3 surface code (2023), and [1] below threshold on Willow 105 qubits, which also reports distance-29 repetition codes on the 72-qubit chip. |
| "planar stabilizer architectures [4]" | [4] | **Faithful.** |
| "adaptive syndrome-weight estimation [5]" | [5] | **Imprecise (R-P2-2).** Spitz et al. estimate the *edge weights of the decoder's matching graph* (error rates) from syndrome correlations. "Syndrome-weight" can be read as the syndrome's Hamming weight, which is a different object that this paper also uses (shot-level detection fraction). Suggested: "adaptive estimation of decoder error rates from syndrome correlations [5]". |
| "decoder-free model inversion [6] to expose correlated crosstalk, high-energy bursts, and non-Pauli leakage" | [6] | **Partly faithful (R-P2-3).** Arms et al. do estimate detector error models (DEMs) without a decoder, and they do report long-range correlated measurement errors on the 105-qubit chip, radiation (high-energy) events, and "TLS-like" multi-round anomalies on the 72-qubit repetition code. They do not study leakage. Suggested: "…decoder-free detector-error-model estimation [6], which has exposed long-range correlated measurement errors, radiation events and multi-round local anomalies on Willow". |
| "circuit-level detector error models [7]" and "ideal Stim circuits [7]" | [7] | **Faithful.** |
| "global cosmic-ray bursts [8]" | [8] | **Faithful.** |
| "Berkson negative collider bias [9]" | [9] | **Faithful** to the origin of selection (collider) bias. The "negative" direction is this paper's own result, not Berkson's, and it is correctly not attributed to him. |
| "Neyman–Scott incidental-parameter inflation in delta-method Wald tests [10]" | [10] | **Faithful** for the incidental-parameter mechanism. The application to stratified delta-method Wald tests is this paper's own work. |
| "multi-round leakage cascades [11]" | [11] | **Faithful.** |
| "algebraic syndrome-channel inversion [6, 12–14]"; "syndrome-statistics noise estimation [12], and hypercube Fourier estimation of Pauli channels from syndromes [13, 14]" | [12–14] | **[12] and [13] are faithful.** [12] proves identifiability under small error rates; [13] removes that assumption using Boolean Fourier analysis. **[14] is imprecise (R-P2-4):** it proves the *logical* channel induced by Pauli noise can be estimated from syndrome data whenever the code can correct the noise; it is not primarily a hypercube Fourier channel estimator. Suggested: "…of physical Pauli channels [13] and of the induced logical channel [14] from syndromes". |
| Scope disclaimer: "does not establish formal theorem-level equivalence with general Pauli-channel syndrome identifiability bounds [13]" | [13] | **Faithful and correctly scoped (`[T12-S18](e)` satisfied).** Read directly: Wagner et al. prove that a stabilizer code with pure distance d_p identifies Pauli channels correlated across up to ⌊(d_p−1)/2⌋ qubits. The proof works through Fourier coefficients ("moments") of the error distribution, which are identified up to sign. It covers data-syndrome codes (measurement errors) and does not rely on vanishing error rates. It explicitly gives no finite-sample estimator analysis: "a detailed analysis of such estimators is ongoing work" (§1). So the draft is right to present WEFT-QEC as finite-sample hypothesis tests *complementing* identifiability theory, without claiming equivalence to it. |
| Walsh–Hadamard parity space (Introduction paragraph 4; Results 2.1; Discussion) | [13] (missing) | **Missing credit (R-P1-2).** Wagner et al. §2.2.2 state that the Boolean Fourier transform of the syndrome and error distribution "is also known under the name Walsh–Hadamard transformation", and their moments are exactly parity expectations. The draft introduces "Walsh–Hadamard parity-moment space" with no citation, which could read as a novel transform. The new content (exact cancellation of lower-order XOR structure in the dual log-ratio w₁₂₃, and the profile LRT on it) is unaffected. Suggested addition at first use: "…into Walsh–Hadamard (Boolean Fourier) parity-moment space, the representation in which syndrome-based Pauli-channel identifiability is established [13], …". |
| "By Wilks' theorem [15] … χ²₁ asymptotically" | [15] | **Faithful.** w is unconstrained at 0 (an interior point), so the standard χ²₁ limit applies. |
| "iterative proportional fitting (generalised iterative scaling) model [16]" | [16] | **Acceptable (R-P2-5, optional).** Darroch & Ratcliff introduce generalised iterative scaling, a generalisation of classical iterative proportional fitting (Deming & Stephan 1940). The parenthetical equates the two. Suggested: "fitted by iterative proportional fitting, a special case of generalised iterative scaling [16]". |
| "Generalised Cochran–Mantel–Haenszel tests [17, 18]" | [17, 18] | **Acceptable.** These are the original Cochran and Mantel–Haenszel papers. The *generalised* (multi-category) form is usually credited to Landis, Heyman & Koch (1978), *Int. Stat. Rev.* **46**, 237–254, doi 10.2307/1402373. Adding it is optional, and it would become [19]. |
| Zenodo datasets with [1] and [2] (Methods 4.2) | [1], [2] | **Faithful.** Confirmed through DataCite, as in §1. |

### R-P1-1 — Arms et al. [6] reports, on the same 72-qubit dataset, exactly the phenomena Fig. 5 describes without attribution

From the full text of [6], §IV.5.2–IV.5.3, on the distance-29 repetition-code memory experiments from the 72-qubit chip (the same Zenodo 13273331 release as this paper's external cohort; 28,056 detectors per 1,000-round shot):

1. **High-energy events.** A search for shot-level anomalies yields 30 candidates, of which 23 are identified as radiation events by their exponential decay. They are "four times more prevalent than previously reported".
2. **"TLS-like" anomalies.** "Correlated flipping of pairs of adjacent detectors in many consecutive rounds", lasting about 200 µs (more than 110 rounds), with an exponential mean separation of 28.4 ms. The authors attribute them tentatively to coupling of a data qubit to a two-level-system-like excitation.

**Why it matters for this draft:**

- **Persistence.** Fig. 5f–g and Table 3 report that every 72-qubit stabilizer shows positive three-round persistence. Same-stabilizer gap, neighbour three-round and chain motifs all lie far above threshold. The legend and the Discussion say "we do not name a single physical cause". [6] is independent, prior, mechanism-level evidence for persistent multi-round same- and adjacent-detector correlations in this exact dataset. The draft should cite it there. That is both a fidelity obligation (prior report of the same phenomenon) and a strengthening of the external-transfer story.
- **Bursts.** The draft says the 72-qubit runs are "burst-sparse" (Discussion), and the Fig. 5 legend says "Neither chip had real bursts". That is consistent with [6] only in the sense that ~23 events across ~200 samples are far below the shot-level burst-active criterion (0.005 of shots above twice the median). The Fig. 5b transient spikes (812–1,554 windows per run above 0.20) are plausibly such events. The wording should say bursts are *rare* (below the criterion), not *absent*, and cite [6].

**Suggested draft edits:**
- **Discussion, "Second, …" sentence:** append "…; isolated radiation events and multi-round TLS-like anomalies have been reported independently in the same 72-qubit repetition-code release [6]".
- **Results 2.5, at the persistence or local-signal sentence:** add "consistent with the persistent adjacent-detector flipping reported independently in this release [6]". Keep the explicit "we do not name a single physical cause".
- **Fig. 5 overview:** "Neither chip had real bursts" becomes "Bursts were too rare on either chip to reach the burst-active criterion". This is a figure change, made in the same pass.

## 3. Paywall triage list (for O.J.R.)

| Ref | Access | How it was checked | Needs a personal read? |
|---|---|---|---|
| [1] *Nature* 2025 | open access (CC-BY) | Crossref, abstract, dataset DOI | No |
| [2] *Nature* 2023 | open access (CC-BY) | Crossref, dataset DOI | No |
| [3] *Nature* 2021 | open access (CC-BY) | Crossref, abstract | No |
| [4] *PRA* 2012 | paywalled; free on arXiv (1208.0928) | Crossref; standard content | No |
| [5] *Adv. Quantum Technol.* 2018 | paywalled; free on arXiv (1712.02360) | Crossref; known content | No (wording fix R-P2-2 only) |
| [6] arXiv 2025 | open | **full text read** | Recommended: yes. It is the closest prior work on the same 72-qubit data (R-P1-1). |
| [7] *Quantum* 2021 | open | Crossref | No |
| [8] *Nat. Phys.* 2022 | paywalled; free on arXiv (2104.05219) | Crossref; known content | No |
| [9] Berkson 1946 | paywalled (JSTOR) | Crossref; classic result | No |
| [10] Neyman & Scott 1948 | paywalled (JSTOR) | Crossref; classic result | No |
| [11] *Nat. Phys.* 2023 | paywalled; free on arXiv (2211.04728) | Crossref; known content | No |
| [12] *PRR* 2021 | open access | Crossref, abstract | No |
| [13] *Quantum* 2022 | open access (CC-BY) | **full text read** (`[T12-S18](e)`) | Already inspected directly; a second read is optional |
| [14] *PRL* 2023 | paywalled; free on arXiv (2209.09267) | Crossref, abstract | No (wording fix R-P2-4 only) |
| [15] Wilks 1938 | free (Project Euclid) | Crossref | No |
| [16] Darroch & Ratcliff 1972 | free (Project Euclid) | Crossref | No |
| [17] Cochran 1954 | paywalled (JSTOR) | Crossref; classic result | No |
| [18] Mantel & Haenszel 1959 | paywalled (OUP) | Crossref; classic result | No |

**No important paywalled paper is load-bearing.** All paywalled items are either classic statistics results cited for their standard content, or have free arXiv versions.

## 4. Summary of actions

| ID | Priority | Action |
|---|---|---|
| R-P1-1 | P1 | Cite [6] for the multi-round adjacent-detector (TLS-like) anomalies and radiation events in the same 72-qubit release (Results 2.5, Discussion). Change "no real bursts" to "too rare to reach the criterion" (Fig. 5 overview). |
| R-P1-2 | P1 | Credit [13] at the first use of the Walsh–Hadamard (Boolean Fourier) parity representation. |
| R-P2-1 | P2 | Add issue numbers to [8] and [11]. |
| R-P2-2 | P2 | [5]: "adaptive syndrome-weight estimation" becomes "adaptive estimation of decoder error rates from syndrome correlations". |
| R-P2-3 | P2 | [6]: the Introduction should not attribute leakage to [6]; list what it actually exposes. |
| R-P2-4 | P2 | [14]: describe it as logical-channel estimation from syndromes. |
| R-P2-5 | P2 (optional) | [16]: "iterative proportional fitting, a special case of generalised iterative scaling". Optionally add Landis et al. 1978 for the generalised CMH test. |

---

## 5. Comparison with Neon's M6 report (`manuscript/refcheck_neon.md`)

*(Written after sections 1–4 above were complete.)*

**Agreement.**
- Both reports find all 18 references real, with resolving DOIs and no metadata errors.
- Both conclude that no important paywalled paper is load-bearing.
- Both say [13] is read directly and the draft's scope disclaimer satisfies `[T12-S18](e)`.
- Both flag [5]: it does not discuss bursts or leakage.
- Both give [16] (IPF vs GIS) and [17, 18] (generalised CMH, Landis et al. 1978) as optional glosses.

Neon's two in-text fixes (separating [1–3] from [4], and splitting [12] from [13, 14]) were already in the draft at `87b6c4e`, and I re-checked them: both are correct.

**Found by Opus only (now folded in):**
- **R-P1-1.** Neon read [6] in full and lists its radiation and TLS-like findings, but did not connect them to this paper. They are on the *same* 72-qubit repetition-code release that Fig. 5 and Results 2.5 analyse, and they describe exactly the persistent adjacent-detector multi-round correlations and rare transient spikes that the draft reported without attribution. Fixed in Results 2.5 (two places), the Discussion, and the Fig. 5 overview ("bursts were too rare … to reach the burst-active criterion" replaces "neither chip had real bursts").
- **R-P1-2.** The Walsh–Hadamard (Boolean Fourier) representation is now credited to [13] at first use.
- **R-P2-3.** Neon passed the Introduction's attribution of leakage to [6]. [6] does not study leakage, so the sentence now attributes leakage to [11].
- **R-P2-1.** Issue numbers added for [8] (1) and [11] (12). Neon noted (20) for [14], which was already present.

**[14] (R-P2-4).** Neon notes, correctly, that [14] uses Boolean Fourier and Möbius machinery throughout, so "hypercube Fourier" is defensible. My point is only that its *object* is the logical channel. The Discussion now reads "…of physical Pauli channels [13] and of the induced logical channel [14] from syndromes", which satisfies both readings.

**Neon only:** the optional display of v2 (2026) for [6]. Not adopted: house style cites the first version.

**Resulting state.**
- Every P1 and P2 item from both reports is folded into `manuscript/draft.md`, and Fig. 5 is re-rendered (0 leaks).
- The optional Landis et al. 1978 reference was not added, to avoid renumbering for a gloss. O.J.R. can add it as [19].
- **M6 is closed.**
