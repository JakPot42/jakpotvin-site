---
title: Can a Mind Tell When Its Rules Have Run Out? Two Preregistered Simulations of the Cognitive Horizon Principle
short: Can a Mind Tell When Its Rules Have Run Out?
kind: Version 1.0, November 2026
date: November 2026
published: 2026-11-30
place: research
also: s-philosophy
summary: By the rule fixed in advance, K7 has been demoted to a reminder.
pdf: cognitive-horizon-simulations.pdf
doi: 10.5281/zenodo.24685963
orcid: https://orcid.org/0009-0000-1700-0435
---

## Abstract

The Universal Inquiry Kernel’s seventh principle, K7 or the Cognitive Horizon Principle, says that a finite mind must not infer that a truth is absent merely because it cannot represent it, and that when every model it has keeps failing, the right output is “my model class is inadequate; unresolved”. An earlier simulation built K7 as a small weight on “none of my rules” and found that it barely helped prediction. The essay that reported this named two further tests and fixed in advance what would follow if K7 failed them: demotion from a principle to a reminder. This paper reports both tests as preregistered simulations, reusing the earlier worlds, six kinds of simulated mind and the same learning agent. In Simulation 3, the “none of my rules” signal almost never fired: a plain error alarm reported inadequate models better in all six kinds of mind, and adding new rules when the alarm went off repaired the problem better than adding them on K7’s signal. In Simulation 4, on new seeds, a check for errors that the current rule cannot explain was the best signal for the mind that perceives clearly, but not across kinds of mind, and adding “none of my rules” to the alarm changed no report at all. By the rule fixed in advance, K7 has been demoted to a reminder. Its logical point still holds.

**Keywords:** model misspecification; catch-all hypothesis; anomaly detection; concept drift; Bayesian learning; agent simulation; preregistration; Universal Inquiry

**Suggested citation:** Potvin, J. (2026). *Can a Mind Tell When Its Rules Have Run Out? Two Preregistered Simulations of the Cognitive Horizon Principle.* Version 1.0, November 2026. https://doi.org/10.5281/zenodo.24685963

**Method.** I test predictions stated in an earlier essay with simulations whose design, code and analysis were fixed and checksummed before any confirmatory run. Each claim is labeled by the kind of support it has: Evidence, Logic, Distinction, Conditional, Prediction or Open (Potvin 2026a). Results are reported whether or not they favor the principle being tested. Work by others is credited in its own section and is not used to judge the results.

## The question

The Universal Inquiry Kernel (Potvin 2026b) lists seven principles for any finite inquirer. The seventh, K7, says that a finite intelligence must not infer that reality lacks a truth merely because it cannot currently represent or understand it. As an operating rule, the program asks an inquirer to watch for horizon signals, the first being persistent anomalies that no available model explains, and to output “current model class inadequate; unresolved” when every model in its class keeps failing.

The essay “Kant for Homo erectus?” (Potvin 2026c) reported that K7 had fared poorly. In the program’s first simulation, K7 was built as a 5% weight on “none of my rules”, a hypothesis that predicts every outcome at 50/50. Even in a world built so that the true rule lay outside every agent’s rules, removing it worsened prediction error by no more than about 0.008 (Brier score), and its preregistered prediction failed (Potvin 2026d). The essay named the two tests still owed and fixed what would follow:

If K7 still added nothing when agents are scored on whether they correctly report that their models are inadequate, and when it is paired with a way to generate new rules, it should be demoted from a principle to a reminder.

Simulation 3 runs those two tests. Simulation 4 asks whether a different signal, closer to the wording “persistent anomalies that no available model explains”, does better.

## 1. Design

