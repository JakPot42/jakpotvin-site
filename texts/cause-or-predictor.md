---
title: What Distinguishes a Cause from a Predictor? Causal Claims Under Structured Change
short: What Distinguishes a Cause from a Predictor?
kind: Version 1.0, November 2026
date: November 2026
published: 2026-11-29
place: s-philosophy
summary: Causal inquiry is layered across intervention, counterfactuals, mechanism, direction, level and scope, and each layer can come apart from the others.
pdf: cause-or-predictor.pdf
doi: 10.5281/zenodo.24665716
orcid: https://orcid.org/0009-0000-1700-0435
---

## Abstract

What distinguishes a cause from a predictor? This essay argues that the answer is not one relation. Causal inquiry is layered across intervention, counterfactuals, mechanism, direction, level and scope, and each layer can come apart from the others. The essay sets out nine distinctions (among them prediction versus intervention competence, estimation versus identification, and causal contribution versus blame), proposes a Causal Answer Card that makes the assumptions behind a causal answer explicit, and proposes an eight-part Causal Claim Profile in place of a single causal truth score. A scoring rule makes the profile usable, and a worked application to two documented claims, smoking and lung cancer and hormone therapy and heart disease, shows it separating a claim that held from one that randomized trials overturned, though both had strong associational support. Its operational test is that a system understands causation to the extent that its model survives the changes it recommends making to the world. The guiding question shifts from “What is a cause?” to “Which causal claims stay true under the interventions, counterfactuals, abstraction changes and domain shifts that matter for the decision at hand?”

**Keywords:** causation; intervention; counterfactuals; causal identification; actual causation; explanation; causal reasoning in AI; responsibility

**Suggested citation:** Potvin, J. (2026). *What Distinguishes a Cause from a Predictor? Causal Claims Under Structured Change.* Version 1.0, November 2026. https://doi.org/10.5281/zenodo.24665716

**Method.** I check each claim only against measured evidence, logic or plain fact, and I label it by the kind of support it has: Evidence, Logic, Distinction, Conditional or Open. The claim table lists the main claims with their labels; the labeling method is described in Potvin (2026a). The essay is part of the Universal Inquiry research program (Potvin 2026b).

## The question

What distinguishes a cause from a predictor?

**Short answer.** Not one relation. Causal inquiry is layered across intervention, counterfactuals, mechanism, direction, level and scope. A passive observer can often get by on prediction. An agent that changes the world needs to know which predictions stay true **because it acted**. The branch’s operational test is: **a system understands causation to the extent that its model survives the changes it recommends making to the world.** This is a test, not a metaphysical reduction of causation.

## 1. Prediction is not intervention competence

A variable can predict an outcome almost perfectly and still be the wrong place to intervene, for example because it is downstream of the real cause. Low HDL cholesterol predicts heart attacks, yet a genetic variant that raises HDL cholesterol on its own was not associated with a lower risk of myocardial infarction (Voight et al. 2012). Predicting what will be observed and knowing what will happen under an intervention are different competences (Pearl and Mackenzie 2018; Shmueli 2010).

## 2. Estimation is not identification

Data alone do not fix a causal answer. Data plus causal assumptions can **identify** a causal quantity; only then does estimating it answer a causal question (Pearl 2009). Even “change X” can be ambiguous: an intervention on weight could mean exercise, diet, surgery or illness, each with different downstream effects. The branch therefore asks every causal answer to come with a **Causal Answer Card** that states:

| Part | What it states |
|---|---|
| V | The variables and what they mean |
| G | The structural or graph assumptions |
| A | What the intervention actually is |
| Q | The estimand: the exact question being asked |
| D | The design that generated the data |
| T | The target population or domain |
| S | The assumptions that let a result transport to that target |
| U | The remaining uncertainty and how sensitive the answer is to the assumptions |

The workflow is: question, Causal Answer Card, data, estimate, sensitivity analysis, decision. A causal graph is a representation, not a photograph of reality.

## 3. Effects of causes, causes of effects, and actual causes

