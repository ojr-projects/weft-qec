# Independent M6 Reference Verification Report (`refcheck_neon.md`)

- **Reviewer:** Independent Neon M6 Reference Verifier (`docs/MANUSCRIPT_PROTOCOL.md` §2 `M6`, `[T12-S18](e)`)
- **Date:** 2026-12-10
- **Target Manuscript:** `manuscript/draft.md` (Citations `[1]`–`[18]` across Introduction, Results, Discussion, Methods, and References)
- **Overall Verdict:** **`PASS WITH MINOR FIXES`**

---

## Executive Summary

All 18 references (`[1]`–`[18]`) in `manuscript/draft.md` exist, correspond to genuine scholarly publications or preprints, have verified author/year/title/venue/pagination metadata, and resolve cleanly via their `https://doi.org/` links (`doi.org` handle resolution confirmed `18/18`; CrossRef metadata verified for `16/18`, with `[6]` verified via arXiv API/DataCite DOI and `[18]` verified via OUP/PubMed/web records where CrossRef omits author/pagination fields).

No reference metadata errors require urgent repair. However, direct full-text inspection of Open Access and arXiv sources uncovered **three minor in-text claim-fidelity / attribution refinements** (most notably `[5]` Spitz et al. 2018 in Introduction line 18, which does not discuss high-energy bursts or non-Pauli leakage and targets adaptive MWPM decoding rather than decoder-free noise auditing; plus `[4]` Fowler et al. 2012 in the experimental threshold sentence in Introduction line 18, and `[12]` Wagner et al. 2021 under "hypercube Fourier estimation" in Discussion line 108), alongside two optional bibliography/citation-precision polishes (`[6]`, `[14]`, `[16]`, `[17–18]`).

All core QEC, hardware, and syndrome-estimation papers (`[1]`–`[8]`, `[11]`–`[14]`) were inspected directly via Open Access publisher HTML or arXiv sources. No paywalled papers require gathering by O.J.R.

---

## Full 18-Reference Audit Table (`[1]`–`[18]`)

