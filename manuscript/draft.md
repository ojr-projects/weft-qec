# Exact pure higher-order syndrome tomography in superconducting surface codes via Walsh–Hadamard profile likelihood ratios

## Abstract

**Motivation:** Quantum error correction hardware characterization routinely infers multi-qubit correlations from detector streams using pairwise graphs, primal log-linear terms, or uncalibrated three-point moments. However, Pauli faults combine via modulo-2 XOR convolution rather than multiplicative Gibbs potentials, causing primal three-way parameters to fire falsely under lower-order rate mismatches, while sparse coincidences, cosmic-ray bursts, in-window collider bias, and fine stratification break standard Wald tests.

**Results:** We present WEFT-QEC, a decoder-free statistical framework built on Primal–Dual Möbius duality in Walsh–Hadamard parity space. Using constrained XOR-2 and XOR-3 profile likelihood-ratio tests stratified across four time blocks and fifteen fixed-width distant-stabilizer activity bins (distance ≥ 4), WEFT-QEC cancels lower-order circuit miscalibration and quarantines wide bursts without collider or Neyman–Scott inflation, paired with a four-detector witness barrier and a ternary iterative proportional fitting extension for leakage cascades. Across seven synthetic oracle-fail gates, stratified profile likelihood holds family-wise error near 5% where competing baselines fail. On held-out runs from Google's 105-qubit Willow processor (170–250 cycles, all burst-free), it achieves calibrated distant-control statistics (0/2,000 Bonferroni hits on distance-7 and distance-5 patches; distance-5 body exceedance 86/2,000 = 4.30%) while eliminating fine-stratification Wald inflation, and satisfies tightened four-body control bounds (mean 1.1223 ≤ 1.60). A four-to-three-body ratio separates four-body Y-error plaquettes (0.7628 and 0.7629 at 170 cycles) from circuit-forbidden cross-round motifs (0.2504 and 0.2165; differences +0.5124 and +0.5464). Frozen circuit-forbidden triples replicate 10/10 across all 10 distance-7 runs alongside temporal hotspots at stabilizers 0 (10/10) and 26 (9/10 against threshold 10.752), whereas pre-registered cross-basis stability of circuit-supported weights fails below 0.90 in 3/4 validation and 4/5 final-test rounds and is withdrawn.

**Availability and Implementation:** Source code, SHA256-locked validation manifests, and diagnostic plot caches are available at `https://github.com/ojr-projects/weft-qec`.

---

## 1. Introduction

Superconducting quantum processors now operate below the surface-code error threshold, recording millions of stabilizer detection events across cycle-count memory experiments (Google Quantum AI and Collaborators, 2025; Google Quantum AI, 2023; Fowler et al., 2012). Measuring physical hardware noise directly from those syndrome streams—without training or auditing logical decoders—exposes correlated crosstalk, high-energy bursts, and non-Pauli leakage that limit fault-tolerant scaling (Spitz et al., 2018; Arms et al., 2025). Throughout this work, we restrict scope strictly to physical syndrome characterization against circuit-level detector error models (Gidney, 2021) and never analyze or audit logical-observable decoding errors.

Standard multi-detector interaction tests, however, collide with the binary algebra of Pauli circuits. Circuit-level Pauli faults combine through modulo-2 addition rather than multiplicative log-linear Gibbs potentials, so an ordinary three-way primal log-linear interaction is strongly nonzero even when only single- and two-body faults exist (Fig. 1a). Any mismatch between hardware single- or two-body error rates and a reference simulator immediately leaks into false three-body primal discoveries.

Three additional statistical obstacles confound higher-order syndrome tomography on real processors. First, at realistic physical detection probabilities of 0.005 to 0.08, triple coincidences are sparse and Poisson-skewed, causing naive marginal Wald tests to miscalibrate wildly. Second, global cosmic-ray bursts (McEwen et al., 2022) and slow parameter drift inflate unstratified multi-detector tests; conditioning on total syndrome weight within the tested window introduces Berkson negative collider bias (Berkson, 1946); quantile-based stratification straddles bimodal burst valleys; and fine stratification across sparse cells introduces Neyman–Scott incidental-parameter inflation in delta-method Wald tests (Neyman and Scott, 1948). Third, circuit-level Pauli Y-errors generate four-detector plaquette hyperedges whose three-detector marginals overlap geometrically with genuine three-body excess or multi-round leakage cascades (Miao et al., 2023), requiring joint three- and four-body attribution.

To resolve these problems, we developed WEFT-QEC. By transforming cell probabilities into Walsh–Hadamard parity-moment space, WEFT-QEC isolates exact pure three- and four-body XOR weights that vanish identically on any lower-order Pauli circuit (Fig. 1a). It tests those weights using constrained Schur-complement profile likelihood-ratio statistics stratified across time blocks and fixed-width distant-stabilizer activity bins (Fig. 1b,c), pairs binary tomography with a four-detector witness barrier and a ternary iterative-proportional-fitting extension for leakage cascades, and distinguishes expected four-body Y-error plaquettes from unexplained cross-round correlations via an exact four-to-three-body ratio. Throughout, we distinguish circuit-supported motifs, which carry nonzero weight under the ideal Pauli circuit model, from circuit-forbidden motifs, which have exact weight zero under that model and therefore isolate unmodeled hardware correlations.

---

## 2. Results

### 2.1 Primal–Dual Möbius duality and adversarial synthetic calibration

Under a binary Pauli detector error model, faults flip subsets of detectors via modulo-2 XOR addition. Because two pairwise faults sharing a detector—such as flips on pairs (1, 2) and (2, 3)—cancel the shared node and populate cell (1, 0, 1), their probabilities fail multiplicative Gibbs factorization: at a realistic fault rate of 0.005, the primal log-linear three-way parameter equals −9.48 and shifts steeply whenever pairwise rates are misspecified (Fig. 1a). Rotating the eight cell probabilities into Walsh–Hadamard parity space via the Hadamard transform $C = H_8 p$ yields a dual Möbius log-ratio $w_{123}$ that equals zero to machine precision ($1.25 \times 10^{-16}$ at Order 3; $1.56 \times 10^{-16}$ at Order 4) regardless of arbitrary single- or two-body miscalibration (Fig. 1a). Exact C99 bitplane counting matched NumPy identically, and our batched Schur-complement constrained profile likelihood solver agreed with general nonlinear optimization to within $1.02 \times 10^{-10}$ (Supplementary Table S1).

Direct plug-in estimates of $w_{123}$ remain unstable under sparse (1, 1, 1) counts and 60-stratum nuisance sparsity, motivating constrained profile likelihood over the lower-order XOR weights. Comparing exact constrained profile likelihood-ratio deviance against symmetric quadratic Wald approximations on five real distance-7 motifs from the final test set confirms that where events are rare and skewed, the likelihood profile rises asymmetrically and differs from the quadratic parabola, whereas both agree near zero on a distant control triple (Fig. 1b). To absorb temporal drift and wide-footprint bursts without collider bias, WEFT-QEC stratifies each shot into 4 time blocks by 15 fixed-width bins of mean activity among distant stabilizers at lattice distance ≥ 4 (Fig. 1c), leaving a local exclusion halo where strictly confined bursts cannot be quarantined.

Across seven synthetic stress-test gates plus a ternary three-state leakage gate, stratified profile likelihood maintained family-wise error rates near 5% where competing estimators broke down (Fig. 1d–f; Supplementary Table S1). Under drift plus 0.3% global bursts, unstratified, in-window collider (99.03% negative bias), and quantile-disjoint arms yielded family-wise error rates of 0.98 to 1.00, whereas fixed-width distant stratification held 0.02 to 0.06 (Fig. 1d,e). Primal log-linear tests, marginal Wald, unregularized delta-method Wald, connected cumulants, and pooled burst tests all failed at 1.00 under their targeted traps, and fine-stratified Wald inflated to 0.50 under 2% synthetic bursts and 0.35 on 14-nuisance four-body nulls while stratified profile likelihood held 0.00 and 0.05 (Fig. 1e; Supplementary Table S1). On planted signals, stratified profile likelihood achieved 1.00 one-sample and 0.90 two-sample rare-signal power (versus 0.89 and 0.73 for pseudocount-regularized Wald), reached 0.92 power beside Y-error plaquettes (versus 0.16 for connected cumulants) while passing 100% of true triples and rejecting 100% of patch-burst decoys under the four-detector witness barrier, and lifted three-state leakage-cascade power from 0.52 and 0.10 under binarization to 1.00 via exact ternary iterative proportional fitting (Fig. 1f; Supplementary Table S1).

### 2.2 Surface-code landscape, real-data baseline contrast, and burst-free calibration

