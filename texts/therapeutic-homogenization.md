---
title: Therapeutic Homogenization? Whether Treatment Makes Personalities More Alike, and What Treating Toward a Normal Slate Would Do
short: Therapeutic Homogenization?
kind: Version 1.0, December 2026
date: December 2026
published: 2026-12-17
place: research
also: s-biology
summary: In 260 treated samples from 171 studies, the spread of scores in the neuroticism domain grew by 8.7% from before to after treatment (95% interval 6.6% to 10.8%), while untreated control samples changed by 1.1% (minus 8.1% to 11.3%).
pdf: therapeutic-homogenization.pdf
doi: 10.5281/zenodo.25365643
orcid: https://orcid.org/0009-0000-1700-0435
---

## Abstract

Precision psychiatry aims to map each patient’s brain and blood chemistry with scans and laboratory measures and to compare them with reference values from healthy people. A question raised about this program is whether treating people toward a “normal” reference would make their personalities alike. This paper answers it in three parts. First, it tests whether current treatments already make treated people more alike, using study-level data from a published meta-analysis of 207 intervention studies (Roberts et al. 2017), with the plan, analysis code and tests frozen by SHA-256 before any outcome value was read. The measure is the ratio of standard deviations: below 1 means treated people became more alike. In 260 treated samples from 171 studies, the spread of scores in the neuroticism domain grew by 8.7% from before to after treatment (95% interval 6.6% to 10.8%), while untreated control samples changed by 1.1% (minus 8.1% to 11.3%). The difference, 7.4% (minus 2.6% to 18.5%), rules out a narrowing of 5% or more under the planned test, though not in an exploratory comparison with clinical control samples alone. In 28 experimental comparisons, treated groups ended as spread out as controls (1.3%, minus 5.6% to 8.7%). The widening was larger when average scores changed more, and present when they did not change. Current treatments moved average traits but did not make treated people more alike; they became more varied, which fits people responding differently to treatment and also fits scores of patients selected for high levels drifting back toward the population’s range; these data cannot separate the two. Second, the paper computes what treating toward a norm would do to a population. Moving the 13.2% of US adults who use antidepressants by the average change observed, under the upper-bound assumption that they are the 13.2% highest in neuroticism, shrinks the population’s spread by 11.3%. Treating everyone above 1.5 SD (about 6.7% of the population) toward a single normal point removes 2.5 times as much variance as treating them to the edge of a normal range ending at 1.5 SD (27.8% against 11.2%). Third, it reports where normal targets exist: precision psychiatry mostly uses normative references to choose a treatment, studies of individual brains find that deviations rarely coincide (in under 7% of people with the same diagnosis), and one treatment in use trains brain activity toward the average of a healthy database (z-score neurofeedback). Arithmetic added after the review shows that making brain measures identical would remove at most the share of a trait’s variance those measures carry, which brain-wide studies so far put low; whether complete remission needs the average itself, rather than the healthy range, is left open with a stated test. On this evidence, whether treating toward a normal slate makes people alike depends on whether the target is a point or a range and on who is treated; the treatments studied so far pull the high end toward the middle but leave treated people at least as different from one another as before.

**Keywords:** personality change; psychiatric treatment; neuroticism; variability; meta-analysis of variation; precision psychiatry; normative modelling; neurofeedback; homogenization

**Suggested citation:** Potvin, J. (2026). *Therapeutic Homogenization? Whether Treatment Makes Personalities More Alike, and What Treating Toward a Normal Slate Would Do.* Version 1.0, December 2026. https://doi.org/10.5281/zenodo.25365643

**Method.** I check each claim only against logic, mathematics, measured evidence or the published record, and I label it by the kind of support it has: Evidence, Logic, Distinction, Conditional or Open. The data source, units, effect size, hypotheses, reading rules, scenarios and analysis code were written and frozen by SHA-256 before any mean, standard deviation, sample size or effect size in the data was read. Changes made afterwards are listed and dated. The claim table lists the main claims with their labels; the labeling method is described in Potvin (2026a). The paper is part of the Universal Inquiry research program (Potvin 2026b). Questions of value, such as whether any treatment should aim at a norm, are described with each side’s arguments and are not judged.

**Sources.** The paper answers a question posed on 1 December 2026: “Personalized psycsiatry goal is to use scans like multimodal fMRI, PET, MRS, EEG etc to map the brains and blood and neurotransmitters. Sounds extremely exciting and promising. But if we use a”normal” slate of what everyone should be for comparison, would treating them all make them the normal slate and make everyone similar personalities?” The data are the supplementary study table of Roberts et al. (2017). Prior work was searched on 1 December 2026.

*If treatment moves people toward a norm, do they end up more alike?*

Psychiatry is trying to become more like the parts of medicine that measure before they treat. Precision psychiatry aims to combine neuroimaging, molecular and genetic measures with clinical assessment to choose treatments for individuals (Comai et al. 2025). A central tool is the normative model: a reference chart, built from large healthy samples, against which an individual’s brain measures are placed in centiles, as a child’s height is placed on a growth chart (Marquand et al. 2016; Bethlehem et al. 2022; Rutherford et al. 2022). The question this paper takes up follows directly. If the reference becomes a target, and treatment aims to bring each person to it, would people become alike, not only in their brains but in their personalities?

Two facts make the question concrete. Treatment does change personality measures: across 207 studies, interventions were followed by marked changes in trait measures over an average of 24 weeks, mostly in emotional stability (Roberts et al. 2017), and in one placebo-controlled trial patients on paroxetine changed several times as much in neuroticism as placebo patients with the same improvement in depression (Tang et al. 2009; the article gives 6.8 times in its abstract and 3.5 times in its results). But these studies measure how far the average moves, not whether people end up more similar. A treatment can move the average and leave people as varied as before, make them more alike, or make them more different. Methods for comparing spread across studies exist and have been used for treatment outcomes in psychiatry (Nakagawa et al. 2015; Senior et al. 2020; Winkelbeiner et al. 2019; Munkholm et al. 2020; Howes and Chapman 2024). As far as the searches found, they have not been applied to personality traits under treatment.