| # | Citation Key | Verified Metadata & DOI | Access Status | Claim Fidelity in `manuscript/draft.md` | Action Needed |
|---|---|---|---|---|---|
| **[1]** | Google Quantum AI & Collaborators (2025), *Nature* **638**, 920–926 | **PASS** — CrossRef & Nature OA match; `10.1038/s41586-024-08449-y` resolves | **Open Access inspected** (Nature HTML) | **PASS** — Intro (`[1–4]`) & Methods 4.2 (`10.5281/zenodo.13273331`, 105Q `d=7`/`d=5` surface codes up to 250 cycles & 72Q `d=29` 1,000-cycle repetition code) | None |
| **[2]** | Google Quantum AI (2023), *Nature* **614**, 676–681 | **PASS** — CrossRef & Nature OA match; `10.1038/s41586-022-05434-1` resolves | **Open Access inspected** (Nature HTML) | **PASS** — Intro (`[1–4]`) & Methods 4.2 (`10.5281/zenodo.6804040`, Sycamore 72Q `d=5` surface code, 25 data / 24 measure qubits) | None |
| **[3]** | Google Quantum AI (2021), *Nature* **595**, 383–387 | **PASS** — CrossRef & Nature OA match; `10.1038/s41586-021-03588-y` resolves | **Open Access inspected** (Nature HTML) | **PASS** — Intro (`[1–4]`) cyclic QEC on Sycamore (`d=11` repetition & `d=2` surface code) | None |
| **[4]** | Fowler et al. (2012), *Phys. Rev. A* **86**(3), 032324 | **PASS** — CrossRef matches (`Austin G. Fowler`, etc.); `10.1103/PhysRevA.86.032324` resolves | **Paywalled + arXiv preprint checked** (`arXiv:1208.0928`) | **MINOR NUANCE** — Intro line 18 cites `[1–4]` for superconducting processors operating near/below threshold and recording millions of detection events; `[4]` is the foundational surface-code theory/architecture paper rather than an experimental hardware run | Optional wording split separating experimental `[1–3]` from foundational surface-code citation `[4]` |
| **[5]** | Spitz et al. (2018), *Adv. Quantum Technol.* **1**(1), 1800012 | **PASS** — CrossRef matches; `10.1002/qute.201800012` resolves | **Paywalled + arXiv preprint checked** (`arXiv:1712.02360` TeX source) | **MINOR FIX** — Intro line 18 cites `[5, 6]` for measuring noise *"without training or auditing logical decoders—exposes correlated crosstalk, high-energy bursts, and non-Pauli leakage"*. `[5]` estimates pairwise matching weights for an *adaptive MWPM decoder* and contains **zero** mention of bursts, cosmic rays, or leakage (mentions crosstalk once in passing) | Re-scope `[5]` in Intro line 18 (e.g., `[5, 6]` for syndrome-stream noise estimation, and `[6, 8, 11]` for crosstalk, bursts, and leakage; or cite `[6]` only for decoder-free characterization) |
| **[6]** | Arms et al. (2025), *arXiv preprint* | **PASS** — arXiv API/HTML matches (`K. E. Arms, M. J. McHugh, J. E. Nyhan, W. F. Reus, J. L. Ulrich`, v1 Dec 2025, v2 Mar 2026); `10.48550/arXiv.2512.10814` resolves | **Open Access inspected** (`arXiv:2512.10814v2` HTML) | **PASS** — Intro line 18 (decoder-free Willow DEM estimation finding correlated errors, radiation bursts, TLS events), Intro line 24 (`[6, 12–14]`), Discussion line 108 (`direct syndrome model inversion [6]`) | Optional: display `arXiv:2512.10814` in the reference string (and optionally `(2025; v2, 2026)`) |
| **[7]** | Gidney (2021), *Quantum* **5**, 497 | **PASS** — CrossRef & Quantum OA match; `10.22331/q-2021-07-06-497` resolves | **Open Access inspected** (Quantum + `arXiv:2103.02202` TeX source) | **PASS** — Intro line 18 (detector error models) & Methods 4.2 (ideal Stim circuits); canonical citation for Stim and its `DETECTOR` / detector-hypergraph formalism | None |
| **[8]** | McEwen et al. (2022), *Nature Physics* **18**, 107–111 | **PASS** — CrossRef (`53` authors) & Nature OA match; `10.1038/s41567-021-01432-8` resolves | **Open Access inspected** (Nature HTML) | **PASS** — Intro line 22 (`global cosmic-ray bursts [8]`) | None |
| **[9]** | Berkson (1946), *Biometrics Bulletin* **2**(3), 47–53 | **PASS** — CrossRef (`vol=2, iss=3, pg=47`) & bibliographic records (`47–53`) match; `10.2307/3002000` resolves to JSTOR | **Paywalled unaccessed** (JSTOR) | **PASS** — Intro line 22 (`Berkson negative collider bias [9]`) | None (field-obvious background) |
| **[10]** | Neyman & Scott (1948), *Econometrica* **16**(1), 1–32 | **PASS** — CrossRef (`vol=16, iss=1, pg=1`) & bibliographic records (`1–32`) match; `10.2307/1914288` resolves to JSTOR | **Paywalled unaccessed** (JSTOR) | **PASS** — Intro line 22 (`Neyman–Scott incidental-parameter inflation [10]`) | None (field-obvious background) |
| **[11]** | Miao et al. (2023), *Nature Physics* **19**, 1780–1786 | **PASS** — CrossRef (`118` authors) & Nature OA match; `10.1038/s41567-023-02226-w` resolves | **Open Access inspected** (Nature HTML) | **PASS** — Intro line 22 (`multi-round leakage cascades [11]`); directly demonstrates leakage building over cycles and spreading via multi-qubit interactions | None |
| **[12]** | Wagner et al. (2021), *Phys. Rev. Research* **3**(1), 013292 | **PASS** — CrossRef matches; `10.1103/PhysRevResearch.3.013292` resolves | **Paywalled + arXiv preprint checked** (`arXiv:2010.02243` TeX source) | **MINOR NUANCE** — Intro line 24 (`[6, 12–14]`) is accurate; Discussion line 108 (`hypercube Fourier estimation of Pauli channels from syndromes [12–14]`) attributes Boolean/hypercube Fourier inversion to `[12]`, whereas `[12]` uses conditional-independence/EM syndrome inversion and the Fourier/Möbius formalism begins in `[13, 14]` | Minor wording adjustment in Discussion line 108 (`syndrome-based and hypercube Fourier estimation [12–14]` or `[13, 14]` for Fourier) |
| **[13]** | Wagner et al. (2022), *Quantum* **6**, 809 | **PASS** — CrossRef, Quantum OA, & arXiv match; `10.22331/q-2022-09-19-809` resolves | **Open Access inspected** (Quantum + `arXiv:2107.14252v2` TeX source) | **PASS** — Intro line 24 (`[6, 12–14]`), Discussion line 108 (`[12–14]`), Discussion line 112 (`Pauli-channel syndrome identifiability bounds [13]`); obeys `[T12-S18](e)` cleanly | None |
| **[14]** | Wagner et al. (2023), *Phys. Rev. Lett.* **130**, 200601 | **PASS** — CrossRef matches (`vol=130, iss=20, art=200601`); `10.1103/PhysRevLett.130.200601` resolves | **Paywalled + arXiv preprint checked** (`arXiv:2209.09267` TeX source) | **PASS** — Intro line 24 (`[6, 12–14]`) & Discussion line 108 (`[12–14]`); explicitly uses Boolean Fourier (`49` occurrences) and Möbius inversion (`14` occurrences) | Optional: add `(20)` issue number to match `[4]`, `[5]`, `[12]` |
| **[15]** | Wilks (1938), *Ann. Math. Stat.* **9**(1), 60–62 | **PASS** — CrossRef matches; `10.1214/aoms/1177732360` resolves to Project Euclid | **Paywalled / JS-gated unaccessed** (Project Euclid) | **PASS** — Methods 4.4 (`By Wilks' theorem [15]...`) | None (field-obvious background) |
| **[16]** | Darroch & Ratcliff (1972), *Ann. Math. Stat.* **43**(5), 1470–1480 | **PASS** — CrossRef matches; `10.1214/aoms/1177692379` resolves to Project Euclid | **Paywalled / JS-gated unaccessed** (Project Euclid) | **PASS (minor gloss)** — Methods 4.6 cites `[16]` for `iterative proportional fitting model [16]`; Darroch & Ratcliff (1972) introduced Generalized Iterative Scaling (GIS), which generalizes IPF for log-linear models | Optional: write `iterative proportional fitting / generalized iterative scaling [16]` |
| **[17]** | Cochran (1954), *Biometrics* **10**(4), 417–451 | **PASS** — CrossRef (`vol=10, iss=4, pg=417`) & bibliographic records (`417–451`) match; `10.2307/3001616` resolves to JSTOR | **Paywalled unaccessed** (JSTOR) | **PASS** — Methods 4.6 (`Generalised Cochran–Mantel–Haenszel tests [17, 18]`); foundational CMH origin | Optional: note `[17, 18]` are original binary CMH papers (generalized $R \times C$ extension is Landis, Heyman & Koch 1978, if desired) |
| **[18]** | Mantel & Haenszel (1959), *J. Natl. Cancer Inst.* **22**(4), 719–748 | **PASS** — `doi.org` handle (`academic.oup.com/jnci/article/22/4/719/...`) & PubMed/OUP records confirm `22(4), 719–748`; `10.1093/jnci/22.4.719` resolves | **Paywalled unaccessed** (OUP) | **PASS** — Methods 4.6 (`Generalised Cochran–Mantel–Haenszel tests [17, 18]`); foundational CMH origin | Same optional note as `[17]` |

