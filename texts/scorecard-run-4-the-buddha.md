---
title: How Do the Buddha’s Factual Claims Fare Against Current Evidence? Results of Philosopher Scorecard Run 4
short: Scorecard Run 4 Results: the Buddha
kind: Version 1.0, November 2026
date: November 2026
published: 2026-11-30
place: research
also: s-philosophy
summary: This report gives the results of the fourth run of the Philosopher Scorecard, a fixed procedure for scoring a philosopher’s factual claims against today’s evidence (Potvin 2026c).
pdf: scorecard-run-4-the-buddha.pdf
doi: 10.5281/zenodo.24673139
orcid: https://orcid.org/0009-0000-1700-0435
---

## Abstract

This report gives the results of the fourth run of the Philosopher Scorecard, a fixed procedure for scoring a philosopher’s factual claims against today’s evidence (Potvin 2026c). The run, on the Buddha, followed a plan published before any coding began (Potvin 2026d). Its main purpose was to test the scoring rules on claims that had not been seen when the rules were written. Two blind teams of three AI scorers each scored all 100 results (46 claims, counting parts and readings). They agreed on 83 labels, a Cohen’s kappa of 0.766 (95 percent interval 0.646 to 0.867), above the preset pass mark of 0.6, so the rules passed. The testability screen also passed (kappa 0.758). By the adjudicated labels, 24 results were Supported, 39 Partly supported, 21 Not supported, 2 Mixed and 14 Untested. Accuracy was 49.3 percent under one reading of the claims that have two readings and 52.1 percent under the other, and 42.9 to 58.6 percent taking the worse or the better reading of each claim. In an exploratory split, results whose tests concern karma or rebirth scored 25.0 and 37.0 percent, and all other results 60.4 and 59.6 percent. The deviation log has eight entries; the largest is a shared web search limit that interrupted scoring. Every coder’s output, the frozen tests, the sealed key maps, the scripts and the checksums are published with this report.

**Keywords:** philosopher scorecard; Buddha; empirical claims; inter-rater reliability; Cohen’s kappa; out-of-sample test; karma and rebirth; meditation research; history of philosophy

**Suggested citation:** Potvin, J. (2026). *How Do the Buddha’s Factual Claims Fare Against Current Evidence? Results of Philosopher Scorecard Run 4.* Version 1.0, November 2026. https://doi.org/10.5281/zenodo.24673139

**Method.** I check each claim in this report only against measured evidence, logic or plain fact, and I label it by the kind of support it has: Evidence, Logic, Distinction, Conditional or Open. The claim table in section 9 lists the main claims with their labels; the labeling method is described in Potvin (2026a). The report is part of the Universal Inquiry research program (Potvin 2026b).

## 1. What was run

The Philosopher Scorecard takes a philosopher’s factual claims from a standard encyclopedia entry by a stated rule, writes a test for each claim before any evidence is searched, and has blind coders score each claim against the best current evidence (Potvin 2026c). This run applied it to the Buddha, using the Stanford Encyclopedia of Philosophy entry by Siderits (2011, revised 2023) for the claims and the Internet Encyclopedia of Philosophy entry by Velez as a check for omissions.

The plan was published on Zenodo at 00:05:43 UTC on 30 November 2026 (Potvin 2026d). The run started at 00:25:31 UTC the same day, and the tests were frozen, with their SHA-256 checksum recorded, at 01:38:26 UTC, before any evidence search. Every step followed the plan except for the entries in the deviation log (section 6).

Every coder was a fresh AI agent (Claude, made by Anthropic), started with only its own input folder and instructions, blind to the other coders and to earlier Scorecard work. Coder 1, which coordinated the run, did no screening, test writing, scoring or adjudicating, because it had seen parts of both entries while saving them.

| Step | Who |
|---|---|
| Screen and reading passes | Coders 21 and 22; coder 35 replaced coder 22 for one step (deviation 3) |
| Held claims and era ties | Coder 23 |
| Tests | Coder 24 wrote them; coder 25 checked their wording |
| Scoring | Team 1: coders 26, 27, 28. Team 2: coders 29, 30, 31 |
| Adjudication | Coders 32 and 33 separately; coder 34 decided splits |

