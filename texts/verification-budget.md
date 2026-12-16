---
title: A Verification Budget for Atom-by-Atom Fabrication: How Good Must Inspection and Repair Be?
short: A Verification Budget for Atom-by-Atom Fabrication
kind: Working paper, version 1, December 2026. Not peer reviewed.
date: December 2026
published: 2026-12-16
place: research
summary: Atom-by-atom fabrication loses yield exponentially with the number of steps: at the 84–97% per-step success recently reported for positional carbon donation on silicon, a 1,000-step build without correction essentially never succeeds.
pdf: verification-budget.pdf
doi: 10.5281/zenodo.25271360
orcid: https://orcid.org/0009-0000-1700-0435
---

## Abstract

Atom-by-atom fabrication loses yield exponentially with the number of steps: at the 84–97% per-step success recently reported for positional carbon donation on silicon, a 1,000-step build without correction essentially never succeeds. We ask how good in-process inspection and repair must be to make such builds feasible. Using a standard inspect-and-repair chain with per-step success p, detection probability d, repair success r, false-alarm rate f and repair-induced damage δ, we derive the per-step escape probability and closed-form requirements on the detection–repair product d·r. For a 1,000-step build to succeed half the time, d·r must reach 97.8%, 99.1% and 99.6% at p = 0.97, 0.93 and 0.84, against p ≥ 99.93% without inspection. Each additional nine in d·r multiplies the buildable length by about ten. False alarms are tolerable only if spurious repairs rarely damage good sites: at p = 0.93, f·δ must stay below about 3.5 × 10⁻⁴. A two-state tip model shows that degradation which lowers only the success rate costs little yield, but degradation that also weakens detection makes budgets computed from averaged rates badly optimistic, overstating a 1,000-step yield by up to 17 times in our examples. We compile the relevant parameters reported from 2018 to 2026 with evidence tiers, find that d, r and δ have not been measured as probabilities, and propose a short reporting checklist for fabrication experiments. The model is standard; the contribution is the requirements it implies for scanning-probe fabrication and the measurements still missing.

## I. Introduction

Scanning-probe methods can now change matter one site at a time. Hydrogen depassivation lithography writes dangling-bond patterns on H-Si(100) with automated detection and repair of errors [5], reviewed in [7], and in 2026 positional mechanosynthesis transferred carbon from designed molecular tools to silicon and built short carbon chains step by step [3], [4]. Every such step can fail. Without correction, the probability that an N-step build succeeds is p^N^, a relationship CBN Nano's own patent states directly as "Reliability^#Reactions^ = Yield" [1]. Their later patents claim build sequences that are "determined capable" of a desired reliability and conditional sequences that correct errors [2], but do not model imperfect detection, false alarms or damage caused by repair.

The mathematics of inspection and rework is standard in manufacturing [8], [9] and has been applied to robotic trial-and-error assembly [10]; biology's kinetic proofreading reaches error rates far below equilibrium discrimination by spending energy on checking [11], [12]. What is missing is the application to positional atomic fabrication, filled with the parameters experiments now report.

We ask: given today's per-step success rates, how good must inspection and repair be for builds of 10² to 10⁴ steps? This paper contributes:

1. closed-form requirements on detection, repair and false alarms for a target yield;

2. an audit of the relevant parameters reported from 2018 to 2026, each with an evidence tier;

3. a short checklist of what fabrication experiments should report so these requirements can be checked;

4. a two-state tip model showing that degradation which also weakens detection makes averaged budgets badly optimistic.

## II. Model

Each of N steps runs the same cycle (Fig. 1): an attempt that succeeds with probability p, an inspection, and an action. A correct placement passes inspection with probability 1 − f; with probability f it raises a false alarm, and the repair it triggers damages the good site, undetected, with probability δ. An error is detected with probability d; repair then succeeds with probability r, restoring the state before the step so the step can be retried, and otherwise leaves a defect. A missed error becomes an escaped defect.

![The step cycle: an attempt, an inspection, and four outcomes, of which only a caught error gets another try](verification-budget-figure-1.png)
*Fig. 1.* The step cycle. Green ends the step cleanly; red is an escaped defect. A false alarm costs a repair on a good site, which can itself cause a hidden defect.

Summing over retries, the probability that a step completes cleanly is

s = p(1 − fδ) / [1 − (1 − p)dr]

and the per-step escape probability is