## 1. The claim and its parts

The question has three parts, and they need different kinds of answer.

- **Part A, evidence.** Do current psychiatric and psychological treatments already make treated people more alike in personality traits, compared with untreated controls?
- **Part B, arithmetic.** How much more alike would a population become if treatment moved people toward a norm, depending on whether the norm is a point or a range and on who is treated?
- **Part C, record.** Do treatments in use already aim at a normative reference?

Part A is tested with four hypotheses fixed in advance. **H1:** in experiments, treated groups end with a smaller spread than control groups. **H2:** treated groups’ spread shrinks from before to after treatment more than control groups’ spread does over the same kind of interval. **H3:** after treatment, treated groups are less spread out than the general population. **H4:** any shrinking remains after allowing for how far the average moved. The primary trait domain is neuroticism (negative emotionality), where treatment changes traits most.

## 2. Data and the fixed plan

**Data.** Roberts et al. (2017) published, as a supplement, a coded table of 2,085 effect-size entries from all 207 studies in their meta-analysis, with the study, sample, design, intervention, trait domain, means and standard deviations (SDs) before and after or for treatment and control groups, and sample sizes. The table was downloaded on 1 December 2026 (SHA-256 recorded in the plan). Before the plan was frozen, only its column headers, its coding manual and the frequencies of classification columns (trait domain, design, treatment or control arm, intervention type) were read; no mean, SD, sample size or effect size was seen.

**Sets.** Entries fall into three sets by the table’s own codes: experimental comparisons (E), where the two SD columns hold the control and treatment groups after the intervention; treated arms followed over time (PT), where they hold the treated group’s SD before and after; and control arms followed over time (PC). The neuroticism domain is the table’s own grouping, which includes neuroticism scales and related measures such as trait anxiety and harm avoidance.

**Effect size.** For each entry, the natural log of the ratio of SDs, later or treated over earlier or control (lnSDR). A value of minus 0.05 means the later or treated group is about 5% less spread out. Sampling variances follow Senior et al. (2020); for pre-post entries the plan assumes a correlation of 0.5 between pre- and post-test scores, as Roberts et al. did, and checks 0.25 and 0.75. Entries are grouped into clusters (one per study, sample and set, at the earliest follow-up), and clusters are pooled by random-effects meta-analysis.

**Exclusions.** Of 2,085 entries, 206 lacked a usable SD or sample size, 86 had identical SDs in the two columns (which cannot be told from copied or imputed values), and 45 had an SD ratio above 3 or below one-third (probable coding errors; a sensitivity analysis keeps them). 1,748 entries remained.

**Reading rules.** A narrowing of at least 5% counts. A hypothesis reads as support if the estimate shows at least 5% narrowing and the whole 95% interval lies below no change; as contradiction if the interval rules out a 5% narrowing; otherwise as inconclusive; and as too few to read with fewer than five clusters.

**Checks.** The plan requires a check of a seeded random sample of the data against the original articles and an adversarial review. The data check is reported in Section 7; the review is reported in the change log.

## 3. Results

| Test | Comparison (neuroticism domain) | Clusters (studies) | Change in spread (95% interval) | Reading under the plan |
|---|---|---|---|---|
| H1, experiments | Treatment group against control group after the intervention | 28 (27) | +1.3% (-5.6% to +8.7%) | Inconclusive |
| H2, over time | Treated arms before to after, minus control arms over the same span | 260 and 27 | +7.4% (-2.6% to +18.5%) | Contradiction |
| H3, population | Treated groups after treatment against the population SD | 1 | | Too few to read |
| H4, beyond the mean shift | Change in spread expected with no change in the average | 256 | +4.0% (+0.9% to +7.2%) | Inconclusive |

| Trait domain | Treated against control, after (E) | Treated arms, before to after (PT) | Control arms, before to after (PC) | Difference (PT minus PC) |
|---|---|---|---|---|
| Neuroticism | +1.3% (-5.6 to +8.7), 28 | +8.7% (+6.6 to +10.8), 260 | +1.1% (-8.1 to +11.3), 27 | +7.4% (-2.6 to +18.5) |
| Extraversion | +8.7% (-2.7 to +21.5), 10 | +0.4% (-2.7 to +3.6), 94 | +3.2% (-9.0 to +17.1), 9 | -2.7% (-14.6 to +10.8) |
| All domains | +3.1% (-3.5 to +10.3), 29 | +5.4% (+3.5 to +7.3), 270 | -1.3% (-7.7 to +5.6), 29 | +6.8% (-0.4 to +14.5) |

Positive values mean the later or treated group is more spread out; each cell gives the change in SD, its 95% interval and the number of clusters. The extraversion and all-domain rows are descriptive. Treated samples in the neuroticism domain changed on average by 0.59 SD toward lower neuroticism (higher emotional stability) (95% interval 0.55 to 0.63) from before to after treatment, in line with Roberts et al.’s findings.

## 4. What the results show

**Treated people did not become more alike; they became more varied.** In the treated arms, the spread of neuroticism-domain scores grew by 8.7% between the start and the end of treatment, and the interval excludes no change. Control arms followed over a similar span changed by 1.1%, with a wide interval. The difference between the two, 7.4%, has an interval from a 2.6% narrowing to an 18.5% widening; it does not exclude no difference, but it does exclude the 5% narrowing the plan set as the threshold. In the 28 experimental comparisons, treated groups ended with practically the same spread as their controls; the interval runs from a 5.6% narrowing to an 8.7% widening, so under the plan’s rule H1 cannot be read either way, although its estimate points to no narrowing.

