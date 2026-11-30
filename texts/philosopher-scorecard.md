---
title: The Philosopher Scorecard: A Rerunnable Method for Scoring Philosophers’ Factual Claims Against Current Evidence
short: The Philosopher Scorecard
kind: Version 1.0, November 2026
date: November 2026
published: 2026-11-29
place: research
summary: Famous philosophers made many factual claims about people, societies and nature, and many of those claims can now be checked against evidence the philosophers could not have had.
pdf: philosopher-scorecard.pdf
doi: 10.5281/zenodo.24665697
orcid: https://orcid.org/0009-0000-1700-0435
---

## Abstract

Famous philosophers made many factual claims about people, societies and nature, and many of those claims can now be checked against evidence the philosophers could not have had. This paper describes the Philosopher Scorecard, a fixed procedure for making that check claim by claim. Claims come from a standard encyclopedia entry by a stated rule. A testability screen, a written test for each claim and fixed definitions of labels and evidence grades are all set before any evidence is searched. Blind coders work independently, every disagreement is settled by blind adjudicators, and every claim keeps a dated record. An era rule separates claims that could have been checked in the philosopher’s lifetime from claims that needed later methods, which gives a foresight score beside accuracy. The method was built over three pilot runs, on Schopenhauer, Nietzsche and Marx, in which pre-set pass marks were missed four times and each miss changed the method before the next step. In the Marx run, under the current rules, the testability screen reached a Cohen’s kappa of 0.89, and two blind teams of three AI scorers agreed on 52 of 72 labels (kappa 0.61, pass mark 0.6). Marx’s 55 scored claims came out at 60.8 percent accuracy under one reading and 50.9 percent under the other. Because the current scoring rules were written after seeing the Marx disagreements, a preregistered run on the Buddha is the first clean test of them.

**Keywords:** philosopher scorecard; empirical claims; history of philosophy; inter-rater reliability; Cohen’s kappa; preregistration; foresight; Universal Inquiry

**Suggested citation:** Potvin, J. (2026). *The Philosopher Scorecard: A Rerunnable Method for Scoring Philosophers’ Factual Claims Against Current Evidence.* Version 1.0, November 2026. https://doi.org/10.5281/zenodo.24665697

**Method.** I check each claim in this paper only against measured evidence, logic or plain fact, and I label it by the kind of support it has: Evidence, Logic, Distinction, Conditional or Open. The claim table in section 7 lists the main claims with their labels; the labeling method is described in Potvin (2026a). The paper is part of the Universal Inquiry research program (Potvin 2026b).

## 1. The question, and what is scored

Schopenhauer held that daily life is suffering; Marx held that the rate of profit tends to fall as production becomes more mechanised; Nietzsche held that the morality of good and evil arose from the resentment of the oppressed. Claims like these are about the world, so evidence gathered since can count for or against them. The question this paper answers is how to check such claims fairly: without choosing the claims that flatter or embarrass a philosopher, without bending a loose claim until it passes or fails, and without blaming a philosopher for lacking methods that did not yet exist.

The Philosopher Scorecard measures one thing: how a philosopher’s **factual claims** fare against the best evidence available today. A factual claim is one that some observation could support or refute. It does not score:

- **value claims**, such as what is good or what one ought to do, since no observation settles them;
- **metaphysical claims** that no observation could settle;
- **interpretation**: the Scorecard records what a standard reference says the philosopher claimed and does not settle disputes among scholars; where a claim allows two reasonable readings, both are scored and both results are shown;
- **the philosopher’s overall worth**: a low factual score says nothing about the value of the rest of the work, and a philosopher whose claims are mostly untestable is reported as such, not as a failure.

The unit is one claim. Each claim keeps its own record (source, test, label, grade, evidence and dated history), so a reader can check any single entry without trusting the total.

## 2. The procedure (current version)

The procedure below is the one fixed for the next run (Potvin 2026c). Section 3 shows how each part came about.

**Choosing philosophers.** Thinkers are taken from the Pantheon dataset of famous biographies (Yu et al. 2016) by a numbers-only rule: the top 50 it lists as philosophers, the top 5 in each of seven neighbouring fields (such as economics, psychology and history), the top 6 born since 1930 in five fields, and one thinker already queued: 113 people in all. A thinker is ready to run if the Stanford Encyclopedia of Philosophy has an entry on them (50 of the 113 on 28 November 2026). Ready thinkers are run in order of English Wikipedia pageviews over the last 12 months, so the people most often looked up are scored first.