Asking what effect a cause has (“What does this drug do?”) is a different question from asking what caused a particular effect (“Did this drug cause this patient’s injury?”), and they need different evidence (Dawid, Faigman and Fienberg 2014). Actual causation is also not simple but-for dependence (Lewis 1973; Halpern 2016). In **overdetermination**, two missiles strike an asteroid at once and either alone would have destroyed it; but-for reasoning says neither caused the outcome, which is wrong. In **preemption**, Suzy’s rock breaks a window first and Billy would have thrown only if she had not; Billy’s backup path should not erase Suzy’s actual role. So a one-line counterfactual definition of causation cannot be complete.

## 4. Probabilistic is not noncausal

A cause that only raises the probability of its effect can still be a genuine cause. Evidence about mechanisms and evidence from interventions can complement each other rather than compete (Russo and Williamson 2007).

## 5. Direction, time and the arrow

Causal direction is not the same as temporal order, and neither is the same as a fundamental asymmetry of time. Finding that the relevant microphysics is almost entirely time-symmetric would not erase macro-level intervention relations or asymmetric boundary conditions. Where the causal arrow ultimately comes from remains open (Reichenbach 1956).

## 6. Levels: macro causes survive micro realization

Being realized by microphysical processes does not eliminate macro-level causation. A macro variable can stay stable under intervention and explanatorily useful even though it is realized in many different microscopic ways. Changes in a central bank’s policy rate shift macroeconomic trajectories across countless micro-level realizations, without any irreducible macro force (Woodward 2003; List and Menzies 2009).

## 7. Prediction, causal explanation and other explanation

Prediction is not causal explanation, and causal explanation is not all of explanation. A strong causal explanation often reveals the consequences of interventions, the alternatives that would have made a difference, and the mechanism. But mathematics, symmetries, constraints and structural relations can explain without citing a productive cause.

## 8. Causal language is not causal competence

A system that talks fluently about causes may not reason causally. When formal causal questions were put to language models in natural language across association, intervention and counterfactual questions, the task proved highly challenging for them (Jin et al. 2023), and one analysis argued that such models may recite causal facts from their training text without causal reasoning (Zečević et al. 2023). Both studies tested 2023 models. The branch’s conclusion is about method: AI causal competence should be tested across intervention, counterfactual reasoning, mechanism and transport to new domains, not only by how well a system talks about causes.

## 9. Contribution, responsibility, blame and liability

Causal contribution, responsibility, blame and liability are four different things (Chockler and Halpern 2004). In a disaster involving an AI recommendation, an operator’s approval, a faulty sensor, a regulatory exemption and an unsafe policy, the first step is to reconstruct the causal graph. Control, knowledge and obligations are then judged separately. Being a cause does not automatically make an agent blameworthy.

## 10. The Causal Claim Profile

A causal claim can be described by eight kinds of support rather than by one causal truth score:

| Part | Support |
|---|---|
| A | Associational evidence |
| I | Interventional evidence |
| K | Counterfactual and actual-cause structure |
| M | Mechanism evidence |
| D | Warrant for the direction of causation |
| L | Level and variable specification |
| T | Transport and invariance: where the claim still holds |
| U | Uncertainty and sensitivity to assumptions |

Written compactly, the profile is C = ⟨A, I, K, M, D, L, T, U⟩. Two claims with the same associational evidence can differ greatly on every other part.

### Scoring the profile

A profile is only useful if two people can fill it in the same way. The scoring rule:

- Each part gets a strength of 0, 1 or 2 and a direction: for the claim, against it, or mixed. “Not scored” means the cited evidence does not settle the part; it differs from 0, which means evidence was sought and none was found.
- Every entry cites the evidence behind it. Two scorers work independently from the same evidence file, a third settles disagreements, and agreement is reported as Cohen’s kappa.
- The eight entries are reported side by side and never added up, because strength on one part cannot make up for a missing one.

| Part | 0 | 1 | 2 |
|---|---|---|---|
| A, association | None, or inconsistent | In one design or population | Replicated across designs and populations, or with a dose response |
| I, intervention | None | Quasi-experiments, natural experiments, or removing the exposure | Randomized trials in the target population |
| K, actual cause | None | Population-level attribution, such as risk avoided | Attribution to individual cases, with stated assumptions |
| M, mechanism | None | Intermediate or surrogate evidence | Steps shown in the target system |
| D, direction | Not established | Exposure precedes outcome in prospective data | Also fixed by intervening on or removing the exposure |
| L, specification | The exposure covers interventions with different effects | Defined, with known versions | One well-defined intervention, or a graded dose |
| T, transport | The effect changes across populations in ways the claim does not state | Replicated in several populations | The same across populations, or the claim states its modifiers |
| U, sensitivity | None | Sampling uncertainty only | Robustness to hidden confounding quantified |