## 2. Reliability

| Test | Pass mark | Result | Outcome |
|---|---|---|---|
| Testability screen, 26 script candidates, coders 21 and 22 | Kappa 0.60 | Kappa 0.758 (24 of 26 agree; chance 0.682) | Passed |
| Scoring rules v0.2, team 1 against team 2, 100 results | Kappa 0.60 | Kappa 0.766 (83 of 100 agree; chance 0.272); 95 percent interval 0.646 to 0.867 | Passed |
| Grades, results both teams labeled | None set | 60 of 84 equal, 82 within one step | Reported |
| Adjudicators, coders 32 and 33, 19 cases | None set | Kappa 0.910 (18 of 19 agree) | Reported |

The bootstrap interval comes from 2,000 resamples of claims, each claim with all its results (seed 20261213). Kappa within the three item groups, each scored by one coder per team, was 0.874, 0.584 and 0.825. The group at 0.584 was the one most affected by the search limit (section 6). Era codes agreed on all four script candidates that both screening coders coded as testable; with all four coded E2, kappa is not defined.

**Decision.** The plan set this rule in advance: if the two teams agree at a kappa of 0.60 or more, the adjudicated labels become the Buddha scores, version 1.0, and scoring rules v0.2 are reported as passing an out-of-sample test. The teams agreed at 0.766, so both follow.

The 17 label disagreements were 9 between Supported and Partly supported, 3 involving Mixed, 3 between a label and Untested, and 2 between Partly supported and Not supported. No result was labeled Supported by one team and Not supported by the other.

## 3. The claims

The extraction script returned 26 candidate sentences from the Stanford entry. The two screening coders then read both entries in full and added 60 claims the script had missed (25 and 35), so 86 candidates were screened. Under the consensus rule, 54 entered the core list, 8 went to the held pool and 24 were excluded. Twelve merges of exact duplicates (each pair quotes the same passage and states the same proposition) left 44 core claims and 6 held claims; coder 23 admitted 2 of the held claims. The run therefore scored 46 claims: 20 from the Stanford entry (ids B), 24 found only in the Internet Encyclopedia entry (ids I), and 2 held claims (P1 from the Stanford entry, P2 from the Internet Encyclopedia entry).

Coder 24 split 27 claims into parts and gave 16 claims or parts two readings, which gives 100 results. Five claims, with 9 results, were coded E1 (a fair test was possible before 400 BCE, the era cutoff set in the plan); all others are E2. Fourteen results are Untested: under the scoring rules a result is Untested when its test is not observable or when no evidence of any kind was found, as for the claims about the realm of rebirth and the cycles of the universe.

Only 4 of the 44 core claims came from the script’s candidates. As in the earlier runs, most claims came from reading the entries, which is why the reading passes are part of the procedure.

## 4. Scores

A result counts 1 if Supported, 0.5 if Partly supported and 0 if Not supported or Mixed. Accuracy is the mean over labeled results. A claim with two readings is counted once under reading A and once under reading B; a result with one reading counts under both.

| Measure | Reading A | Reading B |
|---|---|---|
| Accuracy (Partly supported as 0.5) | 49.3% | 52.1% |
| Strict accuracy (Partly supported as 0) | 25.7% | 27.1% |
| Lenient accuracy (Partly supported as 1) | 72.9% | 77.1% |
| Coverage (labeled results of 84) | 83.3% | 83.3% |
| Foresight (E2 results, 62 labeled) | 46.0% | 50.0% |
| E1 accuracy (8 labeled) | 75.0% | 68.8% |
| Without claims found only in the Internet Encyclopedia (36 results) | 34.7% | 51.4% |
| Team 1’s own labels | 52.9% | 54.3% |
| Team 2’s own labels | 52.9% | 56.5% |