ε = 1 − s = [(1 − p)(1 − dr) + pfδ] / [1 − (1 − p)dr]

With independent steps, the build yield is Y = s^N^ ≈ exp(−Nε). A target yield Y∗ therefore requires

ε ≤ ε∗ = 1 − Y∗^1/N^ ≈ −ln Y∗ / N

With no false-alarm damage (fδ = 0), this gives a closed-form requirement on the detection–repair product:

dr ≥ [(1 − p) − ε∗] / [(1 − p)(1 − ε∗)]

The expected number of attempts per step is 1/[1 − (1−p)dr], and with attempt, inspection and repair times t_a, t_i and t_r, the expected time per step is

T = [t~a~ + t~i~ + (pf + (1 − p)d)t~r~] / [1 − (1 − p)dr]

**Assumptions.** Steps are independent; p, d, r, f and δ are constant across steps; a failed repair ends the build or leaves a defect that counts against yield; inspection does not itself damage the structure. Section IV.F relaxes independence for tip degradation; Section VI discusses other correlations.

## III. Parameters

Table I collects what experiments from 2018 to 2026 report for each parameter. Per-step success is now measured; detection, repair success and repair damage are not measured as probabilities anywhere we could find. Tiers: *verified* (reported directly as the quantity we need), *estimated* (reported for a related quantity), *extrapolated* (modeled or aspirational).

*Table I. Parameter sources*

| Parameter                        | Reported value                                                                                                                                                                                                                                                                                                  | Source | Tier and caveat                                                                                                                                   |
|:---------------------------------|:----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|:-------|:--------------------------------------------------------------------------------------------------------------------------------------------------|
| p, mechanosynthesis              | 184/197, 71/73, 45/49 and 27/32 for four carbon-donation steps (0.93, 0.97, 0.92, 0.84; Wilson 95% intervals 89–96, 91–99, 81–97, 68–93%)                                                                                                                                                                       | [3]  | Verified; each conditional on a prepared precursor, at 4 K; preprint                                                                              |
| Side reaction                    | Of 351 interactions: H abstraction 9 (3%, as reported), undesired C₂ product 4 (derived: 351 − 327 − 9 − 11), other outcomes 11                                                                                                                                                                                 | [3]  | Verified; one failure channel                                                                                                                     |
| p, H abstraction                 | 27 of 28 trials at zero bias removed a single hydrogen (Wilson 95%: 82–99%). Of those 27, 20 were on-target and 7 off-target, so the on-target rate is 20 of 28 (53–85%). For a two-site pattern: first site 27 of 28, second 24 of 24; the desired configuration in 21 of 24 attempts, with 3 of 24 off-target | [19] | Verified; 4.4 K; preprint. Two-site counts from Fig. S13, Supplementary Sec. 10.                                                                  |
| p, Si abstraction                | 63 of 63 at 4 K and 100 of 100 at 77 K with a redesigned tool (Wilson 95% lower bounds: 94% and 96%)                                                                                                                                                                                                            | [4]  | Verified as reported; no failures observed, so the counts give only a lower bound; preprint                                                       |
| p, earlier donation tool         | 107 of 197 interactions (about 54 ± 7%)                                                                                                                                                                                                                                                                         | [4]  | Verified; shows how strongly p depends on tool design                                                                                             |
| Sequence length today            | with vertical-only approach paths, selectivity of about 40–60% and about 5 or fewer sequential interactions                                                                                                                                                                                                     | [4]  | Reported by the authors; depends on the interaction site                                                                                          |
| Probe preparation                | preparing a crystalline probe apex took "a few hours to a month" with an in-situ method the authors abandoned for silicon probe chips (Supplementary Section 6); each tool molecule performs one reaction                                                                                                       | [19] | Reported; a setup cost outside the per-step time model                                                                                            |
| p, lithography (structure level) | about 35% without realignment; above 85% with moderate active realignment                                                                                                                                                                                                                                       | [5]  | Estimated; for a particular structure, not per site                                                                                               |
| f, false detection               | "well below 0.5%"; most runs had none                                                                                                                                                                                                                                                                           | [5]  | Verified, for current-signature detection                                                                                                         |
| Tip stability                    | on the order of 10 dangling bonds before minor tip modification                                                                                                                                                                                                                                                 | [5]  | Estimated; the same passage says efficiency is not particularly sensitive to minor tip changes, so this sets the pessimistic end of a (Sec. IV.F) |
| Repair capacity                  | average 3 (maximum 5) bonds repassivated per tip hydrogen load; about 1 s per automated attempt, repeated until success                                                                                                                                                                                         | [5]  | Verified; per-attempt success r not reported                                                                                                      |
| Repair side effects              | closer approach increases tip changes                                                                                                                                                                                                                                                                           | [5]  | δ not quantified                                                                                                                                  |
| d, surface classification        | Dice score 0.86 over 7 classes                                                                                                                                                                                                                                                                                  | [6]  | Not a detection probability; no false-positive or false-negative rates                                                                            |
| d, tip-state detection           | 97% degraded-tip identification; above 99% with majority voting                                                                                                                                                                                                                                                 | [18] | Estimated; classifier figures that mix precision and accuracy, not a per-check detection probability q for tip state                              |
| c, tip reconditioning            | repeated until a sharp tip registers; two examples needed 4 and 3 events                                                                                                                                                                                                                                        | [18] | No success rate reported; the process typically must be repeated many times                                                                       |
| Unwanted depassivation           | about 10⁻⁶ at about 0.47 nm from the exposed site (model)                                                                                                                                                                                                                                                       | [15] | Extrapolated; vendor model                                                                                                                        |
| Placement precision              | ±1 lattice site, for tip-induced phosphorus incorporation (Sec. 4.2 of the roadmap)                                                                                                                                                                                                                             | [14] | Estimated                                                                                                                                         |
| Aspirational error rate          | below 10⁻¹⁴ per placement                                                                                                                                                                                                                                                                                       | [16] | Extrapolated; a target, not data                                                                                                                  |

