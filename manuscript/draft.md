# Calibrated finite-sample hypothesis testing for higher-order error hyperedges beyond circuit detector error models

**Oliver J. Rimington**  
11 December 2026

## Abstract

**Motivation:** Quantum error correction experiments routinely infer multi-qubit noise from stabilizer syndromes via parity-moment inversion. Because Pauli faults combine by binary exclusive-or addition rather than multiplicative Gibbs potentials, standard log-linear interaction tests misfire under lower-order rate mismatches, while sparse counts, bursts, collider bias, and fine stratification miscalibrate Wald tests.

**Results:** Building on established parity-space factorisation, we present WEFT-QEC, a calibrated finite-sample hypothesis-testing framework pairing constrained profile likelihood-ratio tests with time-block and distant-stabilizer stratification. Across synthetic stress gates and 6,180 pairwise-only local nulls, stratified profile likelihood holds calibrated false-positive control where published moment-inversion z-tests, pooled Wald tests, and fine-stratified Wald tests inflate. Across held-out Google Willow surface-code runs and Sycamore transfer runs, our test yields zero false positives (versus 197 for the published estimator on Sycamore controls), measures physical circuit-forbidden hyperedge probabilities alongside reference zeros, and exposes that cross-basis stability of circuit-supported weights fails to replicate. Finally, across 500,000 out-of-sample Willow shots using two-fold cross-validation, augmenting a parity-relearned matching decoder with WEFT-confirmed four-body and four-round temporal hyperedges reduces logical errors by 340 relative to the relearned pairwise baseline, whereas composable three-body triples show basis-asymmetric decoding effects.

**Conclusion:** Calibrated finite-sample hypothesis testing separates persistent unmodelled hardware correlations from lower-order circuit mismatches and isolates sparse higher-order hyperedges that measurably improve logical decoding.

---

## 1. Introduction

Superconducting quantum processors now operate near or below the surface-code error-correction threshold, recording millions of stabilizer detection events across cycle-count memory experiments [1–3] built on planar stabilizer architectures [4]. Inferring physical error mechanisms directly from measured syndrome streams using circuit-level detector error models [5] builds on adaptive weight estimation [6] and a rapidly growing parity-space correlation literature [7–15]. In Google's Willow experiments, recent syndrome studies have documented correlated measurement errors, persistent adjacent-detector flipping, and frequent radiation events [12], alongside two-level-system (TLS) defect timescales spanning roughly 18 µs at peak density and 23 µs on average with long tails to roughly 200 µs [1], as well as multi-round non-Pauli leakage cascades [16] that limit fault-tolerant scaling.

The algebraic foundation for extracting multi-detector hyperedge rates from binary syndromes is now well established. Because circuit-level Pauli faults combine through modulo-2 exclusive-or (XOR) addition rather than multiplicative Gibbs potentials, transforming detection probabilities into Walsh–Hadamard (Boolean Fourier) parity-moment space diagonalises the binary noise channel and isolates higher-order detector error model (DEM) hyperedge log-weights $w_S$ via Möbius inversion [8, 10–14], with physical fault probabilities given by $p_S = (1 - e^{-2w_S}) / 2$ [12, 14]. By contrast, an ordinary primal log-linear three-way interaction is strongly nonzero even when only single- and two-body Pauli faults exist, causing lower-order rate mismatches to trigger false primal discoveries (Fig. 1a). Prior art already provides exact analytical multi-point inversion, closed-form higher-order correlator formulas, and syndrome-reweighted matching graphs [8, 10–15]. We claim neither the parity-space algebraic identities nor hyperedge DEM decoding as new; rather, our contribution is calibrated finite-sample hypothesis testing over these parity-space hyperedge weights under realistic hardware confounders.

Three statistical obstacles arise when testing thousands of candidate spacetime hyperedges at realistic physical rates. First, at detection fractions of roughly 0.005 to 0.16, triple and quadruple coincidences are sparse and Poisson-skewed, causing naive moment-inversion z-tests and marginal Wald statistics to inflate or collapse unpredictably. Second, global cosmic-ray bursts [17] and temporal parameter drift inflate unstratified tests; conditioning on total syndrome weight within the tested window introduces Berkson negative collider bias [18]; quantile-based binning straddles bimodal burst valleys; and fine stratification across sparse contingency cells induces Neyman–Scott incidental-parameter inflation in delta-method Wald tests [19]. Third, circuit-level Pauli Y-errors generate expected four-detector plaquette hyperedges whose three-detector marginals overlap geometrically with unexplained cross-round correlations or multi-round leakage [16], requiring joint three- and four-body attribution.

To resolve these problems, WEFT-QEC complements parity-space hyperedge estimation [8, 10–14] with constrained Schur-complement profile likelihood-ratio tests stratified across time blocks and fixed-width distant-stabilizer activity bins (Fig. 1a–c). We evaluate the pipeline against a published moment-inversion z-test [12] and delta-method Wald baselines across synthetic stress gates, a pairwise-only local null simulation, 44 Google 105-qubit Willow surface-code runs, external zero-tuning transfers onto Google 2023 Sycamore and 72-qubit Willow repetition data, and a two-fold cross-validated logical decoding evaluation on 500,000 held-out surface-code shots using composable pair-of-edges augmentation [15, 20]. Throughout, we distinguish circuit-supported motifs, which carry nonzero weight under the undecomposed full-Pauli circuit DEM, from circuit-forbidden motifs, which carry exact weight zero under that model and therefore isolate unmodelled hardware correlations, reporting physical effect-size probabilities $\hat{p}$ with confidence intervals alongside every test statistic.

---

## 2. Results

### 2.1 Parity-space hyperedge testing, synthetic calibration, and pairwise-only local null

Rotating three- and four-detector cell probabilities into Walsh–Hadamard parity space maps any lower-order Pauli XOR circuit identically to zero pure higher-order hyperedge log-weight ($w_{123} = 0$ and $w_{1234} = 0$ to machine precision) regardless of arbitrary single- or two-body rate miscalibration (Fig. 1a). On a pure pairwise XOR model at fault rate 0.005, the primal log-linear three-way parameter sits at −9.48 and fires at family-wise error rate 1.00 under a 1.35-fold rate mismatch, whereas the parity-space constrained profile likelihood-ratio test stays calibrated (Supplementary Table S1). Comparing exact constrained profile likelihood against symmetric quadratic Wald parabolas on five distance-7 surface-code motifs shows why likelihood profiling matters in finite samples: under rare $(1, 1, 1)$ count skew across 60 strata, the constrained likelihood profile rises asymmetrically while both approximations agree near zero on distant null controls (Fig. 1b). To absorb global drift and wide bursts without collider bias, WEFT-QEC partitions each shot into 4 time blocks by 15 fixed-width activity bins computed solely from distant stabilizers at Euclidean coordinate separation $\ge 4$ (Fig. 1c), leaving a local exclusion halo where strictly confined bursts cannot be quarantined.

Across seven synthetic stress-test gates plus a ternary three-state leakage gate, stratified profile likelihood maintained family-wise error rates within 0.00 to 0.06 where competing baselines broke down (Fig. 1d–f; Supplementary Table S1). Under drift plus 0.3% global bursts, unstratified, in-window collider (99.03% negative bias), and quantile-disjoint arms collapsed at 0.98 to 1.00 family-wise error, whereas fixed-width distant stratification held 0.02 to 0.06 (Fig. 1d,e). Benchmark comparison against the published Beta(1, 1) moment-inversion z-test of Arms et al. [12] exposed complementary failure modes across the synthetic stress suite: that z-test inflated to family-wise error 1.00 under both lower-order rate miscalibration (mean statistic 2.044, 16.6% above 3.8415) and drift with bursts (mean 15.304, 95.1% exceedance), while collapsing over-conservatively on rare-count sparse nulls (mean 0.117, 0.0% exceedance) with lower planted-signal power than profile likelihood (0.91 versus 1.00; Supplementary Table S1). Fine-stratified delta-method Wald inflated to 0.50 under 2% bursts and 0.35 on 14-nuisance four-body nulls while stratified profile likelihood held 0.00 and 0.05 (Fig. 1e), achieving 1.00 one-sample and 0.90 two-sample rare-signal power, rejecting 100% of patch-burst decoys via the four-detector witness barrier, and raising three-state leakage-cascade power from 0.52 and 0.10 under binarisation to 1.00 via ternary iterative proportional fitting (Fig. 1f; Supplementary Table S1).

Because real distant controls also lack local pairwise couplings, we additionally evaluated calibration under a stricter local null: 6,180 motif tests simulated from a purely pairwise DEM fitted to a development Willow run (1,236 triples per run across five 50,000-shot replicates, preserving full local spatial and temporal pairwise geometry; Fig. 1g; Supplementary Table S2). On this pairwise-only local null, both stratified profile likelihood (0/6,180 Bonferroni hits, mean statistic 1.0197, 6.15% above 3.8415, maximum 16.667) and unstratified profile likelihood (0/6,180 hits, mean 1.0047) held exact family-wise control. By contrast, pooled delta-method Wald leaked 8/6,180 Bonferroni false positives (maximum 37.91), the Arms et al. z-test leaked 12/6,180 false positives (mean 1.2489, maximum 49.349), and fine-stratified delta-method Wald leaked 38/6,180 false positives (mean 1.4086, maximum 61.242; Supplementary Table S2). On planted hardware triples, point estimates $\hat{p}$ from constrained profile likelihood, Arms et al., and Takou and Brown [11] agreed to four to five decimal places (max difference 1.34 × 10⁻⁵; Supplementary Table S1), demonstrating that statistical separation lies in calibration rather than point estimation.

### 2.2 Surface-code landscape, burst-free calibration, and burst-fraction sweep

We next examined 44 surface-code memory runs from Google's 105-qubit Willow processor spanning distance-7 (48 stabilizers: 36 weight-4 interior and 12 weight-2 boundary checks) and distance-5 (24 stabilizers: 16 weight-4 interior and 8 weight-2 boundary checks) patches across X and Z bases and depths from 50 to 250 cycles (Fig. 2a,b). Across all 44 acquisitions, per-run detection fractions spanned 0.0680 to 0.0830 and per-stabilizer rates ranged from 0.0350 to 0.1251, with persistent hotspots visible on the spatial lattice (Fig. 2a,b). Shot-level activity distributions were uniformly unimodal across all 44 runs, with zero shots exceeding twice the run median and negligible quartile drift (1.0031 to 1.0394; Fig. 2c; Supplementary Table S3). Injecting decaying cosmic-ray bursts onto a real 50-cycle distance-7 acquisition populated high-activity distant-witness strata cleanly separated from normal shots (Fig. 2c,d).

To pinpoint where burst immunity begins to separate estimators relative to hardware burst rates, we swept injected burst fractions downward from 2.00% to 0.00% across 600 distant controls per level (200 at 0.00%) on the development distance-7 X 50-cycle run (Fig. 2e; Supplementary Table S4). In real Willow data, zero shots exceeded twice the run median and only 0.040% of unperturbed windows exceeded 0.20 (and at most 0.006% on 72-qubit repetition data). Below 0.20% injected bursts, pooled delta-method Wald and unstratified profile likelihood stayed calibrated (0/600 hits), whereas fine-stratified Wald stayed inflated throughout (mean 1.62 to 1.65) and the Arms et al. z-test stayed elevated from 0.00% onward (mean 1.59 at 0.00%, hitting 6/600 Bonferroni false positives at 0.50%, 144/600 at 1.00%, and 483/600 at 2.00%; Supplementary Table S4). Pooled Wald inflated sharply by 0.50% bursts (25.0% body exceedance) and collapsed at 1.00% (23/600 hits) and 2.00% (277/600 hits), matching the 5% stress collapse (198/200 hits), while stratified profile likelihood held 0/600 Bonferroni hits across every burst fraction (Fig. 2e; Supplementary Table S4). Because all 44 real Willow runs are burst-free at the shot level, live burst protection rests strictly on this injection sweep rather than unperturbed hardware acquisitions.

