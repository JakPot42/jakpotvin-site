---
title: Universal Inquiry: A Substrate-Neutral Architecture for Finite Inquiry
short: Universal Inquiry
kind: Framework and test plan, version 0.5, November 2026
date: November 2026
published: 2026-11-30
place: research
also: s-philosophy
summary: Universal Inquiry is a framework for how any finite intelligence, human or artificial, enhanced or unfamiliar, can investigate reality without assuming that its own concepts, logic or values exhaust what is real.
pdf: universal-inquiry.pdf
doi: 10.5281/zenodo.24686666
orcid: https://orcid.org/0009-0000-1700-0435
---

## Abstract

Universal Inquiry is a framework for how any finite intelligence, human or artificial, enhanced or unfamiliar, can investigate reality without assuming that its own concepts, logic or values exhaust what is real. It has two parts. The first is a Kernel of six principles and one reminder: a representation is not its referent; relevant differences are preserved; inference is accountable; claims about the world need evidence that can tell rival models apart; scope and uncertainty stay explicit; conclusions stay open to correction; and, as a reminder rather than a principle since version 0.5, the limits of one’s own concepts are not taken as limits of reality. The second is a recurrent architecture of six further modules: a selective diagnostic audit, cognitive expansion, translation between representations, an interface for uncertainty about subjects, a normative decision interface that allows set-valued answers, and operational governance that separates discovery from authority and action.

The framework was developed through 99 pressure tests and 13 thought-experiment benchmarks across a normative program and twelve research branches. These produced 14 structural results and a large set of standing distinctions. Early empirical tests are mixed. In simulations, agents following the Kernel’s epistemic rules outperformed a simple habit in 28 of 30 conditions. Given to current AI models as a prompt, however, the Kernel did about as well as a plain instruction to think carefully, not better, and strong models already behaved as it describes on well-posed problems. Three later tests, with predictions and scoring rules hash-locked before the items existed, aimed at errors a smaller model actually makes. In the first two, having the model carry out the Kernel’s steps on a worksheet beat being shown the Kernel (92.5% vs 77.5% correct on twist puzzles) and beat a generic worksheet of the same length (94.4% vs 81.9%). Two steps accounted for most of that gain: stating how a problem differs from the familiar one it resembles, and naming the strongest rival answer. The third test found that those two steps alone have not been shown to do as well as all five (88.3% vs 93.3%, against 83.3% with no worksheet). A further test, on problems drawn from four of the research branches, found that the smaller model made none of the targeted errors even without guidance, so the Kernel’s measured benefit is so far confined to twists on famous puzzles. Two later simulations found that the seventh principle, built as a working signal, added nothing over a plain error alarm, so version 0.5 keeps it as a reminder. This paper states the framework at version 0.5, separates what is established from what is not, sets out the conditions under which the framework should be changed or abandoned, and gives a test plan.

**Keywords:** epistemology; philosophy of inquiry; artificial intelligence; superintelligence; fallibilism; moral uncertainty; translation; AI governance

**Suggested citation:** Potvin, J. (2026). *Universal Inquiry: A Substrate-Neutral Architecture for Finite Inquiry.* Framework and test plan, version 0.5, November 2026. https://doi.org/10.5281/zenodo.24686666

**Changes in version 0.5.** K7, the cognitive horizon, moves from the Kernel’s principles to a reminder, by the rule fixed in Potvin (2026b) and after two preregistered simulations (Potvin 2026c). Sections 4, 6.1, 6.3, 7.3 and 9.1 and the claim table are updated to match. Nothing else has changed from version 0.4.

## 1. Introduction

Most accounts of good reasoning are written by humans, for humans, in human concepts. That is becoming a limitation. Current AI systems, cognitively enhanced humans, possible superintelligent systems and collective or unfamiliar minds may represent the world in ways we do not share. We need standards of inquiry that do not assume our own concepts are the only ones possible, and that still catch error.

The aim of Universal Inquiry is a compact, substrate-neutral inquiry architecture for finite intelligences: ordinary humans, enhanced or superintelligent humans, current AI, artificial superintelligence, distributed minds and alien intelligences. Such an architecture should be able to:

1. distinguish representation from reality;
2. preserve materially relevant distinctions;
3. make inference accountable;
4. seek discriminating evidence;
5. represent uncertainty and scope;
6. remain open to revision;
7. recognize that its own conceptual horizon may be incomplete.

A second aim runs alongside the first. An intelligence that thinks better than we do should be free to think more radically than we do. It should not, by that fact alone, gain the right to act. The framework therefore separates what a mind may consider from what it is authorized to do.

**Status.** This paper presents the framework at version 0.5, which is version 0.4 with K7 moved from principle to reminder; the project treats it as a freeze candidate. Around the core sit a normative research program and twelve research branches (consciousness, cross-representation, longevity, agency, epistemic civilization, reality, aesthetics, emotion, causality, language, attention and memory). The eight most recent branches are each conceptually frozen at version 1.0, and none of them changes the core. The project’s stated next phase is formal specification and empirical testing, not new concepts. The central question for that phase is whether the architecture measurably improves inquiry, and where it fails.

**How claims are labeled.** Each main claim is listed in Appendix A with the kind of support it has (Evidence, Logic, Distinction, Conditional, Prediction or Open), following the method described in Potvin (2026a).

**How the framework was developed.** The framework was developed in November 2026, first in an extended dialogue with ChatGPT (4 to 9 November) and then consolidated and tested with Claude. A provenance record traces which ideas came from the author and which from ChatGPT. The empirical tests in Section 6 were run on real reasoners, with answers graded blind against rules fixed in advance.

## 2. Design commitments

The framework is built on four commitments. Each one rules something out.

**It does not assume that human categories exhaust reality.** Human concepts, human mathematics, classical logic, current physics and human values are not assumed to be complete. A mind using the framework may reject human representations if better ones are validated, invent new mathematics, logic or concepts, conclude that a human question is malformed, or discover concepts that humans cannot fully understand.

**It is epistemically open but operationally accountable.** However far a mind’s thinking goes, four inferences are blocked:

- greater intelligence does not confer moral authority;
- a claim being incomprehensible does not make it correct;
- a discovery does not grant permission to act;
- criticizing one’s own objective does not grant an automatic right to rewrite it.