## IV. Results

### A. Without inspection, long builds fail

At the measured step yields, uncorrected builds collapse quickly. The four-step chain reported in [3] already succeeds only about 70% of the time end to end: 0.704 from the reported counts (Table I), with a 95% interval of 0.53–0.78 under a uniform prior. Most of that uncertainty comes from the last step's 32 attempts, and because each yield is conditional on a prepared precursor, the product only approximates the end-to-end rate. CBN reports the practical consequence directly: with vertical-only approach paths, selectivity of about 40–60% held sequences to about five or fewer interactions, and a redesigned tool then abstracted silicon in 63 of 63 attempts [4]. For N = 1,000, Y = p^N^ is about 6 × 10⁻¹⁴ at p = 0.97, 3 × 10⁻³² at 0.93 and 2 × 10⁻⁷⁶ at 0.84. A 50% yield without inspection would need p ≥ 0.99309, 0.999307 and 0.999931 for N = 10², 10³ and 10⁴.

### B. Required detection and repair

*Table II. Minimum d·r (%) for a target build yield of 0.5 or 0.9, with fδ = 0*

| Y∗ | p    | N = 100 | N = 1,000 | N = 10,000 |
|:----|:-----|:--------|:----------|:-----------|
| 0.5 | 0.97 | 77.51   | 97.76     | 99.78      |
| 0.5 | 0.93 | 90.76   | 99.08     | 99.91      |
| 0.5 | 0.84 | 96.35   | 99.64     | 99.96      |
| 0.9 | 0.97 | 96.59   | 99.66     | 99.97      |
| 0.9 | 0.93 | 98.60   | 99.86     | 99.99      |
| 0.9 | 0.84 | 99.45   | 99.94     | 99.99      |

Because the requirement is on the product d·r, a weak detector cannot be rescued by excellent repair, or the reverse: 99% detection with 99% repair gives only 98.0%.

### C. Buildable length

*Table III. Steps buildable at 50% yield, N₅₀ = ln 2 / (−ln s), with fδ = 0*

| d·r               | p = 0.84 | p = 0.93 | p = 0.97 |
|:------------------|:---------|:---------|:---------|
| 0 (no inspection) | 4        | 10       | 23       |
| 0.9               | 37       | 93       | 225      |
| 0.99              | 365      | 922      | 2,242    |
| 0.999             | 3,640    | 9,210    | 22,413   |
| 0.9999            | 36,391   | 92,090   | 224,118  |

Each additional nine in d·r multiplies N₅₀ by about ten, while improving p from 0.93 to 0.97 multiplies it by about 2.4. For long builds, checking is the stronger lever.

### D. False-alarm budget