---

## Priority Direct-Inspection Notes

### 1. `[13]` Wagner et al. (*Quantum* **6**, 809, 2022; `arXiv:2107.14252v2`) — `[T12-S18](e)`
Direct inspection of the published `Quantum` v2 LaTeX source (`NoiseIdentifiability-quantum.tex`, retrieved from `https://arxiv.org/e-print/2107.14252`) confirms:
- **Exact Method:** Section 2 (`sec:MomentsAndNoise`) defines the Boolean Fourier transform on $\mathbb{F}_2^n$ (extended via symplectic inner product on $\mathbb{F}_2^{2n+m}$ for quantum data-syndrome codes), $E(a) = \sum_{e} (-1)^{a \cdot e} P(e)$, and defines transformed moments via the multiplicative Möbius / inclusion–exclusion transform $F(a) \coloneqq \prod_{b \subseteq a} E(b)^{\mu(a,b)}$ with $\mu(a,b) = (-1)^{|a|+|b|}$.
- **Identifiability Bounds & Scope:** Theorem 1 / Corollary 1 (*Pure distance and identifiability*) prove that for an arbitrary stabilizer or quantum data-syndrome code of pure distance $d_p$, Pauli channels with independent channel supports spanning up to $t \le \lfloor (d_p - 1)/2 \rfloor$ combined qubits and measurement bits are identifiable from syndrome statistics alone when $P_\gamma(0) > 0.5$ (via uniqueness of real positive solutions to the binomial system $E(s) = \prod_{b \in \hat{\Gamma}: b \subseteq s} F(b)$). Section 2.4 (*Practical estimation*) sketches a plug-in method-of-moments estimator and notes that low-sample estimates need not yield valid probability distributions, explicitly leaving rigorous finite-sample performance guarantees and sample complexity to ongoing work.
- **Manuscript Fidelity:** Our manuscript's Introduction (`[6, 12–14]`), Discussion (`hypercube Fourier estimation ... [13, 14]` once `[12]` is phrased accurately), and Discussion limitation (`"WEFT-QEC tests finite-sample spacetime interactions empirically and does not establish formal theorem-level equivalence with general Pauli-channel syndrome identifiability bounds [13]"`) are completely faithful to Wagner et al. (2022) and satisfy `[T12-S18](e)`.

