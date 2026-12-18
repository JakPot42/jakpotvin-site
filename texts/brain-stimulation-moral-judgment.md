---
title: Does Brain Stimulation Change Utilitarian Moral Judgment? A Preregistered Synthesis That Found Too Few Open Studies
short: Brain Stimulation and Utilitarian Judgment
kind: Version 1.0, December 2026
date: December 2026
published: 2026-12-17
place: research
also: s-psychology
summary: The open published record cannot test the dual-process prediction with stimulation; an independent rebuild reached the same readings.
pdf: brain-stimulation-moral-judgment.pdf
doi: 10.5281/zenodo.25365649
orcid: https://orcid.org/0009-0000-1700-0435
---

## Abstract

The dual-process account of moral judgment predicts that disrupting the dorsolateral prefrontal cortex (DLPFC) lowers, and enhancing it raises, utilitarian answers to sacrificial dilemmas. Single brain-stimulation studies disagree on the direction. This preregistered synthesis set out to pool sham-controlled experiments, with an analysis plan, code, tests and extraction rules frozen by SHA-256 before any study was screened. The planned searches (PubMed, OpenAlex and citation chasing) gave 534 unique records; 19 were kept for full text, 13 of them could be read openly, and two extractors, working separately, with a third reading for disagreements, found 7 eligible comparisons in 4 studies. Only 2 comparisons tested inhibitory stimulation of the DLPFC and 1 tested excitatory stimulation, below the plan’s minimum of 3, so neither hypothesis could be read; the descriptive cells by target and protocol were also below 3. The single excitatory comparison went against the prediction (g = minus 0.55 after left-DLPFC anodal tDCS). Whether the two inhibitory comparisons agree depends on a choice the plan did not make: with the acceptability judgment from Tassy et al. (2012) both point against the prediction (plus 0.95 and plus 0.11); with its “would you do it” choice task they point in opposite directions (minus 0.79 and plus 0.11). Four further stimulation studies were excluded, mainly for statistics that were missing or usable only within subgroups, but even with full statistics they would not bring either hypothesis to three comparisons. The open published record cannot test the dual-process prediction with stimulation; an independent rebuild reached the same readings.

**Keywords:** transcranial magnetic stimulation; transcranial direct current stimulation; moral judgment; sacrificial dilemmas; utilitarian; dual-process theory; dorsolateral prefrontal cortex; meta-analysis; preregistration

**Suggested citation:** Potvin, J. (2026). *Does Brain Stimulation Change Utilitarian Moral Judgment? A Preregistered Synthesis That Found Too Few Open Studies.* Version 1.0, December 2026. https://doi.org/10.5281/zenodo.25365649

**Method.** I check each claim only against logic, mathematics, measured evidence or the published record, and I label it by the kind of support it has: Evidence, Logic, Distinction, Conditional or Open. The questions, eligibility rules, searches, extraction rules, effect-size formulas, smallest difference of interest, reading rules, sensitivity analyses and analysis code were written and frozen by SHA-256 before any study was screened or any number extracted. A second analyst, working from the plan alone, rebuilt every number with separate code, and an adversarial reviewer checked the draft against the sources; I checked its main findings with my own code. Changes made afterwards are listed and dated. The claim table lists the main claims with their labels; the labeling method is described in Potvin (2026a). The paper is part of the Universal Inquiry research program (Potvin 2026b).

**Sources.** The question was posed in the Universal Inquiry program in late 2026. Searches were run on 7 December 2026; prior work is credited where it is used.

*If you switch part of the prefrontal cortex down or up, do people judge moral dilemmas differently?*

## 1. The question

In a sacrificial dilemma, a person decides whether it is acceptable to harm one person to save several. The dual-process account holds that utilitarian answers, especially in personal dilemmas such as pushing one person to save five, depend on cognitive control in the DLPFC, which brain imaging links to difficult personal dilemmas resolved in the utilitarian direction (Greene et al. 2001; Greene et al. 2004). It predicts that inhibiting the DLPFC with non-invasive stimulation lowers utilitarian responding and that exciting it raises it. Single studies have reported both directions (Tassy et al. 2012; Jeurissen et al. 2014; Kuehne et al. 2015; Zheng, Lu and Huang 2018). The plan asked:

1. Pooled across sham-controlled experiments, does inhibitory stimulation of the DLPFC change utilitarian responding, and in which direction (H1)?
2. Does excitatory stimulation of the DLPFC (H2)?
3. Across all targets and protocols, how large and consistent are the effects (H3, descriptive)?

