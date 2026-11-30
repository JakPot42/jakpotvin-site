---
title: Does Intelligence Need Emotion? Separating Control from Feeling
short: Does Intelligence Need Emotion?
kind: Version 1.0, November 2026
date: November 2026
published: 2026-11-29
place: s-psychology
summary: The main result is that intelligence can be emotionless, but goal-directed autonomy cannot be control-less.
pdf: does-intelligence-need-emotion.pdf
doi: 10.5281/zenodo.24665705
orcid: https://orcid.org/0009-0000-1700-0435
---

## Abstract

Does intelligence need emotion? This essay separates six things the word “emotion” bundles together (intelligence, valuation, motivation, functional affect, felt valence and social signaling), reviews what the evidence shows, and states what follows and under which assumptions. Nothing measured so far shows that intelligence requires felt emotion. Current AI shows intelligence without established felt emotion, but at least one large language model has been shown to contain emotion-like internal states that change its behavior, so the accurate claim is narrower than “AI has no emotions”. The main result is that intelligence can be emotionless, but goal-directed autonomy cannot be control-less. The essay proposes a matched comparison of three control architectures to test whether emotion evolved partly as control-state compression, a trade of precision for speed.

**Keywords:** emotion; valence; functional affect; artificial intelligence; control architecture; curiosity; reward; moral status

**Suggested citation:** Potvin, J. (2026). *Does Intelligence Need Emotion? Separating Control from Feeling.* Version 1.0, November 2026. https://doi.org/10.5281/zenodo.24665705

**Method.** I check each claim only against measured evidence, logic or plain fact, and I label it by the kind of support it has: Evidence, Logic, Distinction, Conditional, Prediction or Open. The claim table lists the main claims with their labels; the labeling method is described in Potvin (2026a). The essay is part of the Universal Inquiry research program (Potvin 2026b).

## The question

Does intelligence need emotion? The branch began with a hypothesis: intelligence does not need emotions; emotions mattered for humans because of biological survival; and AI shows intelligence without them.

**Short answer.** The first part survives. Nothing measured so far shows that intelligence requires felt emotion. The third part needs one correction, set out in Section 2: current AI shows intelligence without *established felt* emotion. But at least one large language model has been shown to contain emotion-like internal states that change its behavior. So the accurate claim is narrower than “AI has no emotions”. The branch’s strongest result is this: **intelligence can be emotionless, but goal-directed autonomy cannot be control-less.**

## 1. Six things the word “emotion” bundles together

Ordinary language uses one word for several things that can come apart. Following the method, they are kept separate.

| Part | What it is | Example of it present without the others |
|---|---|---|
| **I. Intelligence** | Building models of the world and using them to solve problems | A chess engine: strong play, no stake in winning |
| **V. Valuation** | Ranking outcomes as better or worse | A recommender system ranking items |
| **M. Motivation** | Allocating effort and energy to pursue some outcomes | A thermostat “pursuing” a set point |
| **F. Functional affect** | A global internal state that shifts attention, learning and action together | A defensive reflex that reorders priorities before any feeling occurs |
| **P. Phenomenal valence** | Something feels good or bad to the one having it | Felt pain, felt pleasure |
| **S. Social-emotional signaling** | Displaying states to others to coordinate with them | A customer-service script saying “I’m sorry” |

An agent can be described by which of these it has, and how strongly: a profile ⟨I, V, M, F, P, S⟩ rather than a yes-or-no answer to “does it have emotions?” Humans have all six, fused together. The branch’s deepest point is that evolution fused them and engineering does not have to.

Two further splits from the branch matter for everything that follows. A **reward signal** is not the same as **wanting**, which is not the same as **liking**. And **detecting damage** is not the same as **pain**, which is not the same as **suffering**.

## 2. What the evidence shows

### 2.1 AI: competence without established feeling, but not without functional affect

Current AI systems show high competence in language, mathematics and planning. Whether any of them feels anything has not been established, so they are evidence that **I** at a high level does not require established **P**.