### 2. `[6]` Arms et al. (2025; `arXiv:2512.10814v2`)
Direct inspection of `https://arxiv.org/html/2512.10814v2` (v1 submitted 2025-12-11, v2 updated 2026-03-11; authors K. E. Arms, M. J. McHugh, J. E. Nyhan, W. F. Reus, J. L. Ulrich, LPS) confirms:
- **Decoder-Free DEM Inversion:** Section III formalizes moment-based (III.1) and parity-based (III.2, Eq. 46–48: $\psi_S = -\frac{2}{2^{|S|}}\sum_{B \subseteq S}(-1)^{|B|}\omega_B - \sum_{S \subset A}\psi_A$) DEM rate and structure estimation directly from syndrome bit-vectors without using a decoder.
- **Willow Hardware Findings:** Section IV applies these algorithms to Google's 72- and 105-qubit Willow datasets, demonstrating that syndrome-estimated DEMs fit unseen syndromes better than RL-trained decoder DEMs, and uncovers long-range correlated measurement errors, radiation/high-energy bursts (found more frequently than previously reported), and microsecond-scale TLS-like anomalies in repetition-code syndromes.
- **Manuscript Fidelity:** Our contrast in Introduction (`[6, 12–14]`) and Discussion (`Complementing direct syndrome model inversion [6]...`) is exact and fair.

### 3. `[1]`–`[3]` Google Quantum AI (2025, 2023, 2021)
Direct inspection of all three Open Access *Nature* full texts confirms:
- **`[1]` (2025, *Nature* **638**, 920–926):** Reports sub-threshold surface codes on Willow (72-qubit `d=5` and 105-qubit `d=7` with 49 data qubits, 48 measure qubits, up to 250 cycles, DQLR leakage removal, and RL-optimized matching weights) alongside a 72-qubit `d=29` repetition code (1,000 cycles, correlated error floor occurring once an hour), archived at `https://doi.org/10.5281/zenodo.13273331`.
- **`[2]` (2023, *Nature* **614**, 676–681):** Reports the 72-qubit Sycamore `d=5` surface code (25 data qubits, 24 measure qubits), archived at `https://doi.org/10.5281/zenodo.6804040`.
- **`[3]` (2021, *Nature* **595**, 383–387):** Reports cyclic error correction and exponential error suppression on Sycamore (`d=11` repetition code and `d=2` surface code).

---

## Recommended Fixes for `manuscript/draft.md`

### A. Strict Metadata / DOI Corrections
- **None required.** All 18 DOIs resolve and all bibliographic details match authoritative records.

