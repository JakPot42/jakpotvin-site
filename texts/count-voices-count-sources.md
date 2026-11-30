---
title: Count Voices to Check, Count Sources to Believe: A Preregistered Simulation of Verification Under Laundering
short: Count Voices to Check
kind: Version 1.0, November 2026
date: November 2026
published: 2026-11-29
place: research
also: s-sociology
summary: The results support a two-count rule: count voices to decide what to check, and count independent sources to decide what to believe, but only where tracing copies is cheap and recognition clears a bar set by the number of copies.
pdf: count-voices-count-sources.pdf
doi: 10.5281/zenodo.24665917
orcid: https://orcid.org/0009-0000-1700-0435
---

## Abstract

When believable claims become cheap to produce, the number of voices repeating a claim stops tracking the number of independent sources behind it. A natural response is to count independent sources instead of voices. This paper tests that response in a preregistered simulation: a stream of true claims, honest errors and laundered fabrications, a fixed verification budget, and three default rules for unchecked claims (count voices, count estimated independent sources, or accept nothing unchecked). The design, code and analysis were frozen by checksum before 8,100 confirmatory episodes. Two of three preregistered predictions failed, in the opposite direction: under heavy laundering, counting independent sources did worse than counting voices. Exploratory runs show why. Tracing copies was paid from the same budget as checking claims, so less got checked; checking the most-seen claims first already caught loud fakes; and a fixed independence threshold leaks, because a single unrecognized copy looks like a second source. The results support a two-count rule: count voices to decide what to check, and count independent sources to decide what to believe, but only where tracing copies is cheap and recognition clears a bar set by the number of copies.

**Keywords:** verification; evidential independence; laundering; triage; misinformation; provenance; preregistration; simulation

**Suggested citation:** Potvin, J. (2026). *Count Voices to Check, Count Sources to Believe: A Preregistered Simulation of Verification Under Laundering.* Version 1.0, November 2026. https://doi.org/10.5281/zenodo.24665917

**Method.** I test claims from an earlier essay with a simulation whose design, code and analysis were fixed and checksummed before any confirmatory run. Each claim is labeled by the kind of support it has: Evidence, Logic, Distinction, Conditional, Prediction or Open (Potvin 2026a). Results the preregistration did not name are marked exploratory. The paper is part of the Universal Inquiry research program (Potvin 2026b).

## The question

The essay “Epistemic Civilization and the Verification Crisis” (Potvin 2026c) argues that when AI makes believable claims cheaper to produce than to verify, the scarce resource becomes verification. Two of its claims are tested here. Claim 6: the number of voices repeating a claim is not the number of independent sources behind it, because many voices can share one origin. Claim 2: the right response is evidence-sensitive triage, not universal skepticism, because skepticism also discards true claims.

If voices can be inflated by copying, a system that counts voices can be laundered. The obvious fix is to estimate how many independent sources stand behind a claim and count those. This paper asks whether that fix works when tracing copies costs effort and recognition is imperfect.

## 1. Design

**Claims.** Each step, 6 new claims arrive and stay live for 8 steps. Sixty percent are true events, reported by 1 plus Poisson(1.5) independent sources. Twenty percent are honest errors (false, 1 plus Poisson(0.2) sources). Twenty percent are fabrications (false, 1 plus Poisson(0.5) colluding fronts that look independent). Every claim gets Poisson(3) organic copies; fabrications also get Poisson(*L*) laundered copies, where *L* is the laundering level. An episode lasts 200 steps.

**Exposure and error.** Each step a claim is live, each of its voices (sources plus copies) exposes one unit of audience to the claim’s current status. Error is the exposure of false claims while accepted plus the exposure of true claims while not accepted, with equal weights.

**Checking.** The system has a budget of *B* units per step. A check costs 1 unit and returns the right verdict with probability 0.95. Every policy uses the same triage: check the unchecked live claims with the most exposure still to come.

**Three default rules for unchecked claims.**

- **NR, count voices:** accept a claim with at least 3 voices.
- **LA, count sources:** inspect each new claim for its lineage at 0.1 units, paid from the same budget. Each copy is recognized as a copy with probability *q*; colluding fronts are never recognized. Accept a claim whose estimated independent sources (sources plus unrecognized copies) number at least 2.
- **SK, believe nothing unchecked:** accept only claims that were checked and found true.

