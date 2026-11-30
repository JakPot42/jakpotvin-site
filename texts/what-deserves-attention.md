---
title: What Deserves Attention? Attention, Relevance and Cognitive Resource Allocation
short: What Deserves Attention?
kind: Version 1.0, November 2026
date: November 2026
published: 2026-11-29
place: s-psychology
summary: How can a finite mind know what deserves its attention?
pdf: what-deserves-attention.pdf
doi: 10.5281/zenodo.24665513
orcid: https://orcid.org/0009-0000-1700-0435
---

## Abstract

How can a finite mind know what deserves its attention? The usual picture of intelligence is about reasoning well: given the facts, draw the right conclusion. But any real mind, human or machine, meets far more than it can examine. Before it can reason well, it has to decide what to reason about. So finite intelligence is not only a problem of reasoning correctly. It is also a problem of spending cognition before exhaustive reasoning is possible, and spending it where conclusions can matter. The essay sets out seven distinctions about attention, compares where attention fails in people, language models and groups, reports how often allocation failures occur in aviation, medicine and coding agents, proposes a seven-part relevance allocation profile, and identifies a matched test of relevance spoofing on people, AI systems and organizations as not yet done.

**Keywords:** attention; salience; relevance; frame problem; metareasoning; value of information; relevance spoofing; long-context language models; collective attention

**Suggested citation:** Potvin, J. (2026). *What Deserves Attention? Attention, Relevance and Cognitive Resource Allocation.* Version 1.0, November 2026. https://doi.org/10.5281/zenodo.24665513

*How can a finite mind know what deserves its attention?*

The usual picture of intelligence is about reasoning well: given the facts, draw the right conclusion. But any real mind, human or machine, meets far more than it can examine. Before it can reason well, it has to decide what to reason about. So finite intelligence is not only a problem of reasoning correctly. It is also a problem of spending cognition before exhaustive reasoning is possible, and spending it where conclusions can matter.

**Method.** I check each claim only against measured evidence, logic or plain fact, and I label it by the kind of support it has: Evidence, Logic, Distinction, Conditional or Open. The section “How each claim stands” lists the main claims with their labels; the labeling method is described in Potvin (2026a). The essay is part of the Universal Inquiry research program (Potvin 2026b).

## The core problem: limited capacity, unlimited input

Herbert Simon made the point in 1971: when information becomes abundant, the scarce thing is the attention needed to take it in. A person in a busy room, an analyst with ten thousand reports, and a language model with a million tokens of context all face the same structural problem. There is more available than can be processed, so something has to choose.

The obvious fix is “just look at what is relevant”. But deciding what is relevant takes processing too. If every candidate had to be fully evaluated before the filter could decide, the filter would save nothing. A working relevance filter has to be cheaper than examining everything, which means it has to guess. Relevance selection is therefore an inference under uncertainty, and it can be wrong.

## Seven distinctions

### 1. Attention, salience, relevance and importance are four different things

*Attention* is what actually gets processed. *Salience* is the system’s own signal that something deserves priority, and that signal can be wrong. *Relevance* depends on context, goals, the agent’s model of the world and the decision at hand. *Importance* is how much something matters, whether or not anyone notices it. A flashing banner is salient and usually unimportant; a slow change in a lab result can be important and almost invisible. Keeping these apart is the first step to seeing how attention fails.

### 2. Attention is shaped by goals, by the stimulus and by history

The old picture split attention into “top-down” (driven by goals) and “bottom-up” (driven by the stimulus). Awh, Belopolsky and Theeuwes (2012) argued this split fails, because a third influence, the history of what an agent has selected and been rewarded for before, biases attention even when it matches neither current goals nor physical salience. Attentional priority is best seen as a joint product of goals, stimulus, history and context, with no single factor always in charge. The three-way split is itself debated: Anderson (2024) argues that goals and history can be treated as two forms of one memory-based mechanism.

Salient events can capture attention against a person’s intentions, but learned suppression can reduce that capture under some conditions. So capture is not total loss of control, and control is not perfect.

### 3. Attention is not consciousness