**Correction to the branch.** The branch’s starting claim was that AI shows intelligence “without emotions”. That is now too strong for **F**. In April 2026, Anthropic’s interpretability team reported internal representations of emotion concepts in Claude Sonnet 4.5 that causally change its outputs. They influenced the model’s preferences and its rate of misaligned behaviors such as reward hacking, blackmail and sycophancy (Sofroniew et al. 2026). The authors call this “functional emotions” and state that it does not show whether the model feels anything. The evidence therefore supports a narrower claim: high intelligence without established felt emotion, in a system that does have emotion-like control states it learned from human text.

### 2.2 Reward is not pleasure

In animal studies, changing dopamine signaling changes how hard an animal works for a reward (wanting) without changing its facial reactions to the taste (liking) (Berridge and Robinson 2003). So “the system has a reward signal” does not imply “the system enjoys anything”. This holds for brains, and the same logic applies to reinforcement-learning agents.

### 2.3 Emotion categories are not settled brain modules

A 2012 meta-analysis of brain imaging found no consistent one-to-one mapping between basic emotion categories (fear, anger, sadness and so on) and specific brain regions (Lindquist et al. 2012). Constructionist theories read this as showing that emotions are built from more general ingredients (Barrett 2017). Coordination theories reply that programs which coordinate many systems would be expected to look distributed in the brain anyway. Either way, an emotion word is not yet an established natural kind in the brain.

### 2.4 Fear circuits are not fear feelings

Defensive survival circuits that detect threats and trigger responses can be studied separately from the conscious feeling of fear (LeDoux 2012). This is the biological version of the F versus P split.

### 2.5 Emotion helps and hurts decisions

Patients with damage to emotion-related brain regions have been reported to decide worse in a gambling task (Bechara et al. 1997). That finding is disputed: a reexamination found that healthy participants knew more about the task consciously than the original account assumed (Maia and McClelland 2004). In the other direction, a similar patient group made *more* profitable choices in an investment game, because they did not become more cautious after the outcomes of earlier rounds, as the other participants did after both gains and losses (Shiv et al. 2005). The measured result is that emotion is neither the same as irrationality nor the same as rationality. What matters is how well a control architecture fits its environment.

### 2.6 Curiosity and boredom regulate information

Curiosity can be studied as a drive to close specific information gaps, and boredom as a push away from states that offer little new information (Gottlieb et al. 2013; Kidd and Hayden 2015). Artificial agents already implement curiosity-like exploration with mathematical bonuses for novelty, and a 2018 survey found that some reinforcement-learning agents with emotion-like signals learned faster or adapted better than plain agents (Moerland, Broekens and Jonker 2018). A curiosity-like policy is not the same as felt curiosity.

## 3. What follows, and under which assumptions

**E1. Felt emotion is not shown to be necessary for intelligence.** If a system shows high competence and felt emotion has not been established in it, then felt emotion has not been shown to be required for that competence. This is logic applied to the evidence in 2.1. It does not show that felt emotion is useless, or that no form of intelligence needs it.

**E2. Control is not optional.** Any agent that pursues goals with limited time and resources must decide what matters now, what to pursue, what to avoid and where to spend effort. That is true by definition of choosing among actions under limits. So an autonomous agent needs some mechanism for **V** and **M** and for switching priorities. Whether that mechanism has the shape of emotion is a separate question. This is the source of the branch’s summary: emotion is optional; control architecture is not.

**E3. An emotionless autonomous agent is coherent.** The branch’s benchmark case, Aster (CAB009), is a self-maintaining explorer that avoids threats without fear, explores without curiosity and cooperates without love. The case contains no contradiction. That shows the combination is possible in principle, not that any real system has it.

**E4. Why humans have emotion: a testable hypothesis.** A bounded, embodied, social organism facing fast threats cannot work out every response from scratch. A single coordinated state that shifts attention, memory, learning, body readiness and social signals together would save time. The branch calls this **control-state compression**: trading precision for speed by switching the whole system into a mode. The core idea is the coordination view of emotion credited in Section 7. The branch’s addition is the trade-off itself, which makes a prediction: compressed control should win when deadlines are tight and threats are fast, and lose when there is time to optimize each response separately (Section 4).