### Two real claims scored

The test of a profile is whether it separates claims that a single score would merge. Both claims below had strong associational support. One held; randomized trials overturned the other. The author assigned the scores from the cited sources; a blind second scoring has not yet been done.

| Part | Smoking causes lung cancer | Hormone therapy prevents coronary heart disease (as claimed by 1991) |
|---|---|---|
| A | 2 for: case-control and prospective studies (Doll and Hill 1950, 1954), with a dose response (Doll and Peto 1978) | 2 for: pooled relative risk 0.56 (0.50 to 0.61) across many studies (Stampfer and Colditz 1991) |
| I | 1 for: no randomized trial of smoking, but stopping removes most of the later risk (Peto et al. 2000) | 2 against: no overall benefit in a secondary-prevention trial (Hulley et al. 1998); hazard ratio 1.29 (1.02 to 1.63) in a primary-prevention trial of 16,608 women (Writing Group for the WHI 2002) |
| K | 1 for: stopping before middle age avoids more than 90 percent of the risk attributable to tobacco (Peto et al. 2000) | 0: no attribution of individual cases found |
| M | 2 for: a tobacco-smoke carcinogen binds preferentially at the p53 sites mutated in lung cancer (Denissenko et al. 1996) | 1 for: the expected benefit rested on lipid changes in intermediate-outcome trials and on nonhuman primate studies (Writing Group for the WHI 2002) |
| D | 2 for: smoking recorded before disease, and risk falls after smoking stops (Doll et al. 2004) | 1 for: prospective cohorts were included (Stampfer and Colditz 1991) |
| L | 2 for: graded dose in cigarettes per day (Doll and Peto 1978) | 0 against: “hormone use” mixed different interventions; time since menopause and length of use changed the effect (Hernán et al. 2008) |
| T | 2 for: replicated in Western Europe and North America (Doll et al. 2004) | 0 against: hazard ratio 0.54 (0.19 to 1.51) within 10 years after menopause against 1.20 (0.78 to 1.84) later, interaction P = 0.01 (Hernán et al. 2008) |
| U | 2 for: any hidden factor explaining the association would need to be more common among smokers by at least the observed risk ratio (Cornfield et al. 1959) | Not scored: the cited sources do not settle it |

Both claims score 2 on association, so a score built mostly on association would rate them alike. The profile separates them. With the evidence of 1991 alone, the hormone claim had an empty intervention part and only surrogate evidence on mechanism, where smoking had evidence from removing the exposure, a mechanism shown in lung tissue and a quantified sensitivity bound. Later evidence then turned intervention, specification and transport against the hormone claim. This is one worked application, not a validation; Section 13 sets out the larger test.

### The Causal Answer Card on the same question

The hormone dispute also shows what the card adds. The original cohort comparisons set women currently taking hormones against nonusers. A reanalysis that emulated the trial with observational data (Hernán et al. 2008) stated the card parts that the original question left open:

| Card part | Original comparison | Trial emulation (Hernán et al. 2008) |
|---|---|---|
| A, the intervention | Being a current user | Starting estrogen plus progestin, against not starting |
| Q, the estimand | Association with current use | Intention-to-treat and adherence-adjusted effects of starting |
| D, the design | Users compared with nonusers | A sequence of emulated trials of starters and non-starters |
| T, the target | Not stated | Results given by time since menopause |

Once these were stated, the observational estimate for the first two years after starting (hazard ratio 1.42, 0.92 to 2.20) moved toward the trial’s result, and the authors found that differences in time since menopause and length of follow-up largely explained the remaining gap.

## 11. A test case: the Perfect Predictor and the Bad Controller

