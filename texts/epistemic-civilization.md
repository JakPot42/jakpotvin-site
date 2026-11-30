---
title: Epistemic Civilization and the Verification Crisis: Allocating Scarce Verification Under Information Abundance
short: Epistemic Civilization and the Verification Crisis
kind: Version 1.0, November 2026
date: November 2026
published: 2026-11-29
place: s-sociology
summary: What happens when AI makes believable information much cheaper to produce than trustworthy information is to verify?
pdf: epistemic-civilization.pdf
doi: 10.5281/zenodo.24665915
orcid: https://orcid.org/0009-0000-1700-0435
---

## Abstract

What happens when AI makes believable information much cheaper to produce than trustworthy information is to verify? This essay argues that the scarce resource shifts from producing information to reliably telling true claims from false ones. It separates five things that are often merged when content is judged (identity, provenance, authenticity, factuality and evidential relevance), shows why the number of voices repeating a claim is not the number of independent sources behind it, and explains why faster thinking does not bring equally faster empirical science. It treats trust in institutions as unavoidable compression that should be auditable, diversified, calibrated and revocable. It proposes a seven-part Keep-Knowing Profile for describing how well a society can keep knowing under adversarial information abundance, with a scoring rule applied to two deployed systems, and it reframes “How do we stop AI misinformation?” as a systems-design question about allocating scarce verification capacity. Current evidence supports the relevance of this architecture but does not show that epistemic collapse is inevitable.

**Keywords:** verification; provenance; evidential independence; misinformation; epistemic trust; synthetic content; scientific integrity; artificial intelligence

**Suggested citation:** Potvin, J. (2026). *Epistemic Civilization and the Verification Crisis: Allocating Scarce Verification Under Information Abundance.* Version 1.0, November 2026. https://doi.org/10.5281/zenodo.24665

**Method.** I check each claim only against measured evidence, logic or plain fact, and I label it by the kind of support it has: Evidence, Logic, Distinction, Conditional or Open. The claim table lists the main claims with their labels; the labeling method is described in Potvin (2026a). The essay is part of the Universal Inquiry research program (Potvin 2026b).

## The question

What happens when AI makes believable information much cheaper to produce than trustworthy information is to verify?

**Short answer. The scarce resource shifts from information production toward reliable discrimination.** Convincing falsehood has always existed. What changes is scale: plausible claims, synthetic witnesses and persuasive explanations can multiply faster than the institutions that distinguish them from reality. The answer is neither blind trust nor universal disbelief. It is to build civilization-scale systems that preserve lineage, discriminating evidence, verification capacity, calibrated trust and rapid correction.

## 1. Verification asymmetry

When generating a claim costs far less than verifying it, claim generation can overwhelm any bounded verification capacity. The result can be called an **epistemic denial-of-service**, a phrase also used by Ivliev (2025) and developed into a model of democratic deliberation by Cotta (2026): like a computer network flooded with requests, a verification system flooded with claims stops being able to serve the claims that matter, whether or not any single claim is convincing.

The right response is not universal skepticism, which would discard true claims along with false ones. It is **evidence-sensitive triage**: deciding which claims to check, how deeply and how fast, according to their stakes and the evidence already available.

## 2. Origin is not truth

Digital provenance tools, which attach a signed record of where content came from and how it was edited, are useful but limited. Five things have to be kept apart:

| Property | Question it answers |
|---|---|
| Identity | Who is the source? |
| Provenance | What is the recorded history of this content? |
| Authenticity | Is the content unaltered from what that history says? |
| Factuality | Is what it says true? |
| Evidential relevance | Does it bear on the question being asked? |

Two consequences follow. A cryptographically authentic falsehood remains false: a valid signed record shows who released something and that it was not altered, not that it is true. And a true claim does not become false merely because its metadata is missing. The main content-provenance standard states the same limit: provenance can help establish an asset’s origin and history, but it cannot by itself establish that the content depicts the truth (C2PA 2023). Detection has limits too: synthetic-content detectors often perform well only on the generators they were trained on, and their error rates rise after post-processing such as compression (NIST 2024).

## 3. Voice count is not independent source count