## 2. The fixed plan

The plan, code, tests and extraction instructions were frozen by SHA-256 before any study was screened (prereg.md). Before freezing, the abstracts or snippets of eight papers had been seen, each giving the direction of its main result, together with the pooled estimate of Soutschek and Mattes (2025) for moral judgments after temporo-parietal junction stimulation.

**Eligibility.** Experiments in healthy adults comparing active stimulation with sham (or, flagged, a control site); TMS of any kind or transcranial electrical stimulation over a cortical target; outcome the proportion of utilitarian answers, or ratings of how acceptable or appropriate the utilitarian action is; means with SDs or SEs, or a test statistic convertible to a standardised difference, and group sizes; journal article, preprint or thesis with numbers available in English.

**Search.** PubMed (stimulation terms AND moral, dilemma or utilitarian; all years); OpenAlex title-and-abstract searches for four phrases, each capped by the plan at its first 100 results (one query had 466 hits); and the citations of and references in Darby and Pascual-Leone (2017) and Tassy et al. (2012). Full texts only from open sources.

**Extraction.** Two extractors, working separately, followed frozen instructions; differences were resolved against the source by a third reading. Each comparison was coded by target (DLPFC, ventromedial or orbitofrontal prefrontal cortex, TPJ, other), protocol class (inhibitory: offline TMS at 1 Hz or less, continuous theta burst, online TMS, cathodal tDCS; excitatory: offline TMS at 5 Hz or more, intermittent theta burst, anodal tDCS) and dilemma set (personal first).

**Effect size and reading.** Hedges’ g (active minus sham, positive = more utilitarian); within-participant designs with the plan’s variance formula and r = 0.5 where not reported; comparisons sharing a sham group with its n split. H1 and H2: DerSimonian-Laird random-effects pooling; smallest difference of interest (SESOI) g = 0.2; readings “more” or “less utilitarian, meaningful” or “smaller than the SESOI”, “no meaningful difference” or “inconclusive”. A cell with fewer than 3 comparisons is “too few to read”. For H1, “less utilitarian, meaningful” matches the dual-process prediction; for H2, the mirror.

## 3. Results

**Search and screening.** The searches gave 616 records, 534 after removing duplicates. Title and abstract screening, by one screener, kept 19 for full text. Of these, 13 had an open full text (4 from PubMed Central, 9 from publisher pages, university repositories and a preprint server); 6 could not be read openly: three conference abstracts (Kühne et al. 2013; Riva et al. 2015; Karim et al. 2017), a thesis (Tassy 2012b), a restricted repository copy (Salvo et al. 2021) and a closed journal article (Gan et al. 2022). The first two abstracts and the thesis appear to report the same experiments as included papers, Salvo et al. (2021) stimulated the insula with vignettes that are not sacrificial dilemmas, and Gan et al. (2022) studied the effect of colour on moral judgment, so none of the six is likely to add an independent DLPFC comparison.

**Extraction.** Two extractors coded 4 texts in a first batch and 9 in a second. They agreed on every coded field in the first batch. In the second they agreed on two studies and disagreed on two, which a third reading resolved against the source: one study was excluded because it reported statistics only within subgroups of sex and group size, apart from one whole-sample test covering half of the trials, and in the other the acceptability rating was taken rather than a decision score that the thesis defines in two inconsistent ways (extract/C/batch2_third_reading.md).

**Table 1. Eligible comparisons (Hedges’ g; positive = more utilitarian after active stimulation).**

| Study | Target | Protocol | Design and n | g | Notes |
|---|---|---|---|---|---|
| Kuehne et al. 2015 | left DLPFC | anodal tDCS (excitatory) | within, 27 | minus 0.55 | from paired t on sham-normalised scores; n and direction confirmed by the article’s participant-level table |
| Kuehne et al. 2015 | left DLPFC | cathodal tDCS (inhibitory) | within, 27 | plus 0.11 | as above; direction corrected from that table (first extraction assumed minus) |
| Tassy et al. 2012 | right DLPFC | 1 Hz rTMS (inhibitory) | between, 12 and 12 | plus 0.95 | acceptability judgment; plus-or-minus values unlabelled, read as SEs; choice task gives minus 0.79 |
| Riva et al. 2019 | medial PFC | anodal tDCS (excitatory) | between, 32 and 40 shared | minus 0.02 | willingness rating |
| Riva et al. 2019 | medial PFC | cathodal tDCS (inhibitory) | between, 28 and 40 shared | minus 0.01 | willingness rating |
| Demir 2025 | left anterior temporal lobe | anodal tDCS (excitatory) | between, 30 and 30 shared | plus 0.09 | acceptability rating; thesis in Turkish |
| Demir 2025 | left anterior temporal lobe | cathodal tDCS (inhibitory) | between, 30 and 30 shared | plus 0.19 | as above |

