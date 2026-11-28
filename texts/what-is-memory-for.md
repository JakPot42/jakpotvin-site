---
title: What Is Memory For? Memory, Forgetting and Learning
short: What Is Memory For?
kind: Version 1.0, November 2026
date: November 2026
published: 2026-11-28
place: s-psychology
summary: Memory turns out to be less about keeping the past than about using it well.
pdf: what-is-memory-for.pdf
doi: 10.5281/zenodo.24636563
orcid: https://orcid.org/0009-0000-1700-0435
---

## Abstract

Why should a good intelligence ever forget? The question sounds like it has an obvious answer: it shouldn’t, because forgetting is just failure. Look closer and a stronger question takes its place: how should a finite mind control how much influence its past has on its future? Memory turns out to be less about keeping the past than about using it well. That includes compressing it, updating it, and sometimes setting parts of it aside. The essay sets out seven distinctions about memory, compares where memory fails in people and in AI systems, proposes memory versioning and memory retirement, and describes a seven-part memory profile and a matched four-policy comparison as the main tests.

**Keywords:** memory; forgetting; learning; reconstructive memory; reconsolidation; AI agent memory; memory versioning; memory retirement

**Suggested citation:** Potvin, J. (2026). *What Is Memory For? Memory, Forgetting and Learning.* Version 1.0, November 2026. https://doi.org/10.5281/zenodo.24636563

*Why should a good intelligence ever forget?*

The question sounds like it has an obvious answer: it shouldn’t, because forgetting is just failure. Look closer and a stronger question takes its place: how should a finite mind control how much influence its past has on its future? Memory turns out to be less about keeping the past than about using it well. That includes compressing it, updating it, and sometimes setting parts of it aside.

**Method.** I check each claim only against measured evidence, logic or plain fact, and I label it by the kind of support it has: Evidence, Logic, Distinction, Conditional or Open. The section “How each claim stands” lists the main claims with their labels; the labeling method is described in Potvin (2026a). The essay is part of the Universal Inquiry research program (Potvin 2026b).

## The core idea: memory is not a recording

Remembering an event is not like replaying a video. It is not free invention either. The best current account is that recall combines three things: a stored trace that constrains what can be remembered, reconstruction that fills in the rest, and the current context, which shapes both. So the stored trace and the experience of remembering are different things.

The evidence for reconstruction is strong. In Bartlett’s 1932 experiments, people retelling an unfamiliar folk story steadily reshaped it to fit their own expectations. Loftus’s work showed that misleading information after an event can change what people later report seeing (Loftus, 2005). In the Roediger and McDermott (1995) word-list studies, people confidently “remember” a word that was never shown but fits the list’s theme. Even people with highly superior autobiographical memory, who can recall what they did on almost any date, are as susceptible to false memories as everyone else, and in one misinformation task more so (Patihis et al., 2013).

## Seven distinctions

### 1. Memory is several systems, not one store

Working memory holds what you are using right now. Episodic memory holds particular events. Semantic memory holds general knowledge. Procedural memory holds skills. Prospective memory holds intentions for later. These interact, and the evidence that they can come apart is strong: the patient H.M., after surgery removed much of his hippocampus in 1953, could no longer form new episodic memories but could still learn new motor skills (Scoville and Milner, 1957; Milner, 1962). A memory system has to balance keeping episodes separate against pulling general patterns out of them.

### 2. Keeping detail and being useful are different

No memory can keep every detail equally sharp and equally easy to reach. It compresses: rich experience becomes a summary, and the summary is later expanded back into a reconstruction. Compression is what makes generalization possible, and it is also what makes distortion possible. Fidelity and usefulness are different measures, and gaining one can cost the other. The case of Solomon Shereshevsky, a man with extraordinary retention studied by Luria (1968), is often cited here: he could recall long lists for years but reported great difficulty with abstraction and with forgetting what he no longer needed.

### 3. Failing to recall is not proof of erasure

Forgetting has several causes: the trace is lost, other memories interfere, the right cue is missing, the context has changed, the memory is suppressed, or it has been deliberately set aside. Something you cannot recall today may come back with the right cue. And some forgetting helps. Anderson and Schooler (1991) found that the rate at which people forget closely matches how often information in the environment is needed again, which is what an efficient system would do. Recalling some items can actively weaken related ones (Anderson, Bjork and Bjork, 1994). So perfect retention is not the same as a perfect memory system (Richards and Frankland, 2017).

### 4. A changing world requires memories to change