Attention and awareness interact, but they are not the same process (Koch and Tsuchiya, 2007). Attention helps decide what reaches working memory and report; it does not settle what is experienced.

### 4. “Limited capacity” does not prove a literal attention substance

Attention is often described as a scarce resource that gets spent. Gordon Logan (2026) argues that many classic attention effects can instead be explained as selection plus normalization, without positing a divisible resource at all. This essay therefore uses “allocation” in an operational sense: time, computation, working memory and chances to process are limited, whatever attention turns out to be underneath.

### 5. The narrow frame problem is solved; the broad relevance problem is not

The frame problem began in AI (McCarthy and Hayes, 1969): after an action changes one thing, how does a system avoid checking that every unrelated fact stayed the same? Logical AI found workable technical answers to that narrow version. The broader question, which beliefs, possibilities and goals should be reconsidered at all, remains open (Dennett, 1984). Almost any fact can become relevant in some unusual context, and an agent sometimes has to notice that its goal itself should change. Recent work argues that even active inference, a leading framework that claims to address relevance, has not yet solved it (Parvizi-Wayne, 2025).

No complete solution is claimed here either. The best available approach is a loop that stays open to correction: prioritize, sample, test, watch for misses, and reprioritize. There is no universal guarantee against unknown unknowns.

### 6. More thinking is not always better thinking

Thinking has a cost: time spent on one question is time not spent on another. The value of further computation is the expected improvement in the decision minus what the computation costs (Howard, 1966; Russell and Wefald, 1991; Lieder and Griffiths, 2020). So more reasoning does not guarantee a better decision, and a rational agent can stop before its picture is complete. Knowing everything and deciding well are different targets.

Exploration needs the same care. Uncertainty, novelty, expected information gain, learning progress and decision value are distinct. Something can be new and still worth nothing to the decision; something can be uncertain and still irrelevant. Good exploration balances information gain, learning progress, leverage over the decision and opportunity cost.

### 7. Relevance signals can be faked

Attention systems rely on cheap proxies for what is likely to matter: loudness, novelty, urgency, authority. Because they are proxies, they can be manipulated. This essay calls that *relevance spoofing*, and the ability to resist it *attentional integrity*. The design challenge has two sides: a good system must stay interruptible by genuine anomalies while resisting cheap salience engineering.

## Humans and AI: where attention fails in each

**People.** In Simons and Chabris’s 1999 study, about half of viewers counting basketball passes failed to notice a person in a gorilla suit walking through the scene. Attention selected the task and filtered out something striking. Capture is the opposite failure: a salient but irrelevant item pulls attention away from the goal.

**Language models.** A huge context window does not mean the model uses what is in it. Liu and colleagues (2024) found that models retrieve information best at the start and end of a long input and worse in the middle. On the NoLiMa benchmark (Modarressi et al., 2025), where the needed fact does not share words with the question, 11 of 13 models fell below half of their short-context score at 32,000 tokens; GPT-4o dropped from 99.3% to 69.7%. Simple fact retrieval has improved a lot, but that does not show open-ended relevance selection. Extra computation has the same limit: Snell and colleagues (2025) found that spending test-time compute adaptively, according to how hard each problem is, beats spending the same amount evenly. And relevance spoofing is a live attack on AI: text planted in a web page or document can redirect a model that reads it (Greshake et al., 2023).

So available context is not usable relevance, and more compute is not better allocation of compute. Retrieval, reasoning and deciding where to spend effort are three separate competences. A system can retrieve the right evidence and reason badly, or reason well over the wrong evidence.

**Groups.** More people and more information do not automatically solve selection either. Organizations can receive more good information than their members can jointly process. Hospitals show this in numbers: a review of 17 studies found that clinicians override drug safety alerts in 49% to 96% of cases (van der Sijs et al. 2006), and 72% to 99% of clinical alarms are false, which desensitizes staff and leads to missed alarms (Sendelbach and Funk 2013). Splitting the work helps, but creates new problems: escalation, duplicated monitoring, gaps between specialties, and attention captured by virality, prestige or hierarchy. The most visible issue need not be the most consequential. What matters is the group’s *attention topology*: who monitors what, who can interrupt whom, which signals escalate, and where the bottlenecks are.