Readings A and B are defined claim by claim, so “reading A” does not mean the same kind of reading for every claim. For a karma claim, reading A may compare freed persons with ordinary agents while reading B looks only at freed persons; for a claim about mental states, reading A counts only the five bodily senses while reading B adds an inner faculty. Taking the worse reading of every claim gives 42.9 percent, and taking the better gives 58.6 percent (70 claims or parts with a labeled result).

**Labels and grades.** Over all 100 results: Supported 24, Partly supported 39, Not supported 21, Mixed 2, Untested 14. Evidence grades for the 86 labeled results: A 7, B 15, C 38 and D 26, where D means only indirect evidence was found. How each result was settled: 64 by team agreement, 17 by team agreement on the label with the weaker of two adjacent grades kept, 16 by agreement of the two adjudicators, and 3 by the split decider.

Appendix A lists every result.

## 5. What the results show

**Three examples.** In each, both teams gave the same label and grade.

- **Supported, grade A.** The claim that people cannot will their body or mind into the state they want, and that these bring them affliction (I18), was split in two, and both parts were Supported. For the first part the scorers cited meta-analyses of thought-suppression experiments, which find that suppressed thoughts come back afterwards (Abramowitz, Tolin and Street 2001; Wang, Hagger and Chatzisarantis 2020); for both parts, the Global Burden of Disease estimates for 188 countries, under which only a small fraction of people had no sequelae of disease or injury (GBD 2013 Collaborators 2015).
- **Not supported, grade A.** The claim that all mental states arise in dependence on contact between a sense faculty and its object (B13) was Not supported under reading A, which counts only the five bodily senses. The scorers cited visual hallucinations in 10 of 13 healthy adults kept blindfolded for days (Merabet et al. 2004) and a century of reports of experiences produced by electrical stimulation of the brain (Selimbeyoglu and Parvizi 2010). Under reading B, which adds an inner faculty whose objects are thoughts and memories, the claim was Partly supported, grade B.
- **Partly supported, grade A.** The claim that the techniques of the Buddha’s path are effective in bringing suffering to an end (B4b) had a test that counted reliable reduction without an end as partial. The scorers cited three meta-analyses of randomized trials. Meditation and mindfulness programs reduced anxiety, depression or distress compared with control conditions, but were no better than established treatments (Goyal et al. 2014, 47 trials; Goldberg et al. 2018, 142 samples) and, in nonclinical settings, not shown to be better than specific active controls (Galante et al. 2021, 136 trials). The scorers found no trial reporting a lasting end to suffering.

**Karma and rebirth (exploratory).** This split was not in the plan. It sorts results by whether the frozen test text mentions rebirth, being reborn, karma or karmic, or past, earlier or previous lives; the rule is mechanical and the script is published. Some claims have parts on both sides.

| Results | Number | Untested | Grade D | Grade A or B | Accuracy, A | Accuracy, B |
|---|---|---|---|---|---|---|
| Test mentions karma or rebirth | 38 | 8 | 12 | 3 | 25.0% (22) | 37.0% (23) |
| All other results | 62 | 6 | 14 | 19 | 60.4% (48) | 59.6% (47) |

The number in parentheses is the count of labeled results. Results about karma and rebirth were more often Not supported (15 of 38, against 6 of 62), more often rested on indirect evidence, and less often reached grade A or B. The other results, which include the claims about perception, craving, attachment and the effects of meditation, scored near 60 percent.

**Claims from the second encyclopedia.** Without the 25 claims found only in the Internet Encyclopedia entry, accuracy falls to 34.7 percent under reading A but stays at 51.4 percent under reading B. Among the Stanford results, the two readings give different labels on eight parts, and reading B scores higher on all eight; five of the eight are about karma or rebirth.

## 6. Deviations

The full log is published with this report. In brief:

1. Before any coder output, the analysis scripts were adapted from the Marx run (paths, coder numbers, the Buddha test format), and measures the Marx scripts did not compute were put in a new script. All were checksummed before use.
2. Before the consensus step, the merge script was limited to claims from the same entry, and the exact-duplicate rule was made mechanical. All 12 merges were logged and reviewed.
3. Before the consensus step, coder 22 screened its second-round items but could not save them, because the system’s permission check blocked the write. Coder 1 did not write the file for it. A fresh coder, 35, screened the same 25 items from the same input, as the plan allows for a coder that cannot finish.
4. Before any test existed, the extra-measures script was set to select claims found only in the Internet Encyclopedia entry by the entry field of the claim list.
5. Before the tests were frozen, the script that applies the wording checker’s changes stopped without writing because of a path error; it was fixed and rerun, and all 11 changes were applied as written.
6. During scoring, before any comparison between teams, the shared web search allowance ran out while all six scorers ran at once. Two scorers stopped with rows unfinished; the other four continued with literature databases and pages already found. A rule for what counts as unfinished was set before any comparison, the first-pass files were archived, and the same scorers were resumed with the same inputs and stated search budgets. Labels of finished rows changed only where the row’s own search or retraction check had been cut short; eight labels changed. No cited paper was found to be retracted.
7. Reported for clarity: 33 of the 100 rows were touched on resumption. In an exploratory check, kappa was 0.859 on the 67 untouched rows and 0.547 on the 33 touched rows.
8. During the write-up, a wording error in entry 4 was corrected (the held claim from the Internet Encyclopedia entry is P2, not P1). No number changes.

Deviation 6 is the one that could matter most. The main test passes on the untouched rows alone (kappa 0.859) and on all rows (0.766). The lower agreement on the touched rows may reflect the interruption, or the touched rows may simply be harder: they were the rows the stopped scorers had not finished, not a random sample.

## 7. Limits

- All coders are AI systems of one model family, so their agreement may be higher than agreement between human coders would be. No human scored any part of this run.
- The claims are those the two encyclopedia entries attribute to the Buddha or to the early teachings they treat as his. Whether the historical Buddha taught each one is not tested here.
- The entries decide which claims are scored. More than half of the scored claims came from the second entry, which changes the mix of claims compared with the earlier runs.
- Many results about karma and rebirth rest on indirect evidence (grade D) or are Untested by rule, so their labels are the least firm part of the scores.
- The era cutoff of 400 BCE is a convention; the Buddha’s dates are uncertain.
- The exploratory split in section 5 was chosen after the results were known. Its rule is mechanical and published, but it was not preregistered.

## 8. Comparison with the Marx run

The Marx run (Potvin 2026c) and this run used the same scoring rules, v0.2, and the same design of two blind teams of three and two blind adjudicators. Under those rules the Marx teams agreed at a kappa of 0.61 on 72 results; those rules were written after seeing the Marx disagreements. Here, on 100 results the rules had not seen, the teams agreed at 0.766.

The accuracy scores of the two runs should not be read as a ranking. The Scorecard paper allows a comparison only when runs share rules, source type and scoring design (Potvin 2026c). Rules and design are shared, but the source type differs: the Marx entry had no Internet Encyclopedia counterpart, while 25 of the 46 Buddha claims came only from it. The nearer comparison is therefore the Stanford-only Buddha score, 34.7 and 51.4 percent, beside Marx’s 60.8 and 50.9 percent. Even that compares different subjects: 38 of the 100 Buddha results concern karma or rebirth by the rule in section 5.

## 9. How each claim stands

**Evidence** claims stand or fall on data. **Logic** claims stand or fall on whether they follow. A **Distinction** separates two things often run together. **Conditional** claims hold only if a stated condition is met. **Open** means nothing objective settles it yet.