We next examined 44 publicly released surface-code memory runs from Google's 105-qubit Willow processor spanning distance-7 (48 bulk stabilizers) and distance-5 (24 bulk stabilizers) patches, both X and Z measurement bases, and cycle counts from 50 to 250 across disjoint development, validation-holdout, and final-test partitions (Fig. 2a,b). Per-run global detection rates spanned 0.0680 to 0.0830 across all 44 acquisitions, while time-averaged per-stabilizer rates ranged from 0.0350 to 0.1251 with elevated rates at persistent distance-7 hotspots (Fig. 2a,b). Per-shot bulk detection fractions showed compact unimodal distributions with zero shots exceeding twice the run median across all 44 real acquisitions and minimal quartile drift of 1.0031 to 1.0394 (Fig. 2c; Supplementary Table S2). By contrast, injecting 2% decaying cosmic-ray bursts into a real distance-7 50-cycle run created a heavy right-hand activity tail that populated high-activity strata cleanly separated from normal shots in the 4 × 15 distant-witness grid (Fig. 2c,d).

On that real-data burst-injection stress test, all unstratified estimators collapsed under both 2% and 5% burst loads: pooled delta-method Wald fired 100/200 and 198/200 false positives on distant controls, pooled profile likelihood fired 118/200 and 199/200, and unstratified two-sample contrast fired 72/200 and 192/200, whereas stratified profile likelihood held 0/200 in both regimes (Fig. 2e). Fine-stratified Wald fired 1/200 at 2% bursts and 0/200 at 5%.

Evaluating the locked 20-run final test set (170 to 250 cycles; 2,000 distant-control triples per patch) directly pitted stratified profile likelihood against pooled and fine-stratified delta-method Wald on held-out hardware data (Fig. 2f,g; Table 1; Supplementary Table S2). Stratified profile likelihood stayed well calibrated on both patches, yielding 0/2,000 Bonferroni exceedances on distance-7 (mean statistic 0.9662; 4.25% above the exact 95% quantile 3.8415) and 0/2,000 on distance-5 (mean 0.9715; 86/2,000 = 4.30% above 3.8415). Side-by-side on the exact same held-out controls, fine-stratified delta-method Wald suffered systematic Neyman–Scott inflation across every run, averaging 1.3890 on distance-7 (3/2,000 Bonferroni hits, 8.70% body exceedance) and 1.1917 on distance-5 (2/2,000 hits, 7.30% body exceedance; Fig. 2f,g; Table 1). Pooled delta-method Wald, however, matched stratified profile likelihood closely on these runs (mean 0.9677 and 0.9697; 0/2,000 hits on both patches). Because all 20 held-out runs contained zero burst-active shots, the final-test runs confirm burst-free calibration and eliminate fine-stratification inflation; they do not establish superiority over pooled Wald or serve as a live burst-robustness test, which rests on the injection experiment in Fig. 2e. Across 1,000 held-out distance-7 four-body distant controls, the tightened pre-registered inflation bound was satisfied at mean statistic 1.1223 (≤ 1.60 binding at mean 51.0 windows; 0/1,000 hits ≥ 20, with 1/1,000 Bonferroni hit at 14.404; Fig. 2h; Table 1).

### 2.3 Four-to-three-body attribution separates Y-error plaquettes from circuit-forbidden motifs

Simultaneous two-qubit controlled-Z gates interleaved with mid-cycle data-qubit Hadamard layers generate 25 same-round (X, X, Z, Z) four-detector plaquettes around interior data qubits and 25 circuit-supported mixed cross-round diamonds, alongside 75 circuit-forbidden mixed quads and 50 forward cross-round quads (Fig. 3a). Earlier development runs established that 10 of the top 15 cross-round circuit-forbidden triples (absent from both reference models) sit on 7 interior data qubits enclosed by 9 unique four-detector quads; testing those enclosing quads determines whether cross-round three-body excesses are mere shadows of four-body hardware faults.

On the pre-named primary final-test round of 170 cycles, the exact four-to-three-body ratio $R_{4/3} = w_{1234} / w_{123}^{\mathrm{eff}}$ cleanly separated the 25 same-round Y-error plaquettes from the 9 enclosing circuit-forbidden quads across all 7 data qubits (Fig. 3b; Table 1). Using a 200-replicate shot-cluster bootstrap, same-round plaquettes averaged 0.7628 versus 0.2504 for enclosing circuit-forbidden quads in the X basis (difference +0.5124), and 0.7629 versus 0.2165 in the Z basis (difference +0.5464; Fig. 3b; Table 1). This separation closely replicated the earlier development (+0.5177 and +0.4757 at 50 cycles) and validation-holdout (+0.5140 and +0.5212 at 90 cycles) measurements (Fig. 3c; Supplementary Table S3).

First-order conditional-independence algebra shows that an independent flip fraction $q$ yields $R_{4/3} = q + O(\epsilon)$, meaning roughly 75% to 78% of the three-body excess inside the circuit-forbidden enclosing quads is not explained by the tested four-detector interaction term (Fig. 3d). Across all 10 held-out distance-7 runs, the full 275-quad four-body scan also exposed the mid-cycle Hadamard schedule split directly in hardware: circuit-supported same-round plaquettes and circuit-supported cross-round diamonds cleared $G^2 \ge 20$ on 25/25 quads in every run, whereas circuit-forbidden cross-round quads cleared $G^2 \ge 20$ on 49–58/75 (mixed) and 12–18/25 in each forward direction against 0/1,000 distant-control exceedances at $G^2 \ge 20$ (Fig. 3e,f; Supplementary Table S4).

### 2.4 Persistent circuit-forbidden triples, temporal hotspots, and failure of cross-basis stability

Testing frozen development discoveries across all 18 held-out distance-7 runs confirmed strong reproducibility of spatial circuit-forbidden triples and single-stabilizer temporal hotspots (Fig. 4a–c; Table 2; Supplementary Table S5). Every one of the frozen top-10 circuit-forbidden spatial triples selected at 50 cycles replicated with the identical sign and exceeded the distance-7 Bonferroni threshold (16.85) in all 8 validation-holdout runs and all 10 final-test runs (180/180 cells; minimum final-test statistic 281.5; Fig. 4b). Unlike standard Pauli measurement errors, which correlate at most two consecutive rounds, same-stabilizer correlations across three or four consecutive rounds point to persistent multi-round hardware faults such as qubit leakage or slow two-level defects. Evaluated over three-round temporal motifs against the exact 48-test threshold of 10.752, pre-registered hotspot stabilizer 0 exceeded threshold in 10/10 final-test runs (range 116.28 to 413.43; four-round persistence 10/10), while stabilizer 26 cleared in 9/10 runs (missing only in the 170-cycle Z run at 9.95 < 10.752; four-round persistence 6/10; Fig. 4c). Neighboring stabilizers 13 (6/10 three-round; 8/10 four-round) and 14 (8/10 three-round; 6/10 four-round) showed intermittent large excursions and are recorded descriptively without confirmatory claims. Comparing circuit-supported triples against the reinforcement-learning decoder prior showed 10/10 same-sign agreement in X runs but only 4/10 in every Z run, logged purely as descriptive no-claim context (Supplementary Table S5).

In sharp contrast, pre-registered cross-basis (X versus Z) Pearson correlation of circuit-supported spatial weights failed to replicate at the pre-specified 0.90 threshold (Fig. 4d; Table 2; Supplementary Table S6). On the validation holdout, distance-7 circuit-supported spatial weights fell below 0.90 in 3 of 4 rounds (0.7007 at 90 cycles, 0.6904 at 130 cycles, and 0.4723 at 150 cycles, alongside 0.8063 on cross-round weights at 90 cycles), leading to permanent withdrawal of the stability hypothesis before unsealing the final test set. Evaluated descriptively on the final test set, the exact same failure recurred in 4 of 5 distance-7 rounds: 0.7634 (190 cycles), 0.7308 (210 cycles), 0.5326 (230 cycles), and 0.4791 (250 cycles), with only 170 cycles clearing 0.90 (0.9584; Fig. 4d). Naive three-point connected cumulants failed identically across those same rounds (0.4558 to 0.7346), confirming the instability is a property of the hardware acquisitions rather than the estimator.

Post-hoc inspection of per-motif final-test estimates revealed why Pearson correlation collapsed even as Spearman rank correlation stayed high (0.8681 to 0.9800; Fig. 4d,e): isolated acquisition-specific outliers drove the linear mismatch. Removing the single triple on stabilizers (40, 44, 46) at 190 cycles raised correlation to 0.893, and removing the single triple on stabilizers (27, 33, 34) at 210 and 230 cycles restored agreement to 0.974 and 0.988, whereas the 250-cycle drop stemmed from a multi-motif cluster on stabilizers (28, 34, 35, 38)—matching the site of the 150-cycle validation drop—where dropping two triples left correlation at 0.64 (Fig. 4e; Supplementary Table S6). All of these localizations are post-hoc observations. Distance-5 cross-basis agreement remained above 0.90 across all rounds (0.9095 to 0.9976), and on distance-7 circuit-forbidden spatial triples, WEFT-QEC maintained cross-basis correlation near 0.93 to 0.95 while naive connected cumulants degraded to 0.70–0.81 at 210–250 cycles (Fig. 4f; Supplementary Table S6).