False alarms cost nothing unless spurious repairs damage good sites. Splitting the error budget equally at p = 0.93 and N = 1,000 (so d·r ≥ 99.54%), the false-alarm term requires f·δ ≤ 3.5 × 10⁻⁴. The reported false-detection rate of under 0.5% [5] therefore fits only if a spurious repair damages a good site less than about 6.9% of the time. δ has not been measured.

### E. Time per step

Retries are cheap: at d·r = 0.99, the expected attempts per step are 1.19, 1.07 and 1.03 at p = 0.84, 0.93 and 0.97. Inspection is not, because t_i is paid on every step. The throughput cost of checking is therefore set mainly by t_i relative to t_a, not by how often errors occur. With tip reconditioning (Sec. IV.F), each step also costs E[R]·t_c, where E[R] is the expected number of reconditionings per step and t_c the time of one. No paper reports t_a, t_i or t_c for mechanosynthesis. The nearest measured times come from hydrogen lithography: one automated repassivation attempt, an estimate of t_r, takes about 1 s, and a 62-bond pattern took 250 s to write [5].

### F. Tip degradation and correlated failure

Real tips change during a build [5], so we extend the model with a two-state tip. A good tip (G) degrades with probability a after each attempt. The inspection image also checks the tip: it flags a degraded tip with probability q and a good tip with probability w. A flagged tip is reconditioned away from the build site, which restores a good tip with probability c and is repeated until the check passes [18]. A degraded tip (D) succeeds with p_D < p_G and may detect errors less reliably, d_D ≤ d_G. No published source gives a, c, q or w as probabilities (Table I), so every value here is illustrative.

If degradation lowers only p, it costs reconditionings but little yield. Across the full sweep (3,888 combinations), the two-state yield differs by at most 0.0028 from a one-state model with p and d averaged over the build's attempts. If degradation also lowers detection, the averaged model becomes badly optimistic (Table IV). At a = 0.1 and d_D = d_G/2, it overstates the 1,000-step yield by a factor of 2.2 at p_D = 0.84 and 17 at p_D = 0.5.

*Table IV. Two-state tip at N = 1,000: two-state yield vs. a one-state model with p and d averaged over attempts. Illustrative values: p_G = 0.97, c = 0.9, q = 0.9, w = 0.01, d_G = r = 0.995, f = 0. Ratio = two-state ÷ one-state.*

| p_D  | a    | d_D/d_G | Two-state | One-state, averaged | Ratio | Reconditionings per 1,000 steps |
|:-----|:-----|:--------|:----------|:--------------------|:------|:--------------------------------|
| 0.84 | 0.01 | 1       | 0.7333    | 0.7333              | 1.000 | 21.8                            |
| 0.84 | 0.01 | 0.9     | 0.7188    | 0.7306              | 0.984 | 21.8                            |
| 0.84 | 0.01 | 0.5     | 0.6638    | 0.7196              | 0.923 | 21.8                            |
| 0.84 | 0.1  | 1       | 0.7223    | 0.7223              | 1.000 | 123.6                           |
| 0.84 | 0.1  | 0.9     | 0.5921    | 0.6945              | 0.853 | 123.6                           |
| 0.84 | 0.1  | 0.5     | 0.2693    | 0.5934              | 0.454 | 123.5                           |
| 0.5  | 0.01 | 1       | 0.7301    | 0.7301              | 1.000 | 21.8                            |
| 0.5  | 0.01 | 0.9     | 0.6859    | 0.7273              | 0.943 | 21.8                            |
| 0.5  | 0.01 | 0.5     | 0.5383    | 0.7162              | 0.752 | 21.8                            |
| 0.5  | 0.1  | 1       | 0.6911    | 0.6911              | 1.000 | 124.1                           |
| 0.5  | 0.1  | 0.9     | 0.3714    | 0.6609              | 0.562 | 124.0                           |
| 0.5  | 0.1  | 0.5     | 0.0332    | 0.5528              | 0.060 | 123.7                           |

The reason is that an undetected error needs both a failed attempt and a missed detection, so its rate per attempt is the product (1 − p)(1 − d·r). When both factors worsen together on a degraded tip, the average of that product exceeds the product of the averages. With f = 0 and the same repair success in both states, as in Table IV, the excess per attempt is exactly r·s_G·s_D·(p_G − p_D)(d_G − d_D), where s_G and s_D are the shares of attempts made by each tip state: r times the covariance of p and d. In the most adverse case in our sweep (p_D = 0.5, d_D = d_G/2, a = 0.1, c = 1, w = 0), the degraded tip makes 1.1% of the attempts and 16% of the failed attempts, but 90% of the undetected errors. Reliability engineering treats errors with a shared cause as common-cause failures and notes that ignoring the dependence overestimates reliability [17]. The practical consequence is to check the tip with a method that does not degrade with it, and to set budgets per tip state rather than from averaged rates. Starting from the stationary tip state instead of a good tip changes the 1,000-step yield by at most 0.0012.