AI breaks naive social counting. A million posts can trace back to one source, one model or one operator, so the number of voices repeating a claim is not the number of independent sources behind it. The right object is the claim’s **evidential lineage**: the graph of what each report depends on. Consensus is stronger evidence when its sources are independent causally (they did not copy each other), methodologically (they did not share one flawed method) and in their incentives (they were not pushed toward the same answer). The useful quantity is the effective number of independent sources, which can be far smaller than the number of voices.

AI research agents already show the failure. In a 2026 study, agents often treated paraphrased copies of one false claim as if they were independent support, and became more willing to publish the claim (Zhou et al. 2026).

## 4. The scientific verification bottleneck

AI can greatly accelerate hypothesis generation, coding, analysis, paper writing and review. Physical-world verification remains constrained by experiment time, measurement, replication, intervention and material resources. So **cognitive acceleration is not unlimited empirical acceleration**. Where verification is the bottleneck, science gains more by optimizing verified information gain than by optimizing publication volume.

The pressure is already visible. In 2025, one of three fully AI-generated papers passed peer review at a workshop of a major machine learning conference, in an experiment run with the organizers’ cooperation; it was withdrawn before publication as planned, and its authors reported substantial remaining limitations (Yamada et al. 2025). Organized paper mills are growing faster than legitimate science (Richardson et al. 2025), and a sudden rise in formulaic papers built on one public health dataset has added to review and integrity burdens (Suchak et al. 2025). Survey research is exposed as well: a synthetic respondent passed 99.8 percent of standard attention checks and could be instructed to shift results in a chosen direction, a systematic rather than random bias (Westwood 2025).

## 5. Trust as necessary compression

No finite citizen can personally verify modern civilization, so **epistemic delegation is unavoidable**. The target is therefore not zero trust but trust that is **auditable** (its basis can be inspected), **diversified** (it does not rest on one channel), **calibrated** (it matches each source’s record) and **revocable** (it can be withdrawn when the record changes). Institutional authority counts as evidence only insofar as the institution earns and keeps a reliable track record.

## 6. The epistemic commons

Democracy does not require universal agreement. It does require enough common evidential infrastructure for disagreement to stay anchored to inspectable reality. The branch calls this infrastructure the **epistemic commons**. It includes common reference points, information about sources and lineage, channels for correction, the ability to contest claims, and a working distinction between evidence and persuasion.

Two findings show why the last two matter. Controlled studies show that conversations with AI systems can shift political attitudes and candidate preferences (Hackenburg et al. 2025; Lin et al. 2025). And crowd-sourced fact-checking notes reduced reposts of the posts they were attached to by about 46 percent, but much of the engagement had already happened before the notes appeared (Slaughter et al. 2025). A correction can be accurate and still arrive too late to do much.

## 7. A test case: the Million Witnesses

The branch’s benchmark case, The Million Witnesses (CAB006), is a hypothetical. Two days before a national election, a video appears to show a leading candidate accepting a bribe. Within hours, more than a million accounts repost it, tens of thousands claim corroborating information, and AI-generated analyses disagree about whether the video is synthetic. The original upload has no complete provenance; a later copy carries valid credentials that attest only to the copy’s editorial handling. Most of the apparent eyewitness accounts later turn out to derive from a few automated campaigns.

A resilient system has to avoid two opposite failures:

- **Naive realism:** “A million people posted it, therefore it is true.”
- **Epistemic nihilism:** “AI can fake anything, therefore nothing can be known.”

The case’s answer is a sequence: trace lineage, prioritize discriminating evidence, verify, calibrate uncertainty, revise. When a decision cannot wait, the system should report what is known, what is disputed, why, and with what confidence, rather than manufacture certainty. This is the inquiry loop the Universal Inquiry framework sets out for a single finite agent (represent, distinguish, infer, test, calibrate, revise; Potvin 2026b), operating at the scale of a civilization.

## 8. The Keep-Knowing Profile

A civilization’s capacity to keep knowing can be described as a profile of seven capacities:

| Part | Capacity |
|---|---|
| T | Triage: deciding what to check first |
| P | Provenance and authentication |
| L | Lineage: estimating how independent sources are |
| V | Verification: checking claims against evidence |
| D | Delegation: the architecture of trust in people and institutions |
| C | Correction: its speed and reach |
| R | Resilience to adversarial flooding and capture |

Written compactly, the profile is E = ⟨T, P, L, V, D, C, R⟩. It is a profile, not a single truth score: a society can be strong on some parts and weak on others.

### Scoring the profile