In rats, recalling a fear memory can make it temporarily open to change again, a process called reconsolidation (Nader, Schafe and LeDoux, 2000). In humans the evidence is weaker: the effect depends on narrow conditions, and high-powered replication attempts have failed (Elsey, van Ast and Kindt, 2018; Stemerding et al., 2022). The underlying problem is a tradeoff between stability and plasticity. The branch’s proposed answer is **memory versioning**: update a memory without erasing the record of what it used to say and where it came from.

### 5. Offline is not inactive

Sleep actively reorganizes memory. Replay of recent experience, coordinated brain rhythms and synaptic changes all contribute (Diekelmann and Born, 2010). How this works is still debated: one account emphasizes moving memories into long-term networks, another emphasizes trimming synapses that grew during the day (Tononi and Cirelli, 2014). The specific claim that sleep simply frees up storage space in the hippocampus is not yet established.

### 6. Feeling familiar is not knowing the source

Because memory reconstructs, a memory can feel familiar while its source is wrong: you remember the fact but misremember where you learned it (Johnson, Hashtroudi and Lindsay, 1993). Confidence and accuracy are also different things. The evidence here has a precise shape: confidence at a first, fair test can be a useful sign of accuracy, but confidence tends to grow with repetition and feedback while accuracy does not (Wixted and Wells, 2017). A high-integrity memory system tracks five things for each memory: its content, its source, its time, how it has been processed since, and how uncertain it is.

### 7. Keeping, reaching, using and trusting are four different decisions

A memory can be kept without being easy to reach. It can be reachable without being used. It can be used without being treated as still true. The branch proposes **memory retirement**: a retired memory stays preserved for audit and for undoing mistakes, but loses its default influence on present decisions. This sits between deleting a memory and keeping everything equally accessible.

## Humans and AI: where memory fails in each

**People** mostly fail by reconstruction: misattributed sources, details absorbed from later information, and confidence that grows when accuracy does not. Human memory also fails by holding on too long, as when an outdated belief keeps steering decisions after the facts have changed.

**AI systems** show the same failures in a different form.

- **Stale knowledge.** A language model trained on past data performs worse on text from after its training period, and the gap grows with time (Lazaridou et al., 2021). Something remembered is not necessarily still valid.
- **Long-term memory across conversations.** The LongMemEval benchmark (Wu et al., 2025) tests five abilities, including updating knowledge when a user’s facts change and abstaining when the answer is not in memory. Commercial chat assistants and long-context models showed about a 30% accuracy drop when information had to be remembered across sustained interactions.
- **Remembering is not using.** Mem2ActBench (Shen et al., 2026) built 400 tasks from 2,029 long dialogue sessions, where an agent has to apply earlier preferences and constraints to a new request without being reminded. All seven memory systems tested fell short at actually using what they had stored.
- **Catastrophic forgetting.** Neural networks trained on a new task can lose earlier ones abruptly, unless training protects the weights that mattered (Kirkpatrick et al., 2017).

So memory capability and memory governance are different. A good AI memory needs a full lifecycle: capture, consolidate, retrieve, update, retire and audit. Raw recall benchmarks test only one step of that.

**A constructed test.** The branch’s thought-experiment benchmark CAB013 (unpublished; its conclusion is summarized in Potvin 2026b) compares a perfect archivist that keeps everything accessible with an adaptive rememberer that compresses patterns, versions its updates, retires outdated information and keeps provenance. In a changing environment the adaptive system does better, despite keeping less in active access. But the archivist’s exact records win for one-off events where precise testimony matters. The benchmark therefore rejects both “perfect recall is ideal” and “forgetting is always better”. As with any constructed test, it shows what is possible, not how often it happens.

## What’s new here

Each idea below has been searched for prior versions (searches of 27 and 28 November 2026). The labels say what the searches found, not how good the idea is.