**Source of claims.** The philosopher’s main entry in the Stanford Encyclopedia of Philosophy, saved as text on a stated date with its SHA-256 checksum. Where the Internet Encyclopedia of Philosophy has an entry, it is read as a check for omissions, and claims found only there are marked and reported separately.

**Candidates.** A script lists every sentence in which the entry attributes a view to the philosopher (the name or a pronoun as the subject of a verb such as argues, claims, holds or denies). The script is only a helper: two coders also read the whole entry, and the second encyclopedia, and list claims the script missed.

**Testability screen.** Each candidate is coded yes, borderline or no. A claim passes if it concerns the world (people, societies, organisms, history) rather than concepts or values; states a general pattern, cause, tendency or prediction; and states something an observation could count against. Ten written decision rules cover the hard cases, for example: code only what a sentence states, not what it implies; a hedge in the entry makes only the hedged part borderline; and a borderline code must name the one criterion in doubt. Each coder also screens the other’s reading-pass claims without seeing the other’s codes.

**Consensus.** A claim enters the core list if one coder coded it yes and the other did not code it no. Claims both coders coded borderline go to a held pool, and a fresh tie-break coder decides whether each enters. Claims either coder coded no are excluded, and the disagreement is logged.

**Era codes and foresight.** Each claim is coded E1 if a fair test could have been run with data and methods that existed before the philosopher’s death (documents, records, simple counts), and E2 if a fair test needed later methods (controlled experiments, representative surveys, modern statistics, neuroscience) or the claim predicts later events. For example, Schopenhauer’s claim that daily life is suffering can only be checked by sampling how people feel through ordinary days, a method first described in 1977 (Csikszentmihalyi, Larson and Prescott 1977), so it is E2. Accuracy on E2 claims is reported as **foresight**: claims made before anyone could check them that later evidence supports.

**Frozen tests.** Before any evidence is searched, a coder who has seen no evidence writes, for every claim, what observation would count for it, what would count against it, and what would count as partial support. A claim that joins two propositions is split into parts. Where the entry’s words allow two reasonable readings, both are written as reading A and reading B, in the order they occur to the coder; neither is chosen as the charitable one. The governing rule is that a test may make a claim neither easier nor harder to pass than its words imply. The file is then frozen with a SHA-256 checksum, so any later change can be detected.

**Labels and grades.** Each result gets one label: Supported, Partly supported, Not supported, Mixed (studies of similar quality disagree on the same test) or Untested (no evidence of any kind, or a test the frozen text says is not observable). Each label carries an evidence grade: A for a meta-analysis or systematic review, two or more large datasets that agree, or several replicated studies that agree; B for one large dataset or one well-designed trial or natural experiment; C for smaller, single or correlational studies and historical case studies; D for indirect evidence only. A large dataset means at least 1,000 people, at least 20 countries, or official national statistics. The label and the grade are never merged into one number.

**Decision steps.** Scorers apply eight steps in a fixed order and record which one decided the label. In short: a test marked not observable is Untested; evidence matching the frozen partial text gives Partly supported; otherwise evidence meeting the test for or against gives Supported or Not supported; conflict between studies of similar quality on the same test gives Mixed. Caveats such as unproven causation lower the grade, not the label, unless the partial text names them. Each key paper is checked for retraction, and each note follows a fixed format of at most 90 words.

**Two teams and adjudication.** Two teams of three scorers each score every result, with their own evidence searches, blind to each other and to all earlier work. Where the teams agree on a label it stands. Every disagreement goes to two adjudicators working separately, who see both scorers’ notes cut to the same length and shown in random order, without knowing which team wrote which. If the adjudicators agree, their result stands; if not, a fifth fresh coder decides.

**Measures.** For each reading:

- **Accuracy** = (Supported + half of Partly supported) divided by results labeled Supported, Partly supported, Not supported or Mixed. Strict accuracy (Partly supported as 0) and lenient accuracy (as 1) are shown beside it.
- **Worst and best reading**: accuracy taking the lower, or higher, scoring reading of each two-reading claim.
- **Coverage** = labeled results divided by all results.
- **Foresight** = accuracy on E2 results; **E1 accuracy** = accuracy on E1 results.
- Every score is shown with its count of claims and its mix of grades, never as a bare percentage.