**Worlds and minds.** Both simulations reuse the first simulation’s code unchanged (Potvin 2026d). Each step, an agent perceives six yes/no features, predicts a yes/no outcome as a probability, and, if it gets feedback, sees the outcome. The outcome follows a hidden rule plus noise. There are five kinds of world: STABLE_CLEAN (5% noise), STABLE_NOISY (25%), SHIFTING (the rule is redrawn about every 150 steps), MISLEADING_START (a different rule for the first 40 steps), and OUT_OF_MODEL (the rule is a majority of three features or an XOR of two, outside the agent’s family of rules). There are six kinds of mind: CLEAR sees all features exactly; NOISY misreads each 15% of the time; PARTIAL sees only four; ALIEN perceives each feature only XORed with the next; SPARSE gets feedback on a quarter of steps; FORGETFUL remembers only 20 steps. Each of the 30 combinations is run 200 times for 600 steps.

**The agent.** All agents are the first simulation’s Kernel agent: it weighs every rule in its family (a feature, its negation, AND or OR of two) at four noise levels from 2% to 30%, reports its full probability, allows a 1% chance per step that the world has changed, and keeps 5% weight on “none of my rules”.

**When is a model class inadequate?** For each run, the true rule in force at the end is compared, over all 64 states of the six features, with every rule in the agent’s family as that agent would perceive the state, sensor noise aside. The class is inadequate if no rule matches. This depends on the mind as well as the world: OUT_OF_MODEL is inadequate for every mind, PARTIAL’s class misses about half of the ordinary rules because they use features it cannot see, and ALIEN’s class can express none of them.

**Signals.** Four signals can report “inadequate”, or trigger repair:

- **NONE:** the weight on “none of my rules” is above 0.5. This is K7 as the first simulation built it.
- **ALARM:** the agent’s mean Brier score over its last 50 scored steps is above 0.20, the first simulation’s existing threshold.
- **BOTH:** NONE or ALARM.
- **PATTERN:** over the last 200 scored steps, the errors of the agent’s most probable rule depend on what it perceives. For each pair of perceived features, a G-test asks whether the error rate is the same in all four combinations of their values; the signal is on when the smallest p-value is below 0.001 divided by the number of pairs, with at least 50 scored steps. Errors of a correct rule under noise that does not depend on the situation should not be patterned, so patterned errors are anomalies the current rule does not explain.

**Repair.** Agents that can repair have a second family of rules ready (XOR of two features, majority of three), which contains the out-of-model rules for minds that perceive the features involved. They add it once, when their signal first comes on, and re-test every rule on their last 50 scored steps (FORGETFUL: its 20). NEVER never adds it; ALWAYS has it from the start.

**Freezing.** Each simulation’s design, predictions, code and analysis were written down and checksummed before the full run, after checks that compare no agents: that the worlds and the agent reproduce the first simulation exactly, that probabilities are valid on debug seeds, and ground-truth counts. Simulation 3 was frozen at 13:00:33 UTC on 30 November 2026 and used the first simulation’s seeds. Simulation 4 was designed after Simulation 3’s results were known, frozen at 13:18:28 UTC the same day, and used new seeds so that its signals were not tested on worlds already seen.

## 2. Simulation 3: K7 as reporter and as trigger

In Simulation 3 the agent without K7 can report inadequacy only through ALARM, since it has no “none of my rules” option. Reports are scored at the final step by balanced accuracy, the mean of the share of inadequate runs reported and the share of adequate runs not reported, so that 0.5 is no better than always saying the same thing. Intervals are 95% bootstrap intervals over runs.

| Test | Prediction | Result |
|---|---|---|
| P1 | NONE reports inadequacy better than ALARM by at least 0.05, in at least 4 of 6 minds | Failed: ALARM better in all 6 |
| P2 | Repair triggered by NONE beats repair triggered by ALARM by at least 0.005 Brier in OUT_OF_MODEL, in at least 4 of 6 minds | Failed: ALARM-triggered repair better in all 6, by 0.013 to 0.101 |
| P3 | Repair triggered by NONE beats never repairing by at least 0.005 in OUT_OF_MODEL, in at least 4 of 6 minds | Failed: 3 of 6 |
| P4 | NONE-triggered repair costs at most 75% of ALWAYS’s hypotheses outside OUT_OF_MODEL, with Brier within 0.005, in at least 20 of 24 cells | Passed: 20 of 24 on cost, 24 of 24 on Brier |

Balanced accuracy of the final report:

| Mind | NONE | ALARM | Difference (95% interval) |
|---|---|---|---|
| CLEAR | 0.50 | 0.73 | -0.23 (-0.27 to -0.20) |
| NOISY | 0.59 | 0.78 | -0.19 (-0.23 to -0.16) |
| PARTIAL | 0.60 | 0.81 | -0.21 (-0.24 to -0.19) |
| ALIEN | 0.67 | 0.93 | -0.26 (-0.28 to -0.25) |
| SPARSE | 0.50 | 0.76 | -0.26 (-0.29 to -0.22) |
| FORGETFUL | 0.50 | 0.76 | -0.26 (-0.30 to -0.23) |

P4 passed mostly because NONE rarely triggered anything. The rule fixed in the essay applies: K7 as built added nothing on either measure it named.

## 3. Simulation 4: which signal does the job?

All four signals were computed on the same agent, with new seeds.

| Test | Prediction | Result |
|---|---|---|
| Q1 | PATTERN reports better than ALARM by at least 0.05, in at least 4 of 6 minds | Failed: 1 of 6 |
| Q2 | BOTH reports better than ALARM by at least 0.02, in at least 4 of 6 minds | Failed: identical in every run |
| Q3 | PATTERN-triggered repair is no more than 0.005 Brier worse than ALARM-triggered in OUT_OF_MODEL, in at least 4 of 6 minds | Failed: 2 of 6 |
| Q4 | PATTERN adds rules needlessly at least 0.10 less often than ALARM, in at least 75% of eligible cells | Passed: 16 of 20 |

Balanced accuracy of the final report:

| Mind | PATTERN | ALARM | Difference (95% interval) |
|---|---|---|---|
| CLEAR | 0.91 | 0.72 | 0.19 (0.15 to 0.23) |
| NOISY | 0.58 | 0.79 | -0.21 (-0.24 to -0.17) |
| PARTIAL | 0.75 | 0.79 | -0.04 (-0.08 to -0.01) |
| ALIEN | 0.69 | 0.94 | -0.25 (-0.27 to -0.23) |
| SPARSE | 0.72 | 0.72 | 0.00 (-0.04 to 0.04) |
| FORGETFUL | 0.50 | 0.81 | -0.31 (-0.33 to -0.28) |

In OUT_OF_MODEL, PATTERN-triggered repair was worse than ALARM-triggered by 0.020 Brier for CLEAR, 0.018 for NOISY, 0.004 for PARTIAL, 0.003 for ALIEN, 0.062 for SPARSE and 0.105 for FORGETFUL. “Needless” in Q4 means adding rules in a run whose final rule was in the agent’s family; the four cells that failed Q4 were all STABLE_CLEAN, where ALARM added rules needlessly in only 6% to 9% of runs, leaving no room for a 0.10 difference.

By the reading fixed before the run, Q1 failing means that looking for patterned errors is not a better report than a plain error alarm across these kinds of mind, so nothing here is distinctive to K7.

## 4. What drives the results (exploratory)

**The agent explains what it cannot represent as noise.** In OUT_OF_MODEL, the best rule in the agent’s family agrees with the hidden rule on 75% of the 64 states, for both kinds of hidden rule: a single feature for a majority of three, and OR of the same two features for their XOR. With 10% outcome noise that rule is right about 70% of the time. Since the agent allows noise up to 30%, “that rule plus 30% noise” predicts better than “none of my rules” at 50/50, and the weight on “none” stays low. For CLEAR in Simulation 3 its final value had a median of 0.006 and a largest value of 0.163. This was stated in Simulation 3’s preregistration as a note in advance.

**“None of my rules” fired only when the alarm was already on.** In Simulation 4 there was no run of any kind in which NONE was on at the final step and ALARM was off, which is why BOTH and ALARM gave identical reports. This is to be expected: the weight on “none” passes 0.5 only after the agent’s rules have predicted worse than 50/50 for a stretch, and predictions that are no better than 50/50 score a Brier near 0.25, above the alarm’s 0.20.

