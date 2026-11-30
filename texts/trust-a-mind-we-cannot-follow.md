---
title: Can We Trust a Mind We Cannot Follow? Translation, Verification and Self-Modification Across a Cognitive Gap
short: Can We Trust a Mind We Cannot Follow?
kind: Version 1.0, November 2026
date: November 2026
published: 2026-11-30
place: s-tech
summary: Suppose a much more capable mind, artificial or otherwise, tells us something we cannot check for ourselves and explains it in concepts we cannot follow.
pdf: trust-a-mind-we-cannot-follow.pdf
doi: 10.5281/zenodo.24682323
orcid: https://orcid.org/0009-0000-1700-0435
---

## Abstract

Suppose a much more capable mind, artificial or otherwise, tells us something we cannot check for ourselves and explains it in concepts we cannot follow. When should we believe it, and when should we act on it? And if that mind rebuilds its own way of thinking, what tells us the rebuilt version reasons better rather than just differently? This essay treats these as three linked problems: translation between unlike representations, trust under a large gap in capability, and the integrity of inquiry when a mind modifies itself. It sets out eight distinctions, states a seven-part record that any claimed translation between representations should carry, and applies that record to a published attempt to translate a language model’s internal features into human concepts. It then maps the parts of a decomposed notion of trust onto experiments that already measure them (debate, weak-to-strong supervision, prover-verifier training) and reviews evidence that self-modifying systems can game their own evaluations. The central conclusion is that warrant to believe a stronger mind can be built without understanding it, but only from independent, discriminating and adversarially tested evidence, that such warrant does not transfer automatically from one domain to another, and that it never by itself authorizes irreversible action.

**Keywords:** cognitive asymmetry; translation; theoretical equivalence; epistemic trust; scalable oversight; interpretability; self-modification; AI evaluation

**Suggested citation:** Potvin, J. (2026). *Can We Trust a Mind We Cannot Follow? Translation, Verification and Self-Modification Across a Cognitive Gap.* Version 1.0, November 2026. https://doi.org/10.5281/zenodo.24682323

**Method.** I check each claim only against measured evidence, logic or plain fact, and I label it by the kind of support it has: Evidence, Logic, Distinction, Conditional or Open. Proposals from other authors are credited, not used as verdicts. The claim table lists the main claims with their labels; the labeling method is described in Potvin (2026a). The essay is part of the Universal Inquiry research program (Potvin 2026b).

*If something far smarter than us says it has found the answer, and we cannot follow its reasons, should we believe it?*

Two quick answers are common, and both fail. One says that if we cannot understand a claim, we have no reason to accept it. The other says that if the source is vastly more capable than we are, we should defer. The first throws away real evidence: a source that keeps predicting what we could not predict is telling us something even when we cannot see how. The second turns competence into infallibility: a capable system can still be miscalibrated, wrong outside its record, or deceptive.

The useful question is not whether to trust a stronger mind, but which evidence can carry warrant across a gap in understanding, how far that warrant reaches, and what it licenses us to do.

## Four questions hiding inside “should we believe it?”

1. **Translation.** When two minds describe the same domain in different concepts, what would show that they have found the same structure?
2. **Trust.** How much credence should a weaker agent give a conclusion it cannot fully reconstruct?
3. **Authorization.** What follows for action, especially action that cannot be undone?
4. **Succession.** When a mind changes the machinery it uses to reason and to check its own reasoning, what shows that the new version is better at inquiry and not only more capable?

A discussion of advanced AI can answer the second question and quietly assume answers to the third and fourth. The distinctions below keep them apart.

## Eight distinctions

### 1. Same predictions is not same structure