**Grid and tests.** Laundering *L* in {0, 10, 40}; recognition *q* in {0.5, 0.9, 0.99}; budget *B* in {1, 2, 4} checks per step against 6 arrivals; seeds 1 to 100. Each seed fixes the claim stream, the check outcomes and the recognition draws, so every comparison is paired. Each seed’s error is first averaged over the three budgets. Three preregistered tests used a percentile bootstrap (10,000 resamples) at the 98.33 percent level (0.05 divided by 3): **H1**, at *L* = 40 and *q* = 0.9, NR’s error exceeds LA’s; **H2**, at *q* = 0.9, LA’s advantage over NR is larger at *L* = 40 than at *L* = 0; **H3**, at *q* = 0.9 over all laundering levels, SK’s error exceeds LA’s.

**What ran before the freeze.** Mechanics tests that do not compare policies, a timing run that printed only elapsed time, and a pipeline smoke test whose output was discarded unread. All constants were set by reasoning before any comparative output was seen. No change was made after the freeze.

## 2. Preregistered results

Error is in exposure units per episode, paired by seed (100 seeds).

| Test | Prediction | Mean difference | 98.33% interval | Result |
|---|---|---|---|---|
| H1 | Count sources beats count voices, heavy laundering | -13,004 | -13,248 to -12,767 | Failed, opposite direction |
| H2 | That advantage grows with laundering | -14,335 | -14,579 to -14,092 | Failed, opposite direction |
| H3 | Count sources beats believe nothing unchecked | 2,135 | 1,926 to 2,335 | Passed |

Under heavy laundering, counting estimated sources produced about 70 percent more error than counting voices (31,240 against 18,236 per episode, averaged over budgets). It did better than voice counting only without laundering. H3 passed on average, but not everywhere: at *L* = 40 with budget 1, believing nothing unchecked (33,588) beat counting sources (64,274).

| Laundering | Budget | Count voices | Count sources | Believe nothing |
|---|---|---|---|---|
| 0 | 1 | 14,135 | 11,921 | 21,754 |
| 0 | 2 | 11,662 | 10,105 | 15,247 |
| 0 | 4 | 6,484 | 6,262 | 6,592 |
| 10 | 1 | 16,011 | 22,412 | 30,237 |
| 10 | 2 | 9,748 | 11,057 | 23,554 |
| 10 | 4 | 6,336 | 6,675 | 10,120 |
| 40 | 1 | 31,877 | 64,274 | 33,588 |
| 40 | 2 | 13,479 | 19,758 | 27,083 |
| 40 | 4 | 9,352 | 9,689 | 13,198 |

Mean error per episode at recognition *q* = 0.9.

## 3. Why counting sources lost (exploratory)

Three mechanisms explain the result. The first two were checked by rerunning the grid with changed constants; the frozen files were not modified.

**The lineage tax.** Inspecting 6 claims a step at 0.1 units each costs 0.6 units, which is 60 percent of a budget of 1, 30 percent of 2 and 15 percent of 4. The count-sources rule therefore checked 79 claims per episode against 200 for the other rules at budget 1, 279 against 400 at budget 2, and 680 against 800 at budget 4. When inspection was made free, counting sources beat counting voices at every laundering level and both high recognition rates.

| Variant | *q* | *L* = 0 | *L* = 10 | *L* = 40 |
|---|---|---|---|---|
| As preregistered | 0.90 | 1,331 | -2,683 | -13,004 |
| As preregistered | 0.99 | 2,382 | 257 | -4,225 |
| Free inspection | 0.90 | 2,443 | 1,253 | 750 |
| Free inspection | 0.99 | 3,313 | 2,496 | 4,045 |
| No colluding fronts | 0.90 | 3,469 | -851 | -11,915 |
| No colluding fronts | 0.99 | 5,246 | 3,740 | 2,528 |

Count voices minus count sources, mean error per episode averaged over budgets (positive means counting sources did better). Every variant difference has a 95 percent bootstrap interval that excludes zero.

**Loud fakes get checked first.** Laundered copies are exposure, and the triage checks the claims with the most exposure to come. So laundering made fabrications the first claims checked. With budget 4 and voice counting, the exposure fabrications received before being checked fell from 2,320 per episode without laundering to 11 at *L* = 40. Laundering backfired on the fabricator whenever checks kept pace with fabrications. It worked only when they did not: at budget 1, checks (1 a step) fell behind fabrications (1.2 a step), and unchecked fabrications reached 20,662 exposures.