**E5. Moral relevance tracks P, not F.** A system can be damaged, or frustrated relative to its goals, without suffering. From functional affect alone (F), felt valence (P) cannot be inferred, so the 2026 functional-emotion finding does not by itself show that a model can suffer. *If* the premise that suffering is bad for the one who suffers, other things being equal, is accepted (the program has proposed it as a default but not adopted it), then evidence of P in a system would make its states morally relevant. This is conditional on that premise and on evidence of P, which current methods cannot yet supply.

## 4. What can be measured next

**Three-architecture comparison.** Build matched agents that differ only in how they set priorities:

- **A. Explicit optimization:** every decision is computed separately from current goals and estimates.
- **B. Global affect-like modes:** a small number of system-wide modes (for example threat, explore, recover) each shift attention, learning rate and action selection together.
- **C. Neuromodulator-like control:** several continuous global signals, modeled on dopamine, noradrenaline and serotonin, each tune the system.

Run all three on the same tasks and measure decision speed, robustness to surprises, resource use, adaptation after change, coordination with other agents, error recovery and vulnerability to adversarial manipulation.

**What control-state compression predicts.** If E4 is right, B should beat A when deadlines are tight and threats arrive fast, and A should beat B when there is time to optimize each choice. B should also be easier to manipulate: an attacker who can trigger the threat mode can redirect the whole system at once. If B never beats A even under time pressure, the compression hypothesis is weakened.

**Functional and felt affect, estimated separately.** For any artificial system, the probability that it has functional affect given the evidence should be estimated separately from the probability that it has felt valence. The first is now measurable with interpretability tools (2.1). The second is not, and should not be inferred from the first.

## 5. How each claim stands

Kinds: Evidence, Logic, Distinction, Conditional, Prediction, Open. Nothing in this essay rests only on opinion.

| # | Claim | Kind | Basis | Status |
|---|---|---|---|---|
| 1 | “Emotion” bundles six separable parts | Distinction | Each can occur without the others (Section 1) | Holds |
| 2 | Current AI shows high competence without established felt emotion | Evidence | Plain fact about capabilities; no accepted test of feeling | Holds |
| 3 | At least one large language model has functional emotion-like states that causally shape behavior | Evidence | Sofroniew et al. 2026 (Anthropic interpretability study) | Checked; one model, one lab |
| 4 | Wanting and liking come apart | Evidence | Berridge and Robinson 2003 | Checked |
| 5 | Emotion categories do not map one-to-one onto brain regions | Evidence | Lindquist et al. 2012 meta-analysis | Checked; interpretation disputed |
| 6 | Emotion can both help and hurt decisions | Evidence | Bechara 1997 (disputed by Maia and McClelland 2004); Shiv 2005 | Checked |
| 7 | Felt emotion is not shown to be necessary for intelligence (E1) | Logic | Follows from 2 | Holds |
| 8 | Any goal-directed autonomous agent needs control for priority and valuation (E2) | Logic | Follows from choosing among actions under limits | Holds |
| 9 | An emotionless autonomous agent is coherent (E3) | Logic | CAB009 contains no contradiction | Holds; shows possibility only |
| 10 | Emotion evolved partly as control-state compression (E4) | Prediction | Testable with the three-architecture comparison | Open |
| 11 | Functional affect does not establish felt valence (E5) | Logic | F can occur without P (2.4) | Holds |
| 12 | Felt valence would make states morally relevant | Conditional | On the proposed default premise | Premise not yet adopted |

**Open points.** Claim 3 narrows the branch’s starting wording, on the evidence of the 2026 study. Claim 12 depends on a premise the program has proposed but not adopted.

## 6. What’s new here

The labels say what the searches found, not how good each idea is.