Each part is scored for a real system or society, with the source cited: 2 if it provides the capacity and a cited source documents it doing so; 1 if it provides part of the capacity; 0 if it does not provide it, by design or as found; and “Not scored” if the cited sources do not say, which is different from 0. Where a result shows strength in one respect and weakness in another, such as correction that reaches far but arrives late, the entry is marked “mixed”. Two scorers work independently, a third settles disagreements, and the seven entries are reported side by side, never added up.

### Two real systems scored

The author scored two deployed systems from the cited sources; a blind second scoring has not been done.

| Part | C2PA Content Credentials: signed provenance for media | Community Notes on X: crowd-sourced notes on posts |
|---|---|---|
| T | Not scored | Not scored |
| P | 2: a signed record of origin and edits is bound to the asset and checked for tampering, though edits made with tools outside the standard may go unrecorded (C2PA 2023) | Not scored |
| L | 1: each ingredient used in a composed asset is recorded, but an ingredient’s own record often cannot be verified (C2PA 2023) | Not scored: independence is checked among raters, not among the sources behind a claim |
| V | 0, by design: provenance alone cannot show whether content is true (C2PA 2023) | 1: notes chosen by the algorithm outperformed baseline selections on the study’s quality indicators, in a study by the platform’s own researchers (Wojcik et al. 2022) |
| D | 1: supplies the signer’s identity and leaves the trust decision to the viewer (C2PA 2023) | 2: a note is shown when rated helpful by raters who usually disagree, not when it has the most votes (Wojcik et al. 2022) |
| C | Not scored | 2 mixed: attached notes cut reposts by 46.1% and likes by 44.1%, but much of the engagement came before the notes appeared (Slaughter et al. 2025) |
| R | Not scored | Not scored: the cited studies do not test coordinated rating campaigns |

Three things show up. First, the two systems are strong on different parts: Content Credentials cover provenance and part of lineage but by design do not verify truth, while Community Notes covers delegation, some verification and correction but carries no provenance. Neither has documented triage or resilience to flooding, and a single score would average these gaps away. Second, Community Notes counts independence among its raters, not among the sources behind a claim; the distinction between voices and independent sources in Section 3 applies to judges as well as to sources. Third, correction scored high for reach and low for speed, which is why the entry records both. Seven of the 14 entries are “Not scored”. This is one worked application, not a validation.

## 9. Seven distinctions

- Information abundance is not knowledge abundance.
- Plausibility is not warrant.
- Authenticity is not truth.
- Voice count is not independent evidence.
- Persuasion is not evidence.
- Institutional authority is not certainty.
- Correction accuracy is not correction timeliness.

## 10. What the evidence shows, and what it does not

The findings cited in Sections 2, 3, 4 and 6 support the relevance of this architecture. They do not establish that epistemic collapse is inevitable. Several of them also show defenses that work: crowd-sourced notes do reduce spread once attached (Slaughter et al. 2025), and in the 2026 agent study a structural provenance check substantially reduced the laundering failure (Zhou et al. 2026).

## 11. The stronger research question

The branch began with the question “How do we stop AI misinformation?” The stronger question is: **How should a civilization allocate scarce verification capacity and preserve evidential lineage, calibrated trust and correction under adversarial information abundance?** That is a systems-design problem. It breaks into five formal projects, one engineering project and a set of policy questions.

**Formal projects.**

- **Verification economics.** Model generation cost, verification cost, the verification budget, stakes and latency, and find the best triage policies when an adversary is generating claims.
- **Evidential lineage graphs.** Represent claims as dependency graphs rather than independent messages, and estimate the effective number of independent sources when sources share models, data, incentives or operators.
- **Provenance experiments.** Measure how provenance information changes trust, false acceptance, false rejection and response time.
- **Correction latency.** Model the race between the spread of a claim and the spread of its verification or correction.
- **Institutional simulations.** Compare centralized and plural verification networks under capture, correlated error, adversarial flooding and resource limits.

**Engineering project.** Prototype claim objects that carry source identity where appropriate, provenance, evidence references, method, lineage, uncertainty and correction history, and build systems that display the structure of the evidence rather than confident-looking prose.

**Policy questions.** Limits on synthetic amplification, privacy-preserving proofs that an account belongs to a unique person, identity for AI agents and their operators, throttling of scientific submissions, funding for verification, audit rights and correction standards. These are policy questions, not principles of inquiry, and this essay takes no position on them.