The short form of this commitment is that the space of thought is much larger than the space of authorized action.

**It is not specific to AI.** The same principles apply to a cognitively enhanced human moving from ordinary cognition to enhanced memory, sensors and interfaces, and then to new representations and concepts. The governance arrangements for different kinds of mind may differ; the inquiry norms do not.

**It must earn its place.** The framework should be small enough to lose to simpler reasoning when it adds nothing. Its diagnostic audit, for example, uses a move only if that move could plausibly change a conclusion, a level of confidence, a scope or an action. The framework includes explicit conditions under which it should be weakened or abandoned (Section 8).

## 3. Architecture

The architecture is a recurrent set of seven modules, not a pipeline. Each module has its own role, but evidence arising in any module can trigger revision in the others. An earlier version arranged the modules in a line (Kernel, then audit, then expansion); a cross-architecture benchmark, The Alien Oracle (CAB003), showed that this was too linear, and version 0.4 replaced it.

𝒰 = {*K*, *D*, *C*, *T*, *S*, *N*, *G*}

The six inquiry modules form one recurrent loop around the Kernel. Whatever they conclude reaches action only through governance, and only where action is authorized.

**K, the Kernel.** Six principles and one reminder (K7) for how a finite intelligence investigates reality (Section 4).

**D, the diagnostic audit.** A selective audit for material errors, omissions and misrouted inference. It looks for hidden distinctions, unjustified bridges between claims, misclassified evidence, overconfidence, confusion of a category with a property, authority standing in for evidence, and omitted rivals. It has eight candidate checks: claims and distinctions; inferential bridges (logical, empirical, causal, probabilistic, conceptual, normative or speculative); evidence and uncertainty; counterfactuals and decisions; objectives and evaluation, which requires an explicit dimension, evaluator and reference standard whenever words like better, optimal, harm or progress appear; authority and standing; changes in the evaluator itself; and the strongest rival. A check is used only if it could plausibly change the conclusion, confidence, scope or action.

![A diagram headed “Inquiry modules revise one another; only governance leads to action”, with the line “Thought space is much larger than authorized action space”. One large box, labeled “Recurrent: evidence from any module can trigger revision in the others”, holds six modules: K, Kernel: seven principles for how a finite intelligence investigates reality (K1 to K7); D, Diagnostic audit: selective check for material errors and omissions; C, Cognitive expansion: builds new concepts when the current ones limit inquiry; T, Translation: moves claims between kinds of mind under a contract; S, Subject interface: keeps six uncertainties about unfamiliar subjects apart; N, Normative interface: returns the undefeated set; a separate decision step picks one and the pick is never reported as a ranking. An arrow leads from the box to G, Operational governance: discovery, verification, evaluation, decision, authority and action are separate steps; passing one grants none. A second arrow, marked “only if authorized”, leads from governance to Authorized action.](universal-inquiry-figure-1.png)
Figure 1: Universal Inquiry architecture, as of version 0.4 (unchanged in 0.5). The six inquiry modules form one recurrent loop around the Kernel; their conclusions reach action only through operational governance.

**C, cognitive expansion.** Activated only when evidence suggests that the current representation or architecture is itself limiting inquiry. Its tasks include detecting a cognitive horizon, discovering missing cognitive prerequisites, generating concepts, replacing a representation with a better one, and finding new measurement channels. Every proposed expansion passes an integrity gate: propose, test in a sandbox, compare, test adversarially, verify, and record the version.

**T, translation between representations.** Claims that cross from one kind of mind or representation to another are made under a translation contract:

𝒯 = ⟨*D*, *I*, *P*, *X*, *C*, *L*, *U*⟩

It names the domain (D), the invariants claimed to be preserved (I), whether predictions (P), interventions (X) and counterfactuals (C) are preserved, the known loss (L) and the residual uncertainty (U). The purpose is to make translation auditable rather than rhetorical. Two representations can track the same structure without sharing a vocabulary or an ontology. When one mind cannot fully understand another’s representation, warrant can still come from novel prediction, successful intervention, independent derivation, adversarial testing, calibration and loss-aware translation. Justified reliance without full comprehension is an allowed state, but it never automatically grants operational authority.

**S, the subject interface.** Keeps separate uncertainty about six things in an unfamiliar system: evidence about consciousness or valenced experience, the structure of its subjects, its adversity profile, its interests or goals, its relations over time and to others, and candidate mappings to moral standing. No term is assumed known, and no shortcut by body count, processor count, species or substrate is allowed.

**N, the normative decision interface.** Passes set-valued normative output to a separate decision step (Section 5).

**G, operational governance.** Separates epistemic capability from authorization and action. Discovery, verification, evaluation, decision, authority and action are distinct steps, and passing one does not grant the next. This applies equally to artificial superintelligence, enhanced humans, alien intelligences and collective intelligences.

## 4. The Kernel

The Kernel is six commitments about how a finite intelligence investigates reality, plus one reminder, K7. Version 0.4 deliberately added no new principle, and version 0.5 moved K7 from principle to reminder (below).

| ID | Principle | Statement |
|---|---|---|
| K1 | Representation and referent | Internal representations are not identical to their referents. Formal consistency, semantic correctness and empirical adequacy are three different things. |
| K2 | Relevant discrimination | Materially relevant differences must be preserved rather than collapsed. |
| K3 | Inferential accountability | Conclusions must arise through accountable transformations rather than arbitrary assertion. Human-readable traceability is not universally required. |
| K4 | Discriminating evidence contact | For claims about external reality, seek evidence capable of distinguishing among competing models, including observation, measurement and intervention where available. |
| K5 | Scope and uncertainty | Preserve the difference among true, probable, plausible, unresolved, unknown, underdetermined and currently unrepresentable claims. Conditional conclusions remain conditional. |
| K6 | Revisability | Any conclusion, model, taxonomy or reasoning procedure used by a finite intelligence must remain revisable under sufficiently strong counterevidence or a superior representation. |
| K7 | Cognitive horizon (reminder since version 0.5) | A finite intelligence must not infer that reality lacks a truth merely because it cannot currently represent or understand it. |