The branch’s benchmark case (CAB010) imagines two systems advising a civilization. Oracle P predicts passive observations almost perfectly using every available correlation. Oracle C predicts slightly less well but explicitly models interventions, counterfactuals, mechanisms and domain shifts. In a series of crises, P recommends lowering a blood protein that is downstream of a fatal disease, reads an association between police numbers and crime as a reason to cut police, and drives factory interventions from predictive feature importance that then backfire. C gets each one right because it models what would change under intervention. The case shows that near-perfect passive prediction can coexist with bad intervention policy.

The hard case is when P and C stay observationally identical for a very long time. Then observational performance alone cannot show that C is causally better. That becomes evidentially established only when interventions, counterfactual validation, mechanisms or distribution shifts tell them apart.

## 12. Relationship to Universal Inquiry

The branch requires no change to the Universal Inquiry framework (Potvin 2026b), and it reinforces five of its seven kernel commitments. Interventions can discriminate between models that observational data cannot (discriminating evidence contact). A causal graph is not the world itself (representation and referent are kept separate). Assumptions and scope must stay explicit (scope and uncertainty). A model must be revised when an intervention or a transport to a new domain fails (corrigibility). And current causal variables may not exhaust the possible ways of carving a system into causes (cognitive horizon).

## 13. The stronger question and what to formalize next

The branch moves from “What is a cause?” to: **Which causal claims stay true under the interventions, counterfactuals, abstraction changes and domain shifts that matter for the decision at hand?** The next formal work is:

- Causal Answer Cards;
- systems that are observationally equivalent but diverge under intervention;
- counterfactual benchmarks for preemption and overdetermination;
- causal models that span levels;
- AI tests that run from association through intervention, counterfactuals and mechanism to transport.

## 14. When this analysis should be revised

The branch is complete at version 1.0. It should be reopened if:

1. formal work shows that the Causal Claim Profile is incoherent or redundant;
2. new physics changes the problem of causal direction;
3. an AI system demonstrates a causal competence the analysis is missing;
4. a theory of actual causation materially resolves the current hard cases;
5. research across levels changes the status of macro causation.

Correlation describes what occurs together. Prediction describes what can be anticipated. Causal inquiry asks what stays true when we intervene, change the alternatives, change environments and move between levels of explanation. **Causality is what becomes visible when a model is forced to survive structured change.**

## 15. How each claim stands

Kinds: Evidence, Logic, Distinction, Conditional, Open. Nothing in this essay rests only on opinion.

| # | Claim | Kind | Basis | Status |
|---|---|---|---|---|
| 1 | Prediction is not intervention competence | Distinction | A strong predictor can lie downstream of the cause (Section 1) | Holds |
| 2 | A strong predictor can fail as an intervention target | Evidence | Voight et al. 2012 | Checked |
| 3 | Estimation is not identification | Logic | Data alone do not fix causal structure (Pearl 2009) | Holds |
| 4 | A causal answer should come with a Causal Answer Card | Conditional | If the answer is meant to be checkable | Holds under that aim |
| 5 | The effect of a cause and the cause of an effect are different questions | Distinction | Dawid, Faigman and Fienberg 2014 | Holds |
| 6 | Actual causation is not simple but-for dependence | Logic | Overdetermination and preemption are counterexamples | Holds |
| 7 | A probabilistic cause can be a genuine cause | Distinction | Raising probability is a form of difference-making | Holds |
| 8 | Causal direction, temporal order and fundamental time asymmetry are distinct | Distinction | Time-symmetric laws leave intervention relations and boundary conditions in place | Holds |
| 9 | Where the causal arrow comes from | Open | Not settled by current physics or philosophy | Open |
| 10 | Macro variables can be genuine causes though realized microscopically | Logic | Stable interventions on macro variables (Section 6) | Holds |
| 11 | Not all explanation is causal | Distinction | Mathematical, symmetry and structural explanations | Holds |
| 12 | Fluent causal language does not show causal competence | Evidence | Jin et al. 2023; Zečević et al. 2023 | Checked; 2023 models |
| 13 | Causal contribution, responsibility, blame and liability are distinct | Distinction | Chockler and Halpern 2004 formalize part of this | Holds |
| 14 | Near-perfect passive prediction can coexist with bad intervention policy | Logic | CAB010 is coherent; claim 2 shows a real instance | Holds |
| 15 | A system understands causation to the extent its model survives the changes it recommends | Conditional | Offered as an operational test, not a definition of causation | Holds as a test |
| 16 | Applied to two documented claims with equal associational support, the profile separates the one that held from the one that failed | Evidence | Section 10; scored by the author from cited sources | One application; not yet blind-scored |
| 17 | The Causal Claim Profile is a useful representation of causal claims in general | Open | Needs blind scoring of many claims with agreement reported; Section 13 sets out the work | Open |