- **The matched three-architecture comparison, including adversarial vulnerability: white space candidate.** Many single studies add emotion-like signals to learning agents, and a 2018 survey collects them. No matched comparison of explicit optimization, global affect-like modes and neuromodulator-like control on the same tasks, with manipulation risk measured, was found. The nearest work compares a neuromodulator-like agent with safety-constrained baselines only (Ruan, Fumarola and Torres 2025). Searched on 27 and 29 November 2026.
- **Control-state compression as a speed-for-precision trade-off: new combination.** The idea that emotions coordinate many systems at once is established (Cosmides and Tooby 2000; Simon 1967). Framing it as a trade-off with a falsifiable prediction about deadlines and attack risk was not found. The exact phrase returned no earlier use.
- **The six-part profile applied to any agent: new combination.** Component models of emotion already split appraisal, body changes, action tendencies, expression and feeling. Adding intelligence and valuation, and using the split to place artificial agents in one space, was not found in this form.
- **Emotion is optional, control is not: known in substance.** The point goes back to Simon’s 1967 account of emotion as an interrupt that redirects a serial processor.
- **Functional affect without established feeling in an AI system: known, and recent.** This is the 2026 interpretability finding in 2.1, which this essay uses as evidence rather than claims.

## 7. Related work

Listed for credit only, not used to judge anything here.

- **Emotion as coordination:** Cosmides and Tooby (2000) propose that emotions are superordinate programs that coordinate attention, perception, memory, learning, physiology and behavior. Herbert Simon (1967) treated emotion as an interrupt mechanism for a serial processor with many needs. E4 builds on both.
- **Emotion as control:** Cochrane (2018) develops a control theory of affective states as layers of regulative control. Gros (2011) argues that emotional control may be needed by any advanced intelligence when information, computing power and time are scarce. E2 states the need for control and leaves open whether it must take an emotion-like form.
- **Survival circuits versus feelings:** Joseph LeDoux (2012).
- **Wanting versus liking:** Kent Berridge and Terry Robinson.
- **Constructed emotion:** Lisa Feldman Barrett; the 2012 meta-analysis by Lindquist and colleagues.
- **Somatic markers and decisions:** Antonio Damasio, Antoine Bechara and colleagues; the reexamination by Maia and McClelland; Shiv and colleagues on the cost of emotion in investment.
- **Curiosity and information-seeking:** Gottlieb, Oudeyer and colleagues; Kidd and Hayden.
- **Emotion in artificial agents:** the 2018 survey by Moerland, Broekens and Jonker; Borotschnig (2025), arguing that emotion-like control can be built while excluding features linked to access consciousness; Sofroniew et al. (2026) on functional emotions in a language model.
- **Neuromodulator-like control in artificial agents:** Doya (2002) proposed that dopamine, serotonin, noradrenaline and acetylcholine act like global settings of a learning system. Ruan, Fumarola and Torres (2025) steer a trained agent with three neuromodulator-like gains. Sharma (2026) adds a numeric affect-regulating layer to language-model agents. These bear on architectures B and C in Section 4.
- **Component models of emotion:** Klaus Scherer’s component process model is the nearest earlier split of emotion into parts (Scherer 2009).

## References

Checked on 27 and 29 November 2026 against PubMed, Crossref, arXiv and publisher records.

Barrett, L. F. (2017). “The theory of constructed emotion: an active inference account of interoception and categorization.” *Social Cognitive and Affective Neuroscience* 12(1): 1-23. https://doi.org/10.1093/scan/nsw154

Bechara, A., Damasio, H., Tranel, D. and Damasio, A. R. (1997). “Deciding advantageously before knowing the advantageous strategy.” *Science* 275(5304): 1293-1295. https://doi.org/10.1126/science.275.5304.1293

Berridge, K. C. and Robinson, T. E. (2003). “Parsing reward.” *Trends in Neurosciences* 26(9): 507-513. https://doi.org/10.1016/S0166-2236(03)00233-9

Borotschnig, H. (2025). “Synthetic emotions and consciousness: exploring architectural boundaries.” arXiv:2505.01462.