| Claim | Kind | Where it stands |
|---|---|---|
| Scoring rules v0.2 reach the preset kappa of 0.6 on claims not seen when they were written | Evidence | Kappa 0.766 on 100 Buddha results, interval 0.646 to 0.867; one out-of-sample test |
| Screen wording v0.3 gives high agreement on a new entry | Evidence | Kappa 0.758 on 26 Buddha candidates, after 0.89 on Marx |
| By the adjudicated labels, the Buddha’s accuracy is about half | Evidence | 49.3% and 52.1%; 42.9% to 58.6% from worst to best reading |
| The Buddha’s results about karma and rebirth score lower than the rest | Evidence | 25.0% and 37.0% against 60.4% and 59.6%; exploratory split, chosen after the results |
| The search-limit interruption did not decide the main test | Evidence | Kappa 0.859 on the 67 rows not touched on resumption |
| Accuracy and evidence grade answer different questions | Distinction | A label says which way the evidence points; the grade says how direct it is |
| The Buddha’s scores can be compared with Marx’s | Conditional | Only on the Stanford-only claims, and even then the claim types differ |
| Agreement among AI scorers of one model family overstates agreement among human scorers | Open | Not tested; needs a human-scored sample |

## 10. Related work

**Buddhist claims and evidence.** Bronkhorst (2023) is the nearest earlier work: it reads the four noble truths as psychological claims and asks whether they hold up against current research, concluding that there are no scientific grounds to reject them. It is a theoretical essay, not a scored audit. Wright (2017) uses evolutionary psychology to argue that the Buddhist diagnosis of the mind’s delusions is largely right, for a secular Buddhism without rebirth. Flanagan (2011) argues that a naturalized Buddhism without karma, rebirth or a nonphysical mind makes sense, and finds the evidence that trained meditators are unusually happy inconclusive. Lopez (2008) traces the history of claims that Buddhism is compatible with science, and Thompson (2020) argues against the view that Buddhism is uniquely scientific. Van Dam et al. (2018) set out the methodological problems of meditation research, which bear on how much weight the meditation trials cited here can carry.

**What this report adds.** I found no earlier work that scores the Buddha’s claims one by one, taken from a fixed source by a stated rule, with each test frozen before any evidence search, labels and grades defined in advance, two blind teams, blind adjudication, and a published record of every step. Separating claims that could have been tested in the Buddha’s lifetime from those that needed later methods is also, as far as I found, new for the Buddha. The method is from Potvin (2026c); the run plan is Potvin (2026d).

## 11. Release

Published with this report: the candidate list; the screening, cross-screening and tie-break outputs; the core list with the consensus and merge logs; the draft tests, the wording changes and the frozen tests (SHA-256 beginning 0a3208c2); every scorer’s first-pass and final output and the item assignment; the adjudication and split packets with their sealed key maps; the final scores (buddha_scores_v1.0.json, SHA-256 beginning 9f60b1e6) and all computed measures; the analysis scripts with their checksums; the two scripts written for this report (a recomputation of every reported number, and the exploratory split); and the deviation log. The encyclopedia texts are not redistributed, because they are copyrighted; their checksums are in the preregistration record.

## Appendix A. Every result

S Supported, P Partly supported, N Not supported, M Mixed, U Untested; the letter in parentheses is the evidence grade. Results are listed by part (a, b, c) and reading (A, B). Claims are given as the screening coders restated them; each claim’s source passage is in the published files.