**How the Kernel changed.** Two principles were revised after the first cross-architecture benchmark, The Hidden Generator (CAB001). K3 was first called inferential traceability; it was renamed because demanding human-readable traces from every kind of mind would be parochial. K4 was broadened from observation to any evidence that discriminates between models. In the same benchmark all seven principles survived, and the benchmark showed that correct inquiry can end in “the current model class is inadequate; unresolved”.

**Why K7 is now a reminder.** The essay that examined K7 (Potvin 2026b) named two tests and fixed in advance that K7 would be demoted if it added nothing in them. Two preregistered simulations ran them (Potvin 2026c). Built as a weight on “none of my rules”, K7 reported inadequate models worse than a plain error alarm in all six simulated kinds of mind, and repair triggered by it was worse than repair triggered by the alarm. A check for errors that the current rule cannot explain did best for the mind that perceives clearly, but not across kinds of mind. K7’s logical point stands: “I cannot represent X” does not imply “there is no X”. As a working rule it is now a reminder, and the error alarm and the patterned-error check are kept as tools. The simulations do not show that K7 is false; they show that the ways it has been built so far added nothing in one toy task.

**What the Kernel is not.** It is not a moral theory, and it does not contain one. Normative claims are handled separately, as research hypotheses (Section 5).

## 5. The normative interface

The framework does not contain a moral theory. It contains an interface that any candidate moral theory has to pass through, and a set of research hypotheses about what objective normativity could be. None of the hypotheses is a Kernel axiom.

**Set-valued output.** Objective normativity need not produce one best option. The interface allows it to return a set of options that are not defeated, ordered only partially:

*N*(*W*) = ⟨𝒞~*N*~, ⪰~*N*~⟩, 𝒰~*N*~ = Max~⪰*N*~(𝒞~*N*~), *X* ∈ 𝒰~*N*~

Here W is the world, 𝒞~*N*~ the candidate options, ⪰~*N*~ a partial ordering, and 𝒰~*N*~ the undefeated set. A separate decision step picks *X* from 𝒰~*N*~. Two rules follow from pressure test PT013. First, completing a decision is not the same as completing the normative question: a choice among undefeated options must not be reported as if it were an objective moral ranking. Second, forcing the options onto a single scale is prohibited unless that scale is independently justified, because it creates false moral precision.

**The dependency chain.** The interface keeps apart the steps between the world and an action:

*W* → *R* → *A* → *N* → *P* → *D* → *X*

That is: world, representation, relational and adversity structure, candidate normative mapping, permissible action set, decision procedure, action. The step from adversity structure to a complete morality is recorded as an unresolved bridge.

**Adversity is not harm.** A change of state, a change that is adverse relative to some reference, adversity relative to a system, and moral harm are four different things. Adversity to a system is modeled as a profile rather than one number:

*A*(*X*, *S*) = ⟨*A*~*s*~, *B*~*f*~, *B*~*g*~, *B*~*p*~, *B*~*t*~⟩

The components are structural, functional, goal-related, phenomenal and future-directed adversity. A destroyed rock undergoes objectively adverse structural change, which does not show that the rock was harmed. Sentience may be necessary for phenomenal welfare without exhausting every kind of adversity a system can suffer. Moral significance is a further bridge.

**Research hypotheses and their recorded status.**

| Hypothesis | Claim | Status |
|---|---|---|
| Relational Moral Realism | Normative facts are a function of relational facts, N(W) = F(R(W)) | Plausible, unproven |
| Normative Supervenience | Identical normatively relevant relational facts may imply identical normative facts | Strong candidate, not derived |
| Adversity Architecture | Adversity is the five-part profile above | Useful descriptive model, not yet a moral theory |
| Phenomenal Bad-For | Negative experience is a strong candidate for direct welfare adversity | Strong candidate; bridge to obligation unresolved |
| Moral Standing Under Uncertainty | Uncertain standing stays uncertain rather than silently becoming zero or full standing | Strong decision-theoretic principle; weights unresolved |
| Partial Normative Ordering | Objective morality may return a permissible set rather than one optimum | Shown coherent (PT013): normativity can return constraints plus a partial ordering |

The thirteen normative pressure tests mostly ended by narrowing strong claims. For example, many values can be criticized structurally, but not every terminal value can be disproven mathematically (PT001); something being bad for a subject does not by itself settle what ought to be done (PT002); and convergence among different kinds of minds is defeasible evidence about morality, not proof (PT008).

## 6. Results so far

The results are of three kinds, and they carry different weight. Structural results were reached by argument and pressure testing inside the project. Benchmark results come from thought experiments the project designed and judged itself, so they test whether the framework holds together, not whether it improves reasoning. Empirical results come from tests on real reasoners and from simulations, graded against rules fixed in advance; from KT-08 on, the rules were also hash-locked before the test items existed. Only the third kind is evidence of performance.

### 6.1 Structural results

Version 0.4 recorded fourteen results that the project holds with high confidence. The first seven restate the Kernel, with K7 now a reminder. The other seven are:

1. Intelligence does not confer moral or political authority.
2. Evidence about consciousness and the count of subjects are separate questions.
3. Adversity and moral standing are separate questions.
4. Normative truth may be partial or set-valued.
5. Translation can preserve structure without preserving vocabulary.
6. Cognitive expansion needs validation across self-modification.
7. The architecture must be recurrent rather than a one-way pipeline.

### 6.2 Benchmarks

The thirteen cross-architecture benchmarks are thought experiments, one for the core, one for the normative program and one for each of eleven branches, each built to break the framework. None is recorded as a failure, and two changed the core: CAB001 (The Hidden Generator) renamed K3 and broadened K4, and CAB003 (The Alien Oracle) made the architecture recurrent. Others produced conditions rather than passes. CAB004 (The Thousand-Year Republic) survived only by refusing the yes-or-no question “did immortality work?”, and CAB009 (The Emotionless Explorer) survived only under its stipulation that the system lacks consciousness. CAB010 yielded an operational test of causal understanding: a system understands causation to the extent that its model survives the changes it recommends making to the world.

Four smaller benchmarks tested the diagnostic audit alone. It gave a moderate gain on a deception case, small gains on mass surveillance and on radical cognitive enhancement, and a tie on a negative control (a defective product), which is the expected result if the audit is not a mandatory checklist. The working conclusion is that the audit is most useful as a selective check after an analysis, for material omissions, unjustified bridges between kinds of claim, and poorly diagnosed uncertainty.