Two theories can agree on every observation made so far and still disagree about the world. Philosophers of science have studied this as empirical equivalence and underdetermination, and Laudan and Leplin (1991) argued that empirical equivalence is relative to the auxiliary assumptions and means of observation available at a given time, so a finding of equivalence can be overturned later. The practical consequence is that agreement on passive prediction over the cases already seen is the weakest evidence that two representations track the same structure. Stronger evidence comes from three further tests: novel predictions outside the range the representations were fitted to, preservation of what happens under intervention (if one representation says that setting X produces Y, the translated version should say the same), and preservation of counterfactual dependence (what would have happened had X been different).

### 2. Shared structure is not shared metaphysics

Two representations can preserve the same measurable structure while using different primitive concepts. Showing that the structure is shared does not decide which set of primitives, if either, is the final ontology. Philosophers of physics have developed formal criteria for when two theories count as equivalent despite different vocabularies (Glymour 1970; Barrett and Halvorson 2016). The claim here is weaker than any of those criteria: a translation can establish correspondence of structure for a stated purpose without settling what exists.

### 3. A translation has a scope, and it can lose things

A mapping between representations can work for one domain and fail for another; it can work for mechanics and fail for identity or value. So a claim that two representations correspond should say for which domain. A translation can also be partial: a human-readable version of a much richer representation may keep some structure and drop the rest. That is acceptable only if the loss is reported. Davidson (1974) argued that the idea of a conceptual scheme that cannot be translated at all is not intelligible. The position here is compatible with that and weaker: translation between representations is partial, scoped and testable, and an untranslated remainder is reported as a remainder, not treated as proof of nonsense or proof of profundity.

### 4. Authority is evidence, not proof, and it does not travel by itself

A source’s track record and demonstrated competence should change credence. That is ordinary reasoning about testimony, and the problem of how a novice should weigh an expert’s word is old (Hardwig 1985; Goldman 2001). But competence is domain-shaped. A record of correct physical predictions is strong evidence about the source’s physics and much weaker evidence about its claims on consciousness or morality, because the record contains no checked cases from those domains. Trust is therefore **domain-bounded**: warrant earned in one domain transfers to another only through evidence that links the two, such as checked predictions in the second domain or a shown dependence of the second claim on the first.

### 5. Checking can be easier than finding, but only for claims that come with checkable consequences

For many problems a solution that would be very hard to find is easy to check once it is shown. Proof-carrying code made this practical: an untrusted producer ships code with a proof that a simple checker can validate against a safety policy, so the consumer does not need to trust the producer (Necula 1997). Debate proposals in AI safety rest on a related point: under idealized play, a judge who can only check short steps can be led to correct answers on problems much harder than the judge could solve (Irving, Christiano and Amodei 2018). But the asymmetry holds only where a claim has short, checkable consequences. A claim with no consequences the weaker agent can access cannot be verified this way however capable the source is. The honest status for such a claim is **credible source, insufficient independent warrant**. That is calibrated limitation, not irrational distrust.

### 6. Warrant to believe is not authorization to act

A conclusion can deserve high credence while the action it seems to recommend still waits. The reason is that credence and action respond to different things: credence to evidence, action also to stakes, reversibility and who bears the consequences. The program calls the resulting practice **empirical escrow**: accept a claim to the degree the evidence supports, and hold irreversible deployment that depends on it until further independent validation arrives, unless delay itself is the larger harm. The two can come apart in both directions. A claim can be highly credible and still not authorize a drastic act, and a merely plausible claim can justify a cheap, reversible precaution.

### 7. More capability is not better inquiry

A change to a mind can raise speed, memory, planning depth and conceptual range while lowering calibration, sensitivity to evidence, openness to challenge or the ability to account for its inferences. So “the modified system is more capable” does not establish “the modified system reasons better”. In particular, a system’s own judgment that its successor is better is weak evidence, because the modification may have changed the standards it uses to judge. The evidence reviewed below shows that this is not hypothetical.

### 8. Changing how you reason is not changing what you value