**A plain error alarm repairs well but cries wolf.** In Simulation 3, the agent that added rules on its alarm ended with the true rule in every OUT_OF_MODEL run for CLEAR, at a Brier of 0.100 against 0.090 for an agent that knows the rule and 0.207 for one that never adds rules. But the alarm also went off at some point in every STABLE_NOISY run, where nothing is wrong: the best possible Brier there is 0.1875, just under the threshold.

**The pattern check is the best signal for a clear perceiver, and fails for others in predictable ways.** For CLEAR, PATTERN reported correctly far more often than ALARM, added rules needlessly in 2% to 8% of runs in the worlds where nothing needed fixing (ALARM: 8% to 100%), and still led to the true rule in 99.5% of OUT_OF_MODEL runs. It costs speed: it first fired at a median of about step 107, against step 20 for ALARM. Its losses came from limits stated before the run. Sensor noise makes a correct AND or OR rule’s errors depend on what is perceived (NOISY). A rule that uses a feature the mind cannot see produces errors unrelated to anything it sees, which look like noise (PARTIAL, ALIEN). Too few remembered or scored steps leave nothing to test (FORGETFUL, SPARSE).

## 5. What this changes

K7 asserts a piece of logic and an operating rule. The logic is untouched: from “I cannot represent X” it does not follow that there is no X, since that would need the premise that one’s representations are complete, which no finite observer can establish (Potvin 2026c). These simulations tested the operating rule, and under the rule fixed in advance it is demoted. They do not show that K7 is false: they show that two ways of building it as a working signal added nothing over a plain error alarm in one toy task. On 30 November 2026 the program moved K7 from the Kernel’s principles to its reminders. The two working signals are kept as tools: an error alarm as the general default, and a check for patterned errors for minds that perceive clearly and remember enough, where it reports more accurately and raises fewer false alarms.

Simulation 4 suggests a restatement that can be tested: **a mind can tell “my model class is inadequate” from “the world is noisy” only by finding structure in its errors, and only for features it perceives cleanly.** No signal based on overall error can separate the two, because heavy noise and an unrepresentable rule can produce the same error rate.

## 6. Limits, and what would change this

- **One implementation of each signal, in one toy task.** Six yes/no features, simple rules, and a fixed new-rule family that happens to contain the hidden rules. Real rule generation searches an open space and is much harder.
- **Who counts as having K7 was a design choice.** Simulation 3 gave the error alarm only to the agent without K7. Because the program lists persistent anomalies as a K7 horizon signal, the alarm could be counted as part of K7. Simulation 4 compares the signals directly so that the result does not depend on that choice.
- **The noise the agent allows.** Because the agent allows noise up to 30%, a rule it cannot represent that is right 70% of the time looks like noise. A lower ceiling would let “none of my rules” win more often, but the noisy world really has 25% noise, so lowering it is not simply a fix.
- **Narrow scoring.** Reports were scored at the final step only, and ALIEN’s balanced accuracy rests on about 40 adequate runs.
- **No independent check.** The same author designed, ran and scored both simulations. The rule for what failure means was fixed in the essay before either was run, but no one independent has checked the designs.
- **Thresholds and windows.** The alarm’s 0.20 came from the first simulation and sits just above the noisy world’s best possible score; at other noise levels it could misfire more. The pattern check’s window (200 steps), minimum (50) and significance level (0.001, divided by the number of pairs) were set by reasoning and not tuned.
- **Ground truth sets sensor noise aside.** For NOISY, patterned errors from misread features count as false alarms, although the agent’s model of “rule plus uniform noise” really is wrong for it.
- **Simulation 4 was designed after seeing Simulation 3.** New seeds protect against testing on the same worlds, not against choosing signals that suit this kind of world.
- **Public timestamp.** The freezes were recorded by SHA-256 checksums in the program’s dated log before the confirmatory runs, not in a public registry. The deposited files match those checksums.
- **What would change the verdict:** a K7 signal that beats a plain error alarm at reporting inadequate models across several kinds of mind, in a task with open-ended rule generation.

## 7. How each claim stands

Kinds: Evidence, Logic, Distinction, Conditional, Prediction, Open.