**Dated versions.** Every run’s plan, instruction files and analysis scripts are frozen with checksums before the step they govern, and every change after that is logged as a dated addendum. Each claim keeps the history of every label it has held, with dates and the evidence that moved it, so the record can be corrected as research arrives.

## 3. How the method was built

The method started as version 0.1 on 28 November 2026 with written thresholds for revising it. Three pilot runs followed: Schopenhauer, Nietzsche and Marx. Every coder was a separate AI agent started with only its own input files; coder 1, the agent that coordinated the runs, also scored in the first two runs and in the first Marx version. Every reliability check, and what followed it, is listed below. Kappa is Cohen’s kappa (Cohen 1960).

| Run | Check | Result | What followed |
|---|---|---|---|
| Schopenhauer | Screen, two coders, 56 candidates (pass mark 0.6) | Kappa 0.66 | Passed |
| Schopenhauer | Share of agreed claims the script found (pass mark 70 percent) | 11 of 24 (46 percent) | Missed: a full reading pass by both coders became part of the rule |
| Schopenhauer | Blind second scorer, 10 random claims, 16 results (pass mark 0.6) | 13 of 16, kappa 0.75 | Passed; disagreements over Untested led to the analog rule: Untested only when no evidence of any kind is found, and analog evidence gets grade D |
| Nietzsche | Screen, two coders, 37 candidates (pass mark 0.6) | 25 of 37, kappa 0.45 | Missed: screen rewritten as v0.2 before any scoring |
| Nietzsche | Blind second scorer, 10 units, 13 results | 10 of 13, kappa 0.30 (chance agreement 0.67) | Three disagreements adjudicated, each to the more cautious label |
| Both | Blind test of screen v0.2, two fresh coders, 93 earlier candidates (pass mark 0.6 on each set) | Kappa 0.80 (Schopenhauer set) and 0.59 (Nietzsche set) | Missed: four rules added as v0.3, to be tested on the next philosopher |
| Marx | Screen v0.3, two fresh coders, 63 candidates (pass mark 0.6) | 59 of 63, kappa 0.89 | Passed |
| Marx | Blind second scorer, 10 units, 13 results | 5 of 13, kappa 0.17 | Every result rescored by fresh blind scorers, three of them splitting the results |
| Marx | Fresh blind scorers against coder 1, 72 results (pass mark 0.6) | 48 of 72, kappa 0.49 | Missed: scoring rules rewritten as v0.2 and tested with two new teams |
| Marx | Two blind teams of three under rules v0.2, 72 results (pass mark 0.6) | 52 of 72, kappa 0.61 (chance 0.29) | Passed narrowly; rules v0.2 are the current rules |
| Marx | Two blind adjudicators on the 20 team disagreements | 19 of 20, kappa 0.93 | The split decider settled the one remaining case |

The four missed pass marks each changed the method before the next step: the reading pass, screen v0.2, screen v0.3 and scoring rules v0.2. Two other changes came from looking at disagreements rather than from a threshold: the analog rule, and the decision to rescore every Marx result after the second-scorer sample.

**What the scoring disagreements were.** In the Marx rescoring that missed its mark, the disagreements were Partly supported against Supported (8 results), Partly supported against Not supported (7), a label against Untested (4), Mixed against Partly supported (4), and Mixed against Not supported (1). The v0.2 rules answer each type: a fixed order of decision steps, a rule that the most specific frozen text applies, a rule for tests marked not observable, a rule that caveats lower the grade rather than the label, a narrower definition of Mixed, and numeric cutoffs for what counts as a large dataset.

**Why the Marx pass is not yet a clean test.** Rules v0.2 were written after seeing the Marx disagreements. They are general rules, not claim by claim, but a test on the same claims is not fully out of sample. The next run, on the Buddha, uses the same rules unchanged and is preregistered (Potvin 2026c), so it is the first clean test.

## 4. Pilot results

The pilot runs exist to build and test the method, and their scores are reported so that the method’s output can be inspected. They are not a ranking. The three runs differ in screen wording, scoring rules, scorers and sources, so their scores are not comparable with one another. Only the Marx run was scored under the current rules by two full blind teams.