**The widening grew with the size of the change.** Across 256 treated clusters, the spread widened by about 7.1% more for each standard deviation that the average moved (95% interval 3.2% to 11.1%), and by about 4.0% when the average did not move. Under the plan, this reads as inconclusive: there is no narrowing to explain, and the hypothesis was framed for narrowing.

**Drug and psychological treatment both widened the spread.** Treated arms receiving medication widened by 6.9% (0.7% to 13.5%; 55 clusters), and those receiving psychological treatment by 11.2% (8.6% to 13.9%; 159 clusters). These figures are descriptive.

**Why the spread might widen.** Two explanations fit the pattern, and these data cannot separate them. The first is that people respond to the same treatment by different amounts: if some improve a great deal and others little, a group that started together ends up spread out, and more so the larger the average improvement. Studies of single interventions in non-clinical samples have found such between-person differences in trait change (Olaru et al. 2025; Krämer et al. 2026), though neither reports the spread. Outside the data used here, a treated inpatient sample whose neuroticism was measured during treatment widened in spread, from a standard deviation of 2.33 to 2.73 (Berg et al. 2026, Table 2; ratio computed here; one sample with no control arm). The second is selection: patients are enrolled because their scores are high, which narrows the spread at the start, and on retest some scores drift back toward the wider range of the population. The control arms cannot separate them either. By the table’s own sample codes, 9 of the 27 control clusters are non-clinical samples (students, healthy volunteers) and one more is a healthy comparison group, so they were not selected for high scores. The 17 clinical control arms widened by 4.2% (minus 9.9% to 20.4%), and against them alone the treated arms’ difference is 4.3% (minus 9.9% to 20.7%), which does not rule out a 5% narrowing (exploratory checks, not in the plan).

**The comparison with the population could not be made.** Only one treated cluster in the neuroticism domain had a population SD recorded in the table, and that value, 10, is the T-score SD that the table’s coding manual says to infer, not a measured norm, so H3 has too few cases to read. The values the plan asks for, for that one cluster: before treatment its SD was 32.8% below the population SD (minus 47.0% to minus 14.8%), after treatment 17.7% below (minus 35.1% to plus 4.4%); it was below the population SD both before and after.

## 5. What treating toward a normal slate would do

Part B asks how much more alike a population would become under different ways of treating toward a norm. Trait scores are taken as normally distributed in the population, and the population’s spread is computed after each scenario.

| Scenario | Who is moved, and where to | Population SD afterwards | Variance removed |
|---|---|---|---|
| S1, current scale | The 13.2% highest in neuroticism moved 0.59 SD toward the middle | 0.887 | 21.3% |
| S2, normal range | Everyone above 1.5 SD moved to the edge of the range (1.5 SD) | 0.943 | 11.2% |
| S3, normal point | Everyone above 1.5 SD moved to the population average | 0.850 | 27.8% |
| S4, everyone toward the point | Everyone moved halfway to the average | 0.500 | 75.0% |

**S1 is an upper bound for today’s scale of treatment.** During 2015 to 2018, 13.2% of US adults had used an antidepressant in the past 30 days (Brody and Gu 2020). If those people were exactly the 13.2% with the highest neuroticism, and each moved by the average change observed in treated samples (0.59 SD), the population’s spread would shrink by 11.3%. The treated group’s own spread is left unchanged, because the data show no narrowing within treated groups (Section 4). This is an upper bound in two ways: people who take antidepressants are not exactly the highest 13.2%, and the before-to-after change includes improvement that untreated people would also have shown. A newer figure from a different survey and question, 11.4% of adults taking prescription medication for depression in 2023 (NCHS Data Brief 528), is lower, so the bound still holds.

**Pulling in the tail is not the same as making everyone alike.** The population becomes less spread out in S1 because people at the high end move toward the middle, which is what treating a condition at the high end of a trait does. Within the treated group, people stay as different from one another as before, or become more different.

**Whether the norm is a point or a range matters more than whether it is used.** S2 and S3 treat the same people, everyone above 1.5 SD (about 6.7% of the population). Bringing them to the edge of a normal range removes 11.2% of the population’s variance; bringing them to the single average point removes 27.8%, two and a half times as much. The ratio depends on where the range ends: about 1.8 for a range ending at 1.0 SD and 3.4 for one ending at 2.0 SD. Moving everyone, not just the high end, halfway to the average (S4) removes three-quarters of the variance. The degree of homogenization is set by the design choice: which people are treated, and whether treatment stops at the edge of the normal range or continues to its centre.

## 6. Where normal targets already exist, and what equalizing brain measures would do

**Precision psychiatry mostly uses the norm to choose, not to aim.** In the approach described by Ahn et al. (2025), each patient’s brain circuits are scored relative to healthy reference norms, and the scores are used to choose which treatment to give; the authors report that matching treatment to these profiles could double remission rates compared with unmatched treatment. The reference is a guide to selection, not a state the treatment is designed to reproduce. A recent review of candidate biomarkers concluded that the overwhelming majority have not been shown reliable, valid and useful enough for clinical use (Abi-Dargham et al. 2023).

**Individual deviations from the norm rarely coincide.** Normative-model studies find that patients deviate from the reference in individual ways. In schizophrenia and bipolar disorder, deviations were frequent but highly heterogeneous (Wolfers et al. 2018). Across six diagnoses, the same brain region deviated in fewer than 7% of people with the same diagnosis, although deviations often fell within shared circuits (Segal et al. 2023). In major depression, two subtypes deviated from the normative model in opposite directions (Fan et al. 2026), so a single normative target would move them in opposite directions. On this record, a treatment designed to correct each patient’s own deviations would touch different parts of the brain in different people.