---

## 3. Discussion

WEFT-QEC resolves two coupled barriers in higher-order QEC noise characterization: exact algebraic decoupling from lower-order Pauli XOR miscalibration and collider-free statistical calibration under rare-event Poisson skew and wide-footprint bursts. Transforming to Walsh–Hadamard parity space eliminates the structural bias that causes primal log-linear interactions to fire on pairwise circuits (Fig. 1a), while constrained profile likelihood-ratio inference removes both the Gaussian breakdown of marginal Wald tests and the Neyman–Scott incidental-parameter inflation that affects fine-stratified delta-method Wald across held-out hardware runs (Fig. 2f,g). Complementing direct syndrome model inversion (Arms et al., 2025) and hypercube Fourier estimation of Pauli channels from syndromes (Wagner et al., 2022), WEFT-QEC provides calibrated, finite-sample hypothesis tests across spacetime motifs without touching logical-flip decoders.

Our held-out confirmation and our withdrawn cross-basis hypothesis carry equally instructive physical and operational lessons. Circuit-forbidden multi-body correlations on Willow are real, strongly structured, and remarkably stable: frozen three-body signatures replicate 10/10 across every cycle depth, temporal leakage-like hotspots persist at fixed stabilizers across acquisitions, and four-to-three-body ratios cleanly separate expected Y-error plaquettes from unexplained cross-round correlations (Figs. 3–4). For hardware calibration, these outputs pinpoint fixed stabilizer hotspots (such as stabilizers 0 and 26) and specific cross-round qubit neighborhoods for targeted gate-crosstalk or leakage mitigation without waiting for logical-error decoding statistics. Conversely, individual circuit-supported spatial three-body weights are not stable across independent acquisitions on the distance-7 patch, dropping below 0.90 in 3/4 validation-holdout and 4/5 final-test rounds due to isolated, acquisition-specific outlier spikes that leave rank ordering intact (Fig. 4d,e)—warning against linearly extrapolating raw three-body weights from one calibration run to another, and demonstrating why pre-specified multi-tier holdouts are essential when characterizing superconducting processors.

Several boundaries strictly govern generalization. First, all empirical results derive from one device and two surface-code patches (distance-7 and distance-5 from the 105-qubit Willow dataset); external 72-qubit, repetition-code, and Sycamore datasets, together with all logical-observable flip records, were never opened and remain permanently sealed. Second, all 44 public Willow 105-qubit runs exhibited zero burst-active shots, so our held-out data establish calibration on burst-free runs rather than superiority over pooled Wald or live burst protection, which is demonstrated only via synthetic and real-data burst injections. Third, distant-witness stratification at lattice distance ≥ 4 cannot quarantine local bursts or cascades confined entirely inside the exclusion halo (Fig. 1c), and our $R_{4/3}$ separation establishes an unexplained three-body residual rather than isolating a single physical leakage mechanism. Finally, WEFT-QEC tests finite-sample spacetime interactions empirically and does not establish formal theorem-level equivalence with general Pauli-channel syndrome identifiability bounds (Wagner et al., 2022).

---

## 4. Methods

### 4.1 Discovery Provenance and Anti-Leakage Governance

Initial prototypes from the human PI underwent iterative AI-assisted statistical refinement strictly inside synthetic simulations and the isolated development set (50 and 70 cycles), followed by six read-only audit passes across three independent validation gates prior to unsealing validation (90–150 cycles) and final-test (170–250 cycles) splits. Single-shot vault locks, SHA256-pinned scripts, deterministic parity checks, and full logging of withdrawn hypotheses and pre-unseal fixes prevent adaptive overfitting, Goodharting, and sandbagging (Extended Data Fig. 1; Extended Data Note 1). Having bounded discovery provenance above, Sections 4.2–4.6 present the mathematical, statistical, and empirical specifications in standard standalone form.

### 4.2 Dataset, Disjoint Splits, and Non-Audit Scope

We analyzed the Google Quantum AI 105-qubit Willow surface-code dataset (Zenodo 10.5281/zenodo.13273331), selecting the distance-7 (49 data qubits, 48 bulk stabilizers) and distance-5 (25 data qubits, 24 bulk stabilizers) patches across both X and Z memory bases. Each acquisition contains 50,000 experimental shots unpacked LSB-first from binary detection-event logs, paired with ideal Stim circuits and matched simulated and reinforcement-learning detector error models. Disjoint experimental acquisitions define the three tiers: development (50 and 70 cycles; 8 runs), validation holdout (90, 110, 130, and 150 cycles; 16 runs), and final test (170, 190, 210, 230, and 250 cycles; 20 runs), spanning 44 runs overall. Non-overlapping four-cycle bulk windows yield 11 and 16 windows on development runs, 21 to 36 (mean 28.5) on validation runs, and 41 to 61 (mean 51.0) on final-test runs. Logical observable flip files and external datasets (72-qubit surface code, repetition code, and Sycamore) were excluded at the parser boundary before any data access and remained unopened.

### 4.3 Primal–Dual Möbius Duality and Four-to-Three-Body Ratio Algebra

Let $D \in \{0, 1\}^k$ denote the binary detection vector on $k \in \{3, 4\}$ detectors with joint probability vector $p$ of length $2^k$. Under a binary XOR detector error model $D = \bigoplus_e X_e \mathbf{1}_{S_e} \pmod{2}$ with independent Bernoulli faults $X_e \sim \mathrm{Bernoulli}(p_e)$, the Walsh–Hadamard parity vector $C = H_{2^k} p$, with entries $(H_{2^k})_{b,a} = (-1)^{\mathrm{pop}(b \,\&\, a)}$, factorizes over odd overlaps:

$$C_a = \mathbb{E}\!\left[\prod_{r : a_r = 1} (-1)^{D_r}\right] = \prod_{S : |S \cap a| \text{ odd}} (1 - 2 p_S) = \exp\!\left(-2 \sum_{S : |S \cap a| \text{ odd}} w_S\right),$$

where $w_S = -\frac{1}{2}\log(1 - 2 p_S) \ge 0$ is the log-damping weight of subset mechanism $S$. Applying the Möbius inverse in dual parity space isolates the pure highest-order interaction parameter identically:

$$-8\,w_{123} = \log\frac{C_1 C_2 C_3 C_{123}}{C_{12} C_{13} C_{23}}, \qquad -16\,w_{1234} = \log\frac{C_1 C_2 C_3 C_4 C_{123} C_{124} C_{134} C_{234}}{C_{12} C_{13} C_{14} C_{23} C_{24} C_{34} C_{1234}}.$$

Intuitively, whereas primal log-linear ratios confound XOR addition with multiplicative Gibbs couplings, dual parity log-ratios cancel every lower-order Pauli fault mechanism identically regardless of single- or two-body rate miscalibration. When a three-detector subset $\{1, 2, 3\}$ sits inside a four-detector quad $\{1, 2, 3, 4\}$ where detector 4 fires conditionally independently with probability $q$ given the underlying fault, the effective three-body marginal satisfies $w_{123}^{\mathrm{eff}} = w_{123}^{\mathrm{pure}} + w_{1234}$ and $w_{1234} = \epsilon q^4 + O(\epsilon^2)$, yielding the first-order algebraic identity $R_{4/3} = w_{1234} / w_{123}^{\mathrm{eff}} = q + O(\epsilon)$ when $w_{123}^{\mathrm{pure}} \approx 0$.

### 4.4 Constrained Profile Likelihood-Ratio Tests and Baselines

For binary tables across strata $s = 1, \dots, S$, let $u$ denote the 6 (Order 3) or 14 (Order 4) lower-order XOR nuisance weights and $w_0$ denote the common target pure higher-order weight (with optional simulator reference offset $w_{\mathrm{ref},s} = 0$ for hardware-only tests or $w_{\mathrm{ref}} = w_{\mathrm{DEM}}$ for model-contrast tests). Because exact $p(u, w)$ maps smoothly from dual parity moments back via $p = 2^{-k} H_{2^k} C$, we fit the constrained profile log-likelihood $\ell(w_0) = \max_u \sum_{s,b} n_{s,b} \log p_b(u_s, w_0 + w_{\mathrm{ref},s})$ using an analytical Schur-complement Newton solver with active-stratum symmetric boundary regularization ($\epsilon = 10^{-4}$), relative-ULP line search, and exact independent-marginal fallback. The stratified one-sample test statistic is $G^2 = 2[\ell(\hat w) - \ell(0)]$, compared against $\chi^2_1$ under the null, alongside two-sample contrast statistics $G^2_{\mathrm{dd}}$ comparing hardware against simulated shots. We benchmarked against five baselines: primal log-linear $2 \times 2^3$ and $2 \times 2^4$ tests, marginal three-point connected cumulants ($k_{ijk}$), marginal Gaussian Wald tests, pooled delta-method Wald (with 0.5 continuity pseudocount), and fine-stratified delta-method Wald evaluated across the identical 60 strata.