Across the 20 frozen held-out test runs (170–250 cycles; 2,000 distant controls per patch), stratified profile likelihood held calibrated control on both patches, matching pooled delta-method Wald while eliminating fine-stratified Wald inflation (Fig. 2f,g; Table 1; Supplementary Table S3). Stratified profile likelihood yielded 0/2,000 Bonferroni hits on distance-7 (mean statistic 0.9662, 4.25% above 3.8415) and 0/2,000 on distance-5 (mean 0.9715, exact body exceedance 86/2,000 = 4.30%), while fine-stratified Wald inflated across every run (mean 1.3890 and 3/2,000 hits on distance-7; mean 1.1917 and 2/2,000 hits on distance-5; Fig. 2f,g). On development distance-7 controls (600 tests), Arms et al. similarly yielded 1/600 Bonferroni hits (mean 1.8085, 14.67% body exceedance versus 0/600 and 4.50% for stratified LRT; Supplementary Table S1). Pooled Wald matched stratified profile likelihood on the burst-free held-out runs (mean 0.9677 and 0.9697, 0/2,000 hits each), confirming burst-free calibration and removal of fine-stratification inflation rather than superiority over pooled Wald on clean runs. Across 1,000 held-out distance-7 four-body distant controls, mean statistics satisfied the frozen inflation bound of $\le 1.60$ at mean 51.0 windows (mean 1.1223, 0/1,000 hits $\ge 20$, 1/1,000 Bonferroni hit at 14.404; Fig. 2h; Table 1).

### 2.3 Four-to-three-body attribution separates Y-error plaquettes from circuit-forbidden motifs

Mid-cycle Hadamard layers between controlled-Z gates generate 25 same-round (X, X, Z, Z) four-detector Y-error plaquettes around interior data qubits and 25 circuit-supported mixed cross-round diamonds, alongside 75 circuit-forbidden mixed quads and 50 forward cross-round quads (Fig. 3a). Ten of the top 15 cross-round circuit-forbidden triples sit on 7 interior data qubits enclosed by 9 unique four-detector quads, allowing exact attribution of whether cross-round three-body excesses are shadows of four-body hardware faults.

At the primary 170-cycle evaluation depth, the exact ratio $R_{4/3} = w_{1234} / w_{123}^{\mathrm{eff}}$ cleanly separated the 25 same-round plaquettes from the 9 enclosing circuit-forbidden quads across those 7 data qubits (Fig. 3b; Table 1). Measured directly in physical fault probability alongside the reference DEM, same-round plaquettes averaged $\hat{p} = 0.00527$ in X and 0.00505 in Z (nearly three times the simulated circuit reference of 0.00187), whereas enclosing circuit-forbidden quads averaged $\hat{p} = 0.000225$ in X and 0.000190 in Z against exact zero in the reference DEM (Fig. 3d; Supplementary Table S5). Shot-cluster bootstrap intervals ($B = 200$) yielded $R_{4/3} = 0.7628$ versus 0.2504 in X (difference +0.5124) and 0.7629 versus 0.2165 in Z (difference +0.5464), closely replicating 50- and 90-cycle runs (Fig. 3b,c; Supplementary Table S5). First-order conditional-independence algebra shows $R_{4/3} = q + O(\epsilon)$ (Fig. 3d), establishing that roughly 75% to 78% of the circuit-forbidden three-body excess is not explained by the tested four-detector term without attributing the residual to a single microscopic mechanism. Across all 10 held-out distance-7 runs, the full 275-quad scan reproduced the mid-cycle Hadamard split cleanly: circuit-supported same-round plaquettes and cross-round diamonds cleared $G^2 \ge 20$ on 25/25 quads in every run, compared with 49–58/75 (mixed) and 12–18/25 (forward) circuit-forbidden quads against 0/1,000 distant controls at $G^2 \ge 20$ (Fig. 3e,f; Supplementary Table S6).

### Table 1 | Held-out calibration (170–250 cycles), baseline contrast, four-body inflation bound, and four-to-three-body separation.

| **Target & Patch** | **Scope & Estimator** | **Held-Out Result (170–250 cycles)** | **Interpretation & Key Scope Boundary** |
|---|---|---|---|
| Three-body calibration (distance-7) | 200 distant controls × 10 runs (2,000 tests; threshold = 16.850) — Stratified profile LRT | Mean *G*² = 0.9662 (run max 1.0421); 0/2,000 Bonf hits; body 85/2,000 (4.25% > 3.8415) | All 10/10 runs burst-free; calibrated null control |
| Baseline contrast (distance-7) | Same 2,000 tests — Pooled / Fine-stratified delta-method Wald | Pooled: 0.9677, 0/2,000 (4.45%). Fine-stratified: 1.3890, 3/2,000 (8.70%, max 24.567) | Pooled Wald calibrated on clean runs; fine-stratified Wald inflated |
| Three-body calibration (distance-5) | 200 distant controls × 10 runs (2,000 tests; threshold = 15.579) — Stratified profile LRT | Mean *G*² = 0.9715 (run max 1.0970); 0/2,000 Bonf hits; body 86/2,000 (4.30% > 3.8415) | All 10/10 runs burst-free; calibrated null control |
| Baseline contrast (distance-5) | Same 2,000 tests — Pooled / Fine-stratified delta-method Wald | Pooled: 0.9697, 0/2,000 (4.65%). Fine-stratified: 1.1917, 2/2,000 (7.30%, max 20.390) | Confirms fine-stratified Wald inflation and clean-run pooled parity |
| Four-body bound (distance-7) | 100 distant quads × 10 runs (1,000 tests; threshold = 14.010) — Stratified profile LRT | Mean *G*² = 1.1223 (≤ 1.60 bound at mean 51.0 windows); 1/1,000 Bonf at 14.404 (0/1,000 ≥ 20) | Tightened inflation bound (not nominal χ²₁ calibration) |
| Ratio *R*₄/₃ (X basis, 170 cycles) | Primary 170-cycle round: 25 plaquettes vs 9 enclosing quads (7 data qubits; *B* = 200) | 0.7628 [0.7612, 0.7645] vs 0.2504 [0.2273, 0.2703]; diff +0.5124 [+0.4918, +0.5348]; *p̂* = 0.00527 vs 0.000225 | ~75% of three-body excess unexplained by four-detector term |
| Ratio *R*₄/₃ (Z basis, 170 cycles) | Primary 170-cycle round: 25 plaquettes vs 9 enclosing quads (7 data qubits; *B* = 200) | 0.7629 [0.7611, 0.7647] vs 0.2165 [0.1952, 0.2383]; diff +0.5464 [+0.5237, +0.5671]; *p̂* = 0.00505 vs 0.000190 | Replicates 50- and 90-cycle separation across bases |

### 2.4 Persistent circuit-forbidden triples, temporal hotspots, bootstrap variance inflation, and cross-basis instability

Every one of the top-10 circuit-forbidden spatial triples selected at 50 cycles remained strictly absent under full undecomposed Pauli Stim DEM verification (0 newly supported motifs out of 1,236; top-10 reference probability 0.0; Methods 4.2) and replicated with identical sign above 16.850 in all 18 held-out distance-7 runs (180/180 cells; minimum statistic 281.5; Fig. 4a,b; Table 2). Expressed as physical fault probabilities against zero circuit support, their median excess amplitudes spanned $\hat{p} = 0.000729$ to 0.001690 across the 10 held-out test runs with narrow 95% confidence intervals (Supplementary Table S7). Evaluating within-shot window correlation via 200-replicate shot-block bootstrapping on development distance-7 runs showed variance inflation factors near unity on distant controls and temporal motifs (median 1.05 to 1.07), modest median inflation on the top-10 triples (1.45 at 50 cycles, 1.27 at 70 cycles) with transient per-run outliers that flipped between runs (for example, motif 785 dropped from 12.81 at 50 cycles to 1.10 at 70 cycles while motif 908 rose to 6.61), and 10/10 top-10 triples remaining Bonferroni-significant after variance-inflation adjustment (Fig. 4g; Supplementary Table S7). Circuit-supported triples were inflated more (median 2.28 and 2.11, maximum 25.4), so their raw statistics overstate the evidence.

Across single-stabilizer three-round temporal scans (threshold $\chi^2_{0.05/48} = 10.752$), confirmed hotspots persisted at weight-2 boundary stabilizer 0 (10/10 runs, median $\hat{p} = 0.000375$, range 0.000267 to 0.000684, four-round 10/10) and weight-4 interior stabilizer 26 (9/10 runs, median $\hat{p} = 0.000219$, missing only at Z 170 cycles at 9.95 < 10.752, four-round 6/10; Fig. 4c; Table 2; Supplementary Table S7). Interior stabilizer 13 (6/10, median $\hat{p} = 0.000313$) and boundary stabilizer 14 (8/10, median $\hat{p} = 0.000094$) showed intermittent bursts and are logged descriptively; comparing circuit-supported triples against the reinforcement-learning prior showed 10/10 same-sign agreement in X runs but 4/10 in every Z run as no-claim descriptive context (Supplementary Table S7).

In sharp contrast, cross-basis (X versus Z) Pearson stability of circuit-supported spatial weights failed to replicate at the 0.90 criterion (Fig. 4d; Table 2; Supplementary Table S8). Distance-7 circuit-supported weights fell below 0.90 in 3/4 held-out validation rounds (0.7007 at 90 cycles, 0.6904 at 130 cycles, 0.4723 at 150 cycles; leading to permanent withdrawal of the stability claim before testing) and failed again descriptively in 4/5 held-out final rounds: 0.7634 (190 cycles), 0.7308 (210 cycles), 0.5326 (230 cycles), and 0.4791 (250 cycles), with only 170 cycles passing (0.9584; Fig. 4d). Naive three-point connected cumulants failed identically (0.4558 to 0.7346), while Spearman rank correlation stayed high (0.8681 to 0.9800). Post-hoc inspection localised each linear drop to isolated acquisition-specific outliers—motifs on stabilizers (40, 44, 46) at 190 cycles, (27, 33, 34) at 210 and 230 cycles, and cluster (28, 34, 35, 38) at 250 cycles (Fig. 4e; Supplementary Table S8)—whereas distance-5 agreement stayed above 0.90 throughout and WEFT-QEC preserved 0.93 to 0.95 correlation on circuit-forbidden triples where naive cumulants fell to 0.70–0.81 (Fig. 4f).

### Table 2 | Held-out replication of circuit-forbidden triples and temporal hotspots, alongside cross-basis spatial instability.

| **Target & Feature** | **Evaluation Criterion** | **Validation Runs (90–150 cycles)** | **Final Test Runs (170–250 cycles)** | **Outcome & Scope** |
|---|---|---|---|---|
| Top-10 circuit-forbidden triples | ≥ 8/10 same-sign & ≥ 5/10 Bonf sig per run | 8/8 runs: 10/10 same-sign & sig | 10/10 runs: 10/10 same-sign & sig (min *G*² = 281.5; *p̂* = 0.00073–0.00169 vs 0 DEM) | Confirmed across 18/18 held-out runs |
| Hotspot stabilizer 0 (weight-2 boundary) | Three-round *G*² > 10.752 in ≥ 75% of runs | 8/8 (100%; four-round 8/8) | 10/10 (100%; *p̂* med 0.000375 [0.000319, 0.000432]; four-round 10/10) | Confirmed persistent hotspot |
| Hotspot stabilizer 26 (weight-4 interior) | Three-round *G*² > 10.752 in ≥ 75% of runs | 6/8 (75%) | 9/10 (90%; Z 170c = 9.95; *p̂* med 0.000219 [0.000150, 0.000287]; four-round 6/10) | Confirmed persistent hotspot |
| Stabilizers 13 (interior) & 14 (boundary) | Descriptive only | Logged descriptively | Stab 13: 6/10 (*p̂* = 0.000313). Stab 14: 8/10 (*p̂* = 0.000094) | Descriptive only |
| Cross-basis stability (distance-7 supported spatial) | Cross-basis Pearson *r* ≥ 0.90 | Failed 3/4 rounds (0.7007, ≥0.90, 0.6904, 0.4723) | Failed 4/5 rounds (0.9584, 0.7634, 0.7308, 0.5326, 0.4791) | Failed to replicate; outlier localisations post hoc |

### 2.5 Zero-tuning external transfer across Sycamore and Willow 72-qubit processors