**One treatment in use trains toward a normal point.** Z-score neurofeedback compares a person’s EEG in real time with an age-matched database of healthy people and rewards moments when the measures approach the database average, a target of z = 0 (Thatcher et al. 2006; Thatcher and Lubar 2015). In a retrospective study of 139 children and adults with symptoms of ADHD, all 21 measured EEG parameters moved toward the normative mean after 30 sessions, without a control group (Groeneveld et al. 2019). Whether such training also moves personality traits toward the average has not, as far as the searches found, been measured.

The rest of this section was added on 1 December 2026, after the review, in answer to two questions raised in discussion: whether making everyone’s brain measures the same would make people alike, and whether complete remission might require it. It is arithmetic and a stated test, not part of the plan.

**Making brain measures identical would make people alike only as far as those measures carry personality.** Suppose a trait is a linear function of a set of brain measures plus everything else, and treatment changes only the measures. Then removing a fraction of the measures’ variance removes that fraction times R^2^ of the trait’s variance, where R^2^ is the share of the trait’s variance the measures account for. Making the measures identical in everyone removes R^2^ of the trait’s variance and no more (explore_th.py, X8). Present measures carry little of personality. In about 50,000 people, the median correlation between a single brain measure and any of 41 demographic, cognitive or mental-health measures was 0.01, the largest single correlation that replicated out of sample was 0.16, and multivariate models averaged 0.17 out of sample, with stronger results for cognitive tests than for mental-health questionnaires (Marek et al. 2022). In 1,107 students, brain structure showed no significant association with any Big Five trait apart from one weak one (Avinun et al. 2020). The table gives the variance that equalizing would remove at these levels and at larger ones.

| Share of trait variance the measures carry (R^2^) | Measures made identical | Point target on the measures (S3) | Range target on the measures (S2) |
|---|---|---|---|
| 2.9% (r = 0.17, the multivariate average) | 2.9% | 0.8% | 0.3% |
| 15.2% (r = 0.39, the best multivariate result, for a cognitive test) | 15.2% | 4.2% | 1.7% |
| 50% | 50% | 13.9% | 5.6% |
| 100% | 100% | 27.8% | 11.2% |

Two caveats run in opposite directions. Correlations are not causal shares and may overstate them; measurement error and coarse measures may understate the true link between brain state and personality. Whatever the true share, the arithmetic sets the ceiling: equalizing the measures would make personalities alike in full only if the measures carried nearly all of a trait’s variance.

**Would complete remission require the average itself?** If full recovery required bringing each person’s measures to the reference average, there would be a real trade-off between recovery and individual difference. Part of the record supports the weaker premise that recovery needs more change than many patients get. Residual symptoms after partial remission predicted early relapse, 76% against 25% (Paykel et al. 1995); among paroxetine responders, those whose neuroticism fell most relapsed least, 35% in the top third against 84% in the bottom third (Tang et al. 2009); and in 61 remitted patients, patterns of brain connectivity at remission predicted which 9 would have a recurrence, beyond symptom scores (Dunlop et al. 2023). Three findings weigh against the stronger premise that recovery needs the average itself. Patients in complete remission still differ from healthy controls in brain activation (a meta-analysis of 13 studies with 304 remitted patients and 321 controls; Wang et al. 2022), so remission as now defined by symptoms does not require normal scans. Some differences look like compensation: in a randomized trial in dysthymia, thicker cortex went with milder symptoms, and as medication relieved symptoms, thickness declined toward control values, which the authors read as a compensatory response that was no longer needed (Bansal et al. 2018); a target that pushed every measure to the average from the start could remove such a response. And the reference is itself a spread of healthy people: by the definition of z-scores, about 5% of healthy people lie beyond 1.96 SD on any one measure, and for 20 uncorrelated measures about 64% lie beyond it on at least one. A rule that counted only the average as healthy would class most healthy people as unwell.

**A test.** Among people in full remission, compare relapse over a fixed period between those whose measures lie near the reference average (for example within 0.5 SD on a composite chosen in advance) and those elsewhere inside the healthy range (0.5 to 1.96 SD), adjusting for residual symptoms. If those near the average relapse markedly less, the premise that remission needs the average gains support; if relapse is similar across the healthy range, a range target suffices for lasting remission. A trial version would randomize remitted patients in z-score neurofeedback to stop at the edge of the range or continue to z = 0, and measure relapse and the spread of personality traits. This paper found no study of either kind, in a brief search.

## 7. Robustness and the data check

| Check | Experiments (H1) | Treated arms (PT) | Difference (H2) | Readings of H1, H2 |
|---|---|---|---|---|
| Main analysis | +1.3% (-5.6 to +8.7) | +8.7% (+6.6 to +10.8) | +7.4% (-2.6 to +18.5) | Inconclusive, contradiction |
| Pre-post correlation 0.25 | +1.3% (-5.6 to +8.7) | +8.2% (+6.1 to +10.3) | +6.8% (-3.2 to +17.7) | Inconclusive, contradiction |
| Pre-post correlation 0.75 | +1.3% (-5.6 to +8.7) | +9.5% (+7.4 to +11.6) | +8.5% (-1.6 to +19.7) | Inconclusive, contradiction |
| Keep extreme ratios | -6.7% (-23.5 to +13.8) | +8.3% (+6.0 to +10.6) | +13.4% (-1.7 to +30.8) | Inconclusive, contradiction |
| One value per study | +1.7% (-5.3 to +9.2) | +7.0% (+4.8 to +9.3) | +4.2% (-6.1 to +15.7) | Inconclusive, inconclusive |