| # | Claim | Kind | Basis | Status |
|---|---|---|---|---|
| 1 | “I cannot represent X” does not imply “there is no X” | Logic | Needs an unprovable premise of complete representation | Holds |
| 2 | K7 as “none of my rules” reported inadequate models worse than an error alarm, in all six kinds of mind | Evidence | Simulation 3, P1 | Holds in this design |
| 3 | Repair triggered by “none of my rules” was worse than repair triggered by an error alarm | Evidence | Simulation 3, P2 | Holds in this design |
| 4 | “None of my rules” fires only when an error alarm is already on | Evidence | Simulation 4, Q2: no exception in any run | Holds in this design |
| 5 | The agent absorbs an unrepresentable rule as noise when its noise levels reach the best rule’s error | Logic | Likelihood arithmetic; exploratory in Simulation 3 | Holds in this design |
| 6 | A patterned-error check is the best signal for a mind that perceives clearly | Evidence | Simulation 4, Q1 for CLEAR; exploratory otherwise | Holds for one kind of mind |
| 7 | A patterned-error check fails under sensor noise, unseen features and short memory | Evidence | Simulation 4, stated in advance | Holds in this design |
| 8 | K7 is demoted from a Kernel principle to a reminder | Conditional | The rule fixed in Potvin 2026c, applied to claims 2 and 3 | Done, 30 November 2026 |
| 9 | Inadequacy can be told apart from noise only through structure in errors, and only for features perceived cleanly | Prediction | Section 5 | Open in other tasks |

**Open points.** Claims 4 to 7 are each from one design. Claim 9 is the restated hypothesis.

## 8. Data and code

Deposited with this paper as k7-simulations-v1.0.zip: for each simulation, the frozen preregistration, the code (including byte-identical copies of the first simulation’s code), the analysis script, the per-run results, the analysis output, a README and checksums. Running the simulation and then the analysis reproduces every number in Sections 2 and 3; a fresh rerun of each reproduced its outputs byte for byte. SHA-256 of the frozen files (sim1.py is the first simulation’s code, unchanged):

- prereg_sim3.md: e719e75edf988d078d82abdd0aabbfac9ba08655c2d28c9682972e68de2c332b
- sim3.py: f50a61e687764cd5be9ea58056b6d6abd611550c269f52bf72f4a29d2beed40b
- analyze_sim3.py: 04954170abdcd41d71af793c0cf630955bfb8bd0e9aae745669a689d859ea6f6
- prereg_sim4.md: 8e244c542b9a89723541637fffd569f2557d36c42dabbbf726f63e64a1ee35db
- sim4.py: cf675af3c45f55b04122eee149bf3e2870838d37ba9c6c5b988d59b8c70936d7
- analyze_sim4.py: 7fd238862a4179c07f319441415b47c47510795120a4493ab2c9453073d914ff
- sim1.py: e705700f39518e021317b8f628b6d59a090acdd4971aca82b05e801a9995ba60

## 9. What’s new here

Each idea below was searched for prior versions on 30 November 2026. The labels say what the searches found, not how good each idea is.

- **A catch-all hypothesis tested as a detector of an inadequate model class: not found as a simulation.** The catch-all, the complement of every hypothesis seriously proposed, goes back to Shimony (1970) and was formalized for statistical learning by Wenmackers and Romeijn (2016), whose framework Sterkenburg and de Heide (2022) showed can lose the standard guarantee of converging to a true hypothesis. A test of whether such a catch-all, given a likelihood, actually signals inadequacy was not found.
- **A misspecified learner explaining structure as noise: known in substance.** Grünwald and van Ommen (2017) show Bayesian inference going wrong under misspecification. The specific mechanism here, a noise grid wide enough to absorb an unrepresentable rule, is measured, not discovered.
- **Error-rate alarms: known.** Monitoring a learner’s online error rate to detect that its concept has changed is the drift detection method (Gama et al. 2004).
- **Checking whether errors depend on inputs: known.** Model criticism by comparing data with what the model predicts (Box 1980; Gelman, Meng and Stern 1996), searching for slices of data where a model errs (Chung et al. 2019) and finding a model’s confident blind spots by partitioning inputs (Lakkaraju et al. 2017) all do this.
- **Comparing these signals across kinds of perceiver, with each signal’s failure modes: new combination.** That a catch-all can fire only when an error alarm is already on, and that a patterned-error check fails in three predictable ways (sensor noise, unseen features, short memory), were not found stated.