**Open points.** Claims 9 and 17 are open. Claim 12 rests on studies of 2023 models and should be rechecked against current systems.

## 16. What’s new here

The labels say what the searches found, not how good each idea is.

- **The Causal Claim Profile: new combination.** Its parts are each well studied, and Bradford Hill’s viewpoints (Hill 1965) and the mechanism-plus-difference-making view (Russo and Williamson 2007) combine several of them. An eight-part profile that adds level, transport and assumption sensitivity, and is explicitly not a single score, was not found.
- **The Causal Answer Card: new combination.** The target trial protocol (Hernán and Robins 2016) and the estimand framework for clinical trials (ICH 2019) already require the question, population, treatment and analysis to be stated in advance. A single card that also states graph assumptions, intervention semantics and transport assumptions was not found. The phrase “identification contract” appears in passing in one 2026 paper on multi-agent coordination (Farzulla 2026), not as a structured list.
- **The operational test (a model must survive the changes it recommends): related to known work.** It is close to the interventionist idea that causal relations are those that stay invariant under intervention (Woodward 2003; Peters, Bühlmann and Meinshausen 2016) and to performative stability, where predictions are judged against the outcomes that follow from acting on them (Perdomo et al. 2020). This exact formulation, as a test of causal understanding for advisory systems, was not found.
- **AI causal tests spanning association, intervention, counterfactuals, mechanism and transport: partly known.** Existing benchmarks cover the first three rungs (Jin et al. 2023). A single test that adds mechanism and transport was not found.
- **The individual distinctions: known.** Prediction versus intervention (Pearl and Mackenzie 2018), effects of causes versus causes of effects (Dawid, Faigman and Fienberg 2014), actual causation (Lewis 1973; Halpern 2016), probabilistic causation with mechanisms (Russo and Williamson 2007), macro causation (List and Menzies 2009), prediction versus explanation (Shmueli 2010) and responsibility versus blame (Chockler and Halpern 2004) are all established.

Searched on 29 November 2026.

## 17. Related work

Listed for credit only, not used to judge anything here.

- **Interventions and identification:** Pearl (2009); Pearl and Mackenzie (2018); Pearl and Bareinboim (2014) on transporting results across populations; Peters, Bühlmann and Meinshausen (2016) on invariant prediction.
- **Specifying causal questions in advance:** Hernán and Robins (2016); ICH (2019).
- **Actual causation and responsibility:** Lewis (1973); Halpern (2016); Chockler and Halpern (2004); Dawid, Faigman and Fienberg (2014).
- **Evidence of causation:** Hill (1965); Russo and Williamson (2007).
- **Rating evidence:** the GRADE system rates the certainty of evidence for a clinical question (Guyatt et al. 2008); triangulation combines approaches with different sources of bias (Lawlor, Tilling and Davey Smith 2016). The profile differs in keeping its eight parts separate instead of producing one rating.
- **Examples used in Section 10:** Doll and Hill (1950, 1954); Doll and Peto (1978); Cornfield et al. (1959); Denissenko et al. (1996); Peto et al. (2000); Doll et al. (2004); Stampfer and Colditz (1991); Hulley et al. (1998); Writing Group for the WHI (2002); Hernán et al. (2008).
- **Direction and levels:** Reichenbach (1956); Woodward (2003); List and Menzies (2009).
- **Prediction and explanation:** Shmueli (2010); Perdomo et al. (2020).
- **Causal reasoning in AI:** Jin et al. (2023); Zečević et al. (2023).
- **Example used in Section 1:** Voight et al. (2012).

## References

Checked on 29 November 2026 against Crossref, arXiv and publisher records.