| Id | Claim | Era | Results |
|---|---|---|---|
| B1 | Actions done by someone in whom desire, aversion and ignorance have been destroyed have no karmic consequences, and that person will not be reborn. | E2 | a A: N (D); a B: S (D); b A: N (C); b B: S (C) |
| B2 | Ignorance about one’s own identity (the conceit that there is an ‘I’ and a ‘mine’) is what causes suffering. | E2 | P (B) |
| B3 | People’s experience of transitoriness (impermanence) gives rise to existential suffering: frustration, alienation and despair. | E2 | P (A) |
| B4 | Suffering can be brought to an end by removing its causes, and the techniques of the Buddha’s path are effective in doing so. | E2 | a: P (C); b: P (A) |
| B5 | Ignorance that existence is marked by suffering, impermanence and non-self leads people, in ordinary dealings with the world, to identify parts of themselves as ‘I’ and ‘mine’, and this in turn breeds desire and aversion and further entrenches the ignorance as a habit of mind. | E2 | a: P (C); b: S (B); c: S (D) |
| B6 | Ignorance of suffering, impermanence and non-self leads people, in their ordinary dealings with the world, to identify parts of themselves as ‘I’ and ‘mine’. | E2 | N (C) |
| B7 | Identifying parts of oneself as ‘I’ and ‘mine’ produces attachment, in the form of desire and aversion, and strengthens ignorance. | E2 | a: S (C); b: P (D) |
| B8 | Realizing, through the path’s training, that existence is marked by suffering, impermanence and non-self frees a person from the cycle of suffering and rebirth. | E2 | a: P (C); b: N (C) |
| B9 | Realizing that existence is marked by suffering, impermanence and non-self is what frees a person from the cycle of suffering and rebirth. | E2 | a: P (C); b: N (C) |
| B10 | Meditation training improves a person’s ability to observe their own psychological states. | E2 | P (B) |
| B11 | People have more overall happiness and less pain and suffering when they identify with their own past and future (someone who identifies with their future self is less likely to smoke, for example) and when they act as though persons with moral properties exist. | E2 | a: S (B); b: P (C); c A: P (C); c B: S (B) |
| B12 | Each mental state lasts no longer than the particular contact between a sense faculty and its object in which it arises. | E2 | A: N (B); B: P (C) |
| B13 | All mental states arise in dependence on contact between a sense faculty and its object. | E2 | A: N (A); B: P (B) |
| B14 | People who have not attained enlightenment are reborn as sentient beings of some kind after they die. | E2 | P (C) |
| B15 | People born into fortunate circumstances are so because of good deeds in earlier lives, and unpleasant births result from evil past deeds. | E2 | a: N (C); b: N (C) |
| B16 | The pleasant, unpleasant or neutral experiences that follow an action for its agent are caused by the mental state behind the action, not by the bodily movement. | E2 | A: N (D); B: P (D) |
| B17 | Only intentions driven by desire, aversion or ignorance produce karmic fruit, so a person in whom these three defilements are destroyed generates no karmic consequences and will not be reborn. | E2 | a: N (D); b A: N (D); b B: S (D); c A: N (C); c B: S (C) |
| B18 | Morally evil actions strengthen the self-centred ignorance that perpetuates rebirth and suffering more powerfully than other actions, while recognizing the moral worth of others weakens the sense of self, so people who ignore basic morality are unlikely to make real progress toward ending suffering. | E2 | a: P (C); b: P (C); c: P (D) |
| B19 | Karma works as the Buddha claims: each intentional action brings its agent a specific pleasant or unpleasant result under causal laws, keeping the agent in rebirth while such action continues. | E2 | a: N (D); b: N (C) |
| B20 | Holding or pursuing theories on questions such as whether the enlightened person exists after death does not help people attain liberation from samsara (the round of rebirth and suffering). | E2 | P (D) |
| I1 | Neither extreme asceticism (fasting and breath-control austerities) nor the highest formless meditative attainments lead to nirvana. | E2 | a: S (D); b: U |
| I2 | Neither the highest meditative absorptions nor extreme ascetic practices such as severe fasting lead to nirvana. | E2 | a: U; b: S (D) |
| I3 | Impermanent goods such as wealth, social position, power, sensual pleasure and even refined meditative states cannot bring ultimate happiness, and in time they breed deep existential dissatisfaction. | E2 | a: S (B); b: P (A) |
| I4 | People who hold views dogmatically are drawn into heated disputes, and this clash of views brings them vexation and distress rather than peace. | E1 | a: M (D); b: P (D) |
| I5 | Holding and quarrelling over dogmatic views is accompanied by suffering, vexation and despair. | E1 | A: S (C); B: P (C) |
| I6 | In this life, moral people are praised by the wise and immoral people are censured by society. | E1 | a: S (D); b: P (C) |
| I7 | What people feel shapes what they perceive, so the unenlightened see the world through a veil of emotion and mistaken views, and their experience is always coloured by affective and cognitive biases. | E2 | a: M (C); b: P (C) |
| I8 | Unenlightened minds tend to construct ego-related concepts such as ‘I’ and ‘mine’, and these concepts lead to craving, conceit and dogmatic views about the self. | E2 | a: S (C); b: P (C) |
| I9 | The unenlightened mind tends to proliferate ego-centred concepts such as ‘I’ and ‘mine’, and this conceit breeds craving (above all for immortal existence), further conceit and dogmatic, speculative views about the self. | E2 | a: P (C); b: P (C); c: N (D) |
| I10 | Rebirth as a human being is extremely rare. | E2 | U |
| I11 | The realm a being is reborn into depends on its prevailing mental states during life and especially at the moment of death (for example, hatred leads to hell, love and care to heaven). | E2 | U |
| I12 | Where a person is reborn depends on the mental states that dominate their life, and especially their mind at death: hatred and anger tend toward hell, delusion toward animal birth, obsession with sex and food toward the ghost realm, love and care toward heaven, and frequent meditative absorption toward the higher realms. | E2 | a: U; b: U; c: U; d: U; e: U; f: U |
| I13 | The universe was not created by an all-powerful god; it evolves through recurring cycles of contraction and expansion. | E2 | a: U; b: U |
| I14 | The universe goes through recurring cycles of contraction and expansion. | E2 | U |
| I15 | Many good deeds bring greater benefit than ritual sacrifices offered to the gods. | E2 | A: P (D); B: S (D) |
| I16 | A person’s emotional and intellectual dispositions are the product of their past voluntary actions and past conditioning. | E2 | A: P (A); B: P (C) |
| I17 | Contemplating each of one’s bodily and mental components as ‘not mine, not I, not my self’ makes a person disenchanted, makes lust fade and leads to liberation. | E2 | a: S (D); b: P (D); c: P (D) |
| I18 | People cannot will their body or mind into the state they want, and these constituents bring them affliction. | E1 | a: S (A); b: S (A) |
| I19 | People cannot make their body, feelings, perceptions, dispositions or consciousness be as they wish. | E1 | S (B) |
| I20 | People usually respond to pleasant sensations with craving for more and to unpleasant sensations with aversion. | E2 | a A: S (C); a B: N (C); b A: P (C); b B: P (C) |
| I21 | Responding again and again to pleasant sensations with craving and to unpleasant ones with aversion makes a person increasingly dependent on pleasant experience and prone to grasping. | E2 | a: P (B); b: P (C) |
| I22 | Telling people that the self survives death would increase their craving for immortal existence, while telling them it does not would deepen their confusion. | E2 | a: N (C); b: U |
| I23 | A person’s past actions influence their physical appearance, character, lifespan and prosperity, in this or later lives, though not everything one experiences is due to past actions and new intentions can lessen or remove the effects of past ones. | E2 | a A: S (B); a B: N (D); b: P (B); c A: S (B); c B: N (D) |
| I24 | The negative consequences of past actions can be lessened or even removed by new intentions in the present. | E2 | A: S (B); B: N (D) |
| P1 | People who identify with their future selves are less likely to do things, such as smoking, that bring present pleasure but far greater future pain. | E2 | P (B) |
| P2 | Experiences in meditation, even exalted ones, can lead people to false beliefs about the self, the world and the afterlife. | E2 | P (C) |