- **Four memory policies compared head to head: partly done.** Systems for each policy exist: full retention, compression, versioning and retirement. Spencer (2026) compared full history, a compressing store that evicts old content and a provenance-preserving store on the same tasks, with a smaller test of two ways to record superseded facts; over nine weeks the compressing store’s recall of early content fell while the provenance-preserving stores held up. No matched comparison that includes retirement was found; Yash, Roy and Bhattacharjee (2026) list retain-all and permanent-delete baselines as future work. Running all four would settle which policy best keeps an agent accurate, correctable and safe.
- **One memory profile for humans and AI: partly known.** Human forgetting research and agent memory research cite each other. MEMPROBE (Ding and Wu, 2026) tests AI memory systems with classic human memory paradigms and scores them on a profile that includes historical, source and temporal fidelity; systems with similar overall scores had different profiles. It reports no human data, and no profile scored on both humans and AI was found.
- **Memory retirement: known.** “Towards Reversible Forgetting” (Yash, Roy and Bhattacharjee, 2026) treats agent memory as having active, dormant and retired states, and Oblivion (Rana et al., 2026) treats forgetting as reduced access rather than deletion.
- **Keeping is not using: known.** “What Should an Agent Forget? Separating What Is Stored from What Is Used” (Li and Li, 2026) makes this split for language agents. Tulving and Pearlstone’s 1966 distinction between availability and accessibility is the human-memory version.

The essay’s remaining contribution is one profile applied to both humans and AI, and a matched comparison that adds retirement to the policies already tested, not the individual mechanisms.

## Related work, and what stays open

Related work, listed for credit only and not used to judge anything in this essay. Existing views that overlap with it:

- **Memory as reconstruction:** Bartlett (1932); Schacter’s (2001) work on memory’s “sins” as by-products of an adaptive system.
- **Forgetting as optimization:** Anderson and Schooler (1991); Richards and Frankland (2017), whose account is the closest to this branch.
- **Complementary learning systems:** the view that fast episodic learning and slow pattern extraction need separate systems (McClelland, McNaughton and O’Reilly, 1995).
- **Human and AI memory compared:** surveys that relate human memory types and processes to the memory of AI systems (Y. Wu et al., 2025).
- **Version control and archives:** the branch’s versioning and retirement ideas parallel version control in software and record-retention practice in archives.

Found in the horizon scan: Dorri and Zwick (2025), “Memory Power Asymmetry in Human-AI Relationships”, argue that an AI’s superior memory of a shared history is a source of power over the person, and that mutual forgetting should be protected. This overlaps with the branch’s retirement and governance ideas and is credited here.

What remains open:

- how reliably reconsolidation can be triggered in humans, and under what conditions;
- what sleep actually does to memory, at the level of mechanism;
- what the best rule is for deciding when a memory should be retired;
- whether versioning and retirement actually beat simpler policies in matched experiments, which has been tested only in part (Spencer, 2026) and not at all for retirement.

## What would change this, and what to measure next

The branch proposes describing each memory by a profile rather than one quality score:

| Part | What it asks |
|---|---|
| Fidelity | How much detail is kept? |
| Provenance | Is its source known and correct? |
| Generalization value | Does it help with new situations? |
| Accessibility | How easily is it retrieved? |
| Validity over time | Is it still true, and can it be updated? |
| Decision value | Will it matter for future choices? |
| Retirement state | Is it active, retired, or recoverable? |

Different tasks need different profiles. Whether this profile is useful is itself untested.

The main test is to run matched agents with four memory policies and compare them:

- **Full retention:** everything stays accessible.
- **Compression:** episodes are summarized into patterns.
- **Versioning:** past states are kept, with markers showing what is current.
- **Retirement:** outdated memories are archived and not retrieved by default.

Measure current-task accuracy, generalization, errors from stale memories, source accuracy, speed of adapting to change, auditability and memory cost.

The account should be revised if neuroscience materially changes the trace-plus-reconstruction picture, if forgetting research finds a major mechanism missing here, if reconsolidation proves far more general in humans than current evidence shows, if AI agents reveal a memory function not covered here, or if the policy experiments show versioning and retirement do not help.

## How each claim stands

This essay’s conclusions are meant to follow from the method, not from anyone’s preference. Only measured evidence, logic and plain facts were used to check them. **Evidence** claims stand or fall on data. **Logic** claims stand or fall on whether they follow. **Distinction** claims are true by how the terms are defined, and earn their place only if they do useful work. **Conditional** claims are right given a stated goal. **Open** means nothing objective settles it yet.