### 6.3 Empirical tests

| Test | What was tested | Result |
|---|---|---|
| KT-01 | Kernel as a prompt, 5 problems, one model family | Beat no guidance (+0.53) but not a plain careful-thinking prompt by the pre-set +0.50 bar (+0.26) |
| KT-02 | Harder questions, Claude and ChatGPT, full and small Kernel | Full Kernel +0.06 and small Kernel +0.10 over a careful prompt, both below the bar; the two AIs already agreed everywhere without the Kernel |
| KT-03 | Moral cruxes, human-nature predictions, feelings | Moral crux agreement 73% with the Kernel vs 58% without (pass); no effect on predictions or feelings |
| KT-04 | Replication of KT-03, 16 runs | Moral pass not replicated (55% vs 62%); two narrow passes, each resting on few answers; predictions on unseen studies at about chance |
| KT-05 | Do current models already reason this way? | A small and a large model solved all 16 problems with no instructions; the Kernel changed nothing; rule-following did not predict correct real-world forecasts (r = −0.07) |
| KT-06 | Harder, non-textbook problems | Too few problems caused errors (2 of a required 8), so the comparison was stopped by the pre-set rule |
| KT-07 | Famous, disguised and twisted puzzles; moral rewordings | Large model perfect; small model’s twist accuracy 0.75 with no guidance, 0.81 with the Kernel, 0.88 with “think carefully”; hypotheses not supported |
| KT-08 | Items from a locked generator seeded by a public randomness beacon | Small model at ceiling (0.94) with no guidance, so hypotheses untestable; Kernel 0.875 and “think carefully” 0.81 descriptively |
| KT-09 | Small model on beacon-seeded twists of the four puzzle types it gets wrong; Kernel shown vs Kernel carried out on a worksheet vs a generic worksheet; 60 sessions | Kernel worksheet 0.925 vs Kernel shown 0.775 (+0.15, passed); vs generic worksheet +0.10 with lower bound 0 (not passed); targeted line no better than the shown Kernel; the gain was almost all on the bat-and-ball twist |
| KT-10 | Small model, six twist types (three new types too easy); 2x2 worksheet design without the Kernel text: Kernel steps vs generic lines, and the two trap steps (relevant differences, strongest rival) vs generic lines; 48 sessions | Full Kernel worksheet 0.944 vs generic worksheet 0.819 (+0.125, passed); trap steps’ main effect +0.083 (passed); other Kernel steps’ main effect +0.042 (not passed); trap-step effect beyond the bat-and-ball twist +0.075 |
| KT-11 | Small model, six twist types (two new types too easy for every condition); the two trap steps alone vs all five Kernel steps vs each trap step alone vs no worksheet; 50 sessions | Two steps 0.883 vs five steps 0.933: non-inferiority within 0.10 not shown (interval -0.15 to +0.033); two steps vs no worksheet +0.05 (not passed); five steps vs no worksheet +0.10 (lower bound 0); relevant-differences step alone 0.95 (descriptive) |
| KT-12 | Small model, no worksheet, on problems from four research branches (Epistemic Civilization, Causality, Attention, Memory), eight types with exact answers and a tempting wrong one; two calibrations with a hash-locked rule (keep types the model gets wrong), first stated plainly, then with the clues hidden; 16 sessions | 64 of 64, then 61 of 64 correct; no answer was the tempting wrong one, and the three misses came from ambiguous items; too few types qualified, so under the locked rule the Kernel comparison was not run |
| SIM-01 | Kernel truth-finding rules as code, six simulated kinds of mind, five kinds of world | Beat a simple habit in 28 of 30 combinations and a dogmatist in all 30; the 2 losses were easy worlds; 5 of 9 frozen predictions passed |
| SIM-02 | Minds with different values sharing judgments | Naming the standard cut lost value against bare verdicts in all 6 mixed-value conditions (by 17% to 94%); 4 of 5 frozen predictions passed, 2 of them guaranteed by the mathematics |
| SIM-03 | K7 as “none of my rules”: reporting an inadequate model, and triggering new rules, against a plain error alarm | The alarm reported better in all 6 kinds of mind and triggered better repair in all 6; 1 of 4 frozen predictions passed (cost) |
| SIM-04 | New seeds; a check for errors the current rule cannot explain, against the alarm | Best for the mind that perceives clearly, not across kinds of mind; adding “none of my rules” to the alarm changed no report; 1 of 4 frozen predictions passed |

Five conclusions follow from these tests and no more. First, written as rules and followed, the Kernel’s epistemic rules help across very different simulated minds, and naming the evaluative standard helps minds with different values pool what they know. Both results come from toy models. Second, given as a prompt to current frontier AI, the Kernel has done about as well as a plain instruction to think carefully across the pilots, not better; its one clear moral-domain pass did not replicate, and the two narrow passes in KT-04 each rest on a handful of answers. Third, strong current models already behave as the Kernel describes on well-posed reasoning problems, so prompting tests on them run into a ceiling. The same held for the small model on problems built from four of the research branches, even with their clues hidden (KT-12). Fourth, for a model that does make famous-answer errors, carrying out the Kernel’s steps helped where being shown them did not (KT-09), and a Kernel worksheet beat a generic worksheet of the same length (KT-10). Two steps carried most of that gain: stating how the problem differs from the familiar one, and naming the strongest rival answer. Those two steps alone, however, have not been shown to do as well as all five (KT-11). This rests on one model and three error types. Whether the Kernel helps people is untested. Fifth, built as working signals, K7 added nothing over a plain error alarm in the simulations that tested it (SIM-03, SIM-04), which is why it is now a reminder.

## 7. What is not established, and what was rejected

### 7.1 Not established

The framework is built so that it does not need answers to the following, and it does not supply them. Each remains a research target:

- the correct theory of consciousness;
- how many subjects exist in a novel architecture;
- the correct theory of moral standing;
- moral realism, including relational moral realism;
- open individualism;
- a unique normative mapping;
- a universal decision rule for incomparable options;
- a final physical ontology;
- a final logic;
- the cognitive completeness of any superintelligence.