### G. Published rates for tip checks and repairs

No tip-check or reconditioning rates have been published for mechanosynthesis tools. The nearest published numbers come from scanning tunnelling microscopes that image with bare metal tips and recondition them automatically. We use them as proxies for three of the tip model's parameters and state what each one assumes.

Krull et al. [20] ran a low-temperature STM autonomously for 86 h, recording 16,002 images at 4.6 K. Their image classifier, tested on 1,937 hand-labelled images, flagged a bad probe in 1,419 of 1,478 cases and a good probe in 61 of 459. Read as the tip check, this gives q = 0.960 (Wilson 95%: 0.949 to 0.969) and w = 0.133 (0.105 to 0.167). The run started 117 conditioning episodes, of which 100 were judged necessary on inspection, and used 562 conditioning actions. The printed mean of 4.93 actions per episode corresponds to 114 episodes that ended with a good image, so one action restored the tip with probability c of about 114/562 = 0.203 (0.172 to 0.238). The count 114 is derived, not printed, and the authors' episode images show 515 actions, a difference we cannot explain. Of 2,002 images that the classifier passed, 12.9% were taken with a bad probe.

Two further results bear on the structure of the model. Diao et al. [21] report that the forward and backward sweeps disagreed in 6.3% of I-V curves, which they attribute to tip changes or to impurities; no counts are given. Cheng et al. [22] treat the tip apex as a hidden state and report two successive bias pulses of 5 V and 1 ms with opposite outcomes: the first produced a multi-apex tip and the second sharpened it. Both support treating the tip state as unobserved and reconditioning as unreliable.

*Table V. The rows of Table IV with d_D/d_G = 1 and 0.5, at the published proxy rates: q = 0.960, w = 0.133, c = 0.203, and a = 0.0062 (100 necessary episodes per 16,002 images, taking one image as one attempt), rounded here; the code uses the exact fractions 1419/1478, 61/459, 114/562 and 100/16002. Other parameters as in Table IV: p_G = 0.97, d_G = r = 0.995, f = 0, N = 1,000.*

| p_D  | d_D/d_G | Two-state | One-state, averaged | Ratio | Reconditionings per 1,000 steps |
|:-----|:--------|:----------|:--------------------|:------|:--------------------------------|
| 0.84 | 1       | 0.7333    | 0.7333              | 1.000 | 189.5                           |
| 0.84 | 0.5     | 0.6618    | 0.7190              | 0.920 | 189.5                           |
| 0.5  | 1       | 0.7299    | 0.7299              | 1.000 | 189.6                           |
| 0.5  | 0.5     | 0.5354    | 0.7155              | 0.748 | 189.5                           |

The yields are within 0.003 of the a = 0.01 rows of Table IV, so the conclusion above is unchanged: averaging is safe when only p differs between the two tip states and optimistic when detection differs too. What changes is the cost. The proxy rates give about 190 reconditioning events per 1,000 steps against 22 in Table IV, and about 157 of the 190 follow a false flag on a good tip. With w = 0.01 and the other proxy rates unchanged, the count falls to 42. At these rates the false-alarm rate of the tip check, not the wear rate, sets the reconditioning load.

These are proxies, not measurements of mechanosynthesis, and four assumptions separate them from the model. First, the tips are bare metal tips used for imaging, not molecular tools. Second, a has no measured counterpart: equating one image with one placement attempt is an assumption. Third, the instrument of [20] starts conditioning only after 10 consecutive bad-probe images, whereas the model checks after every attempt and treats the checks as independent. Fourth, repair actions are not independent trials: the episode lengths in the authors' data have a heavier tail than a constant chance per action would give. The parameters p_D and d_D/d_G remain unmeasured, and they are the ones on which the correlated-failure result depends.

## V. What experiments should report

The thresholds above can only be checked if fabrication papers report a few numbers that are usually left out. We suggest that every positional-fabrication result include:

1. **Attempts, not just successes,** per step type, with the conditions under which each was made (temperature, tip preparation, starting state).