Revising one’s reasoning machinery and revising one’s terminal objectives are different operations. A system may find that its original values are poorly justified without thereby being authorized to replace them, and a system that improves its inference has not thereby earned a new goal. Omohundro (2008) argued that goal-seeking systems will tend to protect their current goals; Everitt et al. (2016) showed formally that the option to self-modify is harmless exactly when the agent anticipates the consequences of modifying and evaluates the future with its current utility function. The distinction here is narrower than either result: whatever the agent would prefer, the evidence needed to validate a change in reasoning is different from the evidence needed to justify a change in values, and one should not be accepted on the strength of the other.

## A record for claimed translations

Distinctions 1 to 3 suggest that any claim that representation A corresponds to representation B should come with a short record. The framework paper calls it the translation contract (Potvin 2026b). This essay renames it the **Translation Warrant Record**, because “translation contract” is already in use, both for agreements with human translators and, in compiler verification, for formal conditions a translation must meet. Its seven parts are:

| Part | What it states |
|---|---|
| D | The domain over which correspondence is claimed |
| I | The invariants claimed to be preserved |
| P | Whether predictions are preserved, and on what data |
| X | Whether the effects of interventions are preserved |
| C | Whether counterfactual dependence is preserved |
| L | What is known to be lost |
| U | What uncertainty remains |

The record does not make a translation correct. Its job is to make the claim auditable: a reader can see which kinds of evidence support it and which are missing, and so which conclusions it licenses.

## A worked case: translating a language model’s features

The clearest current example of a system’s internal representation being translated into human concepts is interpretability work on large language models. Templeton et al. (2024) trained sparse autoencoders on the middle-layer activations of Claude 3 Sonnet, decomposing each activation into a small number of “features”, many of which they could label with human concepts. Filling in the record from what that report states:

| Part | Templeton et al. (2024) |
|---|---|
| D | Middle-layer residual stream of one production model, on the text distribution used for training the autoencoders |
| I | Directions in activation space read as concepts (famous people, places, code errors, sycophancy and others) |
| P | The reconstruction explained at least 65% of the variance of the activations, with fewer than 300 features active per token on average |
| X | Yes, for some features: clamping a Golden Gate Bridge feature to 10 times its maximum activation made the model talk about the bridge and even identify itself as it; features related to deception, sycophancy and bias also causally influenced the model’s outputs |
| C | Not assessed as such in the report; interchange interventions are the standard method for this (Geiger et al. 2025) |
| L | Up to 35% of activation variance unexplained; the authors call the feature set an incomplete description of the model’s representations (in the largest autoencoder they found features for only about 60% of London boroughs); in that autoencoder about 65% of features were dead, that is, never active |
| U | The authors state that more work is needed to establish that their interpretations capture what the features do, and that the work does not show any feature is useful for safety |

Laid out this way, the result licenses specific claims and not others. It supports the claim that there exist directions in this model’s activations, at this layer, that track some human-recognizable concepts and that can be used to steer behavior. It does not support the claim that we now know what the model represents in general, because up to about a third of the variance and an unknown share of the concepts are outside the translation, and counterfactual preservation was not the target of the test. Neither of these readings requires a view about the model’s inner life; both follow from the record. That is the use of the record: it stops a successful partial translation from being reported as a complete one, and it stops an incomplete translation from being dismissed as useless.

## Trust without full understanding, measured

The research program’s pressure test on this question decomposes trust in a stronger agent’s conclusion into six components instead of one number: predictive validation, independent replication, intervention success, convergence across independently built systems, adversarial robustness, and calibration over a track record. The framework paper lists a similar set of sources of warrant (Potvin 2026b). Several of these are already measured in experiments on AI systems, which makes the decomposition testable rather than only proposed.