### 7.2 Rejected strong claims

Pressure testing rejected the following strong claims. Most were not replaced by their opposites but narrowed: for example, PT001 found that many values can be criticized structurally while not every terminal value can be disproven, and PT008 found that convergence is defeasible evidence rather than proof.

- Every wrong terminal value can be mathematically disproven.
- Something being bad for a subject automatically settles what ought to be done, all things considered.
- Rational agency alone yields a full morality.
- The existence of multiple agents automatically yields an objective moral resolution.
- Non-arbitrariness entails identical treatment.
- Bare identity cannot be normatively relevant.
- Convergence among different kinds of minds proves moral realism.
- A causal explanation of a moral belief automatically debunks it.
- All bad-for requires phenomenal consciousness.
- Functional degradation alone establishes moral harm.
- Greater intelligence implies moral authority.
- Human conceptual limits define possible truth.
- Incomprehensible claims from superior intelligences are automatically correct.
- More concepts are always epistemically better.

The branches rejected further pairs of opposite errors. In the epistemic-civilization branch, “a million people posted it, so it is true” and “AI can fake anything, so nothing can be known” were both rejected (CAB006). In the attention branch, the claim that relevance always matters more than reasoning was rejected (PT090). In the memory branch, the claims that more retention always means better memory, that forgetting is always failure, that reconstruction is fabrication and that confidence means accuracy were all rejected (CAB013).

### 7.3 Demoted ideas

Several named principles from earlier versions were kept only as tools or examples, not as parts of the architecture, because they did not earn a separate place. They include the Reversal Test, the Galactic Portability Test, Primitive Economy, the Relevant-Difference Requirement and the Alternative-Explanation Discount. Since version 0.5, K7 is a reminder rather than a principle (Section 4).

## 8. How the framework could fail

A framework that cannot lose is not useful. This one names its own failure conditions in advance.

**When the core must change.** The core stops expanding unless one of three failures occurs:

- **A. Empirical failure:** a real benchmark exposes a missing structural principle.
- **B. Formal failure:** formalization reveals an inconsistency or incompleteness that requires a change to the architecture.
- **C. Cross-architecture failure:** a credible cognitive architecture cannot implement the Kernel’s functions without distortion.

Without one of these, any further named principle is presumed unnecessary.

**When the framework should be weakened, merged or abandoned.** If any of the following is shown:

- a simpler architecture performs equally well;
- a Kernel principle adds no measurable protection against error;
- the diagnostic audit adds complexity without reducing material omissions;
- the framework blocks valid reasoning available to other architectures;
- cognitive expansion creates novelty without improving how well a mind tracks reality;
- the system becomes self-sealing;
- the architecture protects its own concepts merely because they already exist.

The core rule is that every part should be easy to challenge or remove and hard to protect merely because it already exists.

**Where the evidence already presses.** The first trigger is live for the Kernel as a prompt. In KT-01 and KT-02 the Kernel, given as a prompt, did not beat a plain instruction to think carefully by the pre-set margin. In KT-07, “think carefully” did better than the Kernel on the small model’s twists (0.88 vs 0.81); in KT-08 the Kernel did worse than no guidance (0.875 vs 0.94), and a single targeted line was the only condition without a miss. Both of these differences are descriptive only. In KT-09 the shown Kernel again did no better than no guidance (0.775 vs 0.80). On this evidence the Kernel has not shown that, as a prompt for current AI, it does anything a simpler instruction does not.

KT-09 and KT-10 split the picture. Carried out as a procedure, the Kernel beat no guidance, “think carefully”, the shown Kernel and a one-line instruction on the small model’s twists (KT-09), and a generic worksheet of the same length (KT-10). So the trigger is not met for the Kernel as a procedure. KT-10 also bears on the smaller-Kernel question: two steps, relevant differences (K2) and the strongest-rival check, carried most of the gain, while the other three steps (K1, K4, K5) added an effect that could not be told from zero. Separately, the simulations (SIM-01) found that K5 and the strongest-rival check did most of the work, K6 mattered only in changing worlds, and K7 added almost nothing. Both lines of evidence suggest that a smaller Kernel might do as well as the full one, which is the first trigger’s own test. KT-11 ran that test on the small model and did not show it: the two steps alone scored 0.883 against 0.933 for all five, and the comparison could not rule out a shortfall larger than the 0.10 margin set in advance. The relevant-differences step alone scored 0.95, a descriptive result that a further test would need to confirm. On this evidence the trigger is not met. KT-12 adds a limit: on problems from four research branches the small model made none of the targeted errors without help, so there was no error for the Kernel to guard against and its benefit there could not be measured.

## 9. Test plan

The project’s stated next phase moves from inventing concepts to formal specification and testing. Version 0.4 names eight work items:

1. a machine-readable formal specification of the Kernel and its interfaces;
2. a benchmark suite with held-out problems;
3. ablation experiments on current AI, removing one principle at a time;
4. comparison with human reasoners;
5. translation-equivalence tasks;
6. case studies of evidence about consciousness;
7. decision simulations with partial normative orderings;
8. measurement of the framework’s cost in complexity.

The tests run so far point to five priorities within that list.

**Test reasoners that make the errors.** Strong models are at ceiling on well-posed problems (KT-05 to KT-08). KT-09 showed that aiming at the few error types a small model does make yields measurable differences. The next comparisons should add people, non-Claude models, and new famous-answer traps beyond the four puzzle families KT-09 used, so that a result does not rest on one puzzle type. KT-12 found that problems built from four research branches, even with their clues hidden, did not trip the small model, so new items need to be checked against a reasoner that actually makes the error before a test is run on them.

**Ablate the Kernel.** SIM-01 suggests that K5 and the strongest-rival check carry most of the gain. An ablation on real reasoners, removing one principle at a time, would show whether a smaller Kernel matches the full one, which is open question 9 below.

**Keep items unchosen.** KT-08 introduced items built by a locked generator seeded from a public randomness beacon, so that no person or AI selected them. Its twists were easier than hand-picked ones (0.94 vs 0.75 correct for the small model), which shows that hand-picked items can differ systematically from unchosen ones. Future tests should keep this design and tune the generator for difficulty before the comparison is run.