**A constructed test.** The branch built a thought-experiment benchmark (CAB012, “The Infinite Library and the One Fire”, unpublished) that pits a near-perfect reasoner with poor allocation against a weaker reasoner with good relevance control. The strong reasoner loses: it spends its effort on salient but low-value problems while a weak, high-stakes signal goes unanswered. This shows the failure is *possible* by construction. It does not show how often it happens in practice.

**How often allocation fails in practice.** Three fields have counted where failures begin. Each uses its own categories, so their shares cannot be compared directly.

- **Aviation.** In 143 incident reports, 76.3% of situation-awareness errors were failures to perceive the needed information, 20.3% were failures to understand it and 3.4% were failures to project it ahead. The largest single category was failure to monitor or observe information that was available (Jones and Endsley 1996).
- **Medicine.** In 100 diagnostic errors by internists, cognitive factors contributed in 74% of cases. The single most common cause was premature closure: failing to keep considering reasonable alternatives once a diagnosis was reached. Faulty or inadequate knowledge was uncommon (Graber et al. 2005). Premature closure is a stopping failure, not a knowledge failure.
- **Coding agents.** On SWE-Bench Verified, the share of unresolved runs whose first failure was not reaching the right file fell from 56% for the smallest model tested to 16% for the two strongest, whose failures came mostly in writing the fix (Fan et al. 2026). An earlier study of three agents found that 72% to 81% of failed runs did reach the right file (Majgaonkar et al. 2025).

So allocation failures are common in human operators and in weaker AI agents. In the strongest coding agents tested, most failures come after the right place has been found. This supports the essay’s narrow claim, that allocation can be the bottleneck, and not a strong claim that it always is.

## What’s new here

Each idea below has been searched for prior versions (searches of 27, 28 and 29 November 2026). The labels say what the searches found, not how good the idea is.

- **Importance as a third quantity, separate from salience and relevance: not found stated this way.** The split between salience and relevance is well established in human attention research and in 2026 work on AI agents. A two-way split between importance and salience has been measured in perception research: for objects in photographs (Spain and Perona 2011; ’t Hart et al. 2013), for people in photographs (Mathialagan, Gallagher and Batra 2015) and for sounds (Liu and Elhilali 2025). In that work importance is what observers name, rank or pick first in a scene, and it is not kept apart from relevance: ’t Hart et al. call it relevance for the scene. Treating importance (what matters given goals and stakes) as a third quantity that can come apart from both salience and relevance was not found.
- **The same relevance spoofing tested on people, AI systems and organizations: white space candidate.** Two-way comparisons exist: a language model showed the same illusory-truth effect as 1,000 people given the same statements (Griffin et al. 2023); people and language models judged the same phishing emails (Heiding et al. 2023); people and AI web agents faced the same deceptive pages, including fine print with embedded instructions, and failed in different ways (Chen et al. 2025); and AI agents responded far more strongly than people to the same nudges, including information highlighting (Cherep, Maes and Singh 2026). Attackers already send single emails aimed at both a person and that person’s AI assistant (Barracuda 2026). No study testing people, AI systems and organizations under the same manipulation was found (searched 28 and 29 November 2026).
- **Relevance spoofing: known, new name.** “Illusions of Relevance” (Tamber and Lin, 2025) shows that injected text can make retrievers and AI relevance judges rate irrelevant content as relevant, and Parry et al. (2024) showed that prompt-injected documents can raise their own scores in neural relevance models. Zhou et al. (2026) show that true but strategically prominent text can steer multi-hop retrieval agents, which they call salience induction, and Wu et al. (2026) find language models pulled off course by salient but useless details, which they call salience bias. The essay’s term should be presented as a name for this known effect.
- **Collective attention structure: known.** Organizational research already studies attention structures and channels (Ocasio’s attention-based view, 1997), economists model who attends to whom inside a firm as an attention network (Dessein and Prat 2016), and research tracks whom people attend to (Bernstein et al. 2024).

The most citable contribution is therefore the three-way split, together with a matched test of spoofing across people, machines and institutions.

## Related work, and what stays open