All checks were fixed in the plan. The widening in treated arms holds in every one. H2 reads as contradiction in four of five; when each study counts once (with a study’s variance taken as the mean of its samples’ variances), its interval widens enough to include a 5% narrowing, and it reads as inconclusive. Keeping the extreme ratios moves the experimental estimate toward narrowing, but through one study (Swarr and Ewing 1977, as named in Table S2; 8 entries) whose post-test columns, by the table’s own notes, hold change scores during therapy, not post-treatment SDs; its SD ratios are very small (0.12 to 0.23), and without it the estimate equals the main one. All 45 extreme ratios come from three studies, 44 of them from that study and one other (Nelis et al. 2011 in the table) whose post-test SDs are about the pre-test SD divided by the square root of the sample size, as standard errors would be, so that row reflects coding artifacts rather than real extremes. In many treated arms the table’s text shows that fewer people were measured after treatment than before, so the two SDs may come from different groups (all who started, and those who finished); excluding the 92 treated clusters whose text mentions completion, dropout or availability leaves the widening at 9.0% (6.1% to 12.0%) (exploratory).

**Data check.** As the plan requires, a seeded random sample of 29 neuroticism-domain clusters (65 entries: 27 treated-arm and 2 experimental clusters) was given to an independent checker, who saw only each study’s reference and measure, not the table’s numbers, and extracted the numbers from the original articles. Only 2 of the 28 sampled studies (29 clusters) had a full text that could be reached legally; the others are behind paywalls or not online. For those two, every value matched the table exactly: 16 of 16 means and SDs in 4 entries, and the sample sizes. No experimental entry could be checked, so the reading of the experimental columns as control and treatment groups rests on the column names and on Roberts et al.’s description of their method, not on a check against the original articles. An internal check supports that reading for most experimental studies: in 22 of the 26 that also have pre-post rows, the experimental rows’ SDs equal post-test SDs of the same study’s arms. In 3 of the 28 experimental clusters, however, the table’s notes or values show other quantities: change-score SDs (Knorr et al. 2012 and Nichols and Beck 1960 in the table) and pre-test SDs (Nelis et al. 2011). Without them H1 is 1.2% (minus 6.5% to 9.6%), still inconclusive (exploratory). The checker also flagged two possible coding issues in the source table: one entry appears to come from a follow-up report rather than the end of treatment (Piper et al. 1999 in the table), and one treated-arm entry may pool a counselling arm with usual care (Simpson et al. 2003 in the table). Dropping both clusters leaves the treated-arm widening at 8.7% (6.6% to 10.9%; an exploratory check, not in the plan).

## 8. What the result means

**For the question as posed.** The question assumed that treatment moves people toward a norm and asked whether they would then become alike. The first half is partly right: treated people’s average neuroticism moved toward the population’s middle by more than half a standard deviation. The second half does not follow from it. Moving a group toward the middle is not the same as making its members alike, and in the studies available they became, if anything, more different from one another. A population as a whole can still become less spread out when its high end is treated, and the arithmetic shows how much; but that is the intended result of treating distress at one end of a trait, and its size is set by who is treated and where treatment stops.

**A refined statement.** Treatment toward a norm makes a population more alike in proportion to how many people it reaches and how far it moves them, and much more so when the target is a point than when it is a range; treatments studied so far reduce the extremes without reducing differences among the people treated.

**For the design of precision psychiatry.** If the pattern holds, three design choices decide whether normative treatment homogenizes: whether the reference is used to select a treatment or as a target; whether a target is the edge of a normal range or its centre; and whether treatment is offered only to people outside the range or to everyone. The record so far shows mostly the first use (selection), studies of deviation that emphasize how individual patients differ, and one practice that trains toward the centre.

**For the program.** This result bears on the program’s earlier questions about what powerful tools do to diversity of minds. Here, a powerful tool moved averages and did not compress differences among those it reached; homogenization, where it appears, comes from the choice of target and the reach of treatment.

## What’s new here

- The first test, as far as the searches found, of whether psychiatric and psychological treatment changes the spread of personality traits, not only their average, using the published study table of a meta-analysis of trait change through intervention (207 studies), with the plan frozen before the data were read.
- The finding that treated groups’ spread in neuroticism widened by about 9% during treatment, with no narrowing against control groups or in experiments.
- A distinction between a population becoming more alike because its extremes are treated and treated people becoming alike, with arithmetic showing that a point target removes about two and a half times as much variance as a range target for the same people, when the range ends at 1.5 SD.
- A record of where normative references are used in psychiatry: mostly to choose treatment, with one practice (z-score neurofeedback) that trains toward the average.
- A bridge from brain measures to traits: equalizing the measures removes the measures’ variance times the share of the trait they carry, with a stated test of whether complete remission needs the average or only the healthy range.

## Related work, and what stays open