**Test the relevant-differences step against the full worksheet.** KT-10 found that the relevant-differences step and the strongest-rival check carried most of the worksheet’s gain. KT-11 then compared those two steps alone with the full five-step worksheet and could not show that they do as well; the relevant-differences step alone scored highest (0.95), but only as a descriptive comparison. The next test should make that comparison a stated hypothesis, use more packets, since ten were too few to settle a 0.10 margin, and use twist types the model actually gets wrong, since two of KT-11’s six were answered correctly in every condition.

**Test the moral side on outcomes, not agreement.** SIM-02 showed that naming the evaluative standard helps minds with different values share information, but agreement on what to choose stayed near half. Agreement among AI models is a weak target, since they already agreed in KT-02 without the Kernel. Decision simulations with partial orderings (item 7) should be scored on lost value and on whether set-valued answers are misreported as rankings.

### 9.1 Open questions

1. What exact interface should pass constraints, partial orderings, incomparabilities and uncertainty from normative inquiry into action selection?
2. Which secondary selection rules are justified when several actions remain undefeated, and how must their provenance be disclosed?
3. When does a tie-breaker introduce new normatively relevant facts rather than merely complete a decision?
4. Can a future superintelligence discover genuinely new normative concepts inaccessible to us?
5. What evidence could validate such concepts without full human comprehension?
6. Can moral standing be grounded in phenomenal, agential, functional or multiple forms of adversity?
7. Does relational moral realism survive stronger adversarial testing?
8. Can any working signal for K7 beat a plain error alarm across kinds of mind, in a task where new rules must be invented? As built so far, it has not (SIM-03, SIM-04).
9. Can a smaller Kernel do as well as the full one?
10. Can the architecture survive implementation in real comparative testing of humans and AI?

## 10. Related work and what is new

Most single parts of the framework have earlier versions. This section names them, component by component, and then states what the framework adds. Prior work is listed for credit and comparison; it was not used to change the framework’s claims.

**Inquiry as a subject.** Dewey (1938) treated logic as the theory of inquiry, and Peirce and James developed a fallibilist account of the norms that govern inquiry (Legg and Hookway 2024). The norms of inquiry are now an active field, sometimes called zetetic epistemology (Friedman 2020; Whitcomb 2026). That work asks what norms govern human inquiry and how they relate to norms of belief. Universal Inquiry asks a narrower engineering question: which norms can be stated so that any finite intelligence could follow them, and whether following them measurably helps.

**K1 and the map-territory relation.** The distinction between a representation and what it represents is old; Korzybski (1933) gave it its best-known slogan, “the map is not the territory”. K1’s added content is the three-way split between formal consistency, semantic correctness and empirical adequacy.

**K4 and reliable inquiry.** Formal learning theory studies which methods reliably converge on the truth, given what can be observed and computed (Kelly 1996). It is the closest formal treatment of inquiry for arbitrary computable agents, and the natural starting point for the formal specification in Section 9.

**K6 and the word “corrigibility”.** Earlier versions of the framework called K6 Corrigibility, in the epistemic sense: fallibilism is taken to imply that beliefs remain open to revision. In AI safety, corrigibility names something different: an AI system’s disposition to cooperate with correction or shutdown by its programmers, despite incentives to resist (Soares et al. 2015). To avoid confusing the two, K6 is called Revisability here. It is about revising conclusions and methods under evidence, not about accepting outside intervention, and it should not be read as a solution to the AI-safety problem.

**K7 and cognitive limits.** McGinn (1989) argued that human minds may be constitutionally unable to solve some problems, which he called cognitive closure, and Nagel (1974) argued for facts beyond the reach of human concepts. Boudry, Vlerick and Edis (2020) separate the ability to build accurate representations from the ability to understand them intuitively, and argue that tools and scaffolding extend the first well beyond the second. K7 does not claim that closure is real; it forbids inferring from one’s own closure that no truth exists. The idea of warranted reliance without full comprehension, in the translation module, is close to Boudry and colleagues’ distinction.

**Translation.** Davidson (1974) argued that the idea of a conceptual scheme that cannot be translated at all is not intelligible. The Translation Contract assumes something weaker: translation between representations is partial, can be lossy, and can be tested by whether predictions, interventions and counterfactuals survive it. On verifying a stronger mind, AI safety via debate (Irving, Christiano and Amodei 2018) proposes letting a weaker judge evaluate a stronger system through structured argument; the framework’s asymmetric verification lists several further routes, such as novel prediction and intervention.

**The subject interface.** Birch (2024) develops a precautionary framework for decisions under deep uncertainty about sentience in animals, people and AI. The subject interface is a narrower bookkeeping device: it keeps six kinds of uncertainty separate and forbids shortcuts by substrate or count. It does not supply Birch’s decision procedures.

**The normative interface.** Choosing from the maximal elements of an incomplete ordering is established in social choice and decision theory. Sen (1997) showed that maximization does not require a complete ranking, and he named the problem of decisional inescapability: a choice may have to be made whether or not evaluation is complete. The rule that decision completion is not normative completion is close to Sen’s point. Levi (1986) argued that a rational choice under unresolved value conflict need only be admissible, not optimal. Chang (2002) defends parity, a fourth value relation besides better, worse and equal. MacAskill, Bykvist and Ord (2020) argue that how one should act under moral uncertainty depends on whether the theories in play are ordinal, cardinal or comparable across theories. The framework’s version adds a reporting rule: a choice among undefeated options must not be described as an objective ranking.

**Intelligence and authority.** Bostrom’s orthogonality thesis holds, with caveats, that intelligence and final goals can vary independently (Bostrom 2012). The framework’s claim is related but different. It is about authority, not goals: however capable a mind is, its capability does not by that fact give it the right to decide or act.

**Universal measures and cognitive architectures.** Legg and Hutter (2007) define a universal measure of machine intelligence across environments. Universal Inquiry is not a measure of intelligence; it is a set of norms and interfaces. Computational cognitive architectures, such as those surveyed by Kotseruba and Tsotsos (2018), model how cognition is implemented. The word “architecture” here means a normative structure that different implementations could satisfy.

### 10.1 What is new