### 4.5 Collider-Free Distant-Witness Stratification and Four-Detector Witness Barrier

To remove global cosmic-ray bursts and temporal drift without inducing Berkson collider bias, each four-cycle window is assigned to one of 4 uniform shot-index time blocks and one of 15 fixed-width bins (edges spanning 0.02 to 0.50, 60 total strata) defined by the mean detection rate across all remote stabilizers located at Manhattan lattice distance ≥ 4 from every stabilizer in the tested motif. Strata with fewer than 500 window observations are excluded from likelihood summation. Because distant witnesses sit outside the local physical coupling radius, conditioning on their activity is collider-free on clean or wide-burst data while avoiding the bimodal valley-straddling bias of equal-quantile bins. To separate genuine three-body excess from local two-state patch-burst mixtures on three detectors, the four-detector witness barrier pairs the tested triple with an external distant witness detector $D_\ell$ (16 cells, 15 degrees of freedom) and contrasts a local three-body model (11 parameters) against a two-component pairwise-only burst mixture (12 parameters) anchored to the reference circuit's four-body projection.

### 4.6 Ternary Leakage Cascade Model and Motif Taxonomy

When readouts distinguish three states {0, 1, leaked}, non-XOR multi-round leakage cascades violate binary XOR parity structure. WEFT-QEC therefore retains primal-space log-linear modeling for ternary tables ($2 \times 3^3$ across contrasted arms and triples), fitting the exact four-marginal e-flat iterative proportional fitting model across strata and testing the targeted 1-degree-of-freedom (2, 1, 1) leakage-synergy contrast via Generalized Cochran–Mantel–Haenszel tests alongside the omnibus 8-degree-of-freedom test (Supplementary Table S1). On the Willow distance-7 (1,236 triples; 275 deduplicated quads) and distance-5 (632 triples) motifs, patterns are partitioned into circuit-supported (nonzero ideal-circuit weight) and circuit-forbidden (zero ideal-circuit weight) families across same-stabilizer three-round and four-round temporal motifs, spatial same-round triples, cross-round triples, distant controls (distance ≥ 4; 200 triples per patch), same-round plaquettes (25 quads), cross-round quads, and four-body distant controls (100 quads). Bonferroni thresholds are 16.850 (distance-7 three-body), 15.579 (distance-5 three-body), 14.010 (distance-7 four-body), and 10.752 (the 0.05/48 quantile of $\chi^2_1$ for 48-stabilizer temporal hotspot scans). Shot-cluster bootstrap intervals for $R_{4/3}$ use 200 deterministic shot-level resamples.

---

## Code and Data Availability

All confirmatory scripts, pre-registration protocols, SHA256 lock manifests, output summaries, sidecars, and deterministic figure-generation scripts (`scripts/plot_fig1.py`–`plot_fig4.py`, `scripts/plot_edfig1_governance.py`) are archived at `https://github.com/ojr-projects/weft-qec`. Running `python3 scripts/verify_promotion_integrity.py` verifies 21/21 SHA256 digests against the upstream audited commit (`ojr-projects/weft-hillclimb@15e04c8`) and confirms zero sealed external-vault files. Raw experimental archives reside on Zenodo (`10.5281/zenodo.13273331`); compact per-stabilizer, activity-strata, and profile-curve caches are provided in `results/manuscript_plot_cache_raw_diagnostics.json`. Artifact-key mapping for repository traceability: development set = `DEV` (`r50`, `r70`), validation holdout = `VAL_DEV` (`r90`–`r150`), final test set = `VAULT_FINAL` (`r170`–`r250`), distance-7 / distance-5 patches = `d7` (`d7_at_q6_7`) / `d5` (`d5_at_q4_7`), stratified profile LRT = `strat_1s_w0`, pooled delta-method Wald = `pooled_dmw_w0`, fine-stratified delta-method Wald = `strat_dmw_w0`, temporal hotspot families = `A1_same_3r` / `A4`, circuit-supported/forbidden spatial and cross-round triples = `B1` / `B2` (`ClassI` / `ClassII`, `B2_df`), same-round plaquettes = `D1_diamond_t0`, cross-round quad families = `D2_mixed_SI_gt0` (`SI>0`) / `D2_mixed_SI_eq0` (`SI=0`) / `D2_fwd_XZ_0011` / `D2_fwd_ZX_0011`, distant controls = `C_distant_ctrl` / `D4_distant_ctrl4`, reinforcement-learning prior contrast = `RL_DEM`, confirmatory hypotheses = `H1`–`H4`, and post-hoc final-test cross-basis localization = `E48`.

---

## Main Tables

### Table 1 | Held-out final-test calibration, real-data baseline contrast, four-body inflation bound, and four-to-three-body separation

| Target & Patch | Scope & Estimator | Held-Out Final-Test Result (170–250 cycles) | Interpretation & Key Scope Boundary |
|---|---|---|---|
| **Three-body calibration (distance-7)** | 200 distant controls × 10 runs (2,000 tests; crit = 16.850) — Stratified profile LRT | Mean *G*² = 0.9662 (run max 1.0421); 0/2,000 Bonf hits (0.08 exp); body 85/2,000 (4.25% > 3.8415) | All 10/10 runs burst-free; calibrated null control |
| **Baseline contrast (distance-7)** | Same 2,000 tests — Pooled delta-method Wald | Mean *G*² = 0.9677; 0/2,000 Bonf hits; body 89/2,000 (4.45%); max 16.271 | Equally calibrated on burst-free runs (no superiority claimed here) |
| **Baseline contrast (distance-7)** | Same 2,000 tests — Fine-stratified delta-method Wald | Mean *G*² = 1.3890; 3/2,000 Bonf hits; body 174/2,000 (8.70%); max 24.567 | Neyman–Scott inflation across fine 4 × 15 strata, eliminated by profile LRT |
| **Three-body calibration (distance-5)** | 200 distant controls × 10 runs (2,000 tests; crit = 15.579) — Stratified profile LRT | Mean *G*² = 0.9715 (run max 1.0970); 0/2,000 Bonf hits (0.16 exp); body 86/2,000 (4.30% > 3.8415) | All 10/10 runs burst-free; calibrated null control |
| **Baseline contrast (distance-5)** | Same 2,000 tests — Pooled / Fine-stratified Wald | Pooled: 0.9697, 0/2,000 (4.65%). Fine-stratified: 1.1917, 2/2,000 (7.30%, max 20.390) | Confirms fine-stratified Wald inflation and pooled-Wald burst-free parity |
| **Four-body bound (distance-7)** | 100 distant quads × 10 runs (1,000 tests; crit = 14.010) — Stratified profile LRT | Mean *G*² = 1.1223 (≤ 1.60 bound at mean 51.0 windows); excess/window = 0.002398; max \|mean *w*₄\| = 1.20 × 10⁻⁶; 1/1,000 Bonf at 14.404 (< 20; 0/1,000 ≥ 20) | Tightened inflation bound (not nominal χ²₁ calibration) |
| **Ratio *R*₄/₃ (X basis, 170 cycles)** | Pre-named round (170 cycles): 25 same-round plaquettes vs 9 enclosing quads (7 data qubits; *B* = 200) | *R*₄/₃: 0.7628 (boot 0.7628 [0.7612, 0.7645]) vs 0.2504 (boot 0.2491 [0.2273, 0.2703]); diff +0.5124 [+0.4918, +0.5348] | ~75% of three-body excess not explained by tested four-detector term |
| **Ratio *R*₄/₃ (Z basis, 170 cycles)** | Pre-named round (170 cycles): 25 same-round plaquettes vs 9 enclosing quads (7 data qubits; *B* = 200) | *R*₄/₃: 0.7629 (boot 0.7627 [0.7611, 0.7647]) vs 0.2165 (boot 0.2165 [0.1952, 0.2383]); diff +0.5464 [+0.5237, +0.5671] | Replicates development (50 cycles) and validation (90 cycles) separation cleanly |

### Table 2 | Held-out replication of frozen circuit-forbidden triples and temporal hotspots, alongside withdrawn cross-basis stability