Roberts et al. (2017) established that interventions change trait averages, and Tang et al. (2009) that an SSRI changes neuroticism beyond its effect on depression; this paper uses their data to ask about spread. Variance-based meta-analysis was developed in ecology and evolution (Nakagawa et al. 2015; Senior et al. 2020) and has been applied to psychiatric treatment outcomes since at least 2019, to symptom scores rather than personality traits (Winkelbeiner et al. 2019; McCutcheon et al. 2021; Munkholm et al. 2020; reviewed by Howes and Chapman 2024). Brain-behaviour effect sizes come from Marek et al. (2022) and, for personality and brain structure, Avinun et al. (2020); residual symptoms as a predictor of relapse from Paykel et al. (1995); brain measures at remission as predictors of recurrence from Dunlop et al. (2023); and compensatory brain change under treatment from Bansal et al. (2018). Normative modelling is set out by Marquand et al. (2016), Bethlehem et al. (2022) and Rutherford et al. (2022), and its finding of individual heterogeneity by Wolfers et al. (2018), Segal et al. (2023) and Fan et al. (2026). Within this program, Potvin (2026c) pooled brain-stimulation experiments on moral judgment and found too few open studies to test the predicted direction. Kramer (1993) raised the possibility that antidepressants reshape personality and popularized the term “cosmetic psychopharmacology” for moving people from one normal state to another, and Elliott (2003) examined the wish to become “better than well”. On the value question, two positions are described here without a verdict. Critics of normalization argue that psychiatry carries an implicit bias toward the normal and that recovery need not mean becoming normal (Chappell and Jeppsson 2023), advocates of the neurodiversity paradigm hold that variation among minds is healthy and valuable, and the social model of disability holds that deviation from the norm is not in itself negative and calls for changes that accommodate it (both as summarized by Evans 2025); Evans (2025) argues that whether intervention is justified depends on which kind of norm is deviated from. The clinical position, which Chappell and Jeppsson describe, is that psychiatry treats disorder defined by distress and dysfunction, not deviation as such.

What stays open: whether the widening reflects varied responses or selection; whether treatment changes the spread of other traits measured more directly; whether brain-based targets, such as neurofeedback toward a normative average, change personality at all; whether complete remission requires measures at the reference average rather than inside the healthy range; and how the arithmetic changes for traits whose distribution is not normal.

## What would change this, and what to measure next

The finding would be weakened by individual-level data showing that, within randomized trials, treated people’s trait scores converge while control participants’ do not, or by an analysis using each study’s own population norms showing that treated groups end below the population’s spread. Both require data Table S2 does not hold. The cleanest next measure would be individual-participant data from placebo-controlled trials that measured personality before and after, such as Tang et al. (2009), to separate varied response from regression; and personality measures before and after z-score neurofeedback, compared with sham training. For the remission question, the relapse comparison set out in Section 6.

## How each claim stands

**Evidence** claims stand or fall on data. **Logic** claims stand or fall on whether they follow. A **Distinction** separates two things often run together. **Conditional** claims hold only if a stated condition is met. **Open** means nothing objective settles it yet.

| # | Claim | Kind | Basis | Status |
|---|---|---|---|---|
| 1 | Treated groups’ spread in the neuroticism domain widened during treatment (about 9%) | Evidence | Sections 3, 7 | Holds in all five checks |
| 2 | Treatment did not narrow spread relative to controls by 5% or more | Evidence | Sections 3, 7 | Holds in four of five checks; inconclusive at one value per study and against clinical controls alone (exploratory) |
| 3 | In experiments, treated groups ended as spread out as controls | Evidence | Section 3 | Estimate near zero; inconclusive under the plan |
| 4 | A population becoming less spread out because its extremes are treated is different from treated people becoming alike | Distinction | Section 5 | Holds |
| 5 | For the same people, a point target removes about 2.5 times as much variance as a range target | Logic | Section 5 | Holds for normally distributed traits and a range ending at 1.5 SD; about 1.8 to 3.4 times for ranges ending at 1.0 to 2.0 SD |
| 6 | At today’s scale, treatment could shrink the population’s spread of neuroticism by up to about 11% | Conditional | Section 5 | Upper bound; holds if the treated are the highest scorers and the observed change is all treatment |
| 7 | Precision psychiatry mostly uses normative references to choose treatment; one practice trains toward the average | Evidence | Section 6 | Holds on the record searched |
| 8 | Whether treating toward a norm is desirable | Open | Related work | Not settled by this evidence |
| 9 | Making brain measures identical removes at most the share of a trait’s variance those measures carry | Logic | Section 6 | Holds if the trait is linear in the measures and treatment changes only them; current measures carry little |
| 10 | Complete remission requires measures at the reference average | Open | Section 6 | Untested; remission now occurs without normal scans |

## Conclusion

In the 207 intervention studies compiled by Roberts et al. (2017), treatment moved average neuroticism toward the middle of the population but did not make the treated people more alike; their scores spread out. A population can still become more alike when its high end is treated, and how much depends on choices that can be made deliberately: how many people are treated, whether the target is a range or a point, and whether the reference is used to choose a treatment or as a destination.

## Changes after the plan, with dates

- 1 December 2026, after the run: no change to the plan, data or code. The data check reached 2 of 28 sampled studies (all values matched); one exploratory check (dropping the two clusters the checker flagged) was added and is labelled as such.
- 1 December 2026, after the adversarial review: the reviewer reran the frozen code (identical output), rebuilt the analysis independently from the plan and reproduced every estimate; no error changed any reading. Corrections made: the claim that the control arms were all selected samples (10 of 27 are not) and its use as evidence; the description of who is treated in S2 and S3 in the abstract; the explanation of the keep-extreme sensitivity; the number of studies in the data check (28, not 29); four references (Howes and Chapman 2024 did not introduce variance meta-analysis to psychiatry; Tang et al. 2009 give two different figures; Abi-Dargham et al. 2023 say the overwhelming majority, not none; Thatcher and Lubar is 2015 and Thatcher 2006 has three authors and a different title); the description of the data table; and the H3 values the plan asks for, now reported. Two departures of the frozen code from the plan were found and are kept as run: the mean shift for S1 was pooled without the plan’s adjustment for averaging entries in a cluster (with it, the shift is 0.587 SD instead of 0.591 and S1’s spread shrinks by 11.2% instead of 11.3%), and sample sizes below 4 move the code to the next size column instead of dropping the entry (no size below 4 occurs, so no effect). Exploratory checks added and labelled: clinical controls only; experimental clusters holding change-score or pre-test SDs; treated arms with fewer people measured after treatment. Review files are in the release.
- 1 December 2026, evening: added to Section 6 the arithmetic linking brain measures to traits (explore_th.py, X8) and the question whether complete remission needs the reference average, with a test, in answer to questions raised after the review. Not in the plan. New references: Avinun et al. 2020; Bansal et al. 2018; Dunlop et al. 2023; Marek et al. 2022; Paykel et al. 1995; Wang et al. 2022.
- 18 December 2026, publication-day checks (check/pubday_2026-12-18.md): credits added (Berg et al. 2026, an outside treated sample whose neuroticism spread widened; Olaru et al. 2025 and Krämer et al. 2026 on individual differences in trait change; Fan et al. 2026 on opposite-direction deviations in depression) and a note on the newer NCHS figure. No estimate or reading changed.