**Table 2. Planned tests.**

| Test | Comparisons | Pooled g (95% interval) | Reading |
|---|---|---|---|
| H1: DLPFC, inhibitory | 2 | plus 0.44 (minus 0.36 to 1.24); tau-squared 0.24 | too few to read |
| H2: DLPFC, excitatory | 1 | minus 0.55 (minus 0.96 to minus 0.15) | too few to read |
| H3: each target by protocol cell | 1 or 2 per cell | not pooled | too few to read |

Pooled numbers are shown for checking only; the plan does not read them. With Tassy’s choice task instead of its acceptability judgment, H1 would be minus 0.26 (minus 1.13 to 0.60), still too few to read. Every planned sensitivity analysis for H1 and H2 (right DLPFC only, sham-controlled only, within-participant r of 0.3 and 0.7, leave one study out, all sacrificial dilemmas combined) also has fewer than 3 comparisons; the dilemma-set analysis cannot differ from the main one, because the frozen instructions record one dilemma set per comparison. The frozen code ran the small-study regression over all 7 comparisons rather than within H1 and H2 as the plan scopes it, giving a slope of 3.52 (minus 1.27 to 8.32); without Tassy et al. (2012) it is 2.12 (minus 4.72 to 8.96). Across different targets and protocols, and with one comparison driving it, this slope does not measure small-study bias in any one effect.

**Studies found but not usable.** Four open stimulation studies of sacrificial dilemmas were excluded: Zheng, Lu and Huang (2018; DLPFC, sham-controlled, bilateral montages that the plan’s protocol classes do not cover, participants aged 17 to 30) gave means for one pair of conditions with no SDs, SEs or single-comparison test; Jeurissen et al. (2014; DLPFC against TPJ stimulation, no sham) reported results in figures only, without per-site group sizes; Fumagalli et al. (2010; ventromedial prefrontal cortex against an occipital control site) gave percentages without SDs or SEs and without group sizes, with Wald chi-square tests from a combined model; and Gan (2026; medial prefrontal cortex, sham-controlled; outcome a rating of how likely the participant would be to sacrifice one person) gave means and SEs only within cells of sex and group size, plus one whole-sample test for half of the trials.

## 4. What the results show

**The open published record cannot test the prediction.** After the planned searches of the open literature with frozen rules, the DLPFC hypotheses rest on three comparisons from two studies, below the plan’s threshold for any reading, and the excluded and unread studies would not bring them to three. The single excitatory comparison went the opposite way to the prediction. Whether the two inhibitory comparisons agree depends on which of Tassy’s two outcomes is used: with its acceptability judgment both point against the prediction; with its choice task Tassy points with the prediction and Kuehne against it. With so few comparisons, no conclusion about the dual-process prediction follows in either direction.

**Reporting limits the evidence.** Three of the four excluded studies were lost mainly because results were reported without SDs or SEs, without group sizes, or only within subgroups. In the included studies, one key result rests on plus-or-minus values never labelled as SDs or SEs, which match standard errors computed over 180 trials rather than over the 12 participants per group (Tassy et al. 2012), so its g may be inflated; one rests on paired tests run on scores rescaled to each participant’s sham session (Kuehne et al. 2015), where the direction of the cathodal test is not stated in the text; the article’s supplementary table of participant-level data, retrieved after review, confirms the group sizes and shows that the cathodal effect went the other way from the direction first assumed; and one on a thesis that defines its decision score in two inconsistent ways (Demir 2025).

**Outcome measures differ.** Riva et al. (2019) rated willingness to carry out the sacrificial action rather than its acceptability, and Tassy et al. (2012) found its acceptability and choice tasks pointing in opposite directions. Pooling such outcomes needs a decision the plan did not make.

## 5. Robustness and the data check

