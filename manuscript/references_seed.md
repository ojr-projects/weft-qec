# Seed Reference Bibliography (`weft-qec`)

> **Stage:** Mode C — `M1` (`docs/MANUSCRIPT_PROTOCOL.md`)  
> **Scope Governance:** Grounded strictly in verified datasets, statistical methods, and `[T12-S18]`-compliant physical noise characterization scope (zero decoder-failure auditing). Every citation includes an initial open-access / paywall triage note for dual independent verification at `M6`.

---

## A. Quantum Error Correction Hardware & Datasets

1. **`GoogleQuantumAI2025_Willow`** — Google Quantum AI and Collaborators (2025). Quantum error correction below the surface code threshold. *Nature*, 638, 920–926. DOI: `10.1038/s41586-024-08449-y`. Open-access dataset archive: Zenodo `10.5281/zenodo.13273331`.
   - **Manuscript Role:** Primary experimental cohort (`google_105Q_surface_code_d3_d5_d7.zip` patches `d7_at_q6_7` and `d5_at_q4_7`, `X` and `Z` memory bases across cycle-count runs `r50`–`r250`), providing real hardware `.b8` syndrome logs, ideal Stim circuits, and `SI1000` / `RL` detector error models. Confirmatory claims (`AUDIT 1`–`AUDIT 3`) remain scoped strictly to this single 105-qubit chip and two patches (`[T12-S18](e)`); subsequently, under separate PI authorization (2026-12-10, `splits/EXTERNAL_OOD_PREREG.md`), `google_72Q_repetition_code_d29.zip` (`X`/`Z` × `sample_{00,50}`) was evaluated in a post-confirmatory zero-tuning OOD transfer (`Figure 5`), while `72Q` surface-code archives (`set1`, `set2`) and all `obs_flips*` files remain permanently sealed.
   - **Access / M6 Triage:** Open access (*Nature* open-access / PMC + Zenodo `13273331` metadata, `105Q`, and `72Q` repetition files verified).

2. **`GoogleQuantumAI2023_Sycamore`** — Google Quantum AI (2023). Suppressing quantum errors by scaling a surface code logical qubit. *Nature*, 614, 676–681. DOI: `10.1038/s41586-022-05434-1` (dataset Zenodo `10.5281/zenodo.6804040`).
   - **Manuscript Role:** Introduction and Discussion background plus PI-authorized post-`AUDIT 3` zero-tuning external OOD transfer (`google_qec3v5_experiment_data.zip`, `surface_code_b{X,Z}_d5_r{17..25}_center_5_5`; `splits/EXTERNAL_OOD_PREREG.md`, `Figure 5`). Remained 100% sealed throughout `AUDIT 1`–`AUDIT 3`; all `obs_flips*` files remain permanently sealed.
   - **Access / M6 Triage:** Open access / PMC check at `M6`; Zenodo `6804040` `d=5` headers/files verified.

3. **`GoogleQuantumAI2021_Repetition`** — Google Quantum AI (2021). Exponential suppression of bit or phase errors with cyclic error correction. *Nature*, 595, 383–387. DOI: `10.1038/s41586-021-03588-y`.
   - **Manuscript Role:** Introduction background on cyclic stabilizer measurements, leakage accumulation, and correlated error floors in superconducting QEC arrays.
   - **Access / M6 Triage:** Open access / PMC check at `M6`; background context citation.

4. **`Fowler2012_SurfaceCodes`** — Fowler, A. G., Mariantoni, M., Martinis, J. M., & Cleland, A. N. (2012). Surface codes: Towards practical large-scale quantum computation. *Physical Review A*, 86(3), 032324. DOI: `10.1103/PhysRevA.86.032324`.
   - **Manuscript Role:** Canonical introduction citation for surface-code check geometry, `X`/`Z` stabilizers, and $Y$-error four-body plaquette hyperedges.
   - **Access / M6 Triage:** Paywalled APS (arXiv `1208.0928` open); standard background citation.