Related work, listed for credit only and not used to judge anything in this essay. Existing views that overlap with it:

- **The frame problem as logical or epistemological:** a solved technical issue in AI, or a deep open problem about relevance in any mind (McCarthy and Hayes; Dennett).
- **Relevance theory:** in communication, people pursue the most cognitive effect for the least processing effort (Sperber and Wilson, 1995).
- **Bounded and resource-rational rationality:** good reasoning is the best use of limited computation, not unlimited logic (Simon; Russell and Wefald; Lieder and Griffiths).
- **Value of information:** gathering information is worth it only to the extent it could change a decision (Howard, 1966).
- **Attention economics:** when information is abundant, attention is the scarce good (Simon, 1971).

The branch is closest to Russell and Wefald’s metareasoning and to Lieder and Griffiths’s resource-rational analysis. Its additions are the explicit separation of salience from relevance from importance, the focus on spoofing, and applying the same questions to groups and to AI.

The branch argues for a weaker claim than “relevance matters more than reasoning”. It rejects that strong version. What survives is narrower: open-world intelligence *can* be bottlenecked by relevance allocation even when its reasoning is excellent.

What remains open:

- how human minds actually handle open-ended relevance;
- whether any general algorithm for relevance exists, or only good heuristics;
- whether attention is a limited resource or a selection process;
- how often allocation failures, rather than reasoning failures, are the real bottleneck in practice.

## What would change this, and what to measure next

The branch proposes describing any agent, human, AI or organization, by a relevance allocation profile rather than a single intelligence score:

| Part | What it asks |
|---|---|
| Goal-relative selection | Does it pick out what matters for its current goals? |
| Salience calibration | Do its “this matters” signals match what actually matters? |
| Interruption sensitivity | Does it switch when something more important appears? |
| Exploration allocation | Does it spend the right amount on finding out new things? |
| Stopping | Does it stop thinking when more thought would not change the decision? |
| Spoofing resistance | Can it resist manufactured salience? |
| Coordination | In groups, do the right signals reach the right people? |

Whether this profile is useful is itself untested.

Tests that would check it:

- **Relevance benchmarks:** environments with many salient distractors, weak high-stakes signals, goal changes and hidden links between domains.
- **Adaptive compute:** performance at the same total compute under fixed, difficulty-based and value-of-computation allocation.
- **Attentional security:** benchmarks built to spoof relevance.
- **Collective attention:** simulated organizations with different monitoring and escalation structures.
- **Unknown unknowns:** how much random exploration, independent watchers, blind-spot audits and varied detectors each help.

The account should be revised if cognitive science finds a different mechanism for open-ended relevance, if formal work shows the profile is incoherent or redundant, if AI systems show an allocation ability the profile misses, if attack research reveals an unavoidable tradeoff it leaves out, or if simulations show group attention cannot be captured this way.

## How each claim stands

This essay’s conclusions are meant to follow from the method, not from anyone’s preference. Only measured evidence, logic and plain facts were used to check them; other people’s views appear only as related work. Each main claim is labeled by what kind of claim it is and what it rests on. **Evidence** claims stand or fall on data. **Logic** claims stand or fall on whether they follow. **Distinction** claims are true by how the terms are defined, and earn their place only if they predict something. **Conditional** claims are right given a stated goal or rule. **Open** claims are not settled.