| Claim | Kind | Where it stands |
|---|---|---|
| Recall combines a trace, reconstruction and current context | Evidence | Strongly supported (Bartlett 1932; Loftus 2005; Roediger and McDermott 1995; Patihis 2013) |
| Memory is several systems, not one store | Evidence | Supported (H.M.: new episodic memory lost, skill learning kept) |
| Fidelity and usefulness differ; compression enables both generalization and distortion | Distinction | Useful; the tradeoff is supported by theme-based false memories. The Shereshevsky case is a single case only |
| Failing to recall is not proof of erasure | Evidence | Supported: the right cue recovers items people could not recall freely (Tulving and Pearlstone 1966) |
| Some forgetting is adaptive | Evidence | Supported: forgetting rates match how often information is needed again (Anderson and Schooler 1991) |
| Perfect retention is not a perfect memory system | Conditional | Follows if memory is judged by its use in a changing world, the branch’s stated goal. For a pure archive, perfect retention would be ideal |
| Recall reopens memories to change | Evidence | Supported in animals (Nader 2000); contested in humans (Elsey 2018; Stemerding 2022) |
| Update memories without erasing their history (versioning) | Conditional | Follows if both accountability and adaptation are goals; tested only in part, in one preprint (Spencer 2026) |
| Sleep actively reorganizes memory | Evidence | Supported; the mechanism is debated; “sleep frees storage space” is not established |
| Familiarity is not source knowledge | Evidence | Supported (Johnson 1993) |
| Confidence is not accuracy | Evidence | Supported, with a refinement from the evidence: confidence at a first, fair test is a useful sign of accuracy; later confidence is not (Wixted and Wells 2017) |
| Remembered is not still valid | Evidence | Supported for AI (Lazaridou 2021) and tested directly by update tasks (LongMemEval 2025) |
| Storing is not using; memory needs governance | Evidence | Supported: memory systems store information yet fail to apply it to tasks (Mem2ActBench 2026) |
| Keeping, reaching, using and trusting are separate decisions | Distinction | Sound; whether retirement beats simpler policies is untested |
| An adaptive rememberer beats a perfect archivist in changing environments, but not for unique events | Evidence | Shown possible by a constructed test (CAB013); not yet tested with real systems |
| Memory is partly relevance allocation across time | Distinction | Useful link to the Attention branch; a bridge, not an identity |
| Memory continuity is not identity | Distinction | Stands; identity is handled in the Longevity branch |
| Memory is the controlled use of the past by the present | Conditional | Follows from the branch’s goal of usefulness for present and future decisions |

**Summary of the claim check:** no claim here rests only on opinion. One claim was refined by the evidence: confidence is informative at a first, fair test. Two proposals need experiments before they count as shown: versioning and retirement, and the CAB013 result.

## Conclusion

Memory is not the preservation of the past. It is the controlled use of the past by the present.

A finite intelligence needs enough fidelity to preserve evidence, enough compression to generalize, enough forgetting to avoid interference, and enough plasticity to update. It needs enough provenance to know where its memories came from, and enough versioning to tell what was once true from what is true now. And it needs enough reversibility to recover when its own way of handling memory turns out to be wrong.

## References

Checked on 27 and 28 November 2026 against PubMed, publisher, proceedings and preprint records.

Anderson, J. R. and Schooler, L. J. (1991). “Reflections of the environment in memory.” *Psychological Science* 2(6):396-408.

Anderson, M. C., Bjork, R. A. and Bjork, E. L. (1994). “Remembering can cause forgetting.” *Journal of Experimental Psychology: Learning, Memory, and Cognition* 20(5):1063-1087.

Bartlett, F. C. (1932). *Remembering*. Cambridge University Press.

Diekelmann, S. and Born, J. (2010). “The memory function of sleep.” *Nature Reviews Neuroscience* 11:114-126.

Ding, J. and Wu, G. (2026). “Probing Stability-Plasticity Tradeoffs in Agent Memory through Cognitive Experimental Paradigms.” arXiv:2609.30558.

Dorri, R. and Zwick, R. (2025). “Memory Power Asymmetry in Human-AI Relationships: Preserving Mutual Forgetting in the Digital Age.” arXiv:2512.06616.

Elsey, J., van Ast, V. and Kindt, M. (2018). “Human memory reconsolidation: A guiding framework and critical review of the evidence.” *Psychological Bulletin* 144(8):797-848.

Johnson, M., Hashtroudi, S. and Lindsay, D. S. (1993). “Source monitoring.” *Psychological Bulletin* 114(1):3-28.

Kirkpatrick, J. et al. (2017). “Overcoming catastrophic forgetting in neural networks.” *PNAS* 114(13):3521-3526.

Lazaridou, A. et al. (2021). “Mind the Gap: Assessing Temporal Generalization in Neural Language Models.” NeurIPS. arXiv:2102.01951.

Li, Y. and Li, Y. (2026). “What Should an Agent Forget? Separating What Is Stored from What Is Used.” arXiv:2609.10263.