**Second analyst.** A second analyst, given the plan, the extraction instructions and the reconciled extraction but not the code or any result, rebuilt every number. All seven g values agreed to within 0.003, H1 agreed to within 0.01 (0.44 in both after the Kuehne correction, which was applied to both codes), and every reading of H1, H2 and H3 agreed (check/comparison_second.md). The small differences come from two conventions the plan leaves open: whether Hedges’ correction is applied to the variance, and whether a shared sham group’s split n is also used when pooling SDs. The comparison did not cover the small-study regression, whose scope the second analyst read as H1 and H2 only.

**Adversarial review.** The reviewer reproduced the frozen results exactly, confirmed every extracted value against its source and every exclusion against the rules, and found no missed eligible study with an open full text in further searches of PubMed, a trial registry and the web. Its main corrections, which I checked with my own code, concerned the small-study regression, the dependence of H1’s direction on Tassy’s outcome, and the claim, now removed, that full statistics from excluded studies could bring a hypothesis to three comparisons (review/review_brainstim.md).

## 6. Fixes tested elsewhere

The problem this synthesis met is reporting: results that cannot be pooled because the statistics are not given, and a literature of small single studies that disagree. Two measures aimed at those problems have been evaluated.

- **Mandatory open data.** After the journal Cognition made open data mandatory in March 2015, the share of articles with a data availability statement rose from 25% to 78%, and among articles with such a statement the share whose data appeared reusable rose from 22% to 62% (Hardwicke et al. 2018). Open data would have settled the unlabelled and inferred values in the included studies and made the excluded studies’ statistics usable.
- **Registered reports.** In psychology, 44% of first hypotheses in registered reports were supported, against 96% in a random sample of standard articles (Scheel, Schijen and Lakens 2021), consistent with less selective reporting when publication is decided before results are known.

The release of this paper includes the frozen extraction instructions and the reconciled extraction file, which a future synthesis can extend as new studies appear.

## 7. What’s new here

Darby and Pascual-Leone (2017) reviewed stimulation and moral behaviour narratively, Soutschek and Mattes (2025) pooled stimulation of the temporo-parietal junction across social behaviours, including moral judgments, and Christian and Soutschek (2022) pooled TMS of the right DLPFC in norm-guided social decisions such as fairness choices, not sacrificial dilemmas. What this paper adds is the combination: a direction test of the dual-process prediction for the DLPFC in sacrificial dilemmas, under rules frozen before screening, with double extraction, a third reading, an independent rebuild and an adversarial review, and an explicit account of which studies could not be used and why.

## Related work, and what stays open

Greene et al. (2001, 2004) proposed the dual-process account from brain imaging during moral dilemmas. Darby and Pascual-Leone (2017) concluded from their review that stimulation alters specific processes rather than morality as such. Soutschek and Mattes (2025) found small-to-moderate effects of temporo-parietal junction stimulation on distinguishing one’s own from others’ mental states and on norm-guided social decisions; judgments of intent were outside this paper’s question. Christian and Soutschek (2022) found in a meta-analysis of TMS studies a causal role of the right DLPFC in norm-guided social decisions, and Camara et al. (2026) reviewed attempts to modulate psychopathic traits with non-invasive stimulation; neither pools sacrificial dilemmas. Within this program, Potvin (2026c) tests whether psychiatric treatment makes treated people’s personalities more alike, another question about changing character through biological intervention. What stays open is the direction, if any, of DLPFC stimulation effects on utilitarian judgment.

## 8. What would change this

- **New experiments.** The excluded and unread studies cannot bring H1 or H2 to three comparisons, so a reading needs new work: a preregistered multi-site experiment of DLPFC inhibition and excitation against sham, with personal dilemmas, both acceptability and choice measures, and open data, would test the prediction directly.
- **Participant-level data** from the included studies would replace the remaining inferred values in Table 1 (Tassy et al.’s unlabelled spread).

## How each claim stands

| # | Claim | Label |
|---|---|---|
| 1 | The open published record holds 2 eligible sham-controlled comparisons of inhibitory and 1 of excitatory DLPFC stimulation on sacrificial-dilemma judgments, too few for the planned tests. | Evidence |
| 2 | The one excitatory comparison goes against the dual-process prediction. | Evidence |
| 3 | If Tassy et al.’s acceptability judgment is used, both inhibitory comparisons point against the dual-process prediction; if its choice task is used, they point in opposite directions. | Conditional |
| 4 | Even with full statistics, the excluded and unread studies would not bring H1 or H2 to three comparisons. | Evidence |
| 5 | With three comparisons, no conclusion about the dual-process prediction follows in either direction. | Logic |
| 6 | Acceptability ratings and willingness or choice measures are different outcomes and can diverge. | Distinction |
| 7 | Whether DLPFC stimulation changes utilitarian judgment, and in which direction. | Open |