| Target & Feature | Pre-Registered Criterion | Validation Holdout (90–150 cycles) | Final Test (170–250 cycles) | Verdict & Scope |
|---|---|---|---|---|
| **Frozen top-10 circuit-forbidden triples** | ≥ 8/10 same-sign & ≥ 5/10 Bonferroni significant on all distance-7 runs | **8/8 runs:** 10/10 same-sign & 10/10 significant | **10/10 runs:** 10/10 same-sign & 10/10 significant (min *G*² = 281.5 vs 16.850) | **Confirmed** (18/18 held-out runs, 0 failures) |
| **Temporal hotspot stabilizer 0** | Three-round *G*² > 10.752 in ≥ 75% of distance-7 runs | **8/8 (100%)** three-round sig (four-round 8/8) | **10/10 (100%)** three-round sig (116.28–413.43; four-round 10/10) | **Confirmed** persistent temporal hotspot |
| **Temporal hotspot stabilizer 26** | Three-round *G*² > 10.752 in ≥ 75% of distance-7 runs | **6/8 (75%)** three-round sig | **9/10 (90%)** three-round sig (Z 170c = 9.95 < 10.752; others 14.66–444.58; four-round 6/10) | **Confirmed** persistent temporal hotspot |
| **Temporal stabilizers 13 & 14** | Descriptive only (emerged at 70 cycles) | Logged descriptively | Stab 13: 6/10 three-round (four-round 8/10). Stab 14: 8/10 three-round (four-round 6/10; max 2,142.40) | **Descriptive only** (no confirmatory claim) |
| **Cross-basis stability (distance-7 circuit-supported spatial)** | Cross-basis Pearson *r* ≥ 0.90 | **FAIL (3/4 rounds < 0.90):** 90c 0.7007, 110c ≥ 0.90, 130c 0.6904, 150c 0.4723 | **Descriptive FAIL (4/5 rounds < 0.90):** 170c 0.9584, 190c 0.7634, 210c 0.7308, 230c 0.5326, 250c 0.4791 | **Failed & Withdrawn** post-validation; outlier localizations post hoc |

---

## References

- Arms, K. E., McHugh, M. J., Nyhan, J. E., Reus, W. F., & Ulrich, J. L. (2025). Estimating Detector Error Models on Google's Willow. arXiv:2512.10814.
- Berkson, J. (1946). Limitations of the application of fourfold table analysis to hospital data. *Biometrics Bulletin*, 2(3), 47–53.
- Cochran, W. G. (1954). Some methods for strengthening the common χ² tests. *Biometrics*, 10(4), 417–451.
- Darroch, J. N., & Ratcliff, D. (1972). Generalized iterative scaling for log-linear models. *The Annals of Mathematical Statistics*, 43(5), 1470–1480.
- Fowler, A. G., Mariantoni, M., Martinis, J. M., & Cleland, A. N. (2012). Surface codes: Towards practical large-scale quantum computation. *Physical Review A*, 86(3), 032324.
- Gidney, C. (2021). Stim: a fast stabilizer circuit simulator. *Quantum*, 5, 497.
- Google Quantum AI (2021). Exponential suppression of bit or phase errors with cyclic error correction. *Nature*, 595, 383–387.
- Google Quantum AI (2023). Suppressing quantum errors by scaling a surface code logical qubit. *Nature*, 614, 676–681.
- Google Quantum AI and Collaborators (2025). Quantum error correction below the surface code threshold. *Nature*, 638, 920–926.
- Mantel, N., & Haenszel, W. (1959). Statistical aspects of the analysis of data from retrospective studies of disease. *Journal of the National Cancer Institute*, 22(4), 719–748.
- McEwen, M., et al. (2022). Resolving catastrophic error bursts from cosmic rays in large arrays of superconducting qubits. *Nature Physics*, 18, 107–111.
- Miao, K. C., et al. (2023). Overcoming leakage in quantum error correction. *Nature Physics*, 19, 1780–1786.
- Neyman, J., & Scott, E. L. (1948). Consistent estimates based on partially consistent observations. *Econometrica*, 16(1), 1–32.
- Spitz, S. T., Tarasinski, B., Beenakker, C. W. J., & O'Brien, T. E. (2018). Adaptive weight estimator for quantum error correction in a time-dependent environment. *Advanced Quantum Technologies*, 1(1), 1800012.
- Wagner, T., Kampermann, H., Bruß, D., & Kliesch, M. (2021). Optimal noise estimation from syndrome statistics of quantum codes. *Physical Review Research*, 3(1), 013292.
- Wagner, T., Kampermann, H., Bruß, D., & Kliesch, M. (2022). Pauli channels can be estimated from syndrome measurements in quantum error correction. *Quantum*, 6, 809.
- Wagner, T., Kampermann, H., Bruß, D., & Kliesch, M. (2023). Learning logical Pauli noise in quantum error correction. *Physical Review Letters*, 130, 200601.
- Westfall, P. H., & Young, S. S. (1993). *Resampling-Based Multiple Testing: Examples and Methods for p-Value Adjustment*. John Wiley & Sons.
- Wilks, S. S. (1938). The large-sample distribution of the likelihood ratio for testing composite hypotheses. *The Annals of Mathematical Statistics*, 9(1), 60–62.

---

## Extended Data Note 1 | Full Procedural Derivation, Adversarial Audit, and Anti-Leakage Governance Record

*(Procedural context accompanying Methods §4.1 and Extended Data Fig. 1 [`figures/edfig1_governance.pdf`], compiled verbatim from committed repository provenance logs.)*

### 1.1 Procedural AI-Assisted Discovery Arc (SANDBOX → AUDIT 1 → AUDIT 2 → AUDIT 3)
1. **Human PI Framing & Pre-Execution Pivot (v0.1):** The project began with the human PI's (O.J.R.) initial hypothesis and prototype concepts for applying exact Möbius interaction testing to QEC syndrome tensors (`docs/origin/IDEATION_INTAKE_2026-12-07_BILINEAR_QEC.md`, `docs/origin/BRIEF.md`). Pre-execution evaluation (`docs/origin/PRE_EXEC_EVAL.md`) uncovered the Primal–Dual Möbius Duality on $\{0, 1\}^3$ before touching any real data, pivoting binary Pauli syndrome tomography into Walsh–Hadamard parity space while retaining primal 2 × 3³ IPF for ternary {0, 1, leaked} cascades.
2. **Isolated DEV Hillclimbing (v0.1–v0.5, r50 & r70):** All mathematical derivation, C99 bitplane optimization, distant-witness stratification, and Order-4 extension were carried out by the AI implementer (Gemini 4 Neon) strictly inside synthetic gates and the 8-run DEV split (r50, r70), audited internally by clean-context integrity subagents (conversations `69619c71`, `36b1348c`, `9a9ec99a`, `954b0f2a`, `1b93c28f`, `a22572f0`).
3. **Cross-Family Read-Only External Audits (Claude Fable, AUDIT 1–AUDIT 3):** An independent model family (Claude Fable) performed six read-only audit passes across three validation gates logged verbatim in `docs/audit/AUDIT_LOG_UPSTREAM_TRACK12.md`:
   - AUDIT 1 Pass 1 (NO-GO, steers T12-S1–T12-S10): required 1-sample stratified LRT, SOTA delta-method Wald baselines, Gate 3/Gate 6 formal calibrations, and withdrawal of $R_{4/3}$ physical leakage claims (T12-S6, T12-S7).
   - AUDIT 1 Pass 2 (NO-GO, steers T12-S11–T12-S13 narrow): required atomic serialization, full sidecar export, 11-file lock coverage, and isolated VAL_DEV branch E2E testing.
   - AUDIT 1 Pass 3 (AUDIT 1 GO, commit `45b1ba3`): cleared single-shot VAL_DEV execution (`780c6a62...`, lock `6852431f...`), issuing execution/wording checklist T12-S14.
   - AUDIT 2 (VAL_DEV one-shot `55fd2ac`, overall_go = False → VAULT_FINAL NO-GO): H1, H3, and H4 passed; pre-registered H2 failed (3/4 d7 Class I rounds < 0.90). VAULT_FINAL remained sealed pending Route 1 pre-registration (T12-S15) and wording remediation (T12-S16).
   - AUDIT 3 Pre-Unseal (AUDIT 3 PRE-UNSEAL GO, commit `abfd83e`): cleared single-shot Route 1 VAULT_FINAL execution (`scripts/run_vault_final_audit3.py` `bdbbe589...`, lock `2c022d56...`, 11/11 OK), permanently retiring H2 from the confirmatory family and tightening Order-4 d7 bounds (avg_mean_g2 ≤ 1.60 binding at mean_W = 51.0).
   - AUDIT 3 Final (VAULT_FINAL raw `dafb3f2`, AUDIT 3 VERIFIED at `a92e7de`): reproduced overall_go = True for {H1, H3, H4} from `results/vault_final_audit3_sidecar.json` with 0 mismatches and 100/100 raw-file SHA256 checks; closed T12-S17 and issued binding T12-S18 [WORDING].