Loftus, E. (2005). “Planting misinformation in the human mind.” *Learning and Memory* 12:361-366.

Luria, A. R. (1968). *The Mind of a Mnemonist: A Little Book about a Vast Memory*. Translated by L. Solotaroff. Basic Books.

McClelland, J. L., McNaughton, B. L. and O’Reilly, R. C. (1995). “Why there are complementary learning systems in the hippocampus and neocortex: Insights from the successes and failures of connectionist models of learning and memory.” *Psychological Review* 102(3):419-457.

Milner, B. (1962). In P. Passouant (ed.), *Physiologie de l’hippocampe*, pp. 257-272. CNRS, Paris.

Nader, K., Schafe, G. and LeDoux, J. (2000). “Fear memories require protein synthesis in the amygdala for reconsolidation after retrieval.” *Nature* 406:722-726.

Patihis, L. et al. (2013). “False memories in highly superior autobiographical memory individuals.” *PNAS* 110(52):20947-20952.

Potvin, J. (2026a). [*Labeling Claims by Kind of Support: A Claim Table for Philosophical Writing.*](/research/labeling-claims-by-kind-of-support/) Method note, version 1.0, November 2026. https://doi.org/10.5281/zenodo.24606204

Potvin, J. (2026b). [*Universal Inquiry: A Substrate-Neutral Architecture for Finite Inquiry.*](/research/universal-inquiry/) Framework and test plan, version 0.4, November 2026. https://doi.org/10.5281/zenodo.24636208

Rana, A., Hung, C.-C., Sun, Q., Kunkel, J. M. and Lawrence, C. (2026). “Oblivion: Self-Adaptive Agentic Memory Control through Decay-Driven Activation.” *Proceedings of the 2026 Conference on Empirical Methods in Natural Language Processing*. arXiv:2604.00131.

Richards, B. and Frankland, P. (2017). “The Persistence and Transience of Memory.” *Neuron* 94(6):1071-1084.

Roediger, H. and McDermott, K. (1995). “Creating false memories.” *Journal of Experimental Psychology: Learning, Memory, and Cognition* 21(4):803-814.

Schacter, D. L. (2001). *The Seven Sins of Memory: How the Mind Forgets and Remembers*. Houghton Mifflin.

Scoville, W. B. and Milner, B. (1957). “Loss of recent memory after bilateral hippocampal lesions.” *Journal of Neurology, Neurosurgery and Psychiatry* 20:11-21.

Shen, Y., Li, K., Zhou, W. and Hu, S. (2026). “Mem2ActBench: A Benchmark for Evaluating Long-Term Memory Utilization in Task-Oriented Autonomous Agents.” ACL 2026, pp. 8173-8190.

Spencer, Q. (2026). “Ground Truth First: A Longitudinal Evaluation Instrument for Agent Memory, and the Tenure Crossover in Memory-Architecture Rankings.” arXiv:2607.21962.

Stemerding, L. E., Stibbe, D., van Ast, V. A. and Kindt, M. (2022). “Demarcating the boundary conditions of memory reconsolidation: An unsuccessful replication.” *Scientific Reports* 12:2285. https://doi.org/10.1038/s41598-022-06119-5

Tononi, G. and Cirelli, C. (2014). “Sleep and the price of plasticity.” *Neuron* 81(1):12-34.

Tulving, E. and Pearlstone, Z. (1966). “Availability versus accessibility of information in memory for words.” *Journal of Verbal Learning and Verbal Behavior* 5(4):381-391. https://doi.org/10.1016/S0022-5371(66)80048-8

Wixted, J. and Wells, G. (2017). “The relationship between eyewitness confidence and identification accuracy: A new synthesis.” *Psychological Science in the Public Interest* 18(1):10-65.

Wu, D. et al. (2025). “LongMemEval: Benchmarking Chat Assistants on Long-Term Interactive Memory.” ICLR. arXiv:2410.10813.

Wu, Y. et al. (2025). “From Human Memory to AI Memory: A Survey on Memory Mechanisms in the Era of LLMs.” arXiv:2504.15965.

Yash, N. S., Roy, T. and Bhattacharjee, U. (2026). “Towards Reversible Forgetting: Managing Obsolete Knowledge in Continual Enterprise AI Agents.” arXiv:2608.18177.

Detailed papers behind this essay: PT091 to PT099 and CAB013 in the Universal Inquiry archive (unpublished). Several 2025 and 2026 sources cited in those papers have not yet been checked and are left out here.