## Conclusion

The dual-process account makes a clear prediction about brain stimulation and utilitarian judgment, and the openly published experiments cannot test it: there are three usable DLPFC comparisons, two of them pointing against the prediction and a third pointing either way depending on which of its outcomes is used, and the studies that were excluded or could not be read would not fill the gap. The finding is about the evidence, not about the brain.

## Changes after the plan, with dates

All dated 7 December 2026; each is a later decision, not in the plan.

- Kuehne et al. (2015): group size 27 first taken from the paired tests’ degrees of freedom (t(26)) and the cathodal test’s direction assumed to follow the anodal test’s sign convention (extract/batch1_reconciliation.md). After review, the article’s supplementary table (S1 Table, participant-level data, which the plan’s open-data rule allows) was retrieved: it confirms n 27 and the anodal direction, and shows the cathodal mean at 103.08% of sham (t 0.584), so the cathodal sign was corrected to positive (extract/final_extraction_v2.csv; results/results_main_v2.json). The first results are kept as results/results_main.json.
- Tassy et al. (2012): plus-or-minus values read as SEs; the acceptability judgment taken over the choice task as the outcome (both extractors; the choice-task result is reported beside it).
- Demir (2025): the acceptability rating taken over the decision score (third reading); the thesis included although its tables are in Turkish, reading “numbers available in English” as numbers that can be read.
- Gan (2026): excluded under the reading of the extraction rule that statistics must cover the whole comparison (third reading).
- Riva et al. (2019): included with a willingness rating, although the plan names acceptability or appropriateness ratings.
- The frozen code ran the small-study regression over all comparisons rather than within H1 and H2; its result is reported as computed, with the scope noted.
- The OpenAlex and NCBI programming interfaces were blocked in the working environment, so OpenAlex listings were read through a web-page reader; long titles were shortened in the logs (search/search_log.md).
- 18 December 2026, publication-day checks (check/pubday_2026-12-18.md): credits added (Christian and Soutschek 2022; Camara et al. 2026). No new eligible study, no newly open study and no correction found; no estimate or reading changed.

## References

Camara, C. F., Sergiou, C. S., Molero Chamizo, A., Sel, A., Rivera Urbina, N. G., Nitsche, M. A. and Hanel, P. H. P. (2026). On the possibility to modulate psychopathic traits via non-invasive brain stimulation: a systematic review and meta-analysis. *Progress in Neuro-Psychopharmacology and Biological Psychiatry* 144, 111582. https://doi.org/10.1016/j.pnpbp.2025.111582

Christian, P. and Soutschek, A. (2022). Causal role of right dorsolateral prefrontal cortex for norm-guided social decision making: a meta-analysis of TMS studies. *Neuropsychologia* 176, 108393. https://doi.org/10.1016/j.neuropsychologia.2022.108393

Darby, R. R. and Pascual-Leone, A. (2017). Moral enhancement using non-invasive brain stimulation. *Frontiers in Human Neuroscience* 11, 77. https://doi.org/10.3389/fnhum.2017.00077

Demir, İ. (2025). *Ahlaki karar verme sürecinde sol anterior temporal lobun rolü: bir tDCS çalışması* [The role of the left anterior temporal lobe in moral decision making: a tDCS study]. Master’s thesis, İstanbul Medipol University.

Fumagalli, M. et al. (2010). Brain switches utilitarian behavior: does gender make the difference? *PLoS ONE* 5(1), e8865. https://doi.org/10.1371/journal.pone.0008865

Gan, T. (2026). Interactive effects of emotional involvement and expected value on moral decision-making. SSRN preprint. https://doi.org/10.2139/ssrn.6952644

Gan, T. et al. (2022). Causal evidence of the roles of the prefrontal and occipital cortices in modulating the impact of color on moral judgment. *Neuropsychologia*. https://doi.org/10.1016/j.neuropsychologia.2022.108267