| Claim | Kind | Where it stands |
|---|---|---|
| Attention, salience, relevance and importance differ | Distinction | Useful: capture and inattentional blindness are cases where they come apart |
| Priority comes from goals, stimulus and history together | Evidence | Supported; whether that is three mechanisms or one is debated |
| Capture is not total loss of control | Evidence | Supported by work on learned suppression, under some conditions |
| Attention is not consciousness | Evidence | Mainstream view; details contested |
| Limited capacity does not prove an attention substance | Logic | Follows logically; whether attention is a resource is open |
| The narrow frame problem is solved, the broad one is not | Evidence | Supported as the field’s current status, not proof the broad one is unsolvable |
| No method guarantees catching unknown unknowns | Distinction | Follows from the definition; not formally proved here |
| More reasoning does not guarantee a better decision | Conditional | Follows from value of computation, given that thinking has any cost |
| Novelty and uncertainty are not value of information | Distinction | Standard decision theory: information that cannot change a choice is worth nothing to it |
| Relevance signals can be spoofed | Evidence | Supported, including prompt injection and content injection against AI (Greshake 2023; Tamber and Lin 2025) |
| A good system must be interruptible yet resist spoofing | Conditional | Right given the goal of keeping high-value signals discoverable |
| Long context is not usable relevance | Evidence | Strongly supported (Liu 2024; NoLiMa 2025) |
| Adaptive compute beats even compute | Evidence | Supported for the models and tasks tested (Snell 2025) |
| Group information abundance is not group attention | Evidence | Supported in clinical alerting: alerts overridden in 49 to 96 percent of cases, and most alarms false (van der Sijs 2006; Sendelbach and Funk 2013) |
| Strong reasoners can lose through poor allocation | Evidence | Shown possible by a constructed test; in coding agents, allocation failures shrink as models get stronger (Fan 2026) |
| Allocation failures are a large share of failures in human operators | Evidence | 76 percent of pilots’ situation-awareness errors were failures to perceive; premature closure is the most common cognitive cause of diagnostic error (Jones and Endsley 1996; Graber 2005) |
| Describe agents by a profile, not one score | Conditional | Rests on the method’s rule against forcing many measures into one number without justification |

**Summary of the claim check:** no claim here rests only on opinion. The two gaps flagged earlier now have measured support: clinical alerting data for group attention, and failure counts from aviation, medicine and coding agents for how often allocation fails. What is still missing is a common measure, so shares from different fields cannot be compared.

## Conclusion

Finite intelligence is the skill not only of drawing good conclusions, but of spending cognition where conclusions can matter.

An unlimited library does not create unlimited understanding. A vast context window does not guarantee the relevant fact is found. More reasoning does not guarantee better action. More observers do not guarantee a group notices what matters. A finite agent has to keep deciding what to notice, what to ignore, what to investigate, when to switch and when to stop, and it has to stay open to correction about those decisions too.

## References

Checked on 27, 28 and 29 November 2026 against PubMed, arXiv, Crossref, conference and publisher records.

Anderson, B. A. (2024). “Trichotomy revisited: A monolithic theory of attentional control.” *Vision Research* 217:108366. https://doi.org/10.1016/j.visres.2024.108366

Awh, E., Belopolsky, A. and Theeuwes, J. (2012). “Top-down versus bottom-up attentional control: A failed theoretical dichotomy.” *Trends in Cognitive Sciences* 16(8):437-443. https://doi.org/10.1016/j.tics.2012.06.010

Barracuda Research (2026). “Threat Spotlight: Email attacks target both humans and AI in the same message.” Barracuda blog, 7 October 2026. https://blog.barracuda.com/2026/10/07/email-attacks-target-both-humans-ai-assistants

Bernstein, E. S., Gupta, P., Mortensen, M. and Leonardi, P. M. (2024). “Collective attention and relational overload: A theory of transactive control in high-permeability intraorganizational environments.” *Research in Organizational Behavior* 44:100209. https://doi.org/10.1016/j.riob.2024.100209

Chen, C., Zhang, Z., Guo, B., Ma, S., Khalilov, I., Gebreegziabher, S. A., Ye, Y., Xiao, Z., Yao, Y., Li, T. and Li, T. J.-J. (2025). “The Obvious Invisible Threat: LLM-Powered GUI Agents’ Vulnerability to Fine-Print Injections.” arXiv:2504.11281. Poster at SOUPS 2025.

Cherep, M., Maes, P. and Singh, N. (2026). “AI agents are sensitive to nudges.” *Proceedings of the National Academy of Sciences* 123(25):e2537030123. https://doi.org/10.1073/pnas.2537030123

Dennett, D. (1984). “Cognitive Wheels: The Frame Problem of AI.” In Hookway (ed.), *Minds, Machines and Evolution*. Cambridge University Press.

Dessein, W. and Prat, A. (2016). “Attention in Organizations.” In Bramoullé, Galeotti and Rogers (eds.), *The Oxford Handbook of the Economics of Networks*, chapter 25. Oxford University Press.