### B. Recommended In-Text Claim-Fidelity Fixes
1. **Introduction (line 18) — Separate experimental threshold runs `[1–3]` from surface-code background `[4]`, and avoid attributing bursts/non-Pauli leakage/decoder-free auditing to `[5]`:**
   - *Current (`draft.md` line 18):*
     > `Superconducting quantum processors now operate near or below the error-correction threshold, recording millions of stabilizer detection events across cycle-count memory experiments [1–4]. Measuring physical hardware noise directly from syndrome streams—without training or auditing logical decoders—exposes correlated crosstalk, high-energy bursts, and non-Pauli leakage that limit fault-tolerant scaling [5, 6].`
   - *Suggested revision:*
     > `Superconducting quantum processors now operate near or below the surface-code error-correction threshold [4], recording millions of stabilizer detection events across cycle-count memory experiments [1–3]. Measuring physical hardware noise directly from syndrome streams—without training or auditing logical decoders—complements adaptive syndrome estimation [5, 6] to expose correlated crosstalk [6], high-energy bursts [6, 8], and non-Pauli leakage [11] that limit fault-tolerant scaling.`
     *(Or more concisely: `...exposes correlated crosstalk, high-energy bursts, and non-Pauli leakage that limit fault-tolerant scaling [6, 8, 11], extending earlier syndrome-based noise estimation [5].`)*

2. **Discussion (line 108) — Scope "hypercube Fourier estimation" accurately across `[12–14]`:**
   - *Current (`draft.md` line 108):*
     > `Complementing direct syndrome model inversion [6] and hypercube Fourier estimation of Pauli channels from syndromes [12–14], WEFT-QEC provides calibrated, finite-sample hypothesis tests across spacetime motifs without touching logical-flip decoders.`
   - *Suggested revision:*
     > `Complementing direct syndrome model inversion [6], syndrome-statistics noise estimation [12], and hypercube Fourier estimation of Pauli channels from syndromes [13, 14], WEFT-QEC provides calibrated, finite-sample hypothesis tests across spacetime motifs without touching logical-flip decoders.`

### C. Optional Citation & Formatting Refinements
- **`[6]` (line 167):** Optionally add the arXiv identifier before the DOI: `Arms, K. E., McHugh, M. J., Nyhan, J. E., Reus, W. F. & Ulrich, J. L. (2025). Estimating Detector Error Models on Google's Willow. *arXiv preprint arXiv:2512.10814*. https://doi.org/10.48550/arXiv.2512.10814` (note: v2 was updated March 2026).
- **`[14]` (line 175):** Optionally include issue `(20)` (`**130**(20), 200601`) to match `[4]`, `[5]`, and `[12]`.
- **`[16]` (line 150):** Optionally phrase as `iterative proportional fitting / generalized iterative scaling model [16]` since Darroch & Ratcliff (1972) introduced GIS generalizing IPF.
- **`[17, 18]` (line 150):** Optionally note that `[17, 18]` are the foundational Cochran–Mantel–Haenszel citations (or cite Landis, Heyman & Koch 1978 if specifically attributing the generalized $R \times C$ CMH extension).

---

## Paywall Triage List for O.J.R. (`MANUSCRIPT_PROTOCOL.md` §2 `M6`)

- **Important paywalled papers needing O.J.R. gathering (core methods, numbers, or claims relied upon):**
  **`NONE.`** Every QEC, hardware, and syndrome-tomography paper relied upon for methods, datasets, or scientific claims (`[1]`–`[8]`, `[11]`–`[14]`) is either Open Access on the publisher site (`[1]`, `[2]`, `[3]`, `[7]`, `[8]`, `[11]`, `[13]`) or inspected in full via its Open Access arXiv source (`[4]`, `[5]`, `[6]`, `[12]`, `[14]`).
- **Unaccessed paywalled papers explicitly accepted as low-consequence field-obvious citations (standard background citations):**
  `[9]` (Berkson 1946, Berkson's collider bias), `[10]` (Neyman & Scott 1948, incidental-parameter problem), `[15]` (Wilks 1938, Wilks' likelihood-ratio theorem), `[16]` (Darroch & Ratcliff 1972, generalized iterative scaling for log-linear models), `[17]` (Cochran 1954, CMH foundation), and `[18]` (Mantel & Haenszel 1959, CMH foundation).