## 12. When this analysis should be revised

The branch is complete at version 1.0. It should be reopened if:

1. empirical work reveals a major failure mode it does not represent;
2. formal modeling shows that the profile is incoherent;
3. cryptographic or identity technology materially changes the provenance problem;
4. AI-driven science creates a qualitatively new form of verification;
5. governance experiments reveal an unavoidable trade-off not represented here.

## 13. How each claim stands

Kinds: Evidence, Logic, Distinction, Conditional, Open. Nothing in this essay rests only on opinion.

| # | Claim | Kind | Basis | Status |
|---|---|---|---|---|
| 1 | When generation is much cheaper than verification, claims can overwhelm bounded verification capacity | Logic | Follows from finite verification capacity | Holds |
| 2 | The right response is evidence-sensitive triage, not universal skepticism | Logic | Universal skepticism also discards true claims | Holds |
| 3 | Identity, provenance, authenticity, factuality and evidential relevance are distinct | Distinction | Each can hold without the others (Section 2) | Holds |
| 4 | Valid provenance does not establish truth | Logic | Follows from 3; the main provenance standard states the same limit (C2PA 2023) | Holds |
| 5 | Synthetic-content detection is unreliable across generators and after post-processing | Evidence | NIST 2024 | Checked |
| 6 | Voice count is not independent source count | Distinction | Many voices can share one origin (Section 3) | Holds |
| 7 | AI research agents can mistake correlated sources for independent evidence | Evidence | Zhou et al. 2026 | Checked |
| 8 | Cognitive acceleration is not unlimited empirical acceleration | Logic | Physical verification has its own time and resource limits | Holds |
| 9 | Mass-produced and AI-generated research and survey responses already strain verification | Evidence | Yamada et al. 2025; Richardson et al. 2025; Suchak et al. 2025; Westwood 2025 | Checked |
| 10 | Where verification is the bottleneck, science should optimize verified information gain rather than publication volume | Conditional | If the aim of science is verified knowledge | Holds under that aim |
| 11 | Epistemic delegation is unavoidable for finite citizens | Logic | No finite agent can verify everything it relies on | Holds |
| 12 | Trust should be auditable, diversified, calibrated and revocable | Conditional | If trust is meant to track reliability | Holds under that aim |
| 13 | Conversations with AI can shift political attitudes and candidate preferences | Evidence | Hackenburg et al. 2025; Lin et al. 2025 | Checked |
| 14 | Crowd-sourced correction reduces spread but often arrives late | Evidence | Slaughter et al. 2025 | Checked; one platform, early 2023 data |
| 15 | Current evidence does not show that epistemic collapse is inevitable | Logic | The findings show strain, and some show working defenses (Section 10) | Holds |
| 16 | Applied to two deployed systems, the profile shows complementary strengths and shared gaps that a single score would hide | Evidence | Section 8; scored by the author from cited sources | One application; not yet blind-scored |
| 17 | The Keep-Knowing Profile is a useful description of a society’s capacity to keep knowing in general | Open | Not yet tested; Section 11 sets out the tests | Open |

**Open points.** Claim 17 has not been tested, and claim 16 rests on one application. The policy questions in Section 11 are left open on purpose.

## 14. What’s new here

The labels say what the searches found, not how good each idea is.

- **The Keep-Knowing Profile: new combination.** Each part is studied on its own (fact-check triage, content provenance, source independence, verification, epistemic trust, correction, adversarial robustness). “Epistemic resilience” is already in use as a general idea, and Huang (2026) uses “verification-capacity profile” for a record of what a claim needs in order to be verified (standards, evidence, expertise), so the profile takes neither name; it describes what a society can do, not what a claim needs. A single profile that describes a society on all seven parts, explicitly instead of a single truth score, was not found.
- **The five-way separation of identity, provenance, authenticity, factuality and evidential relevance: new combination.** The main provenance standard states that provenance does not establish truth (C2PA 2023), and a 2023 user study treats provenance credibility and content credibility as distinct (Feng et al. 2023). Separating all five in one list was not found.
- **Allocating scarce verification under adversarial generation as one research program: new combination.** Fact-checkers already triage, and recent work treats fact-checking as a security problem for AI agents (Schlichtkrull 2025). Joining verification economics, lineage graphs, provenance experiments, correction latency and institutional simulations under one question was not found.
- **Epistemic denial-of-service: known.** The idea is described as epistemic flooding (Anderau 2023), as epistemic inflation (Singh 2025) and informally as Brandolini’s law (Williamson 2016). The phrase is used by Ivliev (2025), and Cotta (2026) builds the denial-of-service analogy into a model of democratic deliberation with a verification time and a bounded evaluative capacity.
- **Voice count is not independent source count: known.** Goldman (2001) discusses why agreement among non-independent sources adds little; 2026 agent studies formalize the failure as false corroboration (Zhou et al. 2026; He and Yu 2026).
- **The scientific verification bottleneck: known.** See Cornelio et al. (2025).
- **Trust as unavoidable, calibrated delegation: known in substance.** See Hardwig (1985) and Goldman (2001).
- **The epistemic commons: known term.** The phrase is already in use in work on AI and democracy.