| Measure | Schopenhauer, v0.1 | Nietzsche, v0.1 | Marx, v0.3 |
|---|---|---|---|
| Source (Stanford entry revision) | 23 Nov 2026, plus Internet Encyclopedia | 25 Jun 2026, plus Internet Encyclopedia | 27 Mar 2025 (no Internet Encyclopedia entry) |
| Scored claims (units) | 40 | 58 | 55 |
| Scored by | Coder 1; blind check on 10 claims | Coder 1; blind check on 10 units | Two blind teams of three; blind adjudicators |
| Accuracy, reading A / B | 56.6% / 47.1% | 45.7% / 44.0% | 60.8% / 50.9% |
| Partly supported as miss to hit, reading A | 39.5% to 73.7% | 13.8% to 77.6% | 37.3% to 84.3% |
| Partly supported as miss to hit, reading B | 28.6% to 65.7% | 12.1% to 75.9% | 27.3% to 74.5% |
| Worst to best reading per claim | 40.8% to 59.2% | 37.1% to 52.6% | 50.0% to 59.1% |
| Foresight (E2), A / B | 51.7% of 29 / 38.9% of 27 | 45.6% / 46.7% of 45 | 56.7% of 30 / 47.1% of 34 |
| Testable in lifetime (E1), A / B | 72.2% of 9 / 75.0% of 8 | 46.2% / 34.6% of 13 | 66.7% / 57.1% of 21 |
| Coverage, A / B | 95.0% / 87.5% | 100% / 100% | 92.7% / 100% |
| Label agreement between blind scorers | 13 of 16 sampled (kappa 0.75) | 10 of 13 sampled (kappa 0.30) | 52 of 72, all results (kappa 0.61) |

**Examples of single results.** Under reading A, Schopenhauer’s claim that unpleasant states fill most everyday moments was Not supported (grade A), since time-sampling studies find them in a minority of moments; his claim that listening to music brings a calmer state was Supported (grade A), from a meta-analysis of music in surgical patients. Among Marx’s claims, the claim that capitalist markets go through recurring cycles of boom and bust was Supported (grade A), and the claim that all capitalist profit comes from the unpaid surplus labour of workers was Mixed under reading A and Not supported under reading B. Four results under Marx’s reading A are Untested because their frozen tests say the full communist society they describe has never existed. Each result’s notes and sources are kept with the run’s records.

**Partial support is common.** Partly supported was the most frequent label in the Nietzsche run (37 of 58 units under each reading) and in the Marx run (24 of 55 under reading A). This is why the strict and lenient accuracies are shown: they bound what the half-credit rule does to each score.

## 5. What the pilots show about the method

- **A keyword script misses many claims.** In the Schopenhauer run the script found only 11 of the 24 agreed claims from the Stanford entry. Two of his best-known claims, that life swings between pain and boredom and that compassion arises from identifying with another’s suffering, were stated in sentences that did not name him as the subject of a reporting verb. A full reading pass is therefore part of the rule, and the share of claims found by script and by reading is reported.
- **How a claim is read moves the score.** The two readings of a claim got different labels on 13 of 22 two-reading claims for Schopenhauer, 16 of 26 for Nietzsche and 13 of 17 for Marx. The gap between the worst and the best reading per claim was 18.4, 15.5 and 9.1 points. Reporting both readings, and the range, is necessary for a fair summary.
- **A single scorer can be biased in either direction.** On the Nietzsche sample the blind second scorer was more cautious than coder 1 on all three disagreements. On Marx, coder 1 was the strictest scorer: its accuracy was 48.2 and 45.5 percent, against 55.9 and 50.0 percent from the fresh blind scorers. A fixed correction cannot fix a bias whose direction changes, which is why every result is now scored by two independent teams.
- **Agreement rose under the written decision steps.** On the same 72 Marx results, blind scorers agreed with coder 1 at kappa 0.49 under the first rules; under rules v0.2, two new teams agreed with each other at kappa 0.61, and the two adjudicators agreed at 0.93. The scorers also differed between the rounds, so this is a before-and-after comparison, not a controlled test of the rules. The share of results labeled Partly supported under reading A fell from 32 to 24 of 55.
- **Scorers’ sources held up.** Seeded spot checks of the AI scorers’ citations found all 8 of 210 and all 8 of 388 sampled sources to be real. In the two-team round, both teams found on their own that a paper an earlier scorer had cited was retracted and left it out.
- **Scores moved less than the revise-if threshold.** Marx accuracy moved 6.7 and 2.7 points from v0.1 to v0.2, and 5.9 and 2.7 points from v0.2 to v0.3, all under the 20-point shift that the run’s plan set as the trigger for a method review.