### 1.2 Four Auditable Controls Against AI Slop, P-Hacking, Goodharting, and Sandbagging
1. **Physical Sealed Vaults & Cryptographic Pre-Registration:** DEV (r50, r70), VAL_DEV (r90–r150), and VAULT_FINAL (r170–r250) are enforced at the first line of `scripts/vault_guard.py` and `scripts/willow_io.py`, locked in `splits/LOCK_SHA256.txt` and `splits/LOCK_VAULT_FINAL_SHA256.txt` (11/11 OK), and protected against overwrites (`FileExistsError`), `--out` overrides (`ValueError`), and silent NaN aborts (`allow_nan=False`). Both VAL_DEV and VAULT_FINAL executed once without crash re-runs (1046.3s and 1414.4s), and raw outputs were committed before analysis (`55fd2ac`, `dafb3f2`). External archives (72Q, 6804040, repetition, obs_flips_*) contain 0 files on disk.
2. **Cross-Family Adversarial Audit Tallies & Zero Waivers:** Across 6 external audit passes, Claude Fable issued 18 numbered steers (T12-S1–T12-S18: 8 [BLOCKING], 10 [WORDING]), with zero [WAIVED — O.J.R.] waivers. All 21 locked confirmatory scripts, manifests, outputs, and upstream logs pass byte-identical SHA256 verification via `python3 scripts/verify_promotion_integrity.py`.
3. **Anti-Sandbagging Ledger of Misses, Withdrawals, and Software Fixes:**
   - *Withdrawn / Failed Hypotheses:* H2 failed 3/4 VAL_DEV d7 Class I rounds (r90, r130, r150), was withdrawn permanently before VAULT_FINAL, and recurred descriptively in 4/5 VAULT_FINAL rounds (r190–r250); $R_{4/3}$ physical leakage-mechanism attribution was withdrawn at AUDIT 1 (T12-S6, T12-S7).
   - *Pre-Unseal Internal-Review Fixes:* v0.2 fixed min(p) > 1e-12 boundary-stratum Newton stalls (boundary_eps = 1e-4) and N ~ 500k BFGS finite-difference stalls (jac=True); v0.3–v0.4 deduplicated permutation-identical D2_rev_* quads (M4 = 275), updated Gate 5 leakage ratios (10:1 → 35:1), and calibrated Gate 2 (min_stratum_n = 500); v0.5 Pass 2/Pass 3 fixed allow_val_dev=True propagation in `load_willow_val_dev_run()` (`a22572f0`) and negative clamps in `_compute_quad_r43_vector` (`1b93c28f`).
   - *Post-Audit Literal Corrections (T12-S18(b)):* Corrected the 48-test hotspot threshold crit48 to 10.752 (`chi2.isf(0.05/48, 1)`) and distance-5 body exceedance to 86/2,000 = 4.30%.
4. **Calibration, Oracle-Fail & Deterministic Parity:** Every estimator passed 7 adversarial oracle-fail gates plus a ternary leakage gate (`results/v05_canonical_gates.json`, `results/v01_qec_oracle_gate.json`), 0.000e+00 DEV round-trip parity (re-executing both validation and final-test runners on development runs to match `results/v05_willow_dev_unified.json` bit-for-bit), and build-time `figdata.assert_literals()` verification on every figure.

---

## Supplementary Tables

### Supplementary Table S1 | Synthetic adversarial calibration, oracle-fail, and power matrix (`results/v05_canonical_gates.json` & `results/v01_qec_oracle_gate.json`)

| Gate & Regime | Replicates / *N* | Failing Baseline(s) (FWER or Power) | Stratified Profile LRT (WEFT-QEC) | Key Quantitative Benchmark |
|---|---|---|---|---|
| **Gate 0 (Exact Identities & Parity)** | Unit suite | — | Max Möbius err 1.25×10⁻¹⁶ (O3), 1.56×10⁻¹⁶ (O4); C99 diff 0 | SciPy L-BFGS-B parity: 1.02×10⁻¹⁰ (O3), 8.73×10⁻¹¹ (O4) |
| **Gate 1 (1.35× Pairwise Miscalibration)** | 50 reps, *N* = 150k | Primal log-linear: FWER = 1.00 (med max\|*Z*\| = 6.02) | FWER: 0.06 (1-sample), 0.04 (2-sample), 0.04 (DMW-2s) | Dual-WEFT mean *G*² = 1.0041 (1s), 0.9987 (2s) |
| **Gate 2 (Drift + 0.3% Bursts + Collider)** | 50 reps, *N* = 150k | Unstrat 2s: 1.00; Pooled 1s: 1.00; In-window: 1.00 (99.03% neg bias); Quantile: 0.98 | FWER: 0.02 (1-sample, 1/50), 0.06 (2-sample, 3/50) | Empirical q999 = 11.911 (1s), 11.663 (2s) vs χ² q999 = 10.828 |
| **Gate 3 (Rare Skew, *p* = 0.005)** | 50 null / 100 pwr, *N* = 100k | Marginal Wald: FWER = 1.00 (med \|*Z*\| = 22.29); Unreg DMW 1s: 1.00 | Null FWER = 0.00 (1s & 2s). Power: 1.00 (1s), 0.90 (2s) | Beats pseudocount-0.5 DMW power (0.89 1s, 0.73 2s) |
| **Gate 4 (Y4 Background + *M*_mix2 Barrier)** | 50 reps, *N* = 200k | Connected cumulant *k*_*ijk*: BG FWER = 1.00, matched power = 0.16 | BG FWER = 0.00, Power = 0.92 (2s DMW-2s = 0.92) | *M*_mix2: 100% pass (+36.08 ΔLL) vs 100% decoy reject (−125.77) |
| **Gate 5 (Willow Geom + 2% / 5% Bursts)** | 10 (2%) / 5 (5%) reps | Pooled LRT: 1.00/1.00; Pooled DMW: 1.00/1.00; Fine DMW (2%): 0.50 | O3 Stratified 1s FWER = 0.00 (2% & 5%); O4 = 0.10 (2%), 0.20 (5%) | Mean *G*² at 2% bursts: 1.0365 (null-996) vs 7.8609 pooled |
| **Gate 6 (Formal Order-4, 275 Quads)** | 20 null / 100 pwr, *N* = 550k | Fine-stratified Wald: FWER = 0.35; Primal16 / Pooled burst: 1.00 | Null FWER = 0.05 (1s & 2s); Burst FWER = 0.05; Power = 1.00 (1s), 0.95 (2s) | Planted recovery: *ŵ*₄ = 0.000656 vs 0.000650 true |
| **v0.1 Gate 5 (Ternary *A*=3 Leakage)** | 50 reps, *N* = 120k | Binarized (leaked→1): power = 0.52; Binarized (leaked→0): power = 0.10 | 1-df (2,1,1) power = 1.00 (null FPR = 0.04); CMH-8df = 0.98 (null = 0.00) | Exact 2 × 3³ e-flat IPF captures non-XOR leakage cascade |

### Supplementary Table S2 | Per-run burst anatomies and Order-3 / Order-4 distant-control statistics across all 36 held-out runs plus real-Willow burst stress