Greene, J. D., Sommerville, R. B., Nystrom, L. E., Darley, J. M. and Cohen, J. D. (2001). An fMRI investigation of emotional engagement in moral judgment. *Science* 293, 2105-2108. https://doi.org/10.1126/science.1062872

Greene, J. D., Nystrom, L. E., Engell, A. D., Darley, J. M. and Cohen, J. D. (2004). The neural bases of cognitive conflict and control in moral judgment. *Neuron* 44(2), 389-400. https://doi.org/10.1016/j.neuron.2004.09.027

Hardwicke, T. E. et al. (2018). Data availability, reusability, and analytic reproducibility: evaluating the impact of a mandatory open data policy at the journal Cognition. *Royal Society Open Science* 5(8), 180448. https://doi.org/10.1098/rsos.180448

Jeurissen, D., Sack, A. T., Roebroeck, A., Russ, B. E. and Pascual-Leone, A. (2014). TMS affects moral judgment, showing the role of DLPFC and TPJ in cognitive and emotional processing. *Frontiers in Neuroscience* 8, 18. https://doi.org/10.3389/fnins.2014.00018

Karim, A. A. et al. (2017). Neurobiology of deception and moral cognition. Conference abstract P111, *Clinical Neurophysiology*. https://doi.org/10.1016/j.clinph.2016.10.234

Kuehne, M., Heimrath, K., Heinze, H.-J. and Zaehle, T. (2015). Transcranial direct current stimulation of the left dorsolateral prefrontal cortex shifts preference of moral judgments. *PLoS ONE* 10(5), e0127061. https://doi.org/10.1371/journal.pone.0127061

Kühne, M. et al. (2013). Influence of anodal stimulation of the left dorsolateral prefrontal cortex on evaluation of moral dilemmas. Conference abstract OP 3, *Clinical Neurophysiology*. https://doi.org/10.1016/j.clinph.2013.04.070

Potvin, J. (2026a). [*Labeling Claims by Kind of Support: A Claim Table for Philosophical Writing.*](/research/labeling-claims-by-kind-of-support/) Method note, version 1.0, November 2026. https://doi.org/10.5281/zenodo.24606204

Potvin, J. (2026b). [*Universal Inquiry: A Substrate-Neutral Architecture for Finite Inquiry.*](/research/universal-inquiry/) Framework and test plan, version 0.5, November 2026. https://doi.org/10.5281/zenodo.24686666

Potvin, J. (2026c). [*Therapeutic Homogenization? Whether Treatment Makes Personalities More Alike, and What Treating Toward a Normal Slate Would Do.*](/research/therapeutic-homogenization/) Version 1.0, December 2026. https://doi.org/10.5281/zenodo.25365643

Riva, P. et al. (2015). Modulatory effects of transcranial direct stimulation on utilitarian responses to moral dilemmas. Conference abstract.

Riva, P. et al. (2019). Selective changes in moral judgment by noninvasive brain stimulation of the medial prefrontal cortex. *Cognitive, Affective, & Behavioral Neuroscience*. https://doi.org/10.3758/s13415-018-00664-1

Salvo, G. et al. (2021). Filthiness of immorality: manipulating disgust and moral rigidity through noninvasive brain stimulation. *Clinical Psychological Science*. https://doi.org/10.1177/21677026211009508

Scheel, A. M., Schijen, M. R. M. J. and Lakens, D. (2021). An excess of positive results: comparing the standard psychology literature with registered reports. *Advances in Methods and Practices in Psychological Science* 4(2). https://doi.org/10.1177/25152459211007467

Soutschek, A. and Mattes, R. S. (2025). Causal role of temporo-parietal junction for social behavior: a meta-analysis. *Brain Stimulation* 18(6), 2028-2039. https://doi.org/10.1016/j.brs.2025.10.024

Tassy, S. et al. (2012). Disrupting the right prefrontal cortex alters moral judgement. *Social Cognitive and Affective Neuroscience* 7(3), 282-288. https://doi.org/10.1093/scan/nsr008

Tassy, S. (2012b). *Rôle du cortex préfrontal dans l’évaluation morale.* Doctoral thesis. https://doi.org/10.70675/d8d7496fzbb89z4787z8d0ez00cadda8f6da

Zheng, H., Lu, X. and Huang, D. (2018). tDCS over DLPFC leads to less utilitarian response in moral-personal judgment. *Frontiers in Neuroscience* 12, 193. https://doi.org/10.3389/fnins.2018.00193