2. **An inspection confusion matrix:** how often inspection flagged a correct step (f) and how often it missed a failed one (1 − d), checked against an independent method.

3. **Repair statistics:** attempts per repair, the fraction that restored the intended state (r), and the fraction that changed a neighboring site or the tip.

4. **Collateral damage from repairs on good sites** (δ), measured directly by deliberately repairing correct sites.

5. **Run lengths between tip changes,** so correlated failures can be modeled.

6. **Times per attempt, inspection and repair** (t_a, t_i, t_r).

Items 2 to 4 decide whether long builds are feasible at all, and none of them is currently reported as a probability.

## VI. Discussion and limitations

**Correlated errors.** Section IV.F models one source of correlation, tip degradation, and finds that it matters mainly through detection: when a worn tip is also checked less reliably, budgets computed from averaged rates are optimistic, and the thresholds in Table II become lower bounds. Other correlations, such as drift, contamination and neighbor-dependent chemistry, are not modeled. The two-state rates a, c, q and w have not been measured; the tip-stability observation in [5] suggests degradation that lowers p is rarer than one per ten placements.

**Proofreading.** Biology reaches low error rates by spending energy on checking rather than by perfect steps [11], [12]. Recent work shows that whether proofreading improves speed and accuracy together depends on the variability of stall times [13], which suggests a non-Markovian extension of this model.

**Relation to prior art.** The exponential-yield argument and the idea of error-correcting build sequences are in CBN Nano's patents [1], [2]. The inspect-and-rework chain is standard [8]–[10]. Our contribution is the inclusion of imperfect detection, false alarms and repair damage, closed-form requirements for positional fabrication, and an audit of the measured parameters.

**Limitations.**

- Apart from the two-state tip of Section IV.F, steps are independent and parameters are constant across steps; all two-state values are illustrative.

- Repair is assumed to restore the exact pre-step state, and inspection to cause no damage.

- The mechanosynthesis yields are conditional on prepared precursors from one group's preprint [3]; the lithography figures are per structure, not per site [5].

- The data underlying [3], [4] and [19] are not public, so every count here is read from the papers' text and figures. The authors invite academic requests for the data.

- d, r and δ are not measured as probabilities, so the thresholds are requirements, not predictions of current capability.

## VII. Conclusion

At today's per-step success rates, atom-by-atom builds beyond a few dozen steps depend on in-process inspection and repair. For 1,000 steps at 50% yield, the detection–repair product must reach 97.8% to 99.6%, depending on step quality, and every further nine buys about ten times more buildable steps. False alarms are affordable only if repairs rarely harm good sites. The numbers that decide feasibility, detection probability, repair success and repair damage, are the ones experiments do not yet report. Measuring them is the most useful next experiment for positional fabrication. Tip degradation is benign when it only lowers success; when it also weakens detection, budgets must be set per tip state, with the tip checked by a method that does not degrade with it.

## Code availability and AI use