## 6. Limits and revise-if rules

**Limits.**

- **All coders are AI systems from one model family.** Their agreement may be higher than agreement between human coders would be, and they may share blind spots. A sample scored by human coders would test this; none has been scored yet.
- **The reference entry shapes the list.** An encyclopedia entry reflects its author’s emphasis. The second encyclopedia reduces this but does not remove it, and the Marx run had none.
- **Tests carry weight.** A loose claim can be made easy or hard to pass by how its test is written. Freezing tests before any search, writing them blind to evidence, and scoring two readings limit this but do not remove it.
- **Much of the evidence is self-report.** Claims about inner experience, such as suffering or calm, are mostly tested through what people report, which has its own biases.
- **Some claims cannot be scored.** Results about societies that have never existed, or resting only on analog evidence, stay Untested or grade D however long one searches.
- **Small counts.** With 40 to 58 scored claims per philosopher, a difference of a few points between philosophers is within what different readings and scorers produce. Scores are reported with counts and ranges, and not as a league table.

**Revise the method if:**

- the two screening coders agree at a kappa below 0.6: the screen’s wording is rewritten before any scoring;
- the script finds fewer than 70 percent of the claims found by reading: the reading pass stays the rule;
- the two scoring teams agree at a kappa below 0.6: the scores are reported as provisional and the scoring rules are revised before the next philosopher;
- a philosopher’s accuracy changes by more than 20 points under a reasonable alternative test or between versions: that score is reported as unstable and the method is reviewed before anything further is published.

## 7. How each claim stands

**Evidence** claims stand or fall on data. **Logic** claims stand or fall on whether they follow. A **Distinction** separates two things often run together. **Conditional** claims hold only if a stated condition is met. **Open** means nothing objective settles it yet.

| Claim | Kind | Where it stands |
|---|---|---|
| Under the current scoring rules, two blind teams agreed on 52 of 72 Marx labels (kappa 0.61) | Evidence | Computed; the rules were written after seeing the Marx disagreements |
| Screen wording v0.3 gave high agreement between two blind coders | Evidence | Kappa 0.89 on 63 Marx candidates; one test so far |
| A keyword script alone misses many claims a reader finds | Evidence | Found 11 of 24 agreed Schopenhauer claims |
| How a claim is read can move a philosopher’s accuracy by many points | Evidence | Worst to best reading spans of 18.4, 15.5 and 9.1 points in the three runs |
| A single scorer’s bias cannot be removed by a fixed correction | Logic | Follows from the bias changing direction between runs (lenient on the Nietzsche sample, strict on Marx) |
| Freezing each test before any evidence search prevents fitting the test to the evidence found | Logic | Follows from the order of steps; the checksums make any later change detectable |
| Accuracy against today’s evidence and foresight answer different questions | Distinction | A claim can be wrong by today’s evidence yet have been impossible to check when made, or right only by later methods |
| Scores of different philosophers can be compared | Conditional | Only if the runs share rules, source type and scoring design; the three pilot runs do not |
| Agreement among AI scorers of one model family overstates agreement among human scorers | Open | Not tested; needs a human-scored sample |
| The current scoring rules reach a kappa of 0.6 on a new philosopher | Open | To be tested by the preregistered Buddha run (Potvin 2026c) |

## 8. Related work

Listed for credit, not used to judge anything here.

- **Testing empirical claims in philosophy:** experimental philosophy uses systematic observation to test empirical claims that arise in philosophical theorizing, often by running new studies of people’s judgments (Sytsma, Reuter and Willemsen 2026). The Scorecard checks historical philosophers’ own stated claims against evidence that already exists.
- **One philosopher at a time:** Knobe and Leiter (2007) argued that Nietzsche’s moral psychology has far better empirical support than the Aristotelian or Kantian traditions. That is a case about one philosopher’s moral psychology as a whole; the Scorecard applies one fixed procedure, claim by claim, across philosophers.
- **What philosophers believe:** the PhilPapers Survey (Bourget and Chalmers 2014) measures what professional philosophers believe, not whether historical claims were true.
- **Scoring experts against outcomes:** Tetlock (2005) scored political experts’ forecasts against what happened. Most philosophers’ claims are general patterns rather than dated forecasts, and the era rule is added to separate what could be checked at the time from what could not.
- **Preregistration:** fixing a plan before seeing the outcomes (Nosek et al. 2018) is applied here at every step, with checksums, and the next run is preregistered in full (Potvin 2026c).
- **AI coders:** Gilardi, Alizadeh and Kubli (2023) found that agreement between repeated ChatGPT annotations was higher than agreement between crowd workers or between trained annotators on text-annotation tasks. High agreement among AI coders therefore does not show that human coders would agree as well, which is why a human-scored sample is listed as an open need.