Applying the unchanged configuration without retuning to two external datasets—10 distance-5 surface-code runs from Google's 2023 Sycamore processor (17–25 cycles, 24 stabilizers) and 4 1,000-cycle distance-29 repetition runs from Google's 72-qubit Willow processor (28 stabilizers, 24.9 million four-round windows per run)—tested calibration across a ~3.3-fold detection-rate span and one-dimensional folded geometry (Fig. 5a–c; Table 3; Supplementary Table S9). Stratified profile likelihood yielded zero Bonferroni false positives across all 2,800 full-scan distant controls (mean 1.0338 and 5.10% exceedance on Sycamore; mean 1.0614 and 5.50% on 72-qubit Willow), resisting $1 + N\delta^2$ bias growth at 24.9 million windows per run (Fig. 5d,e). By contrast, fine-stratified Wald stayed inflated across both cohorts, and the Arms et al. z-test inflated severely on Sycamore (197/2,000 Bonferroni hits, mean 5.8007, 39.90% body exceedance, maximum 73.588) while leaking 2/800 full-scan hits on 72-qubit Willow (mean 1.7294; Table 3). Isolating a single independent bulk window at cycle 500 on 72-qubit Willow removed within-shot correlation: fine-stratified Wald collapsed (mean 0.7416, 1.75% body), pooled Wald (2/800 hits, maximum 22.559) and Arms et al. (9/800 hits, maximum 43.582) leaked extreme-tail false positives, whereas stratified profile likelihood held 0/800 hits while exposing mild sparse-stratum body inflation (mean 1.1179, 7.62% body; Fig. 5e; Table 3).

Local signals separated physical scales sharply across cohorts (Fig. 5f,g; Table 3; Supplementary Table S9). Single-stabilizer three-round persistence was 100% positive across both cohorts yet dropped ~10-fold in median physical probability from Sycamore ($\hat{p} = 0.00388$, interquartile range 0.00263 to 0.00566, 22–24/24 significant) to 72-qubit Willow ($\hat{p} = 0.000360$, interquartile range 0.000304 to 0.000579, 28/28 resolved at $G^2 = 594.8$ to 33,043.5 across 24.9 million windows; Table 3), alongside +31% Sycamore circuit-supported spatial excess ($\hat{p} = 0.01662$ versus 0.01273 reference) and >3,000-fold dynamic range on 72-qubit Willow local chains against zero pairwise-model support. Because both cohorts differ simultaneously in processor generation, code family, check weight, schedule, and reference DEM, the persistence difference reflects joint cohort differences rather than hardware generation alone, and local chain signals on the 2D-folded repetition chain remain consistent with multiple mechanisms including adjacent-detector flipping and radiation events reported in [12] or leakage [16]. Both external cohorts remained shot-level burst-sparse (at most 0.006% windows > 0.20 on 72-qubit Willow), so unstratified and pooled likelihood ratios matched stratified calibration on these clean acquisitions (Table 3).

### Table 3 | Zero-tuning external transfer across Sycamore 2023 (distance-5 surface code) and Willow 72-qubit (distance-29 repetition code).

| **Cohort & Slice** | **Stratified Profile LRT** | **Published & Wald Baselines (Arms / Pooled / Fine-Strat)** | **Physical Effect Size & Calibration Takeaway** |
|---|---|---|---|
| Sycamore distance-5 (2,000 controls; threshold 15.5793) | Mean *G*² = 1.0338 (5.10% body); 0/2,000 Bonf hits (max 15.170) | Arms: 5.8007 (197 hits, 39.90%); Pooled: 1.0400 (0 hits); Fine-strat: 1.1675 (0 hits, 7.00%) | Calibrated at ~3.3× 72-qubit rate; three-round *p̂* med 0.00388 (IQR 0.00263–0.00566); spatial *p̂* = 0.01662 vs 0.01273 DEM |
| Willow 72-qubit all windows (800 controls; threshold 15.9604) | Mean *G*² = 1.0614 (5.50% body); 0/800 Bonf hits (max 11.383) | Arms: 1.7294 (2 hits, 12.38%); Unstrat: 1.0599 (0 hits); Pooled: 1.0590 (0 hits); Fine-strat: 1.1304 (0 hits) | Unbiased at 24.9M windows/run; transient spikes ≤ 0.006%; three-round *p̂* med 0.000360 (28/28 sig, *G*² up to 33,043.5); chains up to 35,810.3 |
| Willow 72-qubit single window (cycle 500; 800 controls) | Mean *G*² = 1.1179 (7.62% body); 0/800 Bonf hits (max 11.780) | Arms: 1.7603 (9 hits, max 43.582); Pooled: 2 hits (max 22.559); Fine-strat: 0.7416 (1.75%) | Avoids tail hits in independent sparse shots while revealing mild sparse-stratum body inflation |

### 2.6 Out-of-sample logical decoding validation

Finally, to test whether statistically isolated circuit-forbidden hyperedges improve logical error suppression, we performed an out-of-sample decoding validation across all 10 held-out distance-7 Willow runs (170–250 cycles, 500,000 shots) using strict two-fold shot cross-validation inside a correlated minimum-weight matching decoder [20] with zero access to held-out logical flips during hyperedge discovery or parameter fitting (Fig. 6; Table 4; Supplementary Table S10). Each candidate circuit-forbidden motif was retained only when decomposable into two existing base matching edges with invariant logical-observable flip parity [15] (yielding 140 Order-3 and 98 Order-4 plus four-round temporal candidates per run; Methods 4.6).

Re-learning just the existing lower-order circuit mechanisms via translation-invariant parity inversion (parity-relearned SI1000, zero added hyperedges) reduced overall logical error rate (LER) from 0.307728 under the reference circuit DEM (SI1000, 153,864 errors) and 0.298296 under Google's reinforcement-learning DEM (RL, 149,148 errors) down to 0.294582 (147,291 errors; −6,573 errors versus SI1000, $p = 1.64 \times 10^{-85}$, and −1,857 versus RL, $p = 2.00 \times 10^{-9}$; Fig. 6a,b; Table 4). Crucially, augmenting that relearned baseline with only the sparse WEFT-confirmed circuit-forbidden four-body and four-round temporal hyperedges (mean 36.0 templates and 7,512 DEM instructions per fold) achieved the lowest logical error rate across all nine tested arms: 0.293902 overall (146,951 errors; −340 net errors versus the relearned pairwise baseline, McNemar $p = 1.85 \times 10^{-4}$; −2,197 versus RL, $p = 1.43 \times 10^{-12}$; and −6,913 versus SI1000, $p = 4.79 \times 10^{-94}$; Fig. 6a–d; Table 4). This improvement was consistent across 9 of 10 individual runs and statistically significant in both X (−173 errors, $p = 0.0120$) and Z (−167 errors, $p = 0.00522$) bases; adding the identical 36 WEFT templates directly onto Google's reinforcement-learning DEM likewise lowered errors across 9 of 10 runs (−267 net errors overall, $p = 0.00200$; Table 4).

In sharp contrast, adding composable three-body circuit-forbidden triples alongside the four-body set (97.7 to 147.9 total templates) produced basis-asymmetric decoding effects across every estimator tested (Fig. 6b,c; Table 4; Supplementary Table S10). On X-basis runs, adding three-body triples gave further gains (−373 errors for WEFT, −410 for Arms et al., and −378 for loose uncalibrated selection versus the relearned pairwise baseline), with negligible difference between selection thresholds. On Z-basis runs, however, adding three-body triples degraded matching accuracy on all 5 acquisitions across all four Order-3 arms (+250 errors for WEFT, +275 for Arms et al., +266 for loose selection, and +533 when added to the reinforcement-learning prior; $p = 0.023$ to $1.67 \times 10^{-6}$). As a result, overall bundled Order-3-plus-Order-4 arms remained statistically indistinguishable from the relearned pairwise baseline ($p > 0.43$) and worse than selective Order-4-plus-temporal augmentation alone, showing that careful hypothesis-level isolation of multi-round temporal and four-body hyperedges avoids noisy three-body pair decompositions that harm Z-basis matching. Google's archived predictions, released with the data, reach a lower logical error rate than every arm tested here (0.2889 overall against 0.2939; 0.3053 in X and 0.2725 in Z; Fig. 6a,b), and our decoder agrees with them on only 77–84% of shots when given the same reinforcement-learning DEM. These results therefore compare error models within one matching implementation; none improves on the archived decoding.

### Table 4 | Two-fold cross-validated out-of-sample logical decoding across 10 held-out distance-7 Willow runs (500,000 shots total).

| **Decoder Arm** | **Mean Added Templates (Edges)** | **Pooled LER (Errors / 500k)** | **Net Δ Errors vs Relearned SI1000 (*p*)** | **X Basis LER & Δ vs Relearned ($\epsilon_L$)** | **Z Basis LER & Δ vs Relearned ($\epsilon_L$)** |
|---|---|---|---|---|---|
| Reference SI1000 DEM | 0.0 (0) | 0.307728 (153,864) | +6,573 (1.64 × 10⁻⁸⁵) | 0.316860, +2,028 (0.001360) | 0.298596, +4,545 (0.001574) |
| Reference RL DEM | 0.0 (0) | 0.298296 (149,148) | +1,857 (2.00 × 10⁻⁹) | 0.307688, −265 (0.001275) | 0.288904, +2,122 (0.001317) |
| Parity-relearned SI1000 | 0.0 (0) | 0.294582 (147,291) | Baseline (—) | 0.308748, Baseline (0.001324) | 0.280416, Baseline (0.001532) |
| RL + WEFT O4/A4 | 36.0 (7,512) | 0.297762 (148,881) | +1,590 (2.88 × 10⁻⁷) | 0.307368, −345 (0.001277) | 0.288156, +1,935 (0.001296) |
| RL + WEFT O3/O4/A4 | 97.7 (23,176) | 0.299064 (149,532) | +2,241 (1.16 × 10⁻¹²) | 0.307092, −414 (0.001275) | 0.291036, +2,655 (0.001321) |
| Relearned + WEFT O4/A4 | 36.0 (7,512) | 0.293902 (146,951) | −340 (1.85 × 10⁻⁴) | 0.308056, −173 (0.001363) | 0.279748, −167 (0.001525) |
| Relearned + WEFT O3/O4/A4 | 97.7 (23,176) | 0.294336 (147,168) | −123 (0.466) | 0.307256, −373 (0.001326) | 0.281416, +250 (0.001536) |
| Relearned + Arms O3/O4/A4 | 128.6 (30,378) | 0.294312 (147,156) | −135 (0.435) | 0.307108, −410 (0.001322) | 0.281516, +275 (0.001543) |
| Relearned + Loose O3/O4/A4 | 147.9 (35,043) | 0.294358 (147,179) | −112 (0.521) | 0.307236, −378 (0.001322) | 0.281480, +266 (0.001557) |

*(McNemar comparisons against RL alone: RL + WEFT O4/A4, −267 errors, $p = 2.00 \times 10^{-3}$; RL + WEFT O3/O4/A4, +384 errors, $p = 0.0145$. Per-run decoding breakdowns appear in Supplementary Table S10.)*

---

## 3. Discussion

WEFT-QEC positions calibrated finite-sample statistical testing alongside established parity-space channel inversion [8, 10–14] and hyperedge-augmented decoding [15]. Parity-moment Möbius inversion already eliminates lower-order XOR confounding analytically; our contribution demonstrates that constrained profile likelihood-ratio inference paired with collider-free distant-witness stratification preserves nominal Type I error across sparse counts, pairwise-correlated local nulls (0/6,180 hits where moment-inversion z-tests fire 12/6,180 and fine-stratified Wald fires 38/6,180), 24.9-million-window scaling, and external transfers where Arms et al. inflates to 197/2,000 false positives on Sycamore controls (Fig. 5).

Our empirical findings on Google's hardware carry clear operational takeaways. Persistent circuit-forbidden three-body triples ($\hat{p} = 0.00073$ to 0.00169 against zero circuit DEM support) and fixed single-stabilizer temporal hotspots (boundary stabilizer 0 and interior stabilizer 26) replicate reliably across acquisitions, while $R_{4/3}$ attribution separates same-round Y-error plaquettes from unexplained cross-round triples (Figs 3–4). Conversely, cross-basis Pearson correlation of circuit-supported weights fails below 0.90 in 3/4 validation rounds and 4/5 final test rounds due to isolated per-acquisition excursions, cautioning against assuming linear run-to-run amplitude stability when benchmarking hardware noise.