| Split & Patch | Run | Mean Rate | Drift Ratio | O3 Strat LRT Mean *G*² (Bonf, >3.8415) | O3 Pooled DMW Mean *G*² (Bonf) | O3 Fine-Strat DMW Mean *G*² (Bonf) | O4 Strat LRT Mean *G*² (Bonf, Mean *w*₄) |
|---|---|---|---|---|---|---|---|
| Final d7 | X/170c | 0.0804 | 1.0117 | 0.9707 (0, 10) | 0.9896 (0) | 1.4763 (2) | 1.3477 (0, +1.20e-6) |
| Final d7 | Z/170c | 0.0788 | 1.0076 | 0.9621 (0, 9) | 0.9672 (0) | 1.4651 (1) | 0.9102 (0, +4.70e-7) |
| Final d7 | X/190c | 0.0804 | 1.0151 | 0.9227 (0, 5) | 0.9367 (0) | 1.2519 (0) | 0.8379 (0, +2.90e-7) |
| Final d7 | Z/190c | 0.0812 | 1.0250 | 0.9315 (0, 9) | 0.9592 (0) | 1.4190 (0) | 1.1725 (0, −1.20e-7) |
| Final d7 | X/210c | 0.0766 | 1.0221 | 1.0038 (0, 10) | 0.9986 (0) | 1.4397 (0) | 1.3203 (0, −3.30e-7) |
| Final d7 | Z/210c | 0.0786 | 1.0082 | 1.0299 (0, 7) | 1.0189 (0) | 1.5176 (0) | 1.0867 (1, +7.50e-7) |
| Final d7 | X/230c | 0.0803 | 1.0162 | 0.8747 (0, 8) | 0.8634 (0) | 1.3232 (0) | 1.1086 (0, −3.20e-7) |
| Final d7 | Z/230c | 0.0787 | 1.0061 | 0.9247 (0, 10) | 0.9029 (0) | 1.3498 (0) | 1.0988 (0, +2.50e-7) |
| Final d7 | X/250c | 0.0781 | 1.0213 | 1.0003 (0, 7) | 1.0161 (0) | 1.2494 (0) | 1.2243 (0, −8.80e-7) |
| Final d7 | Z/250c | 0.0769 | 1.0247 | 1.0421 (0, 10) | 1.0243 (0) | 1.3976 (0) | 1.1162 (0, +8.00e-8) |
| Final d5 | X/170c | 0.0725 | 1.0192 | 1.0283 (0, 8) | 1.0009 (0) | 1.2433 (0) | — |
| Final d5 | Z/170c | 0.0712 | 1.0201 | 1.0814 (0, 10) | 1.0653 (0) | 1.6228 (2) | — |
| Final d5 | X/190c | 0.0732 | 1.0130 | 0.8809 (0, 7) | 0.8811 (0) | 1.2195 (0) | — |
| Final d5 | Z/190c | 0.0736 | 1.0343 | 1.0413 (0, 10) | 1.0701 (0) | 1.0855 (0) | — |
| Final d5 | X/210c | 0.0696 | 1.0071 | 0.8351 (0, 7) | 0.8229 (0) | 0.9494 (0) | — |
| Final d5 | Z/210c | 0.0703 | 1.0359 | 0.9956 (0, 8) | 1.0045 (0) | 1.2576 (0) | — |
| Final d5 | X/230c | 0.0696 | 1.0120 | 1.0970 (0, 11) | 1.0888 (0) | 1.2095 (0) | — |
| Final d5 | Z/230c | 0.0687 | 1.0141 | 0.9674 (0, 11) | 0.9622 (0) | 1.0348 (0) | — |
| Final d5 | X/250c | 0.0680 | 1.0139 | 0.8437 (0, 4) | 0.8589 (0) | 1.0916 (0) | — |
| Final d5 | Z/250c | 0.0681 | 1.0125 | 0.9446 (0, 10) | 0.9427 (0) | 1.2027 (0) | — |
| Val d7 | X/90c | 0.0783 | 1.0113 | 1.2157 (0, 15) | 1.2202 (0) | 2.0766 (3) | 1.4764 (0, +2.39e-6) |
| Val d7 | Z/90c | 0.0830 | 1.0262 | 0.8262 (0, 7) | 0.8570 (0) | 1.5517 (0) | 1.3097 (1, +1.89e-6) |
| Val d7 | X/110c | 0.0789 | 1.0177 | 0.9604 (0, 11) | 0.9340 (0) | 1.5136 (0) | 1.2318 (0, −2.00e-7) |
| Val d7 | Z/110c | 0.0781 | 1.0043 | 0.8350 (0, 9) | 0.8523 (0) | 1.5309 (0) | 1.1622 (0, +1.49e-6) |
| Val d7 | X/130c | 0.0813 | 1.0290 | 1.0656 (0, 15) | 1.0720 (0) | 1.6540 (0) | 0.9983 (0, +5.30e-7) |
| Val d7 | Z/130c | 0.0777 | 1.0052 | 1.0767 (0, 10) | 1.0879 (0) | 1.6790 (0) | 0.9976 (0, +8.50e-7) |
| Val d7 | X/150c | 0.0785 | 1.0031 | 1.0498 (0, 10) | 1.0542 (0) | 1.6275 (0) | 1.2626 (0, +6.60e-7) |
| Val d7 | Z/150c | 0.0794 | 1.0362 | 1.0240 (1, 12) | 1.0182 (0) | 1.5753 (0) | 1.0346 (0, −7.30e-7) |
| Val d5 | X/90c | 0.0727 | 1.0125 | 0.9696 (0, 9) | 0.9643 (0) | 1.1824 (0) | — |
| Val d5 | Z/90c | 0.0776 | 1.0143 | 0.9909 (0, 6) | 0.9970 (0) | 1.4565 (1) | — |
| Val d5 | X/110c | 0.0744 | 1.0181 | 1.1456 (0, 16) | 1.1274 (0) | 1.4110 (0) | — |
| Val d5 | Z/110c | 0.0729 | 1.0394 | 0.8589 (0, 10) | 0.8384 (0) | 1.2352 (0) | — |
| Val d5 | X/130c | 0.0711 | 1.0245 | 0.9869 (0, 15) | 0.9638 (0) | 1.2698 (0) | — |
| Val d5 | Z/130c | 0.0723 | 1.0253 | 0.8037 (0, 6) | 0.7894 (0) | 1.1235 (0) | — |
| Val d5 | X/150c | 0.0712 | 1.0273 | 0.8124 (0, 7) | 0.8404 (0) | 1.1231 (0) | — |
| Val d5 | Z/150c | 0.0708 | 1.0231 | 1.1288 (1, 14) | 1.1425 (1) | 1.4299 (0) | — |
| Burst Stress (2% / 5%) | X/50c | 0.0787 | 1.0133 | 1.2566 (0) / 1.6079 (0) | 18.7166 (100) / 65.1202 (198) | 1.5522 (1) / 1.3422 (0) | 1.1182 (0) / 1.1136 (1) |

*(Note: Val = validation holdout, Final = final test set; all 36 held-out runs above had zero shots > 2× median; on Final d5, one control in Z/190c sits at G² = 3.84043, below exact quantile 3.8415, yielding 86/2,000 = 4.30%.)*

### Supplementary Table S3 | Cross-split *R*₄/₃ separation (same-round plaquettes vs circuit-forbidden enclosing quads, *B* = 200 shot-cluster bootstrap)

| Split & Cycle Depth | Basis | Same-Round Plaquettes Mean (Boot Mean, 95% CI) | Enclosing Quads Mean (Boot Mean, 95% CI) | Difference (Boot Mean, 95% CI) |
|---|---|---|---|---|
| Development (50 cycles) | X | 0.7603 (0.7579 [0.7285, 0.7635]) | 0.2426 (0.2400 [0.1949, 0.2829]) | +0.5177 (+0.5180 [+0.4740, +0.5641]) |
| Development (50 cycles) | Z | 0.7582 (0.7516 [0.7236, 0.7610]) | 0.2825 (0.2807 [0.2427, 0.3160]) | +0.4757 (+0.4709 [+0.4156, +0.5142]) |
| Validation (90 cycles) | X | 0.7645 (0.7608 [0.7338, 0.7749]) | 0.2504 (0.2480 [0.2247, 0.2738]) | +0.5140 (+0.5128 [+0.4825, +0.5406]) |
| Validation (90 cycles) | Z | 0.7695 (0.7678 [0.7393, 0.7723]) | 0.2484 (0.2487 [0.2187, 0.2808]) | +0.5212 (+0.5191 [+0.4856, +0.5517]) |
| **Final Test (170 cycles)** | **X** | **0.7628 (0.7628 [0.7612, 0.7645])** | **0.2504 (0.2491 [0.2273, 0.2703])** | **+0.5124 (+0.5137 [+0.4918, +0.5348])** |
| **Final Test (170 cycles)** | **Z** | **0.7629 (0.7627 [0.7611, 0.7647])** | **0.2165 (0.2165 [0.1952, 0.2383])** | **+0.5464 (+0.5462 [+0.5237, +0.5671])** |

### Supplementary Table S4 | Order-4 per-run control metrics and quad-family exceedances across all 10 final-test distance-7 runs (Bonferroni ≥ 14.010; *G*² ≥ 20 in parentheses)