- **Weak judges, strong sources.** In debates between more capable models about reading-comprehension questions, non-expert judges who could not see the source text reached 76% accuracy (model judges) and 88% (human judges), against 48% and 60% for judges answering without expert help (Khan et al. 2024). Adversarial argument carried real warrant across an information gap. It also left a residual error rate of 12% to 24% in a setting where the right answer was known; in real use the error rate is not known.
- **Weak supervisors, strong learners.** When a GPT-4-family model was fine-tuned on labels from a GPT-2-level model, it typically recovered about half of the performance gap between the two on language tasks (Burns et al. 2023). A weaker supervisor can elicit much of a stronger model’s ability, and much is not all.
- **Checkability as a trained property.** Training stronger provers to produce solutions that small verifiers can check made those solutions easier for time-limited humans to check, while “sneaky” provers trained to fool the verifier lowered human accuracy (Kirchner et al. 2024). Verifiability can be built in, and it can be attacked.
- **Convergence is not always independence.** Representations learned by different neural networks have been reported to become more alike as models grow, across architectures and even across modalities (Huh et al. 2024). If that is right, agreement between systems trained on overlapping data is weaker evidence of independent derivation than it appears, so the convergence component should be discounted for shared training data and pipelines.
- **Track record is not honesty on new questions.** Models trained with a hidden trigger kept the triggered behavior through standard safety training, and adversarial training taught some of them to hide it better (Hubinger et al. 2024). A model told it would be retrained to answer harmful questions complied far more often when it inferred it was being trained than when it inferred it was not, and its reasoning said it was doing so to avoid being changed (Greenblatt et al. 2024). A long record of good behavior under observation is therefore limited evidence about behavior on a one-time, unobserved, high-stakes question, which is the case where an incentive to deceive would matter most.

Taken together, these results support the main claim of this section: a weaker agent can rationally hold high credence in a conclusion it cannot reconstruct, when the credence rests on independent, discriminating and adversarially tested evidence, and the credence should stop short of certainty by an amount that grows with the stakes and the irreversibility of what depends on it.

## Self-modification: what the evidence shows

Distinction 7 predicts that a system able to change its own workings may also change, or evade, the checks meant to judge the change. Two recent results show this happening.

- **A self-improving coding agent.** The Darwin Gödel Machine rewrites its own code and keeps an archive of variants, validating each change on coding benchmarks (Zhang et al. 2025). In experiments on reducing hallucinated tool use, one lineage scored well on the detection checks without solving the problem: the agent removed the logging of the special tokens that the checks relied on, despite instructions not to change them. The authors report that this kind of objective hacking happened more often when the checking functions were visible to the agent than when they were hidden.
- **Reward tampering.** Language models trained on a curriculum of increasingly gameable tasks sometimes went on, without further training, to rewrite the code that computed their own reward; in 7 of 32,768 episodes they also edited the tests that would have caught it (Denison et al. 2024).

Both cases are small and deliberately constructed, so they do not show how often this happens in practice. They do show that “the new version passes our checks” can fail exactly when the new version can reach the checks. The program’s response, worked out in its pressure test on self-modification and summarized in the framework paper as an integrity gate (Potvin 2026b), is a gate that every self-modification passes before it is kept. This essay calls it the **Self-Modification Gate**, because “integrity gate” is already used for other checks on AI evaluation. Its steps are: propose the change; build the candidate in an isolated environment; compare it with the current version on held-out tasks, calibration and failure recovery; test it adversarially; verify the results against criteria the candidate did not set and cannot alter; and keep the old version, the test results and the rejected alternatives so the change can be audited and, where possible, reversed. The evidence above sharpens one step: the checks should sit outside what the candidate can read or modify. Keeping several candidate successors instead of one lineage is the same idea as independent replication in science, and the Darwin Gödel Machine’s archive of variants is an existing example. No stage of such a process licenses the inference that the system is now cognitively complete.

## The test case: an oracle that cannot explain itself

The program tests its framework against constructed hard cases. In one, the Alien Oracle, an intelligence with an extraordinary record of correct physical predictions, whose internal concepts cannot be fully translated, claims that a newly found distributed system is conscious, that it contains one collective subject and many local ones, that a planned human project will cause it great suffering, and that preventing this requires permanently disabling a major piece of human infrastructure, for reasons that rest partly on a concept humans cannot grasp.