Chockler, H. and Halpern, J. Y. (2004). “Responsibility and blame: a structural-model approach.” *Journal of Artificial Intelligence Research* 22: 93-115. https://doi.org/10.1613/jair.1391

Cornfield, J., Haenszel, W., Hammond, E. C., Lilienfeld, A. M., Shimkin, M. B. and Wynder, E. L. (1959). “Smoking and lung cancer: recent evidence and a discussion of some questions.” *Journal of the National Cancer Institute* 22(1): 173-203. https://doi.org/10.1093/jnci/22.1.173

Dawid, A. P., Faigman, D. L. and Fienberg, S. E. (2014). “Fitting science into legal contexts: assessing effects of causes or causes of effects?” *Sociological Methods & Research* 43(3): 359-390. https://doi.org/10.1177/0049124113515188

Denissenko, M. F., Pao, A., Tang, M. and Pfeifer, G. P. (1996). “Preferential formation of benzo[a]pyrene adducts at lung cancer mutational hotspots in P53.” *Science* 274(5286): 430-432. https://doi.org/10.1126/science.274.5286.430

Doll, R. and Hill, A. B. (1950). “Smoking and carcinoma of the lung: preliminary report.” *British Medical Journal* 2(4682): 739-748. https://doi.org/10.1136/bmj.2.4682.739

Doll, R. and Hill, A. B. (1954). “The mortality of doctors in relation to their smoking habits: a preliminary report.” *British Medical Journal* 1(4877): 1451-1455. https://doi.org/10.1136/bmj.1.4877.1451

Doll, R. and Peto, R. (1978). “Cigarette smoking and bronchial carcinoma: dose and time relationships among regular smokers and lifelong non-smokers.” *Journal of Epidemiology and Community Health* 32(4): 303-313. https://doi.org/10.1136/jech.32.4.303

Doll, R., Peto, R., Boreham, J. and Sutherland, I. (2004). “Mortality in relation to smoking: 50 years’ observations on male British doctors.” *BMJ* 328(7455): 1519. https://doi.org/10.1136/bmj.38142.554479.AE

Farzulla, M. (2026). “The Axiom of Consent: Authorization, Friction, and Multi-Agent Coordination.” arXiv:2601.06692.

Guyatt, G. H., Oxman, A. D., Vist, G. E., Kunz, R., Falck-Ytter, Y., Alonso-Coello, P. and Schünemann, H. J. (2008). “GRADE: an emerging consensus on rating quality of evidence and strength of recommendations.” *BMJ* 336(7650): 924-926. https://doi.org/10.1136/bmj.39489.470347.AD

Halpern, J. Y. (2016). *Actual Causality.* MIT Press.

Hernán, M. A., Alonso, A., Logan, R., Grodstein, F., Michels, K. B., Willett, W. C., Manson, J. E. and Robins, J. M. (2008). “Observational studies analyzed like randomized experiments: an application to postmenopausal hormone therapy and coronary heart disease.” *Epidemiology* 19(6): 766-779. https://doi.org/10.1097/EDE.0b013e3181875e61

Hernán, M. A. and Robins, J. M. (2016). “Using big data to emulate a target trial when a randomized trial is not available.” *American Journal of Epidemiology* 183(8): 758-764. https://doi.org/10.1093/aje/kwv254

Hill, A. B. (1965). “The environment and disease: association or causation?” *Proceedings of the Royal Society of Medicine* 58(5): 295-300. https://doi.org/10.1177/003591576505800503

Hulley, S., Grady, D., Bush, T., Furberg, C., Herrington, D., Riggs, B. and Vittinghoff, E. (1998). “Randomized trial of estrogen plus progestin for secondary prevention of coronary heart disease in postmenopausal women.” *JAMA* 280(7): 605-613. https://doi.org/10.1001/jama.280.7.605

ICH (2019). *E9(R1) Addendum on Estimands and Sensitivity Analysis in Clinical Trials to the Guideline on Statistical Principles for Clinical Trials.* International Council for Harmonisation, adopted 20 November 2019.

Jin, Z., Chen, Y., Leeb, F., Gresele, L., Kamal, O., Lyu, Z., Blin, K., Gonzalez Adauto, F., Kleiman-Weiner, M., Sachan, M. and Schölkopf, B. (2023). “CLadder: Assessing Causal Reasoning in Language Models.” *Advances in Neural Information Processing Systems* 36: 31038-31065.