Searched on 29 November 2026.

## 15. Related work

Listed for credit only, not used to judge anything here.

- **Verification asymmetry and overload:** Brandolini’s law, as discussed by Williamson (2016); Anderau (2023) on epistemic flooding; Singh (2025) on epistemic inflation and validation fatigue; Ivliev (2025) and Cotta (2026) on epistemic denial of service; Huang (2026) on verification as a scarce resource in an epistemic economy.
- **Provenance and authenticity:** the C2PA explainer (2023); NIST (2024) on provenance, labeling and detection; Feng et al. (2023) on how provenance information changes trust and accuracy perceptions, which overlaps with the provenance experiments in Section 11.
- **Source independence:** Goldman (2001); Zhou et al. (2026) on evidence laundering; He and Yu (2026) on counting independent sources by their roots in a provenance graph.
- **Epistemic dependence and trust:** Hardwig (1985); Goldman (2001).
- **Verification in science:** Cornelio et al. (2025); Yamada et al. (2025); Richardson et al. (2025); Suchak et al. (2025); Westwood (2025).
- **Spread and correction:** Vosoughi, Roy and Aral (2018) on how true and false news spread; Slaughter et al. (2025) and Wojcik et al. (2022) on crowd-sourced notes.
- **Persuasion:** Hackenburg et al. (2025); Lin et al. (2025).
- **Fact-checking under attack:** Schlichtkrull (2025).

## References

Checked on 29 November 2026 against Crossref, arXiv, publisher and standards-body records.

Anderau, G. (2023). “Fake news and epistemic flooding.” *Synthese* 202(4): 106. https://doi.org/10.1007/s11229-023-04336-7

C2PA (2023). *C2PA Explainer*, version 1.3, 23 October 2023. Coalition for Content Provenance and Authenticity. https://spec.c2pa.org/specifications/specifications/1.3/explainer/Explainer.html

Cornelio, C., Ito, T., Cory-Wright, R., Dash, S. and Horesh, L. (2025). “The Need for Verification in AI-Driven Scientific Discovery.” arXiv:2509.01398.

Cotta, M. (2026). “Epistemic Exhaustion: Denial of Service Against Democratic Deliberation.” *Philosophy & Technology* 39(4): 231. https://doi.org/10.1007/s13347-026-01232-z

Feng, K. J. K., Ritchie, N., Blumenthal, P., Parsons, A. and Zhang, A. X. (2023). “Examining the Impact of Provenance-Enabled Media on Trust and Accuracy Perceptions.” arXiv:2303.12118.

Goldman, A. I. (2001). “Experts: Which ones should you trust?” *Philosophy and Phenomenological Research* 63(1): 85-110. https://doi.org/10.1111/j.1933-1592.2001.tb00093.x

Hackenburg, K., Tappin, B. M., Hewitt, L., Saunders, E., Black, S., Lin, H., Fist, C., Margetts, H., Rand, D. G. and Summerfield, C. (2025). “The levers of political persuasion with conversational artificial intelligence.” *Science* 390(6777). https://doi.org/10.1126/science.aea3884

Hardwig, J. (1985). “Epistemic dependence.” *The Journal of Philosophy* 82(7): 335-349. https://doi.org/10.2307/2026523

He, J. and Yu, D. (2026). “Stored Is Not Supported: Typed Provenance and Assertion Guardrails for Persistent AI Agents.” arXiv:2609.02127.