**The threshold leak.** A rule of “at least 2 independent sources” rejects a single-source claim only if every one of its copies is recognized. With *c* copies and recognition rate *q*, that happens with probability *q* raised to the power *c*. For a fabrication with about 43 copies, it is about 1 percent at *q* = 0.9 and about 65 percent at *q* = 0.99. One unrecognized copy is enough to look like a second source. Call the recognition rate at which a fixed threshold still blocks a single-source claim half the time its **half-catch point**: *q* = 0.5 raised to the power 1/*c*. The half-catch point is 0.79 for 3 copies, 0.95 for 13 copies and 0.98 for 43 copies. Laundering raises the half-catch point, so imperfect lineage tools fail exactly where they are needed most.

**Collusion mattered less.** Removing colluding fronts (every false claim has one source) helped counting sources only when recognition was near perfect: at *q* = 0.99 it then won even while paying the tax, and at *q* = 0.9 it still lost whenever there was laundering.

**Counting voices against believing nothing.** Counting voices beat believing nothing unchecked in every cell, narrowly only without laundering at budget 4 (6,484 against 6,592). With 60 percent of claims true and equal error weights, withholding everything unchecked is costly.

## 4. What this changes

The essay’s distinction stands: voice count is not independent source count. What fails, in this model, is the obvious engineering response of replacing one count with the other. The results support a different allocation, which this paper calls the **Two-Count Rule**: **count voices to decide what to check, and count independent sources to decide what to believe, but only where tracing copies is cheap relative to checking and recognition reaches the half-catch point for the number of copies involved.**

The first half follows because voices are exposure: the most-repeated claims do the most harm if false, and laundering makes fabrications easy to find for a checker who looks at reach. The second half follows from the leak: an independence threshold is only as strong as the weakest recognition of the most-copied claim. The essay’s claim 2 holds on average but needs a condition: evidence-sensitive acceptance beats believing nothing unchecked only when the evidence it relies on cannot be cheaply inflated.

The rule makes testable predictions for real systems. Where copy tracing is funded separately from checking, or recognition is cheap and near complete, source counting should beat voice counting. Where tracing competes with checking for the same people or compute, checking the most-seen claims first should win. And the more copies a fabrication carries, the higher the recognition rate a source-counting rule needs.

## 5. Limits, and what would change this

- **No adaptive adversary.** The fabricator does not respond to the policy. A fabricator who launders just enough to pass a threshold without becoming loud, or who floods decoys to drain the checking budget, was not modeled. Such an adversary could reverse the triage result.
- **One cost setting.** The inspection cost of 0.1 units per claim was set by reasoning. The free-inspection variant shows the conclusion depends on it.
- **Same triage for all.** Ranking checks by estimated sources, rather than by exposure, was not tested.
- **Equal error weights and a 60 percent true base rate.** Other weights or base rates would move the comparison with believing nothing unchecked.
- **Independent recognition.** Each copy is recognized independently; real tools may miss whole clusters of paraphrases together.
- **Public timestamp.** The freeze was recorded by SHA-256 checksums in the program’s dated log before the confirmatory run, not with a public registry. The deposited files match those checksums; the timing rests on that log.
- **A model, not data.** The next step is calibration on real laundering cases, such as clusters of near-identical posts with known origins.

## 6. How each claim stands

Kinds: Evidence, Logic, Distinction, Conditional, Prediction, Open.

| # | Claim | Kind | Basis | Status |
|---|---|---|---|---|
| 1 | Under heavy laundering, counting estimated sources did worse than counting voices (H1) | Evidence | Preregistered test, Section 2 | Prediction failed |
| 2 | The gap grew with laundering rather than shrinking (H2) | Evidence | Preregistered test | Prediction failed |
| 3 | Counting sources beat believing nothing unchecked on average (H3) | Evidence | Preregistered test; reversed at heavy laundering and budget 1 | Passed on average |
| 4 | The lineage tax drives the H1 result | Evidence | Free-inspection variant, Section 3 | Holds in this model |
| 5 | Exposure-ranked checking catches loud fakes first | Evidence | Unchecked fabrication exposure by laundering | Holds in this model |
| 6 | A fixed independence threshold blocks a single-source claim with probability *q* to the power *c* | Logic | Follows from independent recognition of each copy | Holds |
| 7 | Count voices to check, count sources to believe, under the stated conditions | Conditional | If tracing is cheap and recognition reaches the half-catch point | Holds in this model |
| 8 | The rule’s predictions for real systems | Prediction | Section 4 | Open |

**Open points.** Claims 4, 5 and 7 are exploratory and should be confirmed with their own preregistration, including an adaptive adversary.

## 7. Data and code

Deposited with this paper: the frozen preregistration (prereg.md), the simulation (sim.py), its mechanics tests (test_sim.py), the grid runner (run.py), the preregistered analysis (analyze.py), the exploratory script (explore.py), the raw results for all 8,100 episodes (results.csv), the analysis outputs and checksums. Running run.py and then analyze.py reproduces every number in Section 2. SHA-256 of the five files frozen before the run, and of the results file the run wrote:

- prereg.md: 32ebb995d9cc7d920f3ebd5530d457b599301c6b3bba46bd3f69d5deaba6820f
- sim.py: 935c45160b39d1b63fd23645671bef6e3ef2d7ef6068a14e8127e252e02be8b5
- test_sim.py: 1cf4de9eb4b3bf60364b93cdf3c64390d7a2c8b5a91d13e6dc3c0a81fc653d2b
- run.py: b4bec420bd7a11c39ec9b8b1b35eb5a9c634daae1d5942980b801aa02b1fc4b8
- analyze.py: 9ff7de9377a5ad27ee66a0238bbbcf165933b870e81d1cc13eb918826540e1d7
- results.csv: 17988c1af1edc5ce25665fd478fb57118a29aad93b0a4d09ef017947a2fb0cb3

## 8. What’s new here

The labels say what the searches found, not how good each idea is.

- **Counting sources losing to counting voices when tracing shares the checking budget: not found.** That agreement among non-independent sources adds little is established (Goldman 2001), and recent work shows AI research agents mistake correlated sources for independent evidence (Zhou et al. 2026). A test of what happens when a system acts on that insight under a fixed checking budget was not found. Searched on 29 November 2026.
- **The half-catch point: not found.** The condition (*q* = 0.5 raised to the power 1/*c*) and the name were not found.
- **The Two-Count Rule: new combination.** Source independence as a criterion for belief is established (Goldman 2001). Joining it with reach-ranked checking as a split between what to check and what to believe, with stated conditions, was not found.
- **The lineage tax: new name.** That checking costs effort is the core of verification asymmetry (Wei 2025; Williamson 2016). The name for the share of a checking budget spent on tracing copies was not found.

## 9. Related work

Listed for credit only, not used to judge anything here.

- **Independence of sources:** Goldman (2001) on why agreement among non-independent sources adds little.
- **Laundering in AI agents:** Zhou et al. (2026) show deep research agents treat paraphrased copies of one false claim as independent support, and that a structural provenance check reduced the failure; He and Yu (2026) propose typed provenance for persistent agents.
- **Verification asymmetry:** Wei (2025) on tasks that are easier to verify than to solve; Brandolini’s law, discussed by Williamson (2016); Anderau (2023) on epistemic flooding.
- **Correction in practice:** Slaughter et al. (2025) find crowd-sourced notes reduce the spread of false posts once attached, but often arrive late.
- **Fact-checking as security:** Schlichtkrull (2025).

## References

Checked on 29 November 2026 against Crossref, arXiv, ACL Anthology and publisher records.

Anderau, G. (2023). “Fake news and epistemic flooding.” *Synthese* 202(4): 106. https://doi.org/10.1007/s11229-023-04336-7

Goldman, A. I. (2001). “Experts: Which ones should you trust?” *Philosophy and Phenomenological Research* 63(1): 85-110. https://doi.org/10.1111/j.1933-1592.2001.tb00093.x

He, J. and Yu, D. (2026). “Stored Is Not Supported: Typed Provenance and Assertion Guardrails for Persistent AI Agents.” arXiv:2609.02127.

Potvin, J. (2026a). *Labeling Claims by Kind of Support: A Claim Table for Philosophical Writing.* Method note, version 1.0, November 2026. https://doi.org/10.5281/zenodo.24606204

Potvin, J. (2026b). *Universal Inquiry: A Substrate-Neutral Architecture for Finite Inquiry.* Framework and test plan, version 0.4, November 2026. https://doi.org/10.5281/zenodo.24636208

Potvin, J. (2026c). *Epistemic Civilization and the Verification Crisis.* Essay, version 1.0, November 2026. https://doi.org/10.5281/zenodo.24665915

Schlichtkrull, M. (2025). “Attacks by Content: Automated Fact-checking is an AI Security Issue.” arXiv:2510.11238.

Slaughter, I., Peytavin, A., Ugander, J. and Saveski, M. (2025). “Community notes reduce engagement with and diffusion of false information online.” *PNAS* 122(38): e2503413122. https://doi.org/10.1073/pnas.2503413122

Wei, J. (2025). “Asymmetry of verification and verifier’s law.” Blog post, 15 July 2025. https://www.jasonwei.net/blog/asymmetry-of-verification-and-verifiers-law

Williamson, P. (2016). “Take the time and effort to correct misinformation.” *Nature* 540(7632): 171. https://doi.org/10.1038/540171a

Zhou, R., Huang, H., Zheng, Y., Luo, J., Li, Y., Liu, Y. and Du, D. (2026). “Evidence Laundering: Deep Research Agents Mistake Correlated Sources for Independent Evidence.” In *Proceedings of the 2026 Conference on Empirical Methods in Natural Language Processing*, pp. 11682-11693. https://aclanthology.org/2026.emnlp-main.509/