5. **`Gidney2021_Stim`** — Gidney, C. (2021). Stim: a fast stabilizer circuit simulator. *Quantum*, 5, 497. DOI: `10.22331/q-2021-07-06-497`.
   - **Manuscript Role:** Defines the `.stim` circuit specification and `.dem` detector error model representation ($\mathbb{F}_2$ XOR hyperedge decomposition) used in our Primal–Dual Möbius duality derivation and synthetic surface-code benchmarks.
   - **Access / M6 Triage:** Open access (*Quantum* CC-BY).

---

## B. Syndrome-Based Noise / DEM Estimation & Walsh–Hadamard / Fourier Theory

6. **`Arms2025_WillowDEM`** — Arms, K. E., McHugh, M. J., Nyhan, J. E., Reus, W. F., & Ulrich, J. L. (2025). Estimating Detector Error Models on Google's Willow. *arXiv preprint arXiv:2512.10814*. DOI: `https://doi.org/10.48550/arXiv.2512.10814`.
   - **Manuscript Role:** Key 2025–2026 comparator (`R2`, `R9`) formalising Beta(1, 1) Dirichlet-posterior parity inversion and Gaussian moment z-tests (`Algorithm 4`), documenting correlated measurement anomalies, persistent adjacent-detector flipping, and isolated radiation events on Willow. Benchmarked directly in `R2`/`R5`/`R7` across synthetic gates, pairwise local null (`12/6,180` hits), `DEV d7` controls (`1/600` hits), Sycamore `d5` (`197/2,000` hits), Willow 72Q (`2/800` & `9/800` hits), and `R6` decoding.
   - **Access / M6 Triage:** Open access (`arXiv:2512.10814`; verified directly via arXiv API & full-text `Algorithm 4` extraction).

7. **`BlumeKohoutYoung2025`** — Blume-Kohout, R., & Young, K. (2025). Estimating detector error models from syndrome data. *arXiv preprint arXiv:2504.14643*. DOI: `https://doi.org/10.48550/arXiv.2504.14643`.
   - **Manuscript Role:** Established prior art (`R1`) deriving parity-space DEM parameter estimation directly from syndrome statistics; credited explicitly in Introduction, Discussion, and Methods 4.3.
   - **Access / M6 Triage:** Open access (`arXiv:2504.14643`; metadata verified via arXiv API).

8. **`TakouBrown2025`** — Takou, E., & Brown, K. R. (2025). Estimating decoding graphs and hypergraphs of memory QEC experiments. *arXiv preprint arXiv:2504.20212*. DOI: `https://doi.org/10.48550/arXiv.2504.20212`.
   - **Manuscript Role:** Prior art & point-estimation comparator (`R1`, `R2`): multi-point parity correlator hyperedge formula (Eq. 24), compared on `DEV X/r50` top-10 triples (4–5 decimal concordance with `WEFT-QEC` and `Arms et al.`).
   - **Access / M6 Triage:** Open access (`arXiv:2504.20212`; metadata verified via arXiv API & Eq. 24 implemented).

9. **`TakouEtAl2026`** — Takou, E., Benito, C., Vezvaee, A., Lidar, D. A., & Brown, K. R. (2026). Logical error estimation from syndrome data of surface-code experiments. *arXiv preprint arXiv:2606.11496*. DOI: `https://doi.org/10.48550/arXiv.2606.11496`.
   - **Manuscript Role:** Prior art (`R1`) applying syndrome-estimated parity DEMs as decoder priors on Willow and superconducting hardware.
   - **Access / M6 Triage:** Open access (`arXiv:2606.11496`; metadata verified via arXiv API).

10. **`YeZhang2026`** — Ye, C., & Zhang, P. (2026). Reconstruction of detector error model for quantum error correction. *arXiv preprint arXiv:2606.16288*. DOI: `https://doi.org/10.48550/arXiv.2606.16288`.
    - **Manuscript Role:** Prior art (`R1`) deriving general arbitrary-order parity correlation inversion $p_S = (1 - e^{-2w_S})/2$ for DEM reconstruction.
    - **Access / M6 Triage:** Open access (`arXiv:2606.16288`; metadata verified via arXiv API).