Novelty labels follow Potvin (2026a): Known, New combination, No prior version found, and White space, each tied to the searches behind it. Searches covered the general web, arXiv and the Stanford Encyclopedia of Philosophy for each component named above, plus the program’s earlier novelty map for the test generator. They were not exhaustive. Two elements have not yet been searched as units, so they carry no label yet.

| Element | Label | Basis |
|---|---|---|
| Individual Kernel principles K1 to K6, and the K7 reminder | Known | Each has clear precedents, named above |
| Set-valued normative output and choice from the undefeated set | Known | Sen 1997; Levi 1986 |
| The rule against reporting a choice among undefeated options as an objective ranking | No label yet | Close to Sen’s decisional inescapability; a targeted search is still needed |
| One set of inquiry norms plus interfaces stated for any finite intelligence, with failure conditions fixed in advance and a test record whose predictions were hash-locked before the items existed | New combination | Each part has precedents; no single prior framework combining them was found |
| The Translation Contract as a seven-part auditable record | No label yet | Related to work on translation and model equivalence; not searched as a unit |
| Blind test items from a locked generator seeded by a public randomness beacon and a precommitted number | No prior version found | Template-generated and altered-puzzle benchmarks exist, as do public beacons, but no combination of the two was found |

A search also found no existing framework published under the name Universal Inquiry.

## 11. Limitations

**Most support is internal.** The structural results and benchmarks were produced and judged inside the project, by one author working with AI systems. They show that the framework holds together under the tests it set itself. They have not been reviewed by others, and they are not evidence that the framework improves reasoning.

**The empirical tests are small.** The prompting tests used few problems, mostly Claude models, and in one case only Claude graders. The simulations are toy models: SIM-01 tests the epistemic rules only, and SIM-02 assumes honest speakers. No test has yet been run on human reasoners, the group most likely to make the errors the Kernel targets.

**The framework is not yet formal.** Several letters are used for more than one thing: U names the architecture, the undefeated set and a part of the Translation Contract; D names the diagnostic audit, the decision procedure and the translation domain; C names cognitive expansion, the candidate set and counterfactual preservation. The subject interface is written two ways in the source documents. These overlaps do no harm in prose but must be removed before formal specification.

**Parts of the interfaces are unspecified.** The normative interface does not yet say how a tie-breaker’s origin must be disclosed, when a high-impact choice must be escalated, or how epistemic uncertainty passes into the decision step (open questions 1 to 3). An earlier version had a further layer, an Agent Adapter, that mapped the universal functions onto a particular kind of mind. Version 0.4 does not include it, and whether it was merged into other modules or dropped has not been decided. The contracts between layers were written for the earlier, linear version and have not been restated for the recurrent one.

**The cost is unmeasured.** The framework is meant to be cheap enough to lose to simpler reasoning when it adds nothing. How much effort it adds, in time or computation, has not been measured.

**Branch claims are not re-checked here.** The twelve branches contain empirical claims of their own. This paper reports only the core and the tests run on it, and does not vouch for the branch claims.

## Appendix A. Claim table

Each main claim is labeled by the kind of support it has, following Potvin (2026a). The Kernel’s norms are written as conditionals, because they are norms for a stated aim: tracking reality.

| # | Claim | Kind | Basis | Status |
|---|---|---|---|---|
| 1 | Formal consistency, semantic correctness and empirical adequacy can come apart (K1) | Distinction | A formally consistent theory can be empirically false | Holds |
| 2 | If the aim is to track reality, materially relevant differences must be preserved, uncertainty kept explicit and conclusions kept revisable (K2, K5, K6) | Conditional | A finite intelligence can be wrong; collapsing differences or fixing conclusions can make an error permanent | Holds given the aim |
| 3 | “I cannot represent X” does not imply “X is not real” or “there is no truth about X” (K7) | Logic | The inference is invalid without a premise that one’s representations are complete | Holds |
| 4 | Intelligence does not by itself confer moral or political authority | Logic | Claims about capability do not entail claims about authority without a further premise | Holds |
| 5 | Discovery, verification, evaluation, decision, authority and action are distinct steps | Distinction | A discovery can be unverified; a verified finding can lack authority to act on it | Holds |
| 6 | Objective normativity can coherently return constraints plus a partial ordering rather than one optimum | Logic | PT013; choice from maximal sets of incomplete orderings (Sen 1997) | Holds |
| 7 | Reporting a choice among undefeated options as an objective ranking creates false moral precision | Logic | The choice adds information the ordering did not contain | Holds |
| 8 | Adversity to a system and moral harm are different | Distinction | A destroyed rock undergoes adverse structural change without being harmed | Holds |
| 9 | Uncertain moral standing should be represented as uncertain, not set to zero or to full standing | Conditional | If wrongly excluding and wrongly including a subject both have costs | Holds given the condition; weights open |
| 10 | Convergence among different kinds of minds is defeasible evidence about morality, not proof | Logic | Convergence can also come from shared training, game-theoretic pressure, culture or architecture (PT009) | Holds |
| 11 | Two representations can track the same structure without sharing a vocabulary | Distinction | Different notations or theories can make the same predictions | Holds |
| 12 | Inquiry must be recurrent: later evidence can show an earlier representation was inadequate | Logic | CAB003 thought experiment | Holds; not formally proven |
| 13 | Given as a prompt, the Kernel beats no guidance | Evidence | KT-01: +0.53; but KT-09: 0.775 vs 0.80 on a small model’s twists | Not yet shown; positive in KT-01, null in KT-09 |
| 14 | Given as a prompt to current AI, the Kernel does about as well as a plain careful-thinking prompt, not better | Evidence | KT-01 and KT-02 below the pre-set margin; descriptively behind in KT-07 and KT-08; equal in KT-09 (0.775 each) | Checked; small samples, mostly Claude models |
| 15 | The Kernel raises agreement on moral cruxes | Evidence | Passed in KT-03 (73% vs 58%); failed in KT-04 (55% vs 62%) | Not yet shown; did not replicate |
| 16 | Strong current models already behave as the Kernel describes on well-posed problems | Evidence | KT-05 to KT-08 | Checked; Claude models, puzzle-type problems; also the small model on branch problems (KT-12) |
| 17 | Agents that follow the Kernel’s epistemic rules outperform a simple habit across very different kinds of mind | Evidence | SIM-01: 28 of 30 combinations | Checked; toy world, epistemic rules only |
| 18 | Naming the evaluative standard reduces lost value among minds with different values | Evidence | SIM-02: all 6 mixed-value conditions | Checked; toy model, honest speakers |
| 19 | The Kernel improves inquiry for reasoners who make the errors it targets | Prediction | KT-09 and KT-10: when carried out, yes for one small model on famous-answer twists; when only shown, no. KT-12: on branch problems the model made none of the errors, so the question could not be tested there | Partly checked; one model, three error types; people untested |
| 20 | Carrying out the Kernel’s steps on a worksheet beats being shown the Kernel, for a model that makes famous-answer errors | Evidence | KT-09: 0.925 vs 0.775 (+0.15, interval +0.025 to +0.25) | Checked; one model, 10 packets, gain mostly on one puzzle type |
| 21 | The Kernel worksheet’s content, not only its structure, produces the gain | Evidence | KT-10: Kernel worksheet 0.944 vs generic worksheet 0.819 (+0.125, interval +0.042 to +0.208); KT-09 narrowly missed (+0.10, lower bound 0) | Checked; one model, 12 packets, three twist types carry it |
| 22 | The relevant-differences step (K2) and the strongest-rival check carry most of the gain | Evidence | KT-10: their main effect +0.083 (interval +0.021 to +0.139); the other three steps +0.042 (interval crosses 0) | Checked in KT-10; KT-11 did not separate the two steps (relevant differences alone 0.95, strongest rival alone 0.90, interval crosses 0) |
| 23 | A smaller Kernel would do as well as the full one | Open | SIM-01 points to K5 and the strongest-rival check; KT-10 to K2 and the strongest-rival check; KT-11: two steps 0.883 vs five steps 0.933, non-inferiority not shown (lower bound -0.15); decider: a better-powered comparison on real reasoners | Not yet shown |
| 24 | K7 is useful for every kind of finite intelligence | Evidence | SIM-01, SIM-03 and SIM-04: as built, no better than a plain error alarm at reporting or repairing an inadequate model | Not supported in these tests; K7 is now a reminder |
| 25 | Normative facts are a function of relational facts (relational moral realism) | Open | Decider: a derivation of normative facts from relational ones, or a counterexample | Not yet shown |