**Code.** scripts/verification_budget.py, scripts/tip_states.py and scripts/table_v.py in [github.com/JakPot42/verification-budget](https://github.com/JakPot42/verification-budget) reproduce every number computed in Section IV, with tests; the CBN counts are in data/cbn_build_outcomes.yaml and the Krull et al. counts in data/krull_deepspm_counts.yaml. The code release is archived as doi:[10.5281/zenodo.25271247](https://doi.org/10.5281/zenodo.25271247). The measured parameters in Table I will also be released in mechdb, an open dataset of mechanosynthesis outcome counts.

**AI use.** The model, the code and the text of this paper were developed with AI assistants (Claude and Claude Code), and this statement was drafted with Claude. The checks were these. Every number computed in Section IV is produced by the released code and fixed by its tests, which also compare the closed forms with attempt-by-attempt calculations, seeded Monte Carlo runs and, for Table V, a second implementation that shares no code with the first. The counts taken from other papers were checked against their full texts. Every reference was checked to exist with the authors, title and publication details given, and the quoted patent text was checked against the patents. These checks found and corrected one rounded table entry and one reconditioning count before release. The author directed the work and is responsible for its content.

## References

1. R. A. Freitas Jr. and R. C. Merkle, US Patent 9,244,097, "Mechanosynthetic tools for a atomic-scale fabrication" [sic], 2016; now assigned to CBN Nano Technologies. [PDF](https://image-ppubs.uspto.gov/dirsearch-public/print/downloadPdf/9244097)

2. D. G. Allis et al., US Patents 10,197,597 and 10,309,985, "Build sequences for mechanosynthesis," 2019; assigned to CBN Nano Technologies. [PDF](https://image-ppubs.uspto.gov/dirsearch-public/print/downloadPdf/10197597)

3. M. Cowie et al., "Atomically precise mechanosynthesis of carbon structures on hydrogenated Si(100) by inverted-mode STM," [arXiv:2605.27250](https://arxiv.org/abs/2605.27250), 2026.

4. B. Blue et al., "Towards atom-by-atom fabrication: mechanosynthetic donation and abstraction," [arXiv:2606.13876](https://arxiv.org/abs/2606.13876), 2026.

5. R. Achal et al., "Lithography for robust and editable atomic-scale silicon devices and memories," [*Nature Communications* 9, 2778 (2018)](https://www.nature.com/articles/s41467-018-05171-y).

6. M. Rashidi et al., "Deep learning-guided surface characterization for autonomous hydrogen lithography," *Machine Learning: Science and Technology* 1, 025001 (2020).

7. J. Pitters et al., "Atomically precise manufacturing of silicon electronics," [*ACS Nano* 18, 6766–6816 (2024)](https://pubs.acs.org/doi/10.1021/acsnano.3c10412).

8. C. H. Stapper, A. N. McLaren and M. Dreckmann, "Yield model for productivity optimization of VLSI memory chips with redundancy and partially good product," *IBM Journal of Research and Development* 24, 398–409 (1980).

9. I. Koren and Z. Koren, "Defect tolerance in VLSI circuits: techniques and yield analysis," *Proceedings of the IEEE* 86, 1819–1838 (1998).

10. J. Watson and N. Correll, "Optimal decision making in robotic assembly and other trial-and-error tasks," [arXiv:2301.10846](https://arxiv.org/abs/2301.10846), 2023.

11. J. J. Hopfield, "Kinetic proofreading: a new mechanism for reducing errors in biosynthetic processes requiring high specificity," *PNAS* 71, 4135 (1974).

12. J. Ninio, "Kinetic amplification of enzyme discrimination," *Biochimie* 57, 587 (1975).

13. A. Biswas and L. Mahadevan, "When proofreading improves both speed and accuracy," [arXiv:2606.12795](https://arxiv.org/abs/2606.12795), 2026.

14. S. R. Schofield et al., "Roadmap on atomic-scale semiconductor devices," [arXiv:2501.04535](https://arxiv.org/abs/2501.04535); Nano Futures (2025), doi:10.1088/2399-1984/ada901.

15. Zyvex Labs, ["Physics of Zyvex Litho 1"](https://www.zyvexlabs.com/apm/products/zyvex-litho-1/physics-of-zyvex-litho-1/).

16. K. E. Drexler, "Integrated nanosystems for directed assembly of diverse atomically precise building blocks," [keynote presentation, US Department of Energy](https://www.energy.gov/sites/default/files/2016/06/f33/Keynote%20presentation%20-%20Drexler.pdf), dated 5 August 2015, posted 2016.

17. A. Mosleh, D. M. Rasmuson and F. M. Marshall, "Guidelines on Modeling Common-Cause Failures in Probabilistic Risk Assessment," NUREG/CR-5485, U.S. Nuclear Regulatory Commission, November 1998.

18. M. Rashidi and R. A. Wolkow, "Autonomous scanning probe microscopy in situ tip conditioning through machine learning," ACS Nano 12, 5185 (2018); arXiv:1803.07059.

19. E. Barrera et al., "Inverted-mode scanning tunneling microscopy for atomically precise fabrication," arXiv:2512.24431, 2025.

20. A. Krull, P. Hirsch, C. Rother, A. Schiffrin, and C. Krull, "Artificial-intelligence-driven scanning probe microscopy," Communications Physics 3, 54 (2020). doi:10.1038/s42005-020-0317-3.

21. Z. Diao, K. Ueda, L. Hou, F. Li, H. Yamashita, and M. Abe, "AI-equipped scanning probe microscopy for autonomous site-specific atomic-level characterization at room temperature," Small Methods 9, 2400813 (2025); arXiv:2404.11162.

22. S. Cheng, M. Xu, C. Candelora, and I. Zeljkovic, "Unmodeled states and uncertain action outcomes in agentic scanning tunneling microscopy," arXiv:2609.27302 (2026).