## References

Abramowitz, J. S., Tolin, D. F., and Street, G. P. (2001). “Paradoxical Effects of Thought Suppression: A Meta-Analysis of Controlled Studies.” *Clinical Psychology Review* 21(5): 683-703. https://doi.org/10.1016/S0272-7358(00)00057-X

Bronkhorst, J. (2023). “The Buddhist Noble Truths: Are They True?” *Religions* 14(1): 82. https://doi.org/10.3390/rel14010082

Cohen, J. (1960). “A Coefficient of Agreement for Nominal Scales.” *Educational and Psychological Measurement* 20(1): 37-46. https://doi.org/10.1177/001316446002000104

Flanagan, O. (2011). *The Bodhisattva’s Brain: Buddhism Naturalized.* Cambridge, MA: MIT Press.

Galante, J., et al. (2021). “Mindfulness-Based Programmes for Mental Health Promotion in Adults in Nonclinical Settings: A Systematic Review and Meta-Analysis of Randomised Controlled Trials.” *PLOS Medicine* 18(1): e1003481. https://doi.org/10.1371/journal.pmed.1003481

GBD 2013 Collaborators (2015). “Global, Regional, and National Incidence, Prevalence, and Years Lived with Disability for 301 Acute and Chronic Diseases and Injuries in 188 Countries, 1990-2013.” *The Lancet* 386(9995): 743-800. https://doi.org/10.1016/S0140-6736(15)60692-4