Out-of-sample logical decoding across 500,000 held-out surface-code shots clarifies the practical value of hypothesis-tested hyperedges (Fig. 6; Table 4). Re-learning lower-order circuit weights via time-pooled parity inversion captures the largest gain (−6,573 errors versus the reference circuit DEM, −1,857 versus the reinforcement-learning DEM). Above that improved pairwise baseline, adding only the 36 WEFT-confirmed circuit-forbidden four-body and four-round temporal hyperedges consistently reduces logical errors in both bases (−340 errors overall, $p = 1.85 \times 10^{-4}$; and −267 errors atop the RL prior, $p = 2.00 \times 10^{-3}$), whereas naively inserting composable three-body triples helps X decoding yet systematically harms Z decoding across all threshold rules. Relative to heuristic search-and-filter decoding pipelines reporting up to 14% logical error reductions using broader correlation classes and alternative decoders [15], our selective hyperedge gains within correlated matching are modest and directly reflect conservative composable two-edge decompositions.

Several strict boundaries govern generality. First, primary validation and decoding results derive from one Willow device and two patches (chiefly distance-7), supplemented descriptively by external transfer onto Sycamore distance-5 and 72-qubit Willow repetition data; 72-qubit surface-code datasets remain untested, and Sycamore-versus-Willow cohort contrasts confound hardware generation with code family, check weight, schedule, and reference DEM. Second, all 58 real acquisitions analysed were shot-level burst-sparse (at most 0.006% transient windows exceeding 0.20 on 72-qubit data versus 0.5% to 2.0% thresholds in our burst sweep), so live cosmic-ray burst protection rests strictly on controlled injection benchmarks rather than unperturbed hardware runs. Third, distant stratification at coordinate separation $\ge 4$ cannot quarantine strictly local cascades inside the exclusion halo, and public binarised readouts restrict our ternary three-state leakage extension to simulation. Finally, WEFT-QEC provides empirical finite-sample hypothesis tests and does not assert theorem-level equivalence with general Pauli-channel identifiability bounds [8].

---

## 4. Methods

### 4.1 Datasets, disjoint splits, and experimental scope

We analysed Google Quantum AI's public 105-qubit Willow surface-code dataset (Zenodo 10.5281/zenodo.13273331) [1], selecting distance-7 (49 data qubits; 48 stabilizers comprising 36 weight-4 interior and 12 weight-2 boundary checks) and distance-5 (25 data qubits; 24 stabilizers comprising 16 weight-4 interior and 8 weight-2 boundary checks) patches across X and Z memory bases. Each acquisition provides 50,000 experimental shots unpacked LSB-first alongside ideal Stim circuits [5] and matched simulated (SI1000) and reinforcement-learning (RL) detector error models. Disjoint acquisitions define three evaluation tiers: a development set (50 and 70 cycles; 8 runs), a frozen held-out validation set (90, 110, 130, and 150 cycles; 16 runs), and a frozen held-out test set (170, 190, 210, 230, and 250 cycles; 20 runs). Non-overlapping four-cycle bulk windows yield 11 and 16 windows on development runs, 21 to 36 (mean 28.5) on validation runs, and 41 to 61 (mean 51.0) on test runs. The primary four-to-three-body evaluation was anchored to 170 cycles; cross-basis spatial stability was withdrawn as a replication claim after failing 3/4 validation rounds and analysed descriptively thereafter; and four-body distant controls were bounded at mean statistic $\le 1.60$ at mean 51.0 windows.

For external transfer (Fig. 5; Supplementary Table S9), an unchanged zero-tuning configuration evaluated 10 distance-5 surface-code runs from Google's 2023 Sycamore processor (Zenodo 10.5281/zenodo.6804040; 17–25 cycles, 50,000 shots, 24 stabilizers, 632 motifs per run) [2] and 4 distance-29 repetition runs from Google's 72-qubit Willow processor (1,000 cycles, 100,000 shots, 28 stabilizers, 249 windows per shot, 773 motifs per run) [1], plus an isolated single-window cycle-500 slice removing within-shot correlation. External 72-qubit surface-code datasets remain excluded and untested, and logical-observable records remained unopened until the separate two-fold cross-validated decoding validation executed after syndrome-tomography analysis on the 10 distance-7 test runs.

### 4.2 Reference detector error models and undecomposed full-Pauli support verification

Circuit-supported versus circuit-forbidden motif partitioning rests on whether a detector subset appears as a mechanism in the reference circuit DEM. To confirm that motif forbiddenness was not an artefact of graphlike edge decomposition, we rebuilt reference error models directly from the ideal Stim circuits without error decomposition using full 15-term two-qubit depolarising Pauli noise prior to any matching decomposition. On distance-7 50-cycle circuits in both X and Z bases, the undecomposed full-Pauli DEM contained 832 Order-1, 11,684 (X) / 11,682 (Z) Order-2, 8,108 Order-3, and 23,033 Order-4 mechanisms (maximum detector weight 4). Recounting all 1,236 Order-3 motifs confirmed exact 240/1,236 support (120 spatial and 120 cross-round), zero newly supported motifs across all six motif families, exact zero reference weight across all top-10 forbidden triples, and 10/10 covered interior cross-round triples remaining strictly circuit-forbidden.

### 4.3 Parity-space hyperedge weights, physical probabilities, and four-to-three-body ratio algebra

Let $D \in \{0, 1\}^k$ denote the binary detection vector on $k \in \{3, 4\}$ detectors with joint probability vector $p$ of length $2^k$. Under a binary XOR detector error model $D = \bigoplus_e X_e \mathbf{1}_{S_e} \pmod{2}$ with independent Bernoulli faults $X_e \sim \mathrm{Bernoulli}(p_e)$, the Walsh–Hadamard parity vector $C = H_{2^k} p$, with entries $(H_{2^k})_{b,a} = (-1)^{\mathrm{pop}(b \,\&\, a)}$, factorises over odd overlaps [8, 10–14]:

$$C_a = \mathbb{E}\!\left[\prod_{r : a_r = 1} (-1)^{D_r}\right] = \prod_{S : |S \cap a| \text{ odd}} (1 - 2 p_S) = \exp\!\left(-2 \sum_{S : |S \cap a| \text{ odd}} w_S\right),$$

where $w_S = -\frac{1}{2}\log(1 - 2 p_S) \ge 0$ denotes the DEM hyperedge log-weight of mechanism $S$, inverting directly to the physical fault probability $p_S = \frac{1}{2}(1 - e^{-2w_S})$ [12, 14]. Möbius inversion in dual parity space isolates the pure highest-order interaction parameter:

$$-8\,w_{123} = \log\frac{C_1 C_2 C_3 C_{123}}{C_{12} C_{13} C_{23}}, \qquad -16\,w_{1234} = \log\frac{C_1 C_2 C_3 C_4 C_{123} C_{124} C_{134} C_{234}}{C_{12} C_{13} C_{14} C_{23} C_{24} C_{34} C_{1234}}.$$

For a three-detector subset $\{1, 2, 3\}$ enclosed inside a four-detector quad $\{1, 2, 3, 4\}$ where detector 4 fires conditionally independently with probability $q$ given the fault, $w_{123}^{\mathrm{eff}} = w_{123}^{\mathrm{pure}} + w_{1234}$ and $w_{1234} = \epsilon q^4 + O(\epsilon^2)$, yielding the first-order algebraic identity $R_{4/3} = w_{1234} / w_{123}^{\mathrm{eff}} = q + O(\epsilon)$ when $w_{123}^{\mathrm{pure}} \approx 0$.

### 4.4 Constrained profile likelihood-ratio tests, field baselines, and local-null validation

Across strata $s = 1, \dots, S$, let $u$ collect the 6 (Order 3) or 14 (Order 4) lower-order XOR nuisance weights and $w_0$ denote the common higher-order target weight (with reference offset $w_{\mathrm{ref},s} = 0$ for hardware-only tests or $w_{\mathrm{ref}} = w_{\mathrm{DEM}}$ for model-contrast tests). Inverting $p = 2^{-k} H_{2^k} C(u_s, w_0 + w_{\mathrm{ref},s})$, we maximise the constrained profile log-likelihood $\ell(w_0) = \max_u \sum_{s,b} n_{s,b} \log p_b(u_s, w_0 + w_{\mathrm{ref},s})$ via an analytical Schur-complement Newton solver with active-stratum symmetric boundary regularisation ($\epsilon = 10^{-4}$), relative-ULP line search, and independent-marginal fallback. By Wilks' theorem [21], $G^2 = 2[\ell(\hat w) - \ell(0)]$ follows $\chi^2_1$ asymptotically under the null, alongside two-sample contrast statistics comparing hardware against simulated shots. Physical effect-size confidence intervals apply the delta method to the mapped probability $\hat{p} = (1 - e^{-2\hat{w}})/2$ using profile-based standard errors.

We benchmarked against primal log-linear tests, marginal Gaussian Wald tests, connected cumulants ($k_{ijk}$), pooled and fine-stratified delta-method Wald tests, and two published DEM estimators: the Arms et al. Beta(1, 1) Dirichlet-posterior parity inversion and Gaussian moment z-test (Algorithm 4) [12] and the Takou and Brown multi-point parity-correlator formula (Eq. 24) [11]. For the pairwise-only local null check, we stripped all Order-3 and Order-4 mechanisms from the development distance-7 circuit DEM, fitted pairwise weights by parity inversion, sampled five 50,000-shot null replicates via Stim, and tested all 1,236 local and control motifs per replicate across all five estimators. Within-shot window correlation was quantified via 200-replicate shot-level block bootstrapping on development distance-7 runs, reporting variance inflation factors ($\mathrm{SD}_{\mathrm{boot}}^2 / \mathrm{SE}_{\mathrm{naive}}^2$) and inflation-adjusted statistics $G^2_{\mathrm{naive}} / \mathrm{VIF}$.

### 4.5 Distant-witness stratification and four-detector witness barrier

Each four-cycle window is assigned to 1 of 4 uniform shot-index time blocks and 1 of 15 fixed-width activity bins (edges 0.02 to 0.50; 60 total strata) defined by mean detection rate across remote stabilizers separated by Euclidean coordinate distance $\ge 4.0$ (falling back to $\ge 3.0$ when fewer than 8 remote stabilizers qualify, yielding at least 2 remote witnesses on distance-5 and 72-qubit repetition layouts). Strata with fewer than 500 observations are excluded. To distinguish three-body excess from local two-state patch-burst mixtures, the four-detector witness barrier pairs the tested triple with an external distant detector $D_\ell$ (16 cells, 15 degrees of freedom) and contrasts an 11-parameter local three-body model against a 12-parameter pairwise-only burst mixture anchored to the reference circuit's four-body projection.

### 4.6 Ternary leakage model, motif taxonomy, and cross-validated logical decoding protocol

When readouts retain three states {0, 1, leaked}, WEFT-QEC models ternary tables ($2 \times 3^3$) via exact four-marginal iterative proportional fitting [22] across strata, testing the 1-degree-of-freedom $(2, 1, 1)$ leakage-synergy contrast via Generalised Cochran–Mantel–Haenszel tests [23, 24]. Three-body Bonferroni thresholds equal 16.850 (distance-7, 1,236 motifs), 15.579 (distance-5, 632 motifs), 10.752 (48-stabilizer temporal hotspot scan), 15.5793 (Sycamore 632 motifs), 15.9604 (Willow 72-qubit 773 motifs), 9.4746 (Sycamore 24-stabilizer scan), and 9.7577 (72-qubit 28-stabilizer scan); distance-7 Order-4 threshold equals 14.010 (275 deduplicated quads). Shot-cluster bootstrap intervals for $R_{4/3}$ use 200 shot-level resamples.