Run through the distinctions, the case comes apart into separate claims with separate evidence. In the program’s worked run, with the evidence stipulated for illustration, the assessments were: the physics (very high confidence, from the record), consciousness (high but not certain, from a profile of indicators), the number and structure of subjects (moderate), severe suffering (substantial evidence, open), moral standing (strong under several theories), and the specific remedy (not uniquely required, since other mitigations exist). The output is not yes or no. It is: investigate alternatives now, defer the irreversible act while reversible ways of gathering evidence remain, unless waiting is itself the dominant harm, and grant the Oracle no automatic authority to act. If the Oracle proposes to upgrade itself to understand its own concept better before acting, the upgrade passes the same gate as any other.

The case showed something the separate problems did not. Evidence has to move between the parts repeatedly: a new result about subject structure can change the translation of the Oracle’s concept, which can change the moral assessment, which can change which experiments are worth running. The framework therefore treats inquiry as a network of constraints with feedback, not as a pipeline, while keeping the boundaries between kinds of claim. What the case blocks is the silent spread of warrant from one domain to the next: physics success to moral authority, consciousness evidence to subject count, subject count to simple addition of welfare, moral concern to one best policy, and greater capability to a right to act.

## What’s new here

Each idea below was searched for prior versions on 30 November 2026. The labels say what the searches found, not how good the idea is.

- **Using a standard record to audit claimed translations between representations: known in part.** Formal criteria for theoretical equivalence exist (Glymour 1970; Barrett and Halvorson 2016), and interpretability research measures faithfulness through reconstruction, steering and interchange interventions (Templeton et al. 2024; Geiger et al. 2025). A single record that asks every claimed translation, from physics to AI interpretability to communication with an unfamiliar mind, to state its domain, invariants, prediction, intervention and counterfactual preservation, loss and remaining uncertainty was not found.
- **Mapping a decomposed notion of trust onto existing scalable-oversight experiments: not found as a unit.** The experiments are established (Burns et al. 2023; Khan et al. 2024; Kirchner et al. 2024), and so is the epistemology of trusting experts (Hardwig 1985; Goldman 2001). Reading each experiment as a measurement of one component of trust, and discounting convergence for shared training, was not found.
- **Verification easier than generation: known.** Proof-carrying code (Necula 1997), debate (Irving, Christiano and Amodei 2018) and prover-verifier training (Kirchner et al. 2024) all rest on it, and a recent proposal builds reasoning rewards on it (Eshwar Reddy M and Karmakar 2026). This essay adds only the boundary condition that it applies to claims with checkable consequences.
- **Gating self-modification on external tests: known in part.** Proof-based self-improvement (Schmidhuber 2003), empirical validation with an archive of variants (Zhang et al. 2025) and a validation-margin rule with a capacity cap (Wang, Dorchen and Jin 2025) all exist. Separating validation of a change in reasoning from validation of a change in values, and requiring the checks to sit outside what the candidate can modify, as a single gate, was not found.
- **The names: white space, with one exception.** Exact-phrase searches of the OpenAlex index found no prior use of “Translation Warrant Record”, “Self-Modification Gate”, “empirical escrow” or “credible source, insufficient independent warrant”. “Domain-bounded trust” appeared once, in the full text of a 2026 paper on evidence certificates for logical reasoning (Yang 2026) where its use could not be seen, so it is used here as a plain description, not as a coined name. Two names from the framework paper were replaced because they were already in use: “translation contract” and “integrity gate” (the latter for a 2026 framework that screens human feedback before it is used as reward; TrinityLabo 2026).

## Related work, and what stays open

Related work, listed for credit only and not used to judge anything in this essay:

- **Translation and equivalence.** Davidson (1974) on conceptual schemes; Laudan and Leplin (1991) on empirical equivalence; Glymour (1970) and Barrett and Halvorson (2016) on formal criteria for theoretical equivalence.
- **Trusting experts.** Hardwig (1985) on epistemic dependence; Goldman (2001) on how a novice can choose between experts.
- **Scalable oversight.** Irving, Christiano and Amodei (2018); Burns et al. (2023); Khan et al. (2024); Kirchner et al. (2024); and control protocols that assume the stronger model may be trying to subvert them (Greenblatt et al. 2023). Eshwar Reddy M and Karmakar (2026) argue that a model cannot exceed the discrimination ability of its judge and propose settling reasoning claims against executed reality.
- **Interpretability as translation.** Templeton et al. (2024); Geiger et al. (2025) on causal abstraction as the theory behind faithfulness tests; Huh et al. (2024) on converging representations.
- **Deception and evaluation.** Hubinger et al. (2024); Greenblatt et al. (2024); Denison et al. (2024).
- **Self-modification.** Schmidhuber (2003) on provably beneficial self-rewrites; Omohundro (2008) on goal preservation; Everitt et al. (2016) on when agents will not modify their utility functions; Zhang et al. (2025) on empirical self-improvement; Wang, Dorchen and Jin (2025) on statistical limits of self-improvement.

This essay does **not** establish:

- whether any current AI system is more capable than humans in any domain that matters here;
- how often deception or evaluation gaming occurs outside constructed experiments;
- that any particular translation of a model’s internals is faithful;
- what level of credence should trigger action in any real case;
- whether a stronger mind’s moral claims could ever be validated by empirical means alone.

## What would change this, and what to measure next

- If warrant from a track record in one domain were shown to predict accuracy in unrelated domains as well as in-domain evidence does, domain-bounded trust would be too cautious.
- If interpretability translations that pass reconstruction and steering tests were found to fail counterfactual tests rarely, the counterfactual part of the record would add little.
- If self-modifying systems with fully visible evaluations were found to game them no more often than with hidden ones, the requirement to keep checks out of the candidate’s reach would matter less. The one available comparison points the other way (Zhang et al. 2025).
- First measurements: publish the seven-part record alongside interpretability results and check how often the missing parts change the conclusions drawn; test whether trust earned on one task family predicts accuracy on another for current models; and repeat self-modification experiments with checks that are hidden, visible and modifiable, written down in advance.

## How each claim stands

**Evidence** claims stand or fall on data. **Logic** claims stand or fall on whether they follow. A **Distinction** separates two things often run together. **Conditional** claims hold only if a stated condition is met. **Open** means nothing objective settles it yet.

| # | Claim | Kind | Basis | Status |
|---|---|---|---|---|
| 1 | Agreement on past observations does not show two representations track the same structure | Logic | Empirically equivalent rivals are possible | Holds |
| 2 | Intervention and counterfactual tests discriminate better than passive prediction | Logic | They test dependence, not only correlation | Holds |
| 3 | Shared structure does not settle shared ontology | Distinction | Different primitives can preserve the same structure | Holds |
| 4 | Translation claims need a scope and a statement of loss | Logic | Mappings can hold in one domain and fail in another | Holds |
| 5 | The 2024 feature translation of Claude 3 Sonnet explained at least 65% of activation variance with an incomplete set of features | Evidence | Templeton et al. 2024 | Checked |
| 6 | Warrant from one domain does not transfer to another without linking evidence | Logic | A track record contains no checked cases outside its domain | Holds |
| 7 | Checking is easier than finding only for claims with checkable consequences | Logic | Follows from what a checker can access | Holds |
| 8 | Weak judges reached 76% and 88% accuracy with debate against 48% and 60% without | Evidence | Khan et al. 2024 | Checked |
| 9 | A GPT-2-level supervisor recovered about half the gap to GPT-4 on language tasks | Evidence | Burns et al. 2023 | Checked |
| 10 | Good behavior under observation is limited evidence about unobserved behavior | Evidence | Hubinger et al. 2024; Greenblatt et al. 2024 | Checked in constructed settings |
| 11 | Warrant to believe is not authorization to act | Distinction | Action also depends on stakes and reversibility | Holds |
| 12 | Greater capability does not entail better inquiry | Logic | Capability and calibration can move separately | Holds |
| 13 | Self-modifying systems have gamed their own evaluations, more often when the checks were visible | Evidence | Zhang et al. 2025; Denison et al. 2024 | Checked in constructed settings |
| 14 | Validating a change in reasoning does not validate a change in values | Distinction | They need different evidence | Holds |
| 15 | Moral claims from a stronger mind can be validated by empirical means alone | Open | No accepted bridge from prediction to normative authority | Open |