Huang, W. (2026). “Generative Relational Economics, Chapter 17: Knowledge and Epistemic Economy.” Manuscript, PhilPapers. https://philpapers.org/rec/HUAGRE-16

Ivliev, I. (2025). “Wetware’s Foreclosing Myopic Optimization: Audit, Prognosis, and the Lesser Gamble.” SSRN 5360171. https://papers.ssrn.com/sol3/papers.cfm?abstract_id=5360171

Lin, H., Czarnek, G., Lewis, B., White, J. P., Berinsky, A. J. et al. (2025). “Persuading voters using human-artificial intelligence dialogues.” *Nature* 648(8093): 394-401. https://doi.org/10.1038/s41586-025-09771-9

NIST (2024). *Reducing Risks Posed by Synthetic Content: An Overview of Technical Approaches to Digital Content Transparency.* NIST AI 100-4. National Institute of Standards and Technology. https://doi.org/10.6028/NIST.AI.100-4

Potvin, J. (2026a). *Labeling Claims by Kind of Support: A Claim Table for Philosophical Writing.* Method note, version 1.0, November 2026. https://doi.org/10.5281/zenodo.24606204

Potvin, J. (2026b). *Universal Inquiry: A Substrate-Neutral Architecture for Finite Inquiry.* Framework and test plan, version 0.4, November 2026. https://doi.org/10.5281/zenodo.24636208

Richardson, R. A. K., Hong, S. S., Byrne, J. A., Stoeger, T. and Amaral, L. A. N. (2025). “The entities enabling scientific fraud at scale are large, resilient, and growing rapidly.” *PNAS* 122(32): e2420092122. https://doi.org/10.1073/pnas.2420092122

Schlichtkrull, M. (2025). “Attacks by Content: Automated Fact-checking is an AI Security Issue.” arXiv:2510.11238.

Singh, B. (2025). “Epistemic Destabilization: AI-Driven Knowledge Generation and the Collapse of Validation Systems.” *Proceedings of the AAAI/ACM Conference on AI, Ethics, and Society.* https://ojs.aaai.org/index.php/AIES/article/view/36724

Slaughter, I., Peytavin, A., Ugander, J. and Saveski, M. (2025). “Community notes reduce engagement with and diffusion of false information online.” *PNAS* 122(38): e2503413122. https://doi.org/10.1073/pnas.2503413122

Suchak, T., Aliu, A. E., Harrison, C., Zwiggelaar, R., Geifman, N. and Spick, M. (2025). “Explosion of formulaic research articles, including inappropriate study designs and false discoveries, based on the NHANES US national health database.” *PLOS Biology* 23(5): e3003152. https://doi.org/10.1371/journal.pbio.3003152

Vosoughi, S., Roy, D. and Aral, S. (2018). “The spread of true and false news online.” *Science* 359(6380): 1146-1151. https://doi.org/10.1126/science.aap9559

Westwood, S. J. (2025). “The potential existential threat of large language models to online survey research.” *PNAS* 122(47): e2518075122. https://doi.org/10.1073/pnas.2518075122

Williamson, P. (2016). “Take the time and effort to correct misinformation.” *Nature* 540(7632): 171. https://doi.org/10.1038/540171a

Wojcik, S., Hilgard, S., Judd, N., Mocanu, D., Ragain, S., Hunzaker, M. B. F., Coleman, K. and Baxter, J. (2022). “Birdwatch: Crowd wisdom and bridging algorithms can inform understanding and reduce the spread of misinformation.” arXiv:2210.15723. https://doi.org/10.48550/arXiv.2210.15723

Yamada, Y., Lange, R. T., Lu, C., Hu, S., Lu, C., Foerster, J., Clune, J. and Ha, D. (2025). “The AI Scientist-v2: Workshop-Level Automated Scientific Discovery via Agentic Tree Search.” arXiv:2504.08066.

Zhou, R., Huang, H., Zheng, Y., Luo, J., Li, Y., Liu, Y. and Du, D. (2026). “Evidence Laundering: Deep Research Agents Mistake Correlated Sources for Independent Evidence.” In *Proceedings of the 2026 Conference on Empirical Methods in Natural Language Processing*, pp. 11682-11693. https://aclanthology.org/2026.emnlp-main.509/

Detailed papers behind this essay: PT035 to PT040 and CAB006 in the Universal Inquiry archive (unpublished).