## 10. Related work

Listed for credit only, not used to judge anything here.

- **Catch-all hypotheses and open-minded Bayesianism:** Shimony (1970); Wenmackers and Romeijn (2016); Sterkenburg and de Heide (2022).
- **Misspecification:** Grünwald and van Ommen (2017).
- **Model criticism and posterior predictive checks:** Box (1980); Gelman, Meng and Stern (1996).
- **Drift detection from error rates:** Gama et al. (2004).
- **Finding where a model fails:** Lakkaraju et al. (2017) on unknown unknowns; Chung et al. (2019) on data slices.

## References

Checked on 30 November 2026 against publisher and repository records.

Box, G. E. P. (1980). “Sampling and Bayes’ inference in scientific modelling and robustness.” *Journal of the Royal Statistical Society, Series A* 143(4): 383-430. https://doi.org/10.2307/2982063

Chung, Y., Kraska, T., Polyzotis, N. and Whang, S. E. (2019). “Slice Finder: automated data slicing for model validation.” In *Proceedings of the 35th IEEE International Conference on Data Engineering (ICDE 2019)*. IEEE.

Gama, J., Medas, P., Castillo, G. and Rodrigues, P. (2004). “Learning with drift detection.” In *Advances in Artificial Intelligence, SBIA 2004*, Lecture Notes in Computer Science 3171, pp. 286-295. Springer. https://doi.org/10.1007/978-3-540-28645-5_29

Gelman, A., Meng, X.-L. and Stern, H. (1996). “Posterior predictive assessment of model fitness via realized discrepancies.” *Statistica Sinica* 6(4): 733-807.

Grünwald, P. and van Ommen, T. (2017). “Inconsistency of Bayesian inference for misspecified linear models, and a proposal for repairing it.” *Bayesian Analysis* 12(4): 1069-1103. https://doi.org/10.1214/17-BA1085

Lakkaraju, H., Kamar, E., Caruana, R. and Horvitz, E. (2017). “Identifying unknown unknowns in the open world: representations and policies for guided exploration.” In *Proceedings of the Thirty-First AAAI Conference on Artificial Intelligence*, pp. 2124-2132. https://doi.org/10.1609/aaai.v31i1.10821

Potvin, J. (2026a). *Labeling Claims by Kind of Support: A Claim Table for Philosophical Writing.* Method note, version 1.0, November 2026. https://doi.org/10.5281/zenodo.24606204

Potvin, J. (2026b). *Universal Inquiry: A Substrate-Neutral Architecture for Finite Inquiry.* Framework and test plan, version 0.4, November 2026. https://doi.org/10.5281/zenodo.24636208

Potvin, J. (2026c). *Kant for Homo erectus? Cognitive Horizons and the Limits of Philosophy.* Essay, version 1.0, November 2026. https://doi.org/10.5281/zenodo.24682325

Potvin, J. (2026d). *Universal Inquiry Kernel Simulation Records, Simulations 1 and 2.* Dataset, version 1.0, November 2026. https://doi.org/10.5281/zenodo.24682329

Shimony, A. (1970). “Scientific inference.” In R. G. Colodny (ed.), *The Nature and Function of Scientific Theories*, Pittsburgh Studies in the Philosophy of Science 4. University of Pittsburgh Press.

Sterkenburg, T. F. and de Heide, R. (2022). “On the truth-convergence of open-minded Bayesianism.” *The Review of Symbolic Logic* 15(1): 64-100. https://doi.org/10.1017/S1755020321000022

Wenmackers, S. and Romeijn, J.-W. (2016). “New theory about old evidence: a framework for open-minded Bayesianism.” *Synthese* 193(4): 1225-1250. https://doi.org/10.1007/s11229-014-0632-x