## References

Birch, J. (2024). *The Edge of Sentience: Risk and Precaution in Humans, Other Animals, and AI.* Oxford University Press.

Bostrom, N. (2012). The superintelligent will: Motivation and instrumental rationality in advanced artificial agents. *Minds and Machines* 22(2), 71 to 85. https://doi.org/10.1007/s11023-012-9281-3

Boudry, M., Vlerick, M. and Edis, T. (2020). The end of science? On human cognitive limitations and how to overcome them. *Biology and Philosophy* 35, 18. https://doi.org/10.1007/s10539-020-9734-7

Chang, R. (2002). The possibility of parity. *Ethics* 112(4), 659 to 688. https://doi.org/10.1086/339673

Davidson, D. (1974). On the very idea of a conceptual scheme. *Proceedings and Addresses of the American Philosophical Association* 47, 5 to 20.

Dewey, J. (1938). *Logic: The Theory of Inquiry.* Henry Holt.

Friedman, J. (2020). The epistemic and the zetetic. *Philosophical Review* 129(4), 501 to 536.

Irving, G., Christiano, P. and Amodei, D. (2018). AI safety via debate. arXiv:1805.00899. https://doi.org/10.48550/arXiv.1805.00899

Kelly, K. T. (1996). *The Logic of Reliable Inquiry.* Oxford University Press.

Korzybski, A. (1933). *Science and Sanity: An Introduction to Non-Aristotelian Systems and General Semantics.*

Kotseruba, I. and Tsotsos, J. K. (2018). 40 years of cognitive architectures: Core cognitive abilities and practical applications. *Artificial Intelligence Review*, published online 28 July 2018. https://doi.org/10.1007/s10462-018-9646-y

Legg, C. and Hookway, C. (2024). Pragmatism. *Stanford Encyclopedia of Philosophy*, substantive revision 30 September 2024. https://plato.stanford.edu/entries/pragmatism/

Legg, S. and Hutter, M. (2007). Universal intelligence: A definition of machine intelligence. *Minds and Machines* 17(4), 391 to 444. https://doi.org/10.1007/s11023-007-9079-x

Levi, I. (1986). *Hard Choices: Decision Making under Unresolved Conflict.* Cambridge University Press.

MacAskill, W., Bykvist, K. and Ord, T. (2020). *Moral Uncertainty.* Oxford University Press.

McGinn, C. (1989). Can we solve the mind-body problem? *Mind* 98(391), 349 to 366.

Nagel, T. (1974). What is it like to be a bat? *Philosophical Review* 83(4), 435 to 450.

Potvin, J. (2026a). [*Labeling Claims by Kind of Support: A Claim Table for Philosophical Writing.*](/research/labeling-claims-by-kind-of-support/) Method note, version 1.0, November 2026. https://doi.org/10.5281/zenodo.24606204

Potvin, J. (2026b). [*Kant for Homo erectus? Cognitive Horizons and the Limits of Philosophy.*](/essays/kant-for-homo-erectus/) Essay, version 1.0, November 2026. https://doi.org/10.5281/zenodo.24682325

Potvin, J. (2026c). [*Can a Mind Tell When Its Rules Have Run Out? Two Preregistered Simulations of the Cognitive Horizon Principle.*](/research/cognitive-horizon-simulations/) Version 1.0, November 2026. https://doi.org/10.5281/zenodo.24685963

Sen, A. (1997). Maximization and the act of choice. *Econometrica* 65(4), 745 to 779. https://doi.org/10.2307/2171939

Soares, N., Fallenstein, B., Yudkowsky, E. and Armstrong, S. (2015). Corrigibility. In *Workshops at the Twenty-Ninth AAAI Conference on Artificial Intelligence*, Austin, TX.

Whitcomb, D. (2026). Inquiry. *Stanford Encyclopedia of Philosophy*, first published 17 November 2026. https://plato.stanford.edu/entries/inquiry/