11. **`SchwartzmanNowik2026`** — Schwartzman-Nowik, Z., Stafford, M. P., Varbanov, B. M., & Camps, J. (2026). Discovering correlated error mechanisms: data-driven augmentation of detector error models improving decoding. *arXiv preprint arXiv:2611.06605*. DOI: `https://doi.org/10.48550/arXiv.2611.06605`.
    - **Manuscript Role:** Prior art & decoding methodology (`R1`, `R6`): defines pair-of-edges `e1 ^ e2` DEM augmentation for matching decoders, cited directly for our `R6` composable template rule and contrasted honestly on effect-size scope in Discussion.
    - **Access / M6 Triage:** Open access (`arXiv:2611.06605`; metadata verified via arXiv API).

12. **`HiggottGidney2025`** — Higgott, O., & Gidney, C. (2025). Sparse Blossom: correcting a million errors per core second with minimum-weight matching. *Quantum*, 9, 1600. DOI: `https://doi.org/10.22331/q-2025-01-20-1600`.
    - **Manuscript Role:** Software decoder reference (`PyMatching 2.4.0` with correlation reweighting) used across all 9 arms of the `R6` logical decoding validation (`Results 2.6`, `Methods 4.6`).
    - **Access / M6 Triage:** Open access (*Quantum* CC-BY; metadata verified via Crossref API).

7. **`Spitz2018_AdaptiveWeights`** — Spitz, S. T., Tarasinski, B., Beenakker, C. W. J., & O'Brien, T. E. (2018). Adaptive weight estimator for quantum error correction in a time-dependent environment. *Advanced Quantum Technologies*, 1(1), 1800012. DOI: `10.1002/qute.201800012`.
   - **Manuscript Role:** Foundational decoder-free syndrome-correlation method using pairwise $p_{ij}$ inversion from detection events; cited in Introduction and Discussion.
   - **Access / M6 Triage:** Open access on arXiv (`1712.02360`); journal copy check at `M6`.

8. **`Wagner2022_SyndromePauli`** — Wagner, T., Kampermann, H., Bruß, D., & Kliesch, M. (2022). Pauli channels can be estimated from syndrome measurements in quantum error correction. *Quantum*, 6, 809. DOI: `10.22331/q-2022-09-19-809` (`arXiv:2107.14252`).
   - **Manuscript Role:** Theoretical prior art linking Pauli channel estimation from syndrome statistics to Walsh–Hadamard / Boolean Fourier transforms on the hypercube and pure-distance identifiability bounds.
   - **Access / M6 Triage:** Open access (*Quantum* CC-BY). **PRIORITY `[T12-S18](e)` CHECK AT `M6`:** Must inspect the full PDF body directly before citing any theorem-level specifics or exact boundary conditions in the manuscript.

9. **`Wagner2021_OptimalNoise`** — Wagner, T., Kampermann, H., Bruß, D., & Kliesch, M. (2021). Optimal noise estimation from syndrome statistics of quantum codes. *Physical Review Research*, 3(1), 013292. DOI: `10.1103/PhysRevResearch.3.013292` (`arXiv:2010.02243`).
   - **Manuscript Role:** Background citation on statistical optimality and syndrome-moment extraction for Pauli noise estimation.
   - **Access / M6 Triage:** Open access (*Phys. Rev. Research* CC-BY).

10. **`Wagner2023_LogicalPauli`** — Wagner, T., Kampermann, H., Bruß, D., & Kliesch, M. (2023). Learning logical Pauli noise in quantum error correction. *Physical Review Letters*, 130, 200601. DOI: `10.1103/PhysRevLett.130.200601` (`arXiv:2209.09267`).
    - **Manuscript Role:** Background citation contrasting physical/syndrome noise characterization with logical Pauli channel learning.
    - **Access / M6 Triage:** Open access on arXiv (`2209.09267`); APS journal paywalled (low-consequence background citation).

---