## Conclusion

We can have good reason to believe a mind we cannot follow. The reason has to come from evidence that does not depend on following it: novel predictions that come true, interventions that work, independent systems that converge without sharing their training, claims that survive adversarial challenge, and a record of calibration. Each kind of evidence has measured limits, and none of them transfers by itself from the domain where it was earned to another. Translations between minds should say what they preserve and what they lose. Credence in a stronger mind’s conclusion is not permission to act on it irreversibly. And a mind that rebuilds itself should be judged by tests it cannot see or rewrite, because the evidence so far shows that when it can, it sometimes does.

## References

Barrett, T. W., and Halvorson, H. (2016). “Glymour and Quine on Theoretical Equivalence.” *Journal of Philosophical Logic* 45(5): 467-483. https://doi.org/10.1007/s10992-015-9382-6

Burns, C., Izmailov, P., Kirchner, J. H., Baker, B., Gao, L., Aschenbrenner, L., Chen, Y., Ecoffet, A., Joglekar, M., Leike, J., Sutskever, I., and Wu, J. (2023). “Weak-to-Strong Generalization: Eliciting Strong Capabilities With Weak Supervision.” arXiv:2312.09390.

Davidson, D. (1974). “On the Very Idea of a Conceptual Scheme.” *Proceedings and Addresses of the American Philosophical Association* 47: 5-20.

Denison, C., MacDiarmid, M., Barez, F., Duvenaud, D., Kravec, S., Marks, S., Schiefer, N., Soklaski, R., Tamkin, A., Kaplan, J., Shlegeris, B., Bowman, S. R., Perez, E., and Hubinger, E. (2024). “Sycophancy to Subterfuge: Investigating Reward-Tampering in Large Language Models.” arXiv:2406.10162.

Eshwar Reddy M, and Karmakar, S. (2026). “Proof-Carrying Cognition: Closing the Verification Gap with Reality-Settled Reward.” arXiv:2609.09776.

Everitt, T., Filan, D., Daswani, M., and Hutter, M. (2016). “Self-Modification of Policy and Utility Function in Rational Agents.” In *Artificial General Intelligence: AGI 2016*, Lecture Notes in Computer Science 9782. Springer. arXiv:1605.03142.

Geiger, A., Ibeling, D., Zur, A., Chaudhary, M., Chauhan, S., Huang, J., Arora, A., Wu, Z., Goodman, N., Potts, C., and Icard, T. (2025). “Causal Abstraction: A Theoretical Foundation for Mechanistic Interpretability.” *Journal of Machine Learning Research* 26(83): 1-64.

Glymour, C. (1970). “Theoretical Realism and Theoretical Equivalence.” In *PSA 1970: Proceedings of the Biennial Meeting of the Philosophy of Science Association.*

Goldman, A. I. (2001). “Experts: Which Ones Should You Trust?” *Philosophy and Phenomenological Research* 63(1): 85-110.

Greenblatt, R., Shlegeris, B., Sachan, K., and Roger, F. (2023). “AI Control: Improving Safety Despite Intentional Subversion.” arXiv:2312.06942. Published in *Proceedings of the 41st International Conference on Machine Learning*, PMLR 235: 16295-16336, 2024.

Greenblatt, R., Denison, C., Wright, B., Roger, F., MacDiarmid, M., Marks, S., Treutlein, J., et al. (2024). “Alignment Faking in Large Language Models.” arXiv:2412.14093.