## References

Abi-Dargham, A., Moeller, S. J., Ali, F., et al. (2023). Candidate biomarkers in psychiatric disorders: state of the field. *World Psychiatry* 22(2), 236 to 262. https://doi.org/10.1002/wps.21078

Ahn, J., Foland-Ross, L. C., Akiki, T. J., et al., and Williams, L. M. (2025). Developing clinically interpretable neuroimaging biotypes in psychiatry. *Biological Psychiatry* 99(10), 810 to 829 (2026 issue; online 8 September 2025). https://doi.org/10.1016/j.biopsych.2025.08.019

Avinun, R., Israel, S., Knodt, A. R. and Hariri, A. R. (2020). Little evidence for associations between the Big Five personality traits and variability in brain gray or white matter. *NeuroImage* 220, 117092. https://doi.org/10.1016/j.neuroimage.2020.117092

Bansal, R., Hellerstein, D. J. and Peterson, B. S. (2018). Evidence for neuroplastic compensation in the cerebral cortex of persons with depressive illness. *Molecular Psychiatry* 23(2), 375 to 383 (online 2017). https://doi.org/10.1038/mp.2017.34

Becker, B. J. (1988). Synthesizing standardized mean-change measures. *British Journal of Mathematical and Statistical Psychology* 41(2), 257 to 278. https://doi.org/10.1111/j.2044-8317.1988.tb00901.x

Berg, M. C., Richter, M., Gruber, M., Goltermann, J., Claaß, L. V., et al. and Opel, N. (2026). Big Five personality dimensions and their association with depressive symptom severity over the treatment course. *Journal of Affective Disorders* 413, 122173. https://doi.org/10.1016/j.jad.2026.122173

Bethlehem, R. A. I., Seidlitz, J., White, S. R., et al. (2022). Brain charts for the human lifespan. *Nature* 604, 525 to 533. https://doi.org/10.1038/s41586-022-04554-y

Brody, D. J. and Gu, Q. (2020). *Antidepressant Use Among Adults: United States, 2015 to 2018.* NCHS Data Brief No. 377. National Center for Health Statistics. https://www.cdc.gov/nchs/products/databriefs/db377.htm

Chappell, Z. and Jeppsson, S. (2023). Recovery without normalisation: it’s not necessary to be normal, not even in psychiatry. *Clinical Ethics* 18(3), 298 to 305. https://philarchive.org/rec/CHARWN

Comai, S., Manchia, M., Bosia, M., et al. (2025). Moving toward precision and personalized treatment strategies in psychiatry. *International Journal of Neuropsychopharmacology* 28(5). https://doi.org/10.1093/ijnp/pyaf025

DerSimonian, R. and Laird, N. (1986). Meta-analysis in clinical trials. *Controlled Clinical Trials* 7(3), 177 to 188. https://doi.org/10.1016/0197-2456(86)90046-2

Dunlop, B. W., Cha, J., Choi, K. S., Nemeroff, C. B., Craighead, W. E. and Mayberg, H. S. (2023). Functional connectivity of salience and affective networks among remitted depressed patients predicts episode recurrence. *Neuropsychopharmacology* 48(13), 1901 to 1909. https://doi.org/10.1038/s41386-023-01653-w

Elliott, C. (2003). *Better Than Well: American Medicine Meets the American Dream.* New York: W. W. Norton.

Evans, A. (2025). Beyond biological and social normativity: varieties of norm deviation and the justification for intervention. *Synthese* 205, 105. https://doi.org/10.1007/s11229-025-04945-4

Fan, L., An, S., Li, Y., et al. (2026). Two MDD subtypes at opposite poles of a hierarchy-flexibility spectrum: a normative modeling study of brain irreversibility. *Advanced Science*, online 6 December 2026. https://doi.org/10.1002/advs.78984

Groeneveld, K. M., Mennenga, A. M., Heidelberg, R. C., et al. (2019). Z-score neurofeedback and heart rate variability training for adults and children with symptoms of attention-deficit/hyperactivity disorder: a retrospective study. *Applied Psychophysiology and Biofeedback* 44(4), 291 to 308. https://doi.org/10.1007/s10484-019-09439-x

Howes, O. D. and Chapman, G. E. (2024). Understanding variability: the role of meta-analysis of variance. *Psychological Medicine* 54, 3233 to 3236. https://doi.org/10.1017/S0033291724001971

Kramer, P. D. (1993). *Listening to Prozac.* New York: Viking.

Krämer, M. D., Wright, A. J., Haehner, P., Zimmermann, J., Flückiger, C., Hopwood, C. J. and Bleidorn, W. (2026). Self-efficacy predicts differential neuroticism change in a smartphone-based intervention. *Journal of Personality and Social Psychology* 131(6), 1058 to 1078. https://doi.org/10.1037/pspp0000610

Marek, S., Tervo-Clemmens, B., Calabro, F. J., et al. (2022). Reproducible brain-wide association studies require thousands of individuals. *Nature* 603(7902), 654 to 660. https://doi.org/10.1038/s41586-022-04492-9