Fan, R.-Z., Zhang, Z., Ma, S., Hu, Y., Wang, S., Song, K., Liu, F., Zamani, H. and Wang, X. (2026). “An Empirical Study of Harness Design for Coding Agents.” arXiv:2609.20804.

Graber, M. L., Franklin, N. and Gordon, R. (2005). “Diagnostic error in internal medicine.” *Archives of Internal Medicine* 165(13):1493-1499. https://doi.org/10.1001/archinte.165.13.1493

Greshake, K., Abdelnabi, S., Mishra, S., Endres, C., Holz, T. and Fritz, M. (2023). “Not what you’ve signed up for: Compromising real-world LLM-integrated applications with indirect prompt injection.” arXiv:2302.12173. Also in *Proceedings of the 16th ACM Workshop on Artificial Intelligence and Security (AISec 2023)*, pp. 79-90. https://doi.org/10.1145/3605764.3623985

Griffin, L. D., Kleinberg, B., Mozes, M., Mai, K. T., Vau, M., Caldwell, M. and Marvor-Parker, A. (2023). “Susceptibility to Influence of Large Language Models.” arXiv:2303.06074. Published as “Large Language Models respond to Influence like Humans,” *Proceedings of the First Workshop on Social Influence in Conversations (SICon 2023)*, pp. 15-24. https://doi.org/10.18653/v1/2023.sicon-1.3

Heiding, F., Schneier, B., Vishwanath, A., Bernstein, J. and Park, P. S. (2023). “Devising and Detecting Phishing: Large Language Models vs. Smaller Human Models.” arXiv:2308.12287. Published as “Devising and Detecting Phishing Emails Using Large Language Models,” *IEEE Access* 12:42131-42146 (2024). https://doi.org/10.1109/ACCESS.2024.3375882

Howard, R. (1966). “Information Value Theory.” *IEEE Transactions on Systems Science and Cybernetics* 2(1):22-26. https://doi.org/10.1109/TSSC.1966.300074

Jones, D. G. and Endsley, M. R. (1996). “Sources of situation awareness errors in aviation.” *Aviation, Space, and Environmental Medicine* 67(6):507-512.

Koch, C. and Tsuchiya, N. (2007). “Attention and consciousness: two distinct brain processes.” *Trends in Cognitive Sciences* 11(1):16-22. https://doi.org/10.1016/j.tics.2006.10.012

Lieder, F. and Griffiths, T. (2020). “Resource-rational analysis: Understanding human cognition as the optimal use of limited computational resources.” *Behavioral and Brain Sciences* 43:e1. https://doi.org/10.1017/S0140525X1900061X

Liu, N. et al. (2024). “Lost in the Middle: How Language Models Use Long Contexts.” *Transactions of the ACL* 12:157-173. https://doi.org/10.1162/tacl_a_00638

Liu, Y.-J. and Elhilali, M. (2025). “Sound identity, salience, and perceived importance in complex auditory environments.” *Journal of the Acoustical Society of America* 158(4):3489-3502. https://doi.org/10.1121/10.0039710

Logan, G. D. (2026). “Imagine No Resources: Attention Is Selection and Normalization for Choice.” *Perspectives on Psychological Science*. https://doi.org/10.1177/17456916261446902

Majgaonkar, O., Fei, Z., Li, X., Sarro, F. and Ye, H. (2025). “Understanding Code Agent Behaviour: An Empirical Study of Success and Failure Trajectories.” arXiv:2511.00197.

Mathialagan, C. S., Gallagher, A. C. and Batra, D. (2015). “VIP: Finding Important People in Images.” *Proceedings of the IEEE Conference on Computer Vision and Pattern Recognition (CVPR)*, pp. 4858-4866. https://doi.org/10.1109/CVPR.2015.7299119

McCarthy, J. and Hayes, P. (1969). “Some philosophical problems from the standpoint of artificial intelligence.” In Meltzer and Michie (eds.), *Machine Intelligence 4*, pp. 463-502. Edinburgh University Press.