**Novelty.** In searches on 28 November 2026 (Google Scholar, exact phrase) and 29 November 2026 (web search), the name “Philosopher Scorecard” had no prior use, and no fixed, rerunnable procedure for scoring many philosophers’ factual claims against current evidence was found. The parts are not new on their own; the combination is: a numbers-only selection rule, blind-written frozen tests with two readings, an era rule with a foresight score, and two blind scoring teams with blind adjudication. The searches will be rerun on the day of publication.

## References

Anderson, R. L. (2017; substantive revision 2026). “Friedrich Nietzsche.” *Stanford Encyclopedia of Philosophy.* Revision of 25 June 2026. https://plato.stanford.edu/entries/nietzsche/

Bourget, D. and Chalmers, D. J. (2014). “What Do Philosophers Believe?” *Philosophical Studies* 170(3): 465-500. https://doi.org/10.1007/s11098-013-0259-7

Cohen, J. (1960). “A Coefficient of Agreement for Nominal Scales.” *Educational and Psychological Measurement* 20(1): 37-46. https://doi.org/10.1177/001316446002000104

Csikszentmihalyi, M., Larson, R. and Prescott, S. (1977). “The Ecology of Adolescent Activity and Experience.” *Journal of Youth and Adolescence* 6(3): 281-294. https://doi.org/10.1007/BF02138940

Gilardi, F., Alizadeh, M. and Kubli, M. (2023). “ChatGPT Outperforms Crowd Workers for Text-Annotation Tasks.” *Proceedings of the National Academy of Sciences* 120(30): e2305016120. https://doi.org/10.1073/pnas.2305016120

Knobe, J. and Leiter, B. (2007). “The Case for Nietzschean Moral Psychology.” In B. Leiter and N. Sinhababu (eds.), *Nietzsche and Morality.* Oxford University Press.

Nosek, B. A., Ebersole, C. R., DeHaven, A. C. and Mellor, D. T. (2018). “The Preregistration Revolution.” *Proceedings of the National Academy of Sciences* 115(11): 2600-2606. https://doi.org/10.1073/pnas.1708274114

Potvin, J. (2026a). *Labeling Claims by Kind of Support: A Claim Table for Philosophical Writing.* Method note, version 1.0, November 2026. https://doi.org/10.5281/zenodo.24606204

Potvin, J. (2026b). *Universal Inquiry: A Substrate-Neutral Architecture for Finite Inquiry.* Framework and test plan, version 0.4, November 2026. https://doi.org/10.5281/zenodo.24636208

Potvin, J. (2026c). *Preregistration: Philosopher Scorecard Run 4, the Buddha.* Version 1.0, November 2026. https://doi.org/10.5281/zenodo.24665699

Stanford Encyclopedia of Philosophy. “Arthur Schopenhauer.” Substantive revision of 23 November 2026. https://plato.stanford.edu/entries/schopenhauer/

Sytsma, J., Reuter, K. and Willemsen, P. (2026). “Experimental Philosophy.” *Stanford Encyclopedia of Philosophy.* First published 8 April 2026. https://plato.stanford.edu/entries/experimental-philosophy/

Tetlock, P. E. (2005). *Expert Political Judgment: How Good Is It? How Can We Know?* Princeton University Press.

Troxell, M. “Arthur Schopenhauer.” *Internet Encyclopedia of Philosophy.* https://iep.utm.edu/schopenh/

Wilkerson, D. “Friedrich Nietzsche.” *Internet Encyclopedia of Philosophy.* https://iep.utm.edu/nietzsch/

Wolff, J. and Leopold, D. (2003; substantive revision 2025). “Karl Marx.” *Stanford Encyclopedia of Philosophy.* Revision of 27 March 2025. https://plato.stanford.edu/entries/marx/

Yu, A. Z., Ronen, S., Hu, K., Lu, T. and Hidalgo, C. A. (2016). “Pantheon 1.0, a Manually Verified Dataset of Globally Famous Biographies.” *Scientific Data* 3: 150075. https://doi.org/10.1038/sdata.2015.75