Marquand, A. F., Rezek, I., Buitelaar, J. and Beckmann, C. F. (2016). Understanding heterogeneity in clinical cohorts using normative models: beyond case-control studies. *Biological Psychiatry* 80(7), 552 to 561. https://doi.org/10.1016/j.biopsych.2015.12.023

McCutcheon, R. A., Pillinger, T., Mizuno, Y., et al. (2021). The efficacy and heterogeneity of antipsychotic response in schizophrenia: a meta-analysis. *Molecular Psychiatry* 26(4), 1310 to 1320 (online 2019). https://doi.org/10.1038/s41380-019-0502-5

Munkholm, K., Winkelbeiner, S. and Homan, P. (2020). Individual response to antidepressants for depression in adults: a meta-analysis and simulation study. *PLoS ONE* 15(8), e0237950. https://doi.org/10.1371/journal.pone.0237950

Nakagawa, S., Poulin, R., Mengersen, K., Reinhold, K., Engqvist, L., Lagisz, M. and Senior, A. M. (2015). Meta-analysis of variation: ecological and evolutionary applications and beyond. *Methods in Ecology and Evolution* 6(2), 143 to 152. https://doi.org/10.1111/2041-210X.12309

National Center for Health Statistics (2025). Characteristics of adults age 18 and older who took prescription medication for depression: United States, 2023. NCHS Data Brief 528, 16 April 2025. https://www.cdc.gov/nchs/products/databriefs/db528.htm

Olaru, G., Stieger, M., Flückiger, C., Roberts, B. W. and Allemand, M. (2025). Exploring individual differences in volitional personality state and trait change: the role of motivation and engagement during a 12-week intervention. *European Journal of Personality* 40(3), 675 to 693. https://doi.org/10.1177/08902070251374365

Paykel, E. S., Ramana, R., Cooper, Z., Hayhurst, H., Kerr, J. and Barocka, A. (1995). Residual symptoms after partial remission: an important outcome in depression. *Psychological Medicine* 25(6), 1171 to 1180. https://doi.org/10.1017/s0033291700033146

Potvin, J. (2026a). [*Labeling Claims by Kind of Support: A Claim Table for Philosophical Writing.*](/research/labeling-claims-by-kind-of-support/) Method note, version 1.0, November 2026. https://doi.org/10.5281/zenodo.24606204

Potvin, J. (2026b). [*Universal Inquiry: A Substrate-Neutral Architecture for Finite Inquiry.*](/research/universal-inquiry/) Framework and test plan, version 0.5, November 2026. https://doi.org/10.5281/zenodo.24686666

Potvin, J. (2026c). [*Does Brain Stimulation Change Utilitarian Moral Judgment? A Preregistered Synthesis That Found Too Few Open Studies.*](/research/brain-stimulation-moral-judgment/) Version 1.0, December 2026. https://doi.org/10.5281/zenodo.25365649

Roberts, B. W., Luo, J., Briley, D. A., Chow, P. I., Su, R. and Hill, P. L. (2017). A systematic review of personality trait change through intervention. *Psychological Bulletin* 143(2), 117 to 141. https://doi.org/10.1037/bul0000088 (supplementary Table S2: https://supp.apa.org/psycarticles/supplemental/bul0000088/bul0000088_supp.html)

Rutherford, S., Fraza, C., Dinga, R., et al. (2022). Charting brain growth and aging at high spatial precision. *eLife* 11, e72904. https://doi.org/10.7554/eLife.72904

Segal, A., Parkes, L., Aquino, K., et al. (2023). Regional, circuit and network heterogeneity of brain abnormalities in psychiatric disorders. *Nature Neuroscience* 26(9), 1613 to 1629. https://doi.org/10.1038/s41593-023-01404-6

Senior, A. M., Viechtbauer, W. and Nakagawa, S. (2020). Revisiting and expanding the meta-analysis of variation: the log coefficient of variation ratio. *Research Synthesis Methods* 11(4), 553 to 567. https://doi.org/10.1002/jrsm.1423

Tang, T. Z., DeRubeis, R. J., Hollon, S. D., Amsterdam, J., Shelton, R. and Schalet, B. (2009). Personality change during depression treatment: a placebo-controlled trial. *Archives of General Psychiatry* 66(12), 1322 to 1330. https://doi.org/10.1001/archgenpsychiatry.2009.166

Thatcher, R. W. and Lubar, J. F., eds. (2015). *Z Score Neurofeedback: Clinical Applications.* San Diego: Academic Press (first published online September 2014). https://shop.elsevier.com/books/z-score-neurofeedback/thatcher/978-0-12-801291-8

Thatcher, R. W., Biver, C. J. and North, D. M. (2006, with later updates). *Real-Time Z Scores: Technical and Conceptual Foundations.* Applied Neuroscience, Inc. https://www.appliedneuroscience.com/PDFs/Z_score_Technical_Details.pdf

Wang, Z., Zou, Z., Xiao, J., et al. (2022). Task-related neural activation abnormalities in patients with remitted major depressive disorder: a coordinate-based meta-analysis. *Neuroscience and Biobehavioral Reviews* 143, 104929. https://doi.org/10.1016/j.neubiorev.2022.104929

Winkelbeiner, S., Leucht, S., Kane, J. M. and Homan, P. (2019). Evaluation of differences in individual treatment response in schizophrenia spectrum disorders: a meta-analysis. *JAMA Psychiatry* 76(10), 1063 to 1073. https://doi.org/10.1001/jamapsychiatry.2019.1530

Wolfers, T., Doan, N. T., Kaufmann, T., et al. (2018). Mapping the heterogeneous phenotype of schizophrenia and bipolar disorder using normative models. *JAMA Psychiatry* 75(11), 1146 to 1155. https://doi.org/10.1001/jamapsychiatry.2018.2467