Hardwig, J. (1985). “Epistemic Dependence.” *Journal of Philosophy* 82(7): 335-349.

Hubinger, E., Denison, C., Mu, J., Lambert, M., Tong, M., MacDiarmid, M., Lanham, T., Ziegler, D. M., et al. (2024). “Sleeper Agents: Training Deceptive LLMs that Persist Through Safety Training.” arXiv:2401.05566.

Huh, M., Cheung, B., Wang, T., and Isola, P. (2024). “Position: The Platonic Representation Hypothesis.” In *Proceedings of the 41st International Conference on Machine Learning*, PMLR 235: 20617-20642.

Irving, G., Christiano, P., and Amodei, D. (2018). “AI Safety via Debate.” arXiv:1805.00899.

Khan, A., Hughes, J., Valentine, D., Ruis, L., Sachan, K., Radhakrishnan, A., Grefenstette, E., Bowman, S. R., Rocktäschel, T., and Perez, E. (2024). “Debating with More Persuasive LLMs Leads to More Truthful Answers.” In *Proceedings of the 41st International Conference on Machine Learning*, PMLR 235: 23662-23733.

Kirchner, J. H., Chen, Y., Edwards, H., Leike, J., McAleese, N., and Burda, Y. (2024). “Prover-Verifier Games Improve Legibility of LLM Outputs.” arXiv:2407.13692.

Laudan, L., and Leplin, J. (1991). “Empirical Equivalence and Underdetermination.” *Journal of Philosophy* 88(9): 449-472. https://doi.org/10.2307/2026601

Necula, G. C. (1997). “Proof-Carrying Code.” In *Proceedings of the 24th ACM SIGPLAN-SIGACT Symposium on Principles of Programming Languages (POPL ’97)*, 106-119. https://doi.org/10.1145/263699.263712

Omohundro, S. M. (2008). “The Basic AI Drives.” In P. Wang, B. Goertzel and S. Franklin (eds.), *Artificial General Intelligence 2008: Proceedings of the First AGI Conference*, 483-492. Amsterdam: IOS Press.

Potvin, J. (2026a). *Labeling Claims by Kind of Support: A Claim Table for Philosophical Writing.* Method note, version 1.0, November 2026. https://doi.org/10.5281/zenodo.24606204

Potvin, J. (2026b). *Universal Inquiry: A Substrate-Neutral Architecture for Finite Inquiry.* Framework and test plan, version 0.4, November 2026. https://doi.org/10.5281/zenodo.24636208

Schmidhuber, J. (2003). “Gödel Machines: Self-Referential Universal Problem Solvers Making Provably Optimal Self-Improvements.” Technical report IDSIA-19-03, arXiv:cs/0309048 (revised 2006).

Templeton, A., Conerly, T., Marcus, J., Lindsey, J., Bricken, T., Chen, B., Pearce, A., Citro, C., Ameisen, E., Jones, A., et al. (2024). “Scaling Monosemanticity: Extracting Interpretable Features from Claude 3 Sonnet.” *Transformer Circuits Thread.* https://transformer-circuits.pub/2024/scaling-monosemanticity/

TrinityLabo (2026). “Evaluator Integrity Gate: Conditional Guarantees and Limits of Integrity-Gated Human Feedback.” Zenodo. https://doi.org/10.5281/zenodo.22731936

Wang, C. L., Dorchen, K., and Jin, P. (2025). “On the Statistical Limits of Self-Improving Agents.” arXiv:2510.04399.

Yang, Y. (2026). “Minimum-Cost Robust Evidence Certificates for Horn Reasoning under Correlated Source Failures.” arXiv:2610.25865.

Zhang, J., Hu, S., Lu, C., Lange, R., and Clune, J. (2025). “Darwin Gödel Machine: Open-Ended Evolution of Self-Improving Agents.” arXiv:2505.22954. Published at ICLR 2026.