For logical decoding validation (Fig. 6; Table 4), each of the 10 distance-7 test runs (50,000 shots) was evaluated by strict two-fold shot cross-validation (25,000 training shots per fold accessing syndrome events only; evaluated disjointly on the remaining 25,000 shots' logical flips). In each training fold, bulk-round weights of the reference SI1000 DEM were first relearned via translation-invariant time-pooled parity inversion with top-down subtraction (parity-relearned SI1000). Composable circuit-forbidden candidates (140 Order-3 triples and 98 Order-4 mixed/temporal quads whose detector sets have zero reference support, admit decomposition into two base DEM edges $e_1 \oplus e_2$ with invariant logical-observable parity across all valid decompositions [15], and yield positive estimated fault rates) were added per bulk cycle across all valid decompositions weighted equally. We evaluated all nine frozen decoding arms using correlated minimum-weight perfect matching (PyMatching v2.4.0 with correlation reweighting) [20], testing paired discordant errors via exact two-sided McNemar tests and fitting logical error per round $\epsilon_L$ via inverse-variance weighted log-linear regression of $\ln(1 - 2 P_L(r))$ versus cycle depth $r$.

---

## Code and Data Availability

All pipeline scripts, upgrade benchmarks (`scripts/run_r2_r4_r5_r7_upgrades.py`, `scripts/run_r6_decoding_validation.py`), output manifests (`results/r2_r4_r5_r7_upgrades_results.json`, `results/r6_decoding_validation_results.json`, `results/external_ood_transfer_results.json`, `results/manuscript_plot_cache_raw_diagnostics.json`), and deterministic figure and manuscript build scripts are archived at https://github.com/ojr-projects/weft-qec. Raw experimental archives reside on Zenodo (https://doi.org/10.5281/zenodo.13273331 and https://doi.org/10.5281/zenodo.6804040). Neutral repository key mapping: development, validation, and final test sets correspond respectively to `DEV` (`r50`, `r70`), `VAL_DEV` (`r90`–`r150`), and `VAULT_FINAL` (`r170`–`r250`); distance-7 and distance-5 patches correspond to `d7_at_q6_7` and `d5_at_q4_7`; stratified, unstratified, pooled Wald, and fine-stratified Wald estimators correspond to `strat_1s_w0`, `unstrat_1s_w0`, `pooled_dmw_w0`, and `strat_dmw_w0`; motif families map to `A1_same_3r`, `A2_same_gap`, `A3_nbr_3r`, `A4`, `B1`, `B2` (`B2_df`), `D1_diamond_t0`, `D2_*`, controls `C_distant_ctrl` and `D4_distant_ctrl4`; RL prior contrasts map to `RL_DEM`; decoding arms map to `base_si1000`, `base_rl`, `base_pij`, `rl_plus_weft_o4_a4`, `rl_plus_weft_o3_o4_a4`, `pij_plus_weft_o4_a4`, `pij_plus_weft_o3_o4_a4`, `pij_plus_arms_o3_o4_a4`, and `pij_plus_loose_o3_o4_a4`; and external cohorts map to `cohort_a_sycamore_d5` (`r17`–`r25`) and `cohort_b_willow72_rep29` (`sample_00`, `sample_50`).

*AI-assisted development and author responsibility.* Statistical prototyping, pipeline implementation, and manuscript drafting were performed with Gemini Neon; independent read-only code and statistical audits were performed by Claude Fable 5.2; and publication figures, deterministic plotting scripts, and PDF typesetting were produced with Claude Opus 5.5, all under the direction of Oliver J. Rimington, who designed the study, reviewed all analyses and code, and takes full responsibility for the content of this manuscript.

---

## References

[1] Google Quantum AI and Collaborators (2025). Quantum error correction below the surface code threshold. *Nature* **638**, 920–926. https://doi.org/10.1038/s41586-024-08449-y
[2] Google Quantum AI (2023). Suppressing quantum errors by scaling a surface code logical qubit. *Nature* **614**, 676–681. https://doi.org/10.1038/s41586-022-05434-1
[3] Google Quantum AI (2021). Exponential suppression of bit or phase errors with cyclic error correction. *Nature* **595**, 383–387. https://doi.org/10.1038/s41586-021-03588-y
[4] Fowler, A. G., Mariantoni, M., Martinis, J. M. & Cleland, A. N. (2012). Surface codes: Towards practical large-scale quantum computation. *Physical Review A* **86**(3), 032324. https://doi.org/10.1103/PhysRevA.86.032324
[5] Gidney, C. (2021). Stim: a fast stabilizer circuit simulator. *Quantum* **5**, 497. https://doi.org/10.22331/q-2021-07-06-497
[6] Spitz, S. T., Tarasinski, B., Beenakker, C. W. J. & O'Brien, T. E. (2018). Adaptive weight estimator for quantum error correction in a time-dependent environment. *Advanced Quantum Technologies* **1**(1), 1800012. https://doi.org/10.1002/qute.201800012
[7] Wagner, T., Kampermann, H., Bruß, D. & Kliesch, M. (2021). Optimal noise estimation from syndrome statistics of quantum codes. *Physical Review Research* **3**(1), 013292. https://doi.org/10.1103/PhysRevResearch.3.013292
[8] Wagner, T., Kampermann, H., Bruß, D. & Kliesch, M. (2022). Pauli channels can be estimated from syndrome measurements in quantum error correction. *Quantum* **6**, 809. https://doi.org/10.22331/q-2022-09-19-809
[9] Wagner, T., Kampermann, H., Bruß, D. & Kliesch, M. (2023). Learning logical Pauli noise in quantum error correction. *Physical Review Letters* **130**(20), 200601. https://doi.org/10.1103/PhysRevLett.130.200601
[10] Blume-Kohout, R. & Young, K. (2025). Estimating detector error models from syndrome data. *arXiv preprint arXiv:2504.14643*. https://doi.org/10.48550/arXiv.2504.14643
[11] Takou, E. & Brown, K. R. (2025). Estimating decoding graphs and hypergraphs of memory QEC experiments. *arXiv preprint arXiv:2504.20212*. https://doi.org/10.48550/arXiv.2504.20212
[12] Arms, K. E., McHugh, M. J., Nyhan, J. E., Reus, W. F. & Ulrich, J. L. (2025). Estimating Detector Error Models on Google's Willow. *arXiv preprint arXiv:2512.10814*. https://doi.org/10.48550/arXiv.2512.10814
[13] Takou, E., Benito, C., Vezvaee, A., Lidar, D. A. & Brown, K. R. (2026). Logical error estimation from syndrome data of surface-code experiments. *arXiv preprint arXiv:2606.11496*. https://doi.org/10.48550/arXiv.2606.11496
[14] Ye, C. & Zhang, P. (2026). Reconstruction of detector error model for quantum error correction. *arXiv preprint arXiv:2606.16288*. https://doi.org/10.48550/arXiv.2606.16288
[15] Schwartzman-Nowik, Z., Stafford, M. P., Varbanov, B. M. & Camps, J. (2026). Discovering correlated error mechanisms: data-driven augmentation of detector error models improving decoding. *arXiv preprint arXiv:2611.06605*. https://doi.org/10.48550/arXiv.2611.06605
[16] Miao, K. C. et al. (2023). Overcoming leakage in quantum error correction. *Nature Physics* **19**(12), 1780–1786. https://doi.org/10.1038/s41567-023-02226-w
[17] McEwen, M. et al. (2022). Resolving catastrophic error bursts from cosmic rays in large arrays of superconducting qubits. *Nature Physics* **18**(1), 107–111. https://doi.org/10.1038/s41567-021-01432-8
[18] Berkson, J. (1946). Limitations of the application of fourfold table analysis to hospital data. *Biometrics Bulletin* **2**(3), 47–53. https://doi.org/10.2307/3002000
[19] Neyman, J. & Scott, E. L. (1948). Consistent estimates based on partially consistent observations. *Econometrica* **16**(1), 1–32. https://doi.org/10.2307/1914288
[20] Higgott, O. & Gidney, C. (2025). Sparse Blossom: correcting a million errors per core second with minimum-weight matching. *Quantum* **9**, 1600. https://doi.org/10.22331/q-2025-01-20-1600
[21] Wilks, S. S. (1938). The large-sample distribution of the likelihood ratio for testing composite hypotheses. *The Annals of Mathematical Statistics* **9**(1), 60–62. https://doi.org/10.1214/aoms/1177732360
[22] Darroch, J. N. & Ratcliff, D. (1972). Generalized iterative scaling for log-linear models. *The Annals of Mathematical Statistics* **43**(5), 1470–1480. https://doi.org/10.1214/aoms/1177692379
[23] Cochran, W. G. (1954). Some methods for strengthening the common $\chi^2$ tests. *Biometrics* **10**(4), 417–451. https://doi.org/10.2307/3001616
[24] Mantel, N. & Haenszel, W. (1959). Statistical aspects of the analysis of data from retrospective studies of disease. *Journal of the National Cancer Institute* **22**(4), 719–748. https://doi.org/10.1093/jnci/22.4.719

---

## Supplementary Material

### Supplementary Table S1 | Synthetic adversarial calibration, published-baseline benchmark, and power matrix.

| **Gate & Regime** | **Replicates / *N*** | **Failing Baselines (FWER or Power)** | **Stratified Profile LRT (WEFT-QEC)** | **Key Quantitative Benchmark** |
|---|---|---|---|---|
| **Gate 0 (Identities & parity)** | Unit suite | — | Max Möbius err 1.25 × 10⁻¹⁶ (Order-3), 1.56 × 10⁻¹⁶ (Order-4); C99 diff 0 | SciPy L-BFGS-B parity: 1.02 × 10⁻¹⁰ (Order-3), 8.73 × 10⁻¹¹ (Order-4) |
| **Gate 1 (1.35× Pairwise miscalibration)** | 50 reps (25 for Arms), *N* = 150k | Primal log-linear: FWER = 1.00 (med max\|*Z*\| = 6.02); Arms Alg. 4: FWER = 1.00 (mean 2.044, 16.6% body) | FWER = 0.06 (1-sample), 0.04 (2-sample; 25-rep subset: 0.04, mean 0.999) | Mean *G*² = 1.0041 (1-sample), 0.9987 (2-sample) |
| **Gate 2 (Drift + 0.3% bursts + collider)** | 50 reps (25 for Arms), *N* = 150k | Unstrat: 1.00; Pooled: 1.00; In-window: 1.00 (99.03% neg bias); Quantile: 0.98; Arms Alg. 4: 1.00 (mean 15.304, 95.1% body) | FWER = 0.02 (1-sample, 1/50), 0.06 (2-sample, 3/50; 25-rep subset: 0.12, mean 0.948) | Empirical q999 = 11.911 (1-sample), 11.663 (2-sample) vs χ² q999 = 10.828 |
| **Gate 3 (Rare skew, *p* = 0.005)** | 50 null / 100 pwr, *N* = 100k | Marginal Wald: 1.00 (med \|*Z*\| = 22.29); Unreg DMW: 1.00; Arms Alg. 4: collapsed FWER 0.00 (mean 0.117, 0.0% body), pwr = 0.91 | Null FWER = 0.00 (1s & 2s; mean 0.433 on pwr seed); Power = 1.00 (1s), 0.90 (2s) | Beats Arms Alg. 4 (0.91) and pseudocount-0.5 DMW (0.89 1s, 0.73 2s) |
| **Gate 4 (Y-plaquette background + witness barrier)** | 50 reps, *N* = 200k | Connected cumulant $k_{ijk}$: BG FWER = 1.00, matched pwr = 0.16 | BG FWER = 0.00, Power = 0.92 (2-sample Wald = 0.92) | Witness barrier: 100% true pass (+36.08 ΔLL) vs 100% decoy reject (−125.77) |
| **Gate 5 (Willow geometry + 2% / 5% bursts)** | 10 (2%) / 5 (5%) reps | Pooled LRT / Wald: 1.00/1.00; Fine-strat Wald (2%): 0.50 | Order-3 Stratified 1s FWER = 0.00 (0/10, 0/5); Order-4 small-seed = 0.10 (1/10), 0.20 (1/5) | Mean *G*² at 2% bursts across 996 null triples: 1.0365 vs 7.8609 pooled |
| **Gate 6 (Formal Order-4, 275 quads)** | 20 null / 100 pwr, *N* = 550k | Fine-strat Wald: FWER = 0.35; Four-body primal / Pooled burst: 1.00 | Null FWER = 0.05 (1s & 2s); Burst FWER = 0.05; Power = 1.00 (1s), 0.95 (2s) | Planted recovery: *ŵ*₄ = 0.000656 vs 0.000650 true |
| **Ternary three-state leakage gate** | 50 reps, *N* = 120k | Binarised (leaked→1): power = 0.52; Binarised (leaked→0): power = 0.10 | 1-df (2,1,1) power = 1.00 (null FPR = 0.04); Generalised CMH 8-df = 0.98 (null = 0.00) | Exact 2 × 3³ iterative proportional fitting captures non-XOR leakage cascade |
| **Real Willow dev distance-7 controls & concordance** | 600 distant controls; X 50c top-10 | Arms Alg. 4: mean = 1.8085, 14.67% body, 1/600 Bonf (max 20.744) | Controls: mean *G*² = 0.927, 4.50% body (27/600), 0/600 Bonf (max 7.664) | Eliminates Arms Alg. 4 skewness inflation on controls; top-10 *p̂* max \|Δ*p̂*\| = 1.34 × 10⁻⁵ vs Arms/Takou |

### Supplementary Table S2 | Pairwise-only local null calibration across all 6,180 motif tests (five estimators, six families).

| **Motif Family** | **Tests (*n*)** | **Stratified Profile LRT Mean *G*² (Body %, Bonf)** | **Unstratified Profile LRT Mean *G*² (Body %, Bonf)** | **Pooled Delta-Method Wald Mean *G*² (Body %, Bonf)** | **Fine-Stratified Wald Mean *G*² (Body %, Bonf)** | **Arms et al. Alg. 4 Mean *Z*² (Body %, Bonf)** |
|---|---|---|---|---|---|---|
| Three-round temporal | 240 | 1.0436 (7.50%, 0) | 1.0361 (7.50%, 0) | 1.0393 (6.25%, 0) | 1.5524 (10.00%, 1) | 1.1994 (7.92%, 0) |
| Gapped temporal | 240 | 1.0026 (5.83%, 0) | 1.0033 (5.83%, 0) | 0.9999 (5.83%, 0) | 1.8422 (15.00%, 0) | 1.1814 (7.50%, 0) |
| Neighbour temporal | 1,420 | 1.0305 (6.20%, 0) | 0.9819 (4.44%, 0) | 0.9864 (4.65%, 1) | 0.8414 (3.45%, 0) | 1.1995 (6.62%, 2) |
| Same-round spatial | 1,480 | 1.0456 (5.68%, 0) | 1.0329 (5.47%, 0) | 1.0622 (5.68%, 3) | 2.1780 (15.47%, 26) | 1.2842 (7.84%, 4) |
| Cross-round spatial-temporal | 1,800 | 1.0042 (6.00%, 0) | 1.0183 (5.72%, 0) | 1.0523 (5.06%, 2) | 1.4363 (8.94%, 11) | 1.2893 (7.50%, 4) |
| Distant controls | 1,000 | 0.9925 (6.80%, 0) | 0.9633 (4.50%, 0) | 1.0085 (4.20%, 2) | 0.8866 (3.10%, 0) | 1.2225 (7.10%, 2) |
| **Overall pairwise null** | **6,180** | **1.0197 (6.15%, 0; max 16.667)** | **1.0047 (5.24%, 0; max 16.104)** | **1.0299 (5.05%, 8; max 37.910)** | **1.4086 (8.58%, 38; max 61.242)** | **1.2489 (7.33%, 12; max 49.349)** |

*(Simulated from a pairwise-only DEM fitted to the development distance-7 X 50-cycle run across 5 × 50,000-shot Stim replicates; threshold = 16.850 for Bonferroni exceedance and 3.8415 for body exceedance.)*

### Supplementary Table S3 | Per-run burst anatomies and Order-3 / Order-4 distant-control statistics across all 36 held-out runs plus burst injection stress.

| **Cohort & Patch** | **Run** | **Mean Rate** | **Drift Ratio** | **Order-3 Strat LRT Mean *G*² (Bonf, >3.8415)** | **Order-3 Pooled Wald Mean *G*² (Bonf)** | **Order-3 Fine-Strat Wald Mean *G*² (Bonf)** | **Order-4 Strat LRT Mean *G*² (Bonf, Mean *w*₄)** |
|---|---|---|---|---|---|---|---|
| 170–250c d7 | X/170c | 0.0804 | 1.0117 | 0.9707 (0, 10) | 0.9896 (0) | 1.4763 (2) | 1.3477 (0, +1.20 × 10⁻⁶) |
| 170–250c d7 | Z/170c | 0.0788 | 1.0076 | 0.9621 (0, 9) | 0.9672 (0) | 1.4651 (1) | 0.9102 (0, +4.70 × 10⁻⁷) |
| 170–250c d7 | X/190c | 0.0804 | 1.0151 | 0.9227 (0, 5) | 0.9367 (0) | 1.2519 (0) | 0.8379 (0, +2.90 × 10⁻⁷) |
| 170–250c d7 | Z/190c | 0.0812 | 1.0250 | 0.9315 (0, 9) | 0.9592 (0) | 1.4190 (0) | 1.1725 (0, −1.20 × 10⁻⁷) |
| 170–250c d7 | X/210c | 0.0766 | 1.0221 | 1.0038 (0, 10) | 0.9986 (0) | 1.4397 (0) | 1.3203 (0, −3.30 × 10⁻⁷) |
| 170–250c d7 | Z/210c | 0.0786 | 1.0082 | 1.0299 (0, 7) | 1.0189 (0) | 1.5176 (0) | 1.0867 (1, +7.50 × 10⁻⁷) |
| 170–250c d7 | X/230c | 0.0803 | 1.0162 | 0.8747 (0, 8) | 0.8634 (0) | 1.3232 (0) | 1.1086 (0, −3.20 × 10⁻⁷) |
| 170–250c d7 | Z/230c | 0.0787 | 1.0061 | 0.9247 (0, 10) | 0.9029 (0) | 1.3498 (0) | 1.0988 (0, +2.50 × 10⁻⁷) |
| 170–250c d7 | X/250c | 0.0781 | 1.0213 | 1.0003 (0, 7) | 1.0161 (0) | 1.2494 (0) | 1.2243 (0, −8.80 × 10⁻⁷) |
| 170–250c d7 | Z/250c | 0.0769 | 1.0247 | 1.0421 (0, 10) | 1.0243 (0) | 1.3976 (0) | 1.1162 (0, +8.00 × 10⁻⁸) |
| 170–250c d5 | X/170c | 0.0725 | 1.0192 | 1.0283 (0, 8) | 1.0009 (0) | 1.2433 (0) | — |
| 170–250c d5 | Z/170c | 0.0712 | 1.0201 | 1.0814 (0, 10) | 1.0653 (0) | 1.6228 (2) | — |
| 170–250c d5 | X/190c | 0.0732 | 1.0130 | 0.8809 (0, 7) | 0.8811 (0) | 1.2195 (0) | — |
| 170–250c d5 | Z/190c | 0.0736 | 1.0343 | 1.0413 (0, 10) | 1.0701 (0) | 1.0855 (0) | — |
| 170–250c d5 | X/210c | 0.0696 | 1.0071 | 0.8351 (0, 7) | 0.8229 (0) | 0.9494 (0) | — |
| 170–250c d5 | Z/210c | 0.0703 | 1.0359 | 0.9956 (0, 8) | 1.0045 (0) | 1.2576 (0) | — |
| 170–250c d5 | X/230c | 0.0696 | 1.0120 | 1.0970 (0, 11) | 1.0888 (0) | 1.2095 (0) | — |
| 170–250c d5 | Z/230c | 0.0687 | 1.0141 | 0.9674 (0, 11) | 0.9622 (0) | 1.0348 (0) | — |
| 170–250c d5 | X/250c | 0.0680 | 1.0139 | 0.8437 (0, 4) | 0.8589 (0) | 1.0916 (0) | — |
| 170–250c d5 | Z/250c | 0.0681 | 1.0125 | 0.9446 (0, 10) | 0.9427 (0) | 1.2027 (0) | — |
| 90–150c d7 | X/90c | 0.0783 | 1.0113 | 1.2157 (0, 15) | 1.2202 (0) | 2.0766 (3) | 1.4764 (0, +2.39 × 10⁻⁶) |
| 90–150c d7 | Z/90c | 0.0830 | 1.0262 | 0.8262 (0, 7) | 0.8570 (0) | 1.5517 (0) | 1.3097 (1, +1.89 × 10⁻⁶) |
| 90–150c d7 | X/110c | 0.0789 | 1.0177 | 0.9604 (0, 11) | 0.9340 (0) | 1.5136 (0) | 1.2318 (0, −2.00 × 10⁻⁷) |
| 90–150c d7 | Z/110c | 0.0781 | 1.0043 | 0.8350 (0, 9) | 0.8523 (0) | 1.5309 (0) | 1.1622 (0, +1.49 × 10⁻⁶) |
| 90–150c d7 | X/130c | 0.0813 | 1.0290 | 1.0656 (0, 15) | 1.0720 (0) | 1.6540 (0) | 0.9983 (0, +5.30 × 10⁻⁷) |
| 90–150c d7 | Z/130c | 0.0777 | 1.0052 | 1.0767 (0, 10) | 1.0879 (0) | 1.6790 (0) | 0.9976 (0, +8.50 × 10⁻⁷) |
| 90–150c d7 | X/150c | 0.0785 | 1.0031 | 1.0498 (0, 10) | 1.0542 (0) | 1.6275 (0) | 1.2626 (0, +6.60 × 10⁻⁷) |
| 90–150c d7 | Z/150c | 0.0794 | 1.0362 | 1.0240 (1, 12) | 1.0182 (0) | 1.5753 (0) | 1.0346 (0, −7.30 × 10⁻⁷) |
| 90–150c d5 | X/90c | 0.0727 | 1.0125 | 0.9696 (0, 9) | 0.9643 (0) | 1.1824 (0) | — |
| 90–150c d5 | Z/90c | 0.0776 | 1.0143 | 0.9909 (0, 6) | 0.9970 (0) | 1.4565 (1) | — |
| 90–150c d5 | X/110c | 0.0744 | 1.0181 | 1.1456 (0, 16) | 1.1274 (0) | 1.4110 (0) | — |
| 90–150c d5 | Z/110c | 0.0729 | 1.0394 | 0.8589 (0, 10) | 0.8384 (0) | 1.2352 (0) | — |
| 90–150c d5 | X/130c | 0.0711 | 1.0245 | 0.9869 (0, 15) | 0.9638 (0) | 1.2698 (0) | — |
| 90–150c d5 | Z/130c | 0.0723 | 1.0253 | 0.8037 (0, 6) | 0.7894 (0) | 1.1235 (0) | — |
| 90–150c d5 | X/150c | 0.0712 | 1.0273 | 0.8124 (0, 7) | 0.8404 (0) | 1.1231 (0) | — |
| 90–150c d5 | Z/150c | 0.0708 | 1.0231 | 1.1288 (1, 14) | 1.1425 (1) | 1.4299 (0) | — |
| Burst Stress (2% / 5%) | X/50c | 0.0787 | 1.0133 | 1.2566 (0) / 1.6079 (0) | 18.7166 (100) / 65.1202 (198) | 1.5522 (1) / 1.3422 (0) | 1.1182 (0) / 1.1136 (1) |

*(d7 = distance-7 patch, d5 = distance-5 patch, Bonf = Bonferroni exceedance count; all 36 held-out runs had zero shots > 2× median; on 170–250c d5, one control in Z/190c sits at $G^2 = 3.84043 < 3.8415$, yielding 86/2,000 = 4.30%.)*

### Supplementary Table S4 | Downward cosmic-ray burst injection sweep on real development Willow X 50-cycle distant controls (600 tests per injected level).

| **Injected Burst Fraction** | **Observed Shot > 2× Med / Win > 0.20** | **Stratified Profile LRT Mean *G*² (Body %, Bonf)** | **Unstratified LRT Mean *G*² (Body %, Bonf)** | **Pooled Wald Mean *G*² (Body %, Bonf)** | **Fine-Stratified Wald Mean *G*² (Body %, Bonf)** | **Arms et al. Alg. 4 Mean *Z*² (Body %, Bonf)** |
|---|---|---|---|---|---|---|
| 0.00% (unperturbed; *n* = 200) | 0.0000% / 0.0398% | 0.8747 (3.50%, 0) | 0.8277 (2.00%, 0) | 0.8262 (2.50%, 0) | 1.6483 (13.50%, 0) | 1.5917 (14.00%, 0) |
| 0.01% | 0.0033% / 0.0427% | 0.8774 (3.33%, 0) | 0.8274 (2.33%, 0) | 0.8253 (2.33%, 0) | 1.6475 (13.50%, 0) | 1.5878 (14.67%, 0) |
| 0.05% | 0.0240% / 0.0556% | 0.8821 (3.67%, 0) | 0.8831 (2.67%, 0) | 0.8754 (2.67%, 0) | 1.6427 (12.83%, 0) | 1.6688 (14.50%, 0) |
| 0.10% | 0.0573% / 0.0711% | 0.8759 (3.17%, 0) | 0.9502 (3.17%, 0) | 0.9375 (2.83%, 0) | 1.6207 (12.83%, 0) | 1.7660 (16.67%, 0) |
| 0.20% | 0.0993% / 0.1007% | 0.9015 (3.33%, 0) | 1.2411 (8.33%, 0) | 1.2038 (8.17%, 0) | 1.6273 (12.50%, 0) | 2.2342 (20.00%, 0) |
| 0.50% | 0.2713% / 0.1937% | 0.9393 (3.33%, 0) | 2.6427 (26.17%, 0) | 2.4872 (25.00%, 0) | 1.6006 (12.67%, 0) | 4.5021 (42.83%, 6) |
| 1.00% | 0.5873% / 0.3489% | 0.9441 (3.33%, 0) | 7.1143 (63.83%, 52) | 6.3973 (62.83%, 23) | 1.4966 (11.50%, 0) | 11.4087 (79.50%, 144) |
| 2.00% | 1.0847% / 0.6586% | 1.1145 (6.33%, 0) | 20.7773 (96.50%, 325) | 17.5942 (96.50%, 277) | 1.3781 (10.17%, 0) | 31.0699 (99.50%, 483) |

### Supplementary Table S5 | Cross-cohort *R*₄/₃ bootstrap separation (*B* = 200) and Order-4 physical probabilities at 170 cycles.

| **Cohort & Depth** | **Basis** | **Same-Round Plaquettes *R*₄/₃ (Boot 95% CI)** | **Enclosing Quads *R*₄/₃ (Boot 95% CI)** | **Difference (Boot Mean, 95% CI)** | **Mean Physical *p̂*₄ (HW vs SI1000)** |
|---|---|---|---|---|---|
| Development (50c) | X | 0.7603 (0.7579 [0.7285, 0.7635]) | 0.2426 (0.2400 [0.1949, 0.2829]) | +0.5177 (+0.5180 [+0.4740, +0.5641]) | — |
| Development (50c) | Z | 0.7582 (0.7516 [0.7236, 0.7610]) | 0.2825 (0.2807 [0.2427, 0.3160]) | +0.4757 (+0.4709 [+0.4156, +0.5142]) | — |
| Validation (90c) | X | 0.7645 (0.7608 [0.7338, 0.7749]) | 0.2504 (0.2480 [0.2247, 0.2738]) | +0.5140 (+0.5128 [+0.4825, +0.5406]) | — |
| Validation (90c) | Z | 0.7695 (0.7678 [0.7393, 0.7723]) | 0.2484 (0.2487 [0.2187, 0.2808]) | +0.5212 (+0.5191 [+0.4856, +0.5517]) | — |
| Final test (170c) | X | 0.7628 (0.7628 [0.7612, 0.7645]) | 0.2504 (0.2491 [0.2273, 0.2703]) | +0.5124 (+0.5137 [+0.4918, +0.5348]) | Plaquettes: 0.005265 vs 0.001865; Enclosing: 0.000225 vs 0 |
| Final test (170c) | Z | 0.7629 (0.7627 [0.7611, 0.7647]) | 0.2165 (0.2165 [0.1952, 0.2383]) | +0.5464 (+0.5462 [+0.5237, +0.5671]) | Plaquettes: 0.005052 vs 0.001865; Enclosing: 0.000190 vs 0 |

### Supplementary Table S6 | Order-4 per-run control metrics and quad-family exceedances across all 10 distance-7 runs at 170–250 cycles.

| **Run** | ***W*** | **Control Mean *G*²** | **Control Mean *w*₄** | **Distant Controls (100)** | **Same-Round Plaquettes (25)** | **Cross-Round In-Model (25)** | **Forward X→Z Forbidden (25)** | **Forward Z→X Forbidden (25)** | **Cross-Round Forbidden (75)** |
|---|---|---|---|---|---|---|---|---|---|
| X/170c | 41 | 1.3477 | +1.20 × 10⁻⁶ | 0 (0) | 25 (25) | 25 (25) | 14 (12) | 15 (12) | 53 (50) |
| Z/170c | 41 | 0.9102 | +4.70 × 10⁻⁷ | 0 (0) | 25 (25) | 25 (25) | 16 (13) | 13 (13) | 57 (52) |
| X/190c | 46 | 0.8379 | +2.90 × 10⁻⁷ | 0 (0) | 25 (25) | 25 (25) | 18 (14) | 18 (15) | 53 (49) |
| Z/190c | 46 | 1.1725 | −1.20 × 10⁻⁷ | 0 (0) | 25 (25) | 25 (25) | 18 (16) | 16 (12) | 56 (49) |
| X/210c | 51 | 1.3203 | −3.30 × 10⁻⁷ | 0 (0) | 25 (25) | 25 (25) | 19 (16) | 19 (15) | 57 (54) |
| Z/210c | 51 | 1.0867 | +7.50 × 10⁻⁷ | 1 (0; 14.404) | 25 (25) | 25 (25) | 17 (15) | 18 (15) | 60 (53) |
| X/230c | 56 | 1.1086 | −3.20 × 10⁻⁷ | 0 (0) | 25 (25) | 25 (25) | 17 (15) | 21 (16) | 59 (55) |
| Z/230c | 56 | 1.0988 | +2.50 × 10⁻⁷ | 0 (0) | 25 (25) | 25 (25) | 17 (16) | 19 (16) | 60 (53) |
| X/250c | 61 | 1.2243 | −8.80 × 10⁻⁷ | 0 (0) | 25 (25) | 25 (25) | 18 (17) | 18 (14) | 60 (54) |
| Z/250c | 61 | 1.1162 | +8.00 × 10⁻⁸ | 0 (0) | 25 (25) | 25 (25) | 19 (18) | 20 (14) | 60 (58) |

*(Entries report Bonferroni exceedances at $G^2 \ge 14.010$, with counts clearing $G^2 \ge 20$ in parentheses.)*

### Supplementary Table S7 | Top-10 forbidden physical probabilities (170–250 cycles), shot-block bootstrap variance inflation, concordance, and hotspots.

| **Motif / Stabilizer** | **Held-Out Median *p̂* (95% CI, Min–Max)** | **Held-Out *G*² Median (Min–Max)** | **50c Point Concordance (LRT / Arms / Takou)** | **Bootstrap VIF & Adj *G*² (50c / 70c)** | **Per-Run Hotspots & RL Context** |
|---|---|---|---|---|---|
| Motif 797 ((4,12,0)-(6,12,0)-(5,11,1)) | 0.001122 [0.001063, 0.001181] (0.00106–0.00149) | 1,410.3 (1,087.9–1,946.0) | 0.001295 / 0.001282 / 0.001281 | 1.248 (294.9) / 4.083 (120.1) | 10/10 held-out test runs > 16.850 |
| Motif 1006 ((9,7,0)-(9,9,0)-(10,8,1)) | 0.001606 [0.001506, 0.001705] (0.00152–0.00168) | 1,022.5 (791.0–1,234.7) | 0.001718 / 0.001710 / 0.001709 | 1.262 (229.1) / 1.298 (251.4) | 10/10 held-out test runs > 16.850 |
| Motif 785 ((4,10,0)-(4,12,0)-(5,11,1)) | 0.001143 [0.001085, 0.001201] (0.00093–0.00149) | 1,284.1 (784.7–1,840.1) | 0.000963 / 0.000952 / 0.000951 | 12.806 (19.68) / 1.096 (526.2) | Transient 50c burst outlier; still > 16.850 |
| Motif 1005 ((9,7,0)-(9,9,0)-(8,8,1)) | 0.001690 [0.001591, 0.001788] (0.00157–0.00184) | 1,062.8 (897.4–1,352.9) | 0.001620 / 0.001621 / 0.001620 | 1.400 (169.8) / 1.980 (205.3) | 10/10 held-out test runs > 16.850 |
| Motif 967 ((8,4,0)-(9,5,0)-(10,4,1)) | 0.000729 [0.000671, 0.000787] (0.00069–0.00080) | 605.5 (500.9–905.8) | 0.000605 / 0.000601 / 0.000600 | 1.208 (105.7) / 1.556 (150.8) | 10/10 held-out test runs > 16.850 |
| Motif 990 ((8,8,0)-(9,9,0)-(10,8,1)) | 0.001604 [0.001493, 0.001716] (0.00152–0.00176) | 775.8 (649.8–1,104.9) | 0.001732 / 0.001738 / 0.001738 | 2.331 (104.0) / 1.217 (256.3) | 10/10 held-out test runs > 16.850 |
| Motif 1018 ((9,9,0)-(10,8,0)-(8,8,1)) | 0.001681 [0.001570, 0.001792] (0.00157–0.00176) | 835.4 (632.7–1,067.3) | 0.001835 / 0.001830 / 0.001829 | 1.506 (167.1) / 1.162 (286.7) | 10/10 held-out test runs > 16.850 |
| Motif 916 ((7,3,0)-(8,2,0)-(6,2,1)) | 0.001070 [0.000985, 0.001155] (0.00098–0.00119) | 692.3 (281.5–880.8) | 0.001188 / 0.001186 / 0.001186 | 1.621 (132.1) / 1.173 (248.2) | Lowest test run 281.48 in Z/210c |
| Motif 1000 ((9,5,0)-(10,4,0)-(8,4,1)) | 0.000866 [0.000797, 0.000936] (0.00082–0.00096) | 626.6 (390.2–920.7) | 0.000783 / 0.000791 / 0.000791 | 1.256 (113.3) / 1.243 (225.5) | 10/10 held-out test runs > 16.850 |
| Motif 908 ((6,10,0)-(8,10,0)-(7,9,1)) | 0.001435 [0.001342, 0.001529] (0.00134–0.00160) | 901.1 (688.6–1,176.5) | 0.001591 / 0.001590 / 0.001590 | 2.536 (96.9) / 6.614 (41.8) | Median VIF: 1.453 (50c) / 1.271 (70c) |
| Stab 0 (0,8) weight-2 boundary | 0.000375 [0.000319, 0.000432] (0.00027–0.00068) | 209.1 (116.3–413.4) | — | Controls VIF: 1.057 / 1.050 | 10/10 sig (4-rd 10/10); RL Z asymm 4/10 |
| Stab 26 (6,12) weight-4 interior | 0.000219 [0.000150, 0.000287] (0.00011–0.00106) | 37.6 (9.95–444.6) | — | Temporal VIF: 1.058 / 1.067 | 9/10 sig (Z/170c = 9.95; 4-rd 6/10) |
| Stab 13 (4,10) & 14 (4,12) (*desc.*) | 13: 0.000313; 14: 0.000094 | 13: 72.9; 14: 24.2 (max 2,142.4) | — | Supported VIF: 2.282 / 2.106 | 13: 6/10 (4-rd 8/10); 14: 8/10 (4-rd 6/10) |

*(Reference DEM weight = 0.0 for all top-10 forbidden triples and temporal hotspots; 50-cycle and 70-cycle bootstrap uses $B = 200$ shot resamples; RL-prior top-10 same-sign agreement: 10/10 in every X run, 4/10 in every Z run as descriptive no-claim context.)*

### Supplementary Table S8 | Full 40-row descriptive cross-basis agreement (170–250 cycles) and post-hoc outlier sensitivity.

| **Patch & Cycle Depth** | **Family (Spatial / Cross-Round, Supported / Forbidden)** | **Raw Weight *r*** | **Circuit-Residual *r*** | **Rank Correlation ρ** | **Naive *k*₃ Pearson *r*** |
|---|---|---|---|---|---|
| d7 / 170c | Spatial Supp / Cross-Round Supp | 0.9584 / 0.9826 | 0.9509 / 0.9813 | 0.9647 / 0.9578 | 0.9382 / 0.9830 |
| d7 / 170c | Spatial Forb / Cross-Round Forb | 0.9293 / 0.9593 | — / — | 0.9146 / 0.9049 | 0.9617 / 0.9599 |
| d7 / 190c | Spatial Supp / Cross-Round Supp | 0.7634 / 0.9692 | 0.7325 / 0.9681 | 0.8681 / 0.9376 | 0.7181 / 0.9716 |
| d7 / 190c | Spatial Forb / Cross-Round Forb | 0.9340 / 0.8706 | — / — | 0.9153 / 0.9196 | 0.8895 / 0.8154 |
| d7 / 210c | Spatial Supp / Cross-Round Supp | 0.7308 / 0.9926 | 0.7139 / 0.9920 | 0.9772 / 0.9845 | 0.7346 / 0.9835 |
| d7 / 210c | Spatial Forb / Cross-Round Forb | 0.9471 / 0.9693 | — / — | 0.9259 / 0.9400 | 0.7745 / 0.9418 |
| d7 / 230c | Spatial Supp / Cross-Round Supp | 0.5326 / 0.9909 | 0.5303 / 0.9901 | 0.9800 / 0.9808 | 0.5170 / 0.9775 |
| d7 / 230c | Spatial Forb / Cross-Round Forb | 0.9503 / 0.9624 | — / — | 0.9452 / 0.9180 | 0.7028 / 0.9239 |
| d7 / 250c | Spatial Supp / Cross-Round Supp | 0.4791 / 0.9486 | 0.4137 / 0.9441 | 0.8714 / 0.9542 | 0.4558 / 0.9573 |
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

*(Post-hoc outlier localisation on distance-7 circuit-supported spatial triples: dropping the triple on stabilizers (40, 44, 46) at 190 cycles gives $r = 0.893$; dropping (27, 33, 34) gives 0.974 at 210 cycles and 0.988 at 230 cycles; 250 cycles reflects a three-triple cluster on stabilizers (28, 34, 35, 38), where dropping two triples leaves $r = 0.64$.)*

### Supplementary Table S9 | Per-run external transfer metrics across all 10 Sycamore distance-5 runs and 4 Willow 72-qubit repetition runs.

| **Cohort & Slice** | **Run** | **Windows** | **Shot Med** | **Tail (>2× med / Win >0.20)** | **Stratified LRT Mean *G*² (Hits, >3.8415)** | **Unstrat LRT / Pooled Wald (Hits)** | **Fine-Strat Wald Mean *G*² (Hits)** | **Beyond-Model Local Signals (Hits & Max *G*²)** |
|---|---|---|---|---|---|---|---|---|
| Sycamore d5 | X/17c | 3 | 0.1589 | 0.00006 shots | 0.8603 (0, 11) | 0.8450 / 0.8455 (0) | 1.0746 (0) | 3-rd persist. 23/24 (391.0); spat. supp. 32/48 (258.9); cross-rd forb. 24/96 (183.6) |
| Sycamore d5 | Z/17c | 3 | 0.1615 | 0.00002 shots | 1.0706 (0, 11) | 1.0661 / 1.0708 (0) | 1.3549 (0) | 3-rd persist. 22/24 (338.6); spat. supp. 33/48 (245.8); cross-rd forb. 19/96 (162.4) |
| Sycamore d5 | X/19c | 4 | 0.1597 | 0.00082 shots | 0.9003 (0, 6) | 0.9086 / 0.9012 (0) | 1.0498 (0) | 3-rd persist. 24/24 (522.8); spat. supp. 34/48 (415.4); cross-rd forb. 41/96 (265.7) |
| Sycamore d5 | Z/19c | 4 | 0.1620 | 0.00002 shots | 0.9071 (0, 6) | 0.9128 / 0.9081 (0) | 1.1284 (0) | 3-rd persist. 23/24 (590.0); spat. supp. 39/48 (355.6); cross-rd forb. 40/96 (249.7) |
| Sycamore d5 | X/21c | 4 | 0.1604 | 0.00078 shots | 0.9733 (0, 7) | 0.9974 / 0.9999 (0) | 1.1749 (0) | 3-rd persist. 24/24 (602.1); spat. supp. 34/48 (360.7); cross-rd forb. 34/96 (244.6) |
| Sycamore d5 | Z/21c | 4 | 0.1625 | 0.00004 shots | 1.1360 (0, 12) | 1.1329 / 1.1290 (0) | 1.2896 (0) | 3-rd persist. 24/24 (570.0); spat. supp. 33/48 (414.2); cross-rd forb. 37/96 (313.3) |
| Sycamore d5 | X/23c | 5 | 0.1610 | 0.00002 shots | 1.2132 (0, 13) | 1.2427 / 1.2331 (0) | 1.1344 (0) | 3-rd persist. 24/24 (748.4); spat. supp. 35/48 (512.9); cross-rd forb. 39/96 (419.5) |
| Sycamore d5 | Z/23c | 5 | 0.1610 | 0.00000 shots | 1.0689 (0, 12) | 1.0722 / 1.0671 (0) | 1.0802 (0) | 3-rd persist. 24/24 (760.6); spat. supp. 42/48 (541.9); cross-rd forb. 40/96 (376.0) |
| Sycamore d5 | X/25c | 5 | 0.1615 | 0.00000 shots | 1.0246 (0, 10) | 1.0268 / 1.0244 (0) | 1.1859 (0) | 3-rd persist. 24/24 (820.0); spat. supp. 38/48 (452.7); cross-rd forb. 48/96 (371.9) |
| Sycamore d5 | Z/25c | 5 | 0.1615 | 0.00000 shots | 1.1834 (0, 14) | 1.2255 / 1.2207 (0) | 1.2026 (0) | 3-rd persist. 24/24 (830.2); spat. supp. 40/48 (542.4); cross-rd forb. 45/96 (421.2) |
| 72Q (all win) | X/early | 249 | 0.0512 | 0 / 1,554 win | 1.2481 (0, 16) | 1.2360 / 1.2354 (0) | 1.3197 (0) | 3-rd 28/28 (640.8–23,705.4); gap 28/28 (20,826.4); nbr 68/158 (23,368.3) |
| 72Q (1 win/shot) | X/early | 1 | 0.0512 | — | 1.1038 (0, 16) | 1.0258 / 1.0926 (0 / 1) | 0.7158 (0) | Cycle 500 slice (Arms 9/800 across 4 runs; pooled max 22.56) |
| 72Q (all win) | X/mid | 249 | 0.0483 | 0 / 1,063 win | 0.8839 (0, 8) | 0.8886 / 0.8883 (0) | 0.9547 (0) | 3-rd 28/28 (605.7–25,872.8); gap 28/28 (21,971.2); nbr 68/158 (27,637.6) |
| 72Q (1 win/shot) | X/mid | 1 | 0.0483 | — | 1.0128 (0, 11) | 1.0380 / 1.0968 (0 / 1) | 0.7249 (0) | Cycle 500 independent slice |
| 72Q (all win) | Z/early | 249 | 0.0499 | 0 / 1,175 win | 0.9892 (0, 10) | 0.9908 / 0.9899 (0) | 1.0534 (0) | 3-rd 28/28 (594.8–29,408.4); gap 28/28 (24,519.2); nbr 65/158 (31,401.7) |
| 72Q (1 win/shot) | Z/early | 1 | 0.0499 | — | 1.1955 (0, 18) | 1.1063 / 1.1700 (0 / 0) | 0.7706 (0) | Cycle 500 independent slice |
| 72Q (all win) | Z/mid | 249 | 0.0468 | 0 / 812 win | 1.1244 (0, 10) | 1.1243 / 1.1224 (0) | 1.1937 (0) | 3-rd 28/28 (843.4–33,043.5); gap 28/28 (27,811.8); nbr 68/158 (35,810.3) |
| 72Q (1 win/shot) | Z/mid | 1 | 0.0468 | — | 1.1594 (0, 16) | 0.9289 / 0.8881 (0 / 0) | 0.7549 (0) | Cycle 500 independent slice |

*(Arms et al. Alg. 4 control summary across cohorts: Sycamore 197/2,000 hits [mean 5.8007], Willow 72-qubit all windows 2/800 hits [mean 1.7294], Willow 72-qubit single window 9/800 hits [mean 1.7603, max 43.582].)*

### Supplementary Table S10 | Per-run logical error rates across all 10 held-out distance-7 Willow runs (50,000 shots per run, two-fold CV).

| **Run** | **SI1000 / RL Base LER** | **Relearned SI1000 LER** | **RL + WEFT O4/A4 (Δ Errors)** | **RL + WEFT O3/O4/A4 (Δ Errors)** | **Relearned + WEFT O4/A4 (Δ Errors, *p*)** | **Relearned + WEFT O3/O4/A4 (Δ Errors)** | **Relearned + Arms / Loose O3/O4/A4** | **Archived Ref LER (SI / RL)** |
|---|---|---|---|---|---|---|---|---|
| X/170c | 0.29972 / 0.28804 | 0.28944 | 0.28750 (−27) | 0.28854 (+25) | 0.28804 (−70, 0.0148) | 0.28754 (−95) | 0.28718 (−113) / 0.28758 (−93) | 0.29574 / 0.28822 |
| X/190c | 0.30738 / 0.30104 | 0.29904 | 0.30104 (+0) | 0.29934 (−85) | 0.29822 (−41, 0.130) | 0.29832 (−36) | 0.29816 (−44) / 0.29814 (−45) | 0.31062 / 0.29544 |
| X/210c | 0.30236 / 0.29750 | 0.29790 | 0.29704 (−23) | 0.29498 (−126) | 0.29722 (−34, 0.239) | 0.29538 (−126) | 0.29584 (−103) / 0.29574 (−108) | 0.30138 / 0.29254 |
| X/230c | 0.33936 / 0.32678 | 0.33244 | 0.32640 (−19) | 0.32782 (+52) | 0.33166 (−39, 0.253) | 0.33128 (−58) | 0.33112 (−66) / 0.33108 (−68) | 0.33562 / 0.32930 |
| X/250c | 0.33548 / 0.32508 | 0.32492 | 0.32486 (−11) | 0.32478 (−15) | 0.32514 (+11, 0.782) | 0.32376 (−58) | 0.32324 (−84) / 0.32364 (−64) | 0.33396 / 0.32088 |
| Z/170c | 0.26214 / 0.25412 | 0.24186 | 0.25386 (−13) | 0.25708 (+148) | 0.24162 (−12, 0.627) | 0.24308 (+61) | 0.24286 (+50) / 0.24278 (+46) | 0.25614 / 0.23590 |
| Z/190c | 0.30344 / 0.29092 | 0.28634 | 0.29060 (−16) | 0.29230 (+69) | 0.28486 (−74, 0.00569) | 0.28736 (+51) | 0.28742 (+54) / 0.28730 (+48) | 0.29742 / 0.27852 |
| Z/210c | 0.29458 / 0.29500 | 0.27528 | 0.29342 (−79) | 0.29716 (+108) | 0.27500 (−14, 0.627) | 0.27556 (+14) | 0.27604 (+38) / 0.27546 (+9) | 0.29330 / 0.27530 |
| Z/230c | 0.31784 / 0.30534 | 0.30020 | 0.30432 (−51) | 0.30674 (+70) | 0.29926 (−47, 0.104) | 0.30164 (+72) | 0.30202 (+91) / 0.30212 (+96) | 0.31188 / 0.29024 |
| Z/250c | 0.31498 / 0.29914 | 0.29840 | 0.29858 (−28) | 0.30190 (+138) | 0.29800 (−20, 0.503) | 0.29944 (+52) | 0.29924 (+42) / 0.29974 (+67) | 0.30638 / 0.28260 |

*(RL-augmented Δ errors are measured vs Reference RL DEM; Relearned-augmented Δ errors are measured vs Parity-relearned SI1000. Candidate pool per run: 140 composable Order-3 and 98 Order-4 mixed/temporal circuit-forbidden templates.)*