| Run | *W* | Control Mean *G*² | Control Mean *w*₄ | Distant Controls (100) | Same-Round Plaquettes (25) | Cross-Round In-Model (25) | Forward X→Z Forbidden (25) | Forward Z→X Forbidden (25) | Cross-Round Forbidden (75) |
|---|---|---|---|---|---|---|---|---|---|
| X/170c | 41 | 1.3477 | +1.20e-6 | 0 (0) | 25 (25) | 25 (25) | 14 (12) | 15 (12) | 53 (50) |
| Z/170c | 41 | 0.9102 | +4.70e-7 | 0 (0) | 25 (25) | 25 (25) | 16 (13) | 13 (13) | 57 (52) |
| X/190c | 46 | 0.8379 | +2.90e-7 | 0 (0) | 25 (25) | 25 (25) | 18 (14) | 18 (15) | 53 (49) |
| Z/190c | 46 | 1.1725 | −1.20e-7 | 0 (0) | 25 (25) | 25 (25) | 18 (16) | 16 (12) | 56 (49) |
| X/210c | 51 | 1.3203 | −3.30e-7 | 0 (0) | 25 (25) | 25 (25) | 19 (16) | 19 (15) | 57 (54) |
| Z/210c | 51 | 1.0867 | +7.50e-7 | 1 (0; 14.404) | 25 (25) | 25 (25) | 17 (15) | 18 (15) | 60 (53) |
| X/230c | 56 | 1.1086 | −3.20e-7 | 0 (0) | 25 (25) | 25 (25) | 17 (15) | 21 (16) | 59 (55) |
| Z/230c | 56 | 1.0988 | +2.50e-7 | 0 (0) | 25 (25) | 25 (25) | 17 (16) | 19 (16) | 60 (53) |
| X/250c | 61 | 1.2243 | −8.80e-7 | 0 (0) | 25 (25) | 25 (25) | 18 (17) | 18 (14) | 60 (54) |
| Z/250c | 61 | 1.1162 | +8.00e-8 | 0 (0) | 25 (25) | 25 (25) | 19 (18) | 20 (14) | 60 (58) |

### Supplementary Table S5 | Final-test distance-7 three-round hotspot *G*² margins (threshold 10.752), four-round persistence, top-10 replication, and descriptive RL-prior counts

| Run | Stab 0 (0,8) | Stab 26 (6,12) | Stab 13 *(desc.)* | Stab 14 *(desc.)* | Top-10 Forbidden (sign / Bonf) | RL-Prior Top-10 *(no-claim)* |
|---|---|---|---|---|---|---|
| X/170c | 168.29 (True) | 37.08 (True) | 652.58 (True) | 51.22 (True) | 10/10 / 10/10 | 10/10 sign, 10/10 Bonf |
| Z/170c | 116.28 (True) | **9.95 (False)** | 81.84 (True) | 16.63 (True) | 10/10 / 10/10 | 4/10 sign, 9/10 Bonf |
| X/190c | 337.67 (True) | 14.66 (True) | 8.74 (False) | 2142.40 (True) | 10/10 / 10/10 | 10/10 sign, 10/10 Bonf |
| Z/190c | 413.43 (True) | 61.11 (True) | 64.01 (True) | 1872.44 (True) | 10/10 / 10/10 | 4/10 sign, 8/10 Bonf |
| X/210c | 166.70 (True) | 15.60 (True) | 90.17 (True) | 23.62 (True) | 10/10 / 10/10 | 10/10 sign, 10/10 Bonf |
| Z/210c | 117.00 (True) | 38.11 (True) | 1.11 (False) | 3.07 (False) | 10/10 / 10/10 | 4/10 sign, 9/10 Bonf |
| X/230c | 230.92 (True) | 68.45 (True) | 85.91 (True) | 24.78 (True) | 10/10 / 10/10 | 10/10 sign, 10/10 Bonf |
| Z/230c | 265.28 (True) | 444.58 (True) | 5.34 (False) | 12.56 (True) | 10/10 / 10/10 | 4/10 sign, 10/10 Bonf |
| X/250c | 223.90 (True) | 19.54 (True) | 0.81 (False) | 3.82 (False) | 10/10 / 10/10 | 10/10 sign, 10/10 Bonf |
| Z/250c | 194.31 (True) | 57.41 (True) | 207.56 (True) | 26.94 (True) | 10/10 / 10/10 | 4/10 sign, 10/10 Bonf |
| **Summary** | **10/10 (4r 10/10)** | **9/10 (4r 6/10)** | 6/10 (4r 8/10) | 8/10 (4r 6/10) | **10/10 runs** | *No claim* |

### Supplementary Table S6 | Full 40-row descriptive final-test cross-basis agreement (cross-basis hypothesis withdrawn post-validation) and post-hoc outlier sensitivity

| Patch & Cycle Depth | Family (Spatial / Cross-Round, Supported / Forbidden) | WEFT Geom *r* | WEFT SI-Resid *r* | WEFT Spearman ρ | Naive *k*₃ Pearson *r* |
|---|---|---|---|---|---|
| d7 / 170c | Spatial Supp / Cross-Round Supp | 0.9584 / 0.9826 | 0.9509 / 0.9813 | 0.9647 / 0.9578 | 0.9382 / 0.9830 |
| d7 / 170c | Spatial Forb / Cross-Round Forb | 0.9293 / 0.9593 | — / — | 0.9146 / 0.9049 | 0.9617 / 0.9599 |
| d7 / 190c | Spatial Supp / Cross-Round Supp | **0.7634** / 0.9692 | **0.7325** / 0.9681 | 0.8681 / 0.9376 | 0.7181 / 0.9716 |
| d7 / 190c | Spatial Forb / Cross-Round Forb | 0.9340 / 0.8706 | — / — | 0.9153 / 0.9196 | 0.8895 / 0.8154 |
| d7 / 210c | Spatial Supp / Cross-Round Supp | **0.7308** / 0.9926 | **0.7139** / 0.9920 | 0.9772 / 0.9845 | 0.7346 / 0.9835 |
| d7 / 210c | Spatial Forb / Cross-Round Forb | 0.9471 / 0.9693 | — / — | 0.9259 / 0.9400 | 0.7745 / 0.9418 |
| d7 / 230c | Spatial Supp / Cross-Round Supp | **0.5326** / 0.9909 | **0.5303** / 0.9901 | 0.9800 / 0.9808 | 0.5170 / 0.9775 |
| d7 / 230c | Spatial Forb / Cross-Round Forb | 0.9503 / 0.9624 | — / — | 0.9452 / 0.9180 | 0.7028 / 0.9239 |
| d7 / 250c | Spatial Supp / Cross-Round Supp | **0.4791** / 0.9486 | **0.4137** / 0.9441 | 0.8714 / 0.9542 | 0.4558 / 0.9573 |
| d7 / 250c | Spatial Forb / Cross-Round Forb | 0.9487 / 0.8811 | — / — | 0.9262 / 0.9333 | 0.8110 / 0.8590 |
| d5 / 170c | Spatial Supp / Cross-Round Supp | 0.9905 / 0.9942 | 0.9887 / 0.9938 | 0.9021 / 0.9781 | 0.9789 / 0.9948 |
| d5 / 170c | Spatial Forb / Cross-Round Forb | 0.9235 / 0.9296 | — / — | 0.9233 / 0.8705 | 0.9712 / 0.9516 |
| d5 / 190c | Spatial Supp / Cross-Round Supp | 0.9968 / 0.9931 | 0.9964 / 0.9923 | 0.9680 / 0.9766 | 0.9946 / 0.9933 |
| d5 / 190c | Spatial Forb / Cross-Round Forb | 0.9095 / 0.9311 | — / — | 0.9087 / 0.8969 | 0.9737 / 0.9647 |
| d5 / 210c | Spatial Supp / Cross-Round Supp | 0.9427 / 0.9919 | 0.9252 / 0.9912 | 0.9842 / 0.9728 | 0.9413 / 0.9791 |
| d5 / 210c | Spatial Forb / Cross-Round Forb | 0.9406 / 0.9418 | — / — | 0.9445 / 0.9080 | 0.9233 / 0.8957 |
| d5 / 230c | Spatial Supp / Cross-Round Supp | 0.9366 / 0.9976 | 0.9205 / 0.9970 | 0.9895 / 0.9899 | 0.9308 / 0.9714 |
| d5 / 230c | Spatial Forb / Cross-Round Forb | 0.9605 / 0.9558 | — / — | 0.9544 / 0.9095 | 0.9411 / 0.8962 |
| d5 / 250c | Spatial Supp / Cross-Round Supp | 0.9490 / 0.9957 | 0.9336 / 0.9951 | 0.9658 / 0.9792 | 0.9311 / 0.9954 |
| d5 / 250c | Spatial Forb / Cross-Round Forb | 0.9648 / 0.9673 | — / — | 0.9640 / 0.9412 | 0.9709 / 0.9561 |

*(Post-hoc outlier localization on d7 Spatial Supp [B1_ClassI]: dropping motif index 668 on stabilizers [40, 44, 46] at 190c yields r = 0.893; dropping motif index 594 on stabilizers [27, 33, 34] yields 0.974 at 210c and 0.988 at 230c; 250c reflects a multi-motif cluster on stabilizers [28, 34, 35, 38], motif indices 599–601, where dropping two motifs leaves r = 0.64.)*