Lawlor, D. A., Tilling, K. and Davey Smith, G. (2016). “Triangulation in aetiological epidemiology.” *International Journal of Epidemiology* 45(6): 1866-1886. https://doi.org/10.1093/ije/dyw314

Lewis, D. (1973). “Causation.” *The Journal of Philosophy* 70(17): 556-567. https://doi.org/10.2307/2025310

List, C. and Menzies, P. (2009). “Nonreductive physicalism and the limits of the exclusion principle.” *The Journal of Philosophy* 106(9): 475-502. https://doi.org/10.5840/jphil2009106936

Pearl, J. (2009). *Causality: Models, Reasoning, and Inference.* 2nd edition. Cambridge University Press.

Pearl, J. and Bareinboim, E. (2014). “External validity: from do-calculus to transportability across populations.” *Statistical Science* 29(4): 579-595. https://doi.org/10.1214/14-STS486

Pearl, J. and Mackenzie, D. (2018). *The Book of Why: The New Science of Cause and Effect.* Basic Books.

Perdomo, J. C., Zrnic, T., Mendler-Dünner, C. and Hardt, M. (2020). “Performative prediction.” *Proceedings of the 37th International Conference on Machine Learning*, PMLR 119: 7599-7609.

Peters, J., Bühlmann, P. and Meinshausen, N. (2016). “Causal inference by using invariant prediction: identification and confidence intervals.” *Journal of the Royal Statistical Society Series B* 78(5): 947-1012. https://doi.org/10.1111/rssb.12167

Peto, R., Darby, S., Deo, H., Silcocks, P., Whitley, E. and Doll, R. (2000). “Smoking, smoking cessation, and lung cancer in the UK since 1950: combination of national statistics with two case-control studies.” *BMJ* 321(7257): 323-329. https://doi.org/10.1136/bmj.321.7257.323

Potvin, J. (2026a). *Labeling Claims by Kind of Support: A Claim Table for Philosophical Writing.* Method note, version 1.0, November 2026. https://doi.org/10.5281/zenodo.24606204

Potvin, J. (2026b). *Universal Inquiry: A Substrate-Neutral Architecture for Finite Inquiry.* Framework and test plan, version 0.4, November 2026. https://doi.org/10.5281/zenodo.24636208

Reichenbach, H. (1956). *The Direction of Time.* University of California Press.

Russo, F. and Williamson, J. (2007). “Interpreting causality in the health sciences.” *International Studies in the Philosophy of Science* 21(2): 157-170. https://doi.org/10.1080/02698590701498084

Shmueli, G. (2010). “To explain or to predict?” *Statistical Science* 25(3): 289-310. https://doi.org/10.1214/10-STS330

Stampfer, M. J. and Colditz, G. A. (1991). “Estrogen replacement therapy and coronary heart disease: a quantitative assessment of the epidemiologic evidence.” *Preventive Medicine* 20(1): 47-63. https://doi.org/10.1016/0091-7435(91)90006-P

Voight, B. F., Peloso, G. M., Orho-Melander, M. et al. (2012). “Plasma HDL cholesterol and risk of myocardial infarction: a mendelian randomisation study.” *The Lancet* 380(9841): 572-580. https://doi.org/10.1016/S0140-6736(12)60312-2

Woodward, J. (2003). *Making Things Happen: A Theory of Causal Explanation.* Oxford University Press.

Writing Group for the Women’s Health Initiative Investigators (2002). “Risks and benefits of estrogen plus progestin in healthy postmenopausal women: principal results from the Women’s Health Initiative randomized controlled trial.” *JAMA* 288(3): 321-333. https://doi.org/10.1001/jama.288.3.321

Zečević, M., Willig, M., Dhami, D. S. and Kersting, K. (2023). “Causal Parrots: Large Language Models May Talk Causality But Are Not Causal.” *Transactions on Machine Learning Research.* arXiv:2308.13067.

Detailed papers behind this essay: PT064 to PT072 and CAB010 in the Universal Inquiry archive (unpublished).