Goldberg, S. B., et al. (2018). “Mindfulness-Based Interventions for Psychiatric Disorders: A Systematic Review and Meta-Analysis.” *Clinical Psychology Review* 59: 52-60. https://doi.org/10.1016/j.cpr.2017.10.011

Goyal, M., et al. (2014). “Meditation Programs for Psychological Stress and Well-being: A Systematic Review and Meta-analysis.” *JAMA Internal Medicine* 174(3): 357-368. https://doi.org/10.1001/jamainternmed.2013.13018

Lopez, D. S., Jr. (2008). *Buddhism and Science: A Guide for the Perplexed.* Chicago: University of Chicago Press.

Merabet, L. B., et al. (2004). “Visual Hallucinations During Prolonged Blindfolding in Sighted Subjects.” *Journal of Neuro-Ophthalmology* 24(2): 109-113. https://doi.org/10.1097/00041327-200406000-00003

Potvin, J. (2026a). *Labeling Claims by Kind of Support: A Claim Table for Philosophical Writing.* Method note, version 1.0, November 2026. https://doi.org/10.5281/zenodo.24606204

Potvin, J. (2026b). *Universal Inquiry: A Substrate-Neutral Architecture for Finite Inquiry.* Framework and test plan, version 0.4, November 2026. https://doi.org/10.5281/zenodo.24636208

Potvin, J. (2026c). *The Philosopher Scorecard: A Rerunnable Method for Scoring Philosophers’ Factual Claims Against Current Evidence.* Version 1.0, November 2026. https://doi.org/10.5281/zenodo.24665697

Potvin, J. (2026d). *Preregistration: Philosopher Scorecard Run 4, the Buddha.* Version 1.0, November 2026. https://doi.org/10.5281/zenodo.24665699

Selimbeyoglu, A., and Parvizi, J. (2010). “Electrical Stimulation of the Human Brain: Perceptual and Behavioral Phenomena Reported in the Old and New Literature.” *Frontiers in Human Neuroscience* 4: 46. https://doi.org/10.3389/fnhum.2010.00046

Siderits, M. (2011; substantive revision 2023). “Buddha.” *Stanford Encyclopedia of Philosophy.* https://plato.stanford.edu/entries/buddha/

Thompson, E. (2020). *Why I Am Not a Buddhist.* New Haven: Yale University Press.

Van Dam, N. T., et al. (2018). “Mind the Hype: A Critical Evaluation and Prescriptive Agenda for Research on Mindfulness and Meditation.” *Perspectives on Psychological Science* 13(1): 36-61. https://doi.org/10.1177/1745691617709589

Velez, A. “Buddha.” *Internet Encyclopedia of Philosophy.* https://iep.utm.edu/buddha/

Wang, D., Hagger, M. S., and Chatzisarantis, N. L. D. (2020). “Ironic Effects of Thought Suppression: A Meta-Analysis.” *Perspectives on Psychological Science* 15(3): 778-793. https://doi.org/10.1177/1745691619898795

Wright, R. (2017). *Why Buddhism Is True: The Science and Philosophy of Meditation and Enlightenment.* New York: Simon & Schuster.