## C. Correlated Error Bursts, Cosmic Rays & Leakage Physics

11. **`McEwen2022_CosmicRays`** — McEwen, M., Faoro, L., Arya, K., Dunsworth, A., Huang, T., Kim, S., Burkett, B., Fowler, A., Arute, F., Bardin, J. C., et al. (2022). Resolving catastrophic error bursts from cosmic rays in large arrays of superconducting qubits. *Nature Physics*, 18, 107–111. DOI: `10.1038/s41567-021-01432-8`.
    - **Manuscript Role:** Motivates why wide-footprint high-energy ionizing bursts inflate unstratified multi-detector correlations across superconducting arrays, and defines the burst-quarantine problem solved by our distant-witness stratification. *(Verify full author list at `M6`.)*
    - **Access / M6 Triage:** Paywalled (*Nature Physics*; arXiv `2104.05219` open); verify arXiv/PMC at `M6`.

12. **`Miao2023_Leakage`** — Miao, K. C., McEwen, M., Atalaya, J., Kafri, D., Pryadko, L. P., Bengtsson, A., Opremcak, A., Satzinger, K. J., Chen, Z., Klimov, P. V., et al. (2023). Overcoming leakage in quantum error correction. *Nature Physics*, 19, 1780–1786. DOI: `10.1038/s41567-023-02226-w`.
    - **Manuscript Role:** Motivates multi-round non-Pauli leakage persistence, single-stabilizer temporal correlation signatures, and why ternary `{0, 1, leaked}` readouts require non-XOR contingency modeling ($A = 3$ extension). *(Verify full author list at `M6`.)*
    - **Access / M6 Triage:** Paywalled (*Nature Physics*; arXiv `2211.04728` open); verify arXiv/PMC at `M6`.

---

## D. Statistical & Mathematical Foundations

13. **`Wilks1938_LRT`** — Wilks, S. S. (1938). The large-sample distribution of the likelihood ratio for testing composite hypotheses. *The Annals of Mathematical Statistics*, 9(1), 60–62. DOI: `10.1214/aoms/1177732360`. *(OA via Project Euclid; basis for constrained 1-df profile likelihood-ratio $\chi^2_1$ calibration.)*

14. **`NeymanScott1948_Incidental`** — Neyman, J., & Scott, E. L. (1948). Consistent estimates based on partially consistent observations. *Econometrica*, 16(1), 1–32. DOI: `10.2307/1914288`. *(Canonical citation explaining incidental-parameter variance bias under fine stratification observed in `strat_dmw_w0`.)*

15. **`Berkson1946_Collider`** — Berkson, J. (1946). Limitations of the application of fourfold table analysis to hospital data. *Biometrics Bulletin*, 2(3), 47–53. DOI: `10.2307/3002000`. *(Canonical citation for collider bias induced by conditioning on tested-window total syndrome weight.)*

16. **`DarrochRatcliff1972_IPF`** — Darroch, J. N., & Ratcliff, D. (1972). Generalized iterative scaling for log-linear models. *The Annals of Mathematical Statistics*, 43(5), 1470–1480. DOI: `10.1214/aoms/1177692379`. *(OA via Project Euclid; basis for exact $2 \times 3^3$ e-flat iterative proportional fitting in the ternary leakage extension.)*

17. **`Cochran1954_CMH` / `MantelHaenszel1959_CMH`** — Cochran, W. G. (1954). Some methods for strengthening the common $\chi^2$ tests. *Biometrics*, 10(4), 417–451; Mantel, N., & Haenszel, W. (1959). Statistical aspects of the analysis of data from retrospective studies of disease. *JNCI*, 22(4), 719–748. *(Canonical citations for stratified 8-df and 1-df ternary leakage-synergy contrasts.)*

18. **`WestfallYoung1993_Resampling`** — Westfall, P. H., & Young, S. S. (1993). *Resampling-Based Multiple Testing: Examples and Methods for p-Value Adjustment*. John Wiley & Sons. *(Background citation for family-wise error control across $\binom{L}{3}$ spacetime motifs.)*