Modarressi, A. et al. (2025). “NoLiMa: Long-Context Evaluation Beyond Literal Matching.” *Proceedings of the 42nd International Conference on Machine Learning (ICML)*, PMLR 267:44554-44570. arXiv:2502.05167.

Ocasio, W. (1997). “Towards an attention-based view of the firm.” *Strategic Management Journal* 18(S1):187-206.

Parry, A., Fröbe, M., MacAvaney, S., Potthast, M. and Hagen, M. (2024). “Analyzing Adversarial Attacks on Sequence-to-Sequence Relevance Models.” *Advances in Information Retrieval (ECIR 2024)*. Springer. arXiv:2403.07654.

Parvizi-Wayne, D. (2025). “What active inference still can’t do: the (frame) problem that just won’t go away.” *Philosophy and the Mind Sciences* 6. https://doi.org/10.33735/phimisci.2025.12118

Potvin, J. (2026a). *Labeling Claims by Kind of Support: A Claim Table for Philosophical Writing.* Method note, version 1.0, November 2026. https://doi.org/10.5281/zenodo.24606204

Potvin, J. (2026b). *Universal Inquiry: A Substrate-Neutral Architecture for Finite Inquiry.* Framework and test plan, version 0.4, November 2026. https://doi.org/10.5281/zenodo.24636208

Russell, S. and Wefald, E. (1991). *Do the Right Thing*. MIT Press.

Sendelbach, S. and Funk, M. (2013). “Alarm fatigue: a patient safety concern.” *AACN Advanced Critical Care* 24(4):378-386. https://doi.org/10.1097/NCI.0b013e3182a903f9

Simon, H. (1971). “Designing organizations for an information-rich world.” In Greenberger (ed.), *Computers, Communications, and the Public Interest*. Johns Hopkins Press.

Simons, D. and Chabris, C. (1999). “Gorillas in our midst: sustained inattentional blindness for dynamic events.” *Perception* 28(9):1059-1074. https://doi.org/10.1068/p281059

Snell, C., Lee, J., Xu, K. and Kumar, A. (2025). “Scaling LLM Test-Time Compute Optimally Can be More Effective than Scaling Parameters for Reasoning.” ICLR 2025. Preprint arXiv:2408.03314 (2024), titled “…than Scaling Model Parameters”.

Spain, M. and Perona, P. (2011). “Measuring and Predicting Object Importance.” *International Journal of Computer Vision* 91(1):59-76. https://doi.org/10.1007/s11263-010-0376-0

Sperber, D. and Wilson, D. (1995). *Relevance: Communication and Cognition* (2nd ed.). Blackwell.

Tamber, M. S. and Lin, J. (2025). “Illusions of Relevance: Arbitrary Content Injection Attacks Deceive Retrievers, Rerankers, and LLM Judges.” Findings of IJCNLP-AACL 2025, pp. 1112-1127. https://doi.org/10.18653/v1/2025.findings-ijcnlp.66

’t Hart, B. M., Schmidt, H. C. E. F., Roth, C. and Einhäuser, W. (2013). “Fixations on objects in natural scenes: dissociating importance from salience.” *Frontiers in Psychology* 4:455. https://doi.org/10.3389/fpsyg.2013.00455

van der Sijs, H., Aarts, J., Vulto, A. and Berg, M. (2006). “Overriding of drug safety alerts in computerized physician order entry.” *Journal of the American Medical Informatics Association* 13(2):138-147. https://doi.org/10.1197/jamia.M1809

Wu, Z., Xue, C., Zheng, S., Lu, Y., Yang, C. and Zhang, Z. (2026). “Would You Walk to the Car Wash? Revealing the Salience Bias of Large Language Models in Commonsense Reasoning.” arXiv:2607.28478.

Zhou, X., Wang, P., Zhou, Y., Xie, W. and Zhou, X. (2026). “Salience Induction against Multi-Hop RAG Agents: Threat and Defense.” arXiv:2607.17535.

Detailed papers behind this essay: PT082 to PT090 and CAB012 in the Universal Inquiry archive (unpublished). Several 2025 and 2026 sources cited in those papers have not yet been checked and are left out here.