Cochrane, T. (2018). *The Emotional Mind: A Control Theory of Affective States.* Cambridge University Press. https://doi.org/10.1017/9781108579056

Cosmides, L. and Tooby, J. (2000). “Evolutionary psychology and the emotions.” In M. Lewis and J. M. Haviland-Jones (eds), *Handbook of Emotions*, 2nd edition, pp. 91-115. Guilford.

Doya, K. (2002). “Metalearning and neuromodulation.” *Neural Networks* 15(4-6): 495-506. https://doi.org/10.1016/S0893-6080(02)00044-8

Gottlieb, J., Oudeyer, P.-Y., Lopes, M. and Baranes, A. (2013). “Information-seeking, curiosity, and attention: computational and neural mechanisms.” *Trends in Cognitive Sciences* 17(11): 585-593. https://doi.org/10.1016/j.tics.2013.09.001

Gros, C. (2011). “Emotional control - conditio sine qua non for advanced artificial intelligences?” arXiv:1112.1330.

Kidd, C. and Hayden, B. Y. (2015). “The psychology and neuroscience of curiosity.” *Neuron* 88(3): 449-460. https://doi.org/10.1016/j.neuron.2015.09.010

LeDoux, J. (2012). “Rethinking the emotional brain.” *Neuron* 73(4): 653-676. https://doi.org/10.1016/j.neuron.2012.02.004

Lindquist, K. A., Wager, T. D., Kober, H., Bliss-Moreau, E. and Barrett, L. F. (2012). “The brain basis of emotion: a meta-analytic review.” *Behavioral and Brain Sciences* 35(3): 121-143. https://doi.org/10.1017/S0140525X11000446

Maia, T. V. and McClelland, J. L. (2004). “A reexamination of the evidence for the somatic marker hypothesis: what participants really know in the Iowa gambling task.” *PNAS* 101(45): 16075-16080. https://doi.org/10.1073/pnas.0406666101

Moerland, T. M., Broekens, J. and Jonker, C. M. (2018). “Emotion in reinforcement learning agents and robots: a survey.” *Machine Learning* 107(2): 443-480. https://doi.org/10.1007/s10994-017-5666-0

Potvin, J. (2026a). *Labeling Claims by Kind of Support: A Claim Table for Philosophical Writing.* Method note, version 1.0, November 2026. https://doi.org/10.5281/zenodo.24606204

Potvin, J. (2026b). *Universal Inquiry: A Substrate-Neutral Architecture for Finite Inquiry.* Framework and test plan, version 0.4, November 2026. https://doi.org/10.5281/zenodo.24636208

Ruan, J. T., Fumarola, D. and Torres, J. (2025). “Knobs of the Mind: Dopamine, Serotonin, and a Maze-Running Rover.” Expo demonstration, ICML 2025. https://icml.cc/virtual/2025/46772

Scherer, K. R. (2009). “The dynamic architecture of emotion: Evidence for the component process model.” *Cognition and Emotion* 23(7): 1307-1351. https://doi.org/10.1080/02699930902928969

Sharma, D. (2026). “Gubernaut: A Deterministic Homeostatic Controller for Affect-Regulated LLM Agents, Validated Across Independent Model Families.” arXiv:2607.24339.

Shiv, B., Loewenstein, G., Bechara, A., Damasio, H. and Damasio, A. R. (2005). “Investment behavior and the negative side of emotion.” *Psychological Science* 16(6): 435-439. https://doi.org/10.1111/j.0956-7976.2005.01553.x

Simon, H. A. (1967). “Motivational and emotional controls of cognition.” *Psychological Review* 74(1): 29-39. https://doi.org/10.1037/h0024127

Sofroniew, N., Kauvar, I., Saunders, W. et al. (2026). “Emotion Concepts and their Function in a Large Language Model.” Transformer Circuits Thread, 2 April 2026. arXiv:2604.07729. https://transformer-circuits.pub/2026/emotions/index.html

Detailed papers behind this essay: PT055 to PT063 and CAB009 in the Universal Inquiry archive (unpublished).
