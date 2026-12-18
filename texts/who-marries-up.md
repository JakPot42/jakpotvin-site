---
title: Who Marries Up? Education and Occupational Status in US Marriages, 1972 to 2024
short: Who Marries Up?
kind: Version 1.0, December 2026
date: December 2026
published: 2026-12-17
place: research
also: s-sociology
summary: On these data, US wives in 2014 to 2024 more often had the higher degree than their husbands; whether they also ranked higher within their own sex depends on whose report is used, and no recent gap in occupational status is established.
pdf: who-marries-up.pdf
doi: 10.5281/zenodo.25365645
orcid: https://orcid.org/0009-0000-1700-0435
---

## Abstract

“Hypergamy” is the claim that women tend to marry men of higher status than themselves. This paper tests it in US marriages recorded by the General Social Survey from 1972 to 2024, by education and by occupational prestige, with an analysis plan, code and tests frozen by SHA-256 before any education, spouse or prestige value was tabulated. Status is measured absolutely (who has the higher degree) and relative to one’s own sex (each spouse’s rank among all men or all women aged 25 to 64 in the same period). In 2014 to 2024 the share of couples in which the husband had the higher degree, minus the share in which the wife did, was minus 7.5 percentage points (95% interval minus 10.0 to minus 5.2), against plus 5.7 in 1972 to 1983; husbands still had the higher degree more often in 1994 to 2003 (plus 2.4). Ranked within their own sex, wives in 2014 to 2024 also more often stood higher in the planned estimate (minus 7.3, minus 9.9 to minus 4.9). An exploratory check made after review shows that this depends on which spouse answered the survey: in couples reported by the husband the gap was minus 0.5 (minus 4.1 to 3.1), in couples reported by the wife minus 13.9 (minus 17.3 to minus 10.6), and the difference between the two grew from 3.1 points in 1972 to 1983 to 13.4. On their own reports, married men and married women were about equally selected on schooling. The absolute gap favoured wives whichever spouse answered (minus 4.7 and minus 10.3). By occupational prestige the 2014 to 2024 gap was inconclusive (minus 2.1, minus 5.5 to 1.7); in 2004 to 2013 husbands had ranked higher by 6.6 points (2.9 to 10.3). The planned comparison with random pairing cannot show a direction of pairing, because sorting by similarity alone moves it. Whether relative educational hypergamy changed since the 1970s is inconclusive, because large groups of spouses with equal schooling sit near the threshold used to call one rank higher. On these data, US wives in 2014 to 2024 more often had the higher degree than their husbands; whether they also ranked higher within their own sex depends on whose report is used, and no recent gap in occupational status is established. The data describe who married whom, not what anyone wanted.

**Keywords:** hypergamy; hypogamy; assortative mating; marriage; education; occupational prestige; gender; General Social Survey; proxy reports; preregistration

**Suggested citation:** Potvin, J. (2026). *Who Marries Up? Education and Occupational Status in US Marriages, 1972 to 2024.* Version 1.0, December 2026. https://doi.org/10.5281/zenodo.25365645

**Method.** I check each claim only against logic, mathematics, measured evidence or the published record, and I label it by the kind of support it has: Evidence, Logic, Distinction, Conditional or Open. The questions, measures, smallest differences of interest, reading rules, sensitivity analyses and analysis code were written and frozen by SHA-256 before any value of the tested variables was tabulated. A second analyst, working from the plan alone, rebuilt every estimate with separate code, and an adversarial reviewer checked the draft against the data. Changes made afterwards are listed and dated, and analyses added afterwards are labelled exploratory. The claim table lists the main claims with their labels; the labeling method is described in Potvin (2026a). The paper is part of the Universal Inquiry research program (Potvin 2026b).

**Sources.** The question was posed in the Universal Inquiry program in late 2026 as a test of popular claims about hypergamy against data. Data come from the US General Social Survey; prior work is credited where it is used. Searches were run on 6 and 7 December 2026.

*Do women marry men above themselves, and if so, is it about who marries or who marries whom?*

## 1. The question and its parts

The word hypergamy is used in two ways. In demography it usually means that the husband has more of something, most often education, than his wife (absolute hypergamy). In economics and in popular writing it can also mean that the husband ranks higher among men than his wife ranks among women (relative hypergamy; Almås et al. 2023; Alexander 2023). Demographers have also used “relative hypergamy” in a third sense, for hypergamy net of changes in each sex’s educational distribution (Bouchet-Valat 2015). The two can point in opposite directions: when women as a group have more education than men, a wife can have the same schooling as her husband and still rank higher among women than he does among men.

This paper asks three things of US marriages from 1972 to 2024:

1. Do husbands more often than wives hold the higher degree?
2. Ranked within their own sex, by years of schooling and by occupational prestige, do husbands more often stand higher?
3. How much of any relative gap comes from who is married at all, and how much from who marries whom?

The third part matters because a relative gap can arise without any tendency to pair with someone above oneself. If men with more schooling are more likely to be married than men with less, and women’s chances of marriage depend less on schooling, then husbands will on average outrank their wives even if married people paired at random. The plan measures this with a random-pairing value: the gap that the same husbands and wives would show if they had been paired at random. Section 4 shows that this split answers less than the plan expected.

## 2. Data and the fixed plan

The plan, code and tests were frozen by SHA-256 at 2026-12-07T02:37:33Z (prereg.md), before any education, spouse or prestige value was tabulated. The data are the General Social Survey (GSS) 1972-2024 cumulative file, Release 3a (Davern et al. 2026), downloaded on 3 December 2026 for an earlier paper in this program, which used other variables. Before freezing only the variable names and labels were read.

**Sample.** Married respondents aged 25 to 64 who reported both their own and their spouse’s value of a measure. The GSS records the spouse’s sex directly only in its household roster (1975 to 2022) and in one 2008 question, and the plan did not use them; respondents who reported a gay or lesbian orientation (asked from 2008) were left out and the other spouses were taken to be of the other sex, so a small number of same-sex couples may remain. For a man, the husband’s value is his own and the wife’s is the one he reported for his spouse; for a woman the reverse. So in every couple one spouse’s values are self-reports and the other’s are reports by the partner, a limit the plan stated in advance. Surveys are grouped into five periods: 1972-1983, 1984-1993, 1994-2003, 2004-2013 and 2014-2024. All estimates use the GSS person post-stratification weight (wtssps), which adjusts the respondents, not the spouses they describe.

**Measures.**

- Absolute education: highest degree (less than high school, high school, junior college, bachelor’s, graduate) of each spouse.
- Relative education: years of schooling, turned into each spouse’s rank among all respondents of the same sex aged 25 to 64 in the same period, married or not (a weighted mid-rank: the share below plus half the share equal).
- Relative occupational prestige: the 2010 prestige score of each spouse’s occupation, ranked the same way.

**Hypergamy minus hypogamy (D).** For each period and measure, the share of couples in which the husband is higher minus the share in which the wife is higher, among all couples, including equal ones. For relative measures, “higher” means a rank more than 5 percentile points above the spouse’s. The two shares are also reported separately (Table 3). The same measure has been called net hypergamy (Rose 2005).

**Who marries, and who marries whom.** The random-pairing value (E) is D computed over every husband-wife pair that could be formed from the period’s husbands and wives, weighting each pair by the product of the couples’ weights. D minus E is the departure from random pairing. It includes sorting by similarity (homogamy), which has no direction (section 4).

**Tests and reading rule.** The hypotheses concern 2014-2024: H1 absolute education, H2 relative education, H3 relative prestige, H4 D minus E for H2 and H3, and H5 the change from 1972-1983. The smallest difference of interest (SESOI) is 3 percentage points of couples. Intervals are 95% percentile intervals from 2,000 bootstrap resamples of respondents within period, with ranks recomputed in each resample. A result reads “husband higher meaningfully more often” if its interval is above zero and its estimate is at least 0.03; “wife higher meaningfully more often” in the mirror case; “smaller than the SESOI” when the interval excludes zero but the estimate is below 0.03 in size; “no meaningful difference” if the interval lies within plus or minus 0.03; and “inconclusive” otherwise.

## 3. Results

**Table 1. Tests (married couples with a respondent aged 25 to 64; 2014-2024 unless stated).**

| Test | Estimate (95% interval), points | Couples | Reading |
|---|---|---|---|
| H1: absolute education, D | minus 7.5 (minus 10.0 to minus 5.2) | 5,645 | wife higher meaningfully more often |
| H2: relative education, D | minus 7.3 (minus 9.9 to minus 4.9) | 5,616 | wife higher meaningfully more often |
| H3: relative prestige, D | minus 2.1 (minus 5.5 to 1.7) | 5,186 | inconclusive |
| H4: relative education, D minus E | minus 1.5 (minus 2.9 to minus 0.1) | 5,616 | wife higher more often, smaller than the SESOI |
| H4: relative prestige, D minus E | plus 0.6 (minus 1.3 to 2.2) | 5,186 | no meaningful difference |
| H5: absolute education, change from 1972-1983 | minus 13.2 (minus 16.1 to minus 10.5) | | fell meaningfully |
| H5: relative education, change | plus 14.1 (minus 8.9 to 17.3) | | inconclusive |
| H5: relative prestige, change | minus 2.8 (minus 8.0 to 2.3) | | inconclusive |

**Table 2. Hypergamy minus hypogamy (D), random-pairing value (E) and D minus E, by period, in percentage points (95% intervals).**

| Period | Measure | D | E | D minus E |
|---|---|---|---|---|
| 1972-1983 | absolute education | 5.7 (4.1 to 7.4) | 2.7 (1.5 to 4.0) | 3.0 (2.4 to 3.6) |
| 1984-1993 | absolute education | 3.3 (1.5 to 5.2) | 1.5 (0.1 to 2.9) | 1.8 (1.2 to 2.5) |
| 1994-2003 | absolute education | 2.4 (0.5 to 4.3) | 1.3 (minus 0.1 to 2.9) | 1.1 (0.3 to 1.9) |
| 2004-2013 | absolute education | minus 0.8 (minus 3.2 to 1.6) | minus 0.5 (minus 2.3 to 1.2) | minus 0.3 (minus 1.3 to 0.8) |
| 2014-2024 | absolute education | minus 7.5 (minus 10.0 to minus 5.2) | minus 5.9 (minus 7.7 to minus 4.2) | minus 1.6 (minus 2.6 to minus 0.6) |
| 1972-1983 | relative education\* | minus 21.5 (minus 23.6 to 0.8) | minus 13.7 (minus 15.0 to 1.4) | minus 7.8 (minus 9.1 to minus 0.7) |
| 1984-1993 | relative education\* | minus 3.5 (minus 5.8 to 4.4) | minus 1.8 (minus 3.0 to 1.5) | minus 1.7 (minus 3.1 to 2.9) |
| 1994-2003 | relative education\* | 4.7 (2.4 to 7.1) | 2.5 (1.0 to 4.1) | 2.1 (0.9 to 3.5) |
| 2004-2013 | relative education\* | 1.7 (minus 1.4 to 4.2) | 0.2 (minus 1.6 to 1.9) | 1.5 (minus 0.3 to 3.0) |
| 2014-2024 | relative education | minus 7.3 (minus 9.9 to minus 4.9) | minus 5.8 (minus 7.7 to minus 4.2) | minus 1.5 (minus 2.9 to minus 0.1) |
| 1972-1983 | relative prestige | 0.7 (minus 2.9 to 4.5) | 0.9 (minus 1.7 to 3.8) | minus 0.2 (minus 1.9 to 1.3) |
| 1984-1993 | relative prestige | 3.6 (minus 0.7 to 6.6) | 3.4 (0.5 to 5.4) | 0.3 (minus 1.8 to 1.9) |
| 1994-2003 | relative prestige | 4.7 (1.6 to 7.5) | 2.6 (0.5 to 5.1) | 2.0 (0.4 to 3.3) |
| 2004-2013 | relative prestige | 6.6 (2.9 to 10.3) | 3.1 (0.3 to 5.7) | 3.5 (1.8 to 5.3) |
| 2014-2024 | relative prestige | minus 2.1 (minus 5.5 to 1.7) | minus 2.7 (minus 5.2 to 0.2) | 0.6 (minus 1.3 to 2.2) |

Positive values mean the husband was higher more often than the wife. Couples per period: 7,898, 5,915, 5,550, 4,519 and 5,645 for absolute education; 7,900, 5,913, 5,507, 4,499 and 5,616 for relative education; 6,218, 5,372, 5,212, 4,727 and 5,186 for prestige. \* These values depend on how tied years of schooling are handled and on ranking within period rather than survey year (section 5).

**Table 3. Shares of all couples, by period, in percent.**

| Period | Husband higher degree | Wife higher degree | Same degree | Equal rank, education | Equal rank, prestige |
|---|---|---|---|---|---|
| 1972-1983 | 23.8 | 18.1 | 58.1 | 15.7 | 15.2 |
| 1984-1993 | 23.5 | 20.2 | 56.3 | 31.1 | 16.5 |
| 1994-2003 | 25.1 | 22.7 | 52.2 | 34.0 | 15.9 |
| 2004-2013 | 23.4 | 24.2 | 52.4 | 36.0 | 15.1 |
| 2014-2024 | 21.5 | 29.1 | 49.4 | 35.2 | 16.4 |

“Equal rank” means ranks within 5 percentile points of each other. The low 1972-1983 figure for education comes from the tie problem described in section 5.

**Mean ranks.** In 2014-2024, wives’ mean rank in years of schooling within the couple sample was 0.540 and husbands’ was 0.510 (prestige: 0.552 and 0.541). These figures mix self-reports with reports by the spouse. On self-reports alone, married women’s mean rank among women was 0.539 and married men’s among men was 0.535 (exploratory, below).

**Which spouse answered (exploratory, added after review).** Any couple could be reported by either spouse, because the GSS interviews one adult per household. If both spouses reported each other’s schooling as they report their own, and couples of both kinds responded alike, D computed from couples reported by husbands and from couples reported by wives should agree within sampling error. Table 4 shows they do not (explore_reporter.py; 500 bootstrap resamples).

**Table 4. D by which spouse answered, in percentage points.**

| Period | Measure | Reported by husband | Reported by wife | Difference (95% interval) |
|---|---|---|---|---|
| 1972-1983 | absolute education | 6.3 | 5.1 | 1.2 (minus 1.9 to 4.4) |
| 1984-1993 | absolute education | 4.2 | 2.5 | 1.6 (minus 2.2 to 5.5) |
| 1994-2003 | absolute education | 2.2 | 2.7 | minus 0.5 (minus 3.8 to 3.7) |
| 2004-2013 | absolute education | 1.7 | minus 3.0 | 4.7 (0.3 to 9.4) |
| 2014-2024 | absolute education | minus 4.7 | minus 10.3 | 5.6 (0.9 to 10.0) |
| 1972-1983 | relative education | minus 19.8 | minus 23.0 | 3.1 (minus 1.5 to 7.8) |
| 1984-1993 | relative education | minus 1.7 | minus 5.3 | 3.6 (minus 1.6 to 8.3) |
| 1994-2003 | relative education | 7.5 | 2.0 | 5.4 (0.8 to 10.1) |
| 2004-2013 | relative education | 6.4 | minus 2.6 | 9.0 (3.8 to 14.2) |
| 2014-2024 | relative education | minus 0.5 | minus 13.9 | 13.4 (8.7 to 18.7) |
| 1972-1983 | relative prestige | 0.5 | 0.8 | minus 0.3 (minus 5.6 to 5.6) |
| 1984-1993 | relative prestige | 4.6 | 2.7 | 1.8 (minus 3.4 to 7.6) |
| 1994-2003 | relative prestige | 3.7 | 5.6 | minus 1.9 (minus 7.7 to 3.5) |
| 2004-2013 | relative prestige | 6.7 | 6.5 | 0.3 (minus 6.0 to 6.6) |
| 2014-2024 | relative prestige | 0.7 | minus 4.8 | 5.6 (minus 0.5 to 12.3) |

Difference = reported by husband minus reported by wife. For 2014-2024 the intervals of the two groups are: absolute education minus 8.0 to minus 1.4 and minus 13.6 to minus 7.0; relative education minus 4.1 to 3.1 and minus 17.3 to minus 10.6; relative prestige minus 3.7 to 5.7 and minus 9.9 to minus 0.1.

## 4. What the results show

**Absolute educational hypergamy reversed, recently.** In 1972-1983, couples in which the husband had the higher degree outnumbered those in which the wife did by 5.7 points; husbands still had the higher degree more often in 1994-2003 (plus 2.4, 0.5 to 4.3); 2004-2013 was inconclusive; and by 2014-2024 the reverse held by 7.5 points. This matches the reversal found for the US and most other countries (Esteve, García-Román and Permanyer 2012; Schwartz and Han 2014; Esteve et al. 2016; Qian 2017). Counted as shares of all couples (Table 3), the husband-higher share changed little (23.8% to 21.5%); the reversal came from a rise in wife-higher couples (18.1% to 29.1%) as equal couples fell (58.1% to 49.4%). Urbina, Frye and Lopus (2024) argued that hypergamy should be judged against all marriages and, applying this to Latin America, found no end to hypergamy and a decline in homogamy in most countries; in these US data the hypergamous share fell slightly. The absolute reversal holds whichever spouse answered (minus 4.7 and minus 10.3 in 2014-2024), though its size depends on it.

**Relative to their own sex: it depends on who answered.** The planned estimate says that in 2014-2024 wives more often ranked higher among women than their husbands ranked among men, by 7.3 points. In couples reported by the husband the gap is minus 0.5 (minus 4.1 to 3.1), which the plan’s rule would read as inconclusive; in couples reported by the wife it is minus 13.9 (minus 17.3 to minus 10.6). The planned result is the average of these two. The source of the difference is visible in the mean ranks: husbands’ schooling as reported by their wives ranks lower (0.486) than husbands’ own reports (0.535), while wives’ schooling as reported by their husbands (0.542) matches wives’ own reports (0.539). Prestige shows the same pattern (husbands 0.525 as reported by wives, 0.558 self-reported). The difference between the two kinds of couple grew from 3.1 points in 1972-1983 to 13.4 in 2014-2024 (Table 4). The data cannot say whether husbands overstate their schooling, wives understate their husbands’, or couples in which the wife answers differ from couples in which the husband answers, for example through who agrees to be interviewed. So the planned H2 result is carried by couples reported by wives and should not be read as established.

**Not who is married.** The draft before review read the random-pairing value (minus 5.8) as showing that married women are more positively selected on schooling than married men. That is not supported. On self-reports alone, married women’s mean rank among women (0.539) and married men’s among men (0.535) are almost the same, and pairing married men’s own ranks at random with married women’s own ranks gives minus 0.6 (minus 4.1 to 3.3). Built from spouse reports alone, the same value is minus 10.9. The planned E of minus 5.8 lies between them because half of the husbands’ values come from wives’ reports.

**D minus E does not show a direction of pairing.** The plan read a negative D minus E as pairing in the wife’s favour and a positive one as pairing in the husband’s favour. That inference does not hold. D minus E is the departure from random pairing, and sorting by similarity, which has no direction, moves it whenever husbands’ and wives’ rank distributions differ. If the 2014-2024 husbands and wives had been paired strictly by rank order, with no preference for either to be higher, D would be minus 23.1 and D minus E minus 17.3. In an exploratory benchmark that keeps the observed similarity of spouses (a symmetric Gaussian copula with the observed correlation of their normal scores, 0.56 for education and 0.31 for prestige) and the observed rank distributions, D would be minus 8.0 for education and minus 3.2 for prestige. Against that benchmark the observed values are 0.6 and 1.1 points toward the husband, both below the SESOI (verify_review.py). The planned H4 readings are reported as computed but describe departure from random pairing, not direction. The H4 education reading also changes in three of the six planned sensitivity analyses, and its interval ends 0.1 point from zero. Log-linear models with asymmetry terms (Schwartz and Mare 2005; Qian 2017) are the standard tool for the directional question.

**Occupational prestige: a husband advantage in 2004-2013, not established for 2014-2024.** Husbands ranked higher in prestige than wives by 4.7 points in 1994-2003 and 6.6 points in 2004-2013. For 2014-2024 the estimate is minus 2.1 (minus 5.5 to 1.7), which the plan reads as inconclusive. Without the 2021, 2022 and 2024 surveys, which were conducted mostly or partly online, the planned sensitivity estimate was plus 0.2 (minus 4.5 to 6.0), but that change comes mainly from ranking against 2014-2018 respondents only. On the same 2014-2024 ranks, couples from 2014-2018 give minus 1.9 and couples from 2021-2024 minus 2.3, and the in-person surveys of 2016 and 2018 give minus 4.0 and minus 5.2 (exploratory). So the fall after 2013 is not only a change in survey mode. Two cautions apply. Couples enter the prestige measure only if both spouses have an occupation score, and the share of married couples left out because the wife had none fell from 17.6% in 1972-1983 to 8.0% in 2014-2024 (husbands: 7.0% to 2.6%), so the periods compare couples selected differently on employment. And the 2014-2024 prestige gap also depends on who answered (0.7 in couples reported by husbands, minus 4.8 by wives).

**What the data cannot say.** The GSS records marriages, not preferences, searches or rejections. A pattern of pairing can come from preferences, from where people meet, or from who is still single at a given age. Each period pools intact marriages formed up to about 40 years earlier, so a change between periods mixes changes in who marries whom with changes in which marriages last. Schwartz and Han (2014) found that marriages in which the wife had more education were more likely to dissolve in older marriage cohorts and that this difference had disappeared in recent ones, which would make hypogamous couples rarer in the early stocks than at marriage. The GSS asked age at first marriage only until 2006 and age at current marriage only in 1994, so the 2014-2024 sample cannot be restricted to recent marriages; restricting to respondents aged 25 to 44 enlarges the 2014-2024 gaps (H1 minus 11.4, H2 minus 13.1). Prestige scores belong to occupations, not to persons, use one set of scores for all years, and miss income and wealth, which the GSS does not record for spouses in most years. Ranks are within the respondent’s period, not the spouse’s birth year. Cohabiting partners are left out, although the GSS has asked about a partner’s education since 2012. The 1972-1974 surveys used block-quota rather than full probability samples.

## 5. Robustness and the data check

**Second analyst.** A second analyst, given the plan and the data file but not the code or any result, wrote separate code. All 45 point estimates (D, E and D minus E for three measures in five periods) and all 15 couple counts agreed with the frozen code to within 3 in 10^15 (check/comparison_second.md). Bootstrap intervals, computed with a different resampling order, agreed to within 0.004 (largest difference 0.0037), and every reading agreed.

**Sensitivity analyses (plan section 6).** The readings of H1 and H2 held in every planned sensitivity analysis except H2 with no threshold (t = 0), where the interval was very wide (estimate minus 11.8, minus 39.9 to 21.2). The H4 readings changed in three of six analyses each:

| Analysis | H1 | H2 | H3 | H4 education | H4 prestige |
|---|---|---|---|---|---|
| Threshold 0 | minus 7.5 | minus 11.8, inconclusive | minus 4.6, inconclusive | minus 6.0, inconclusive | minus 1.8, inconclusive |
| Threshold 0.10 | minus 7.5 | minus 8.0 | minus 1.1, inconclusive | minus 2.0, smaller than SESOI | 1.0, no meaningful difference |
| Unweighted | minus 8.9 | minus 9.4 | minus 1.6, inconclusive | minus 1.9, smaller than SESOI | 0.8, no meaningful difference |
| Respondent aged 25 to 44 | minus 11.4 | minus 13.1 | minus 2.0, inconclusive | minus 3.6, wife higher meaningfully more often | 1.0, inconclusive |
| Education ranked on degree | minus 7.5 | minus 7.5 | minus 2.1, inconclusive | minus 1.6, smaller than SESOI | 0.6, no meaningful difference |
| Without 2021, 2022, 2024 | minus 6.6 | minus 7.1 | plus 0.2, inconclusive | minus 1.0, no meaningful difference | 0.9, inconclusive |

Where no reading is given, H1 and H2 read “wife higher meaningfully more often”. The planned sensitivity results for H5 were:

| Analysis | H5 absolute education | H5 relative education | H5 relative prestige |
|---|---|---|---|
| Threshold 0 | minus 13.2, fell meaningfully | plus 8.5 (minus 21.5 to 40.9), inconclusive | minus 4.3, inconclusive |
| Threshold 0.10 | minus 13.2, fell meaningfully | minus 9.7 (minus 12.6 to minus 4.6), fell meaningfully | minus 3.1, inconclusive |
| Unweighted | minus 14.3, fell meaningfully | plus 13.4, inconclusive | minus 1.0, inconclusive |
| Respondent aged 25 to 44 | minus 19.2, fell meaningfully | plus 8.3, inconclusive | plus 0.5, inconclusive |
| Education ranked on degree | minus 13.2, fell meaningfully | minus 6.1, inconclusive | minus 2.8, inconclusive |
| Without 2021, 2022, 2024 | minus 12.3, fell meaningfully | plus 14.4, inconclusive | minus 0.5, inconclusive |

With the GSS nonresponse-adjusted weight (wtssnrps) in place of wtssps, the 2014-2024 estimates were minus 7.5 (H1), minus 7.9 (H2) and minus 2.5 (H3) (exploratory).

**Tied groups and the change since the 1970s.** The second analyst found that the relative-education estimates for 1972-1983, and so the planned test of change (H5), depend on how ties are handled, and the review showed the problem is wider. Many people report exactly 12 years of school. In 1972-1983 a woman with 12 years ranked 6.1 percentile points above a man with 12 years, just over the plan’s 5-point threshold, so every couple in which both had 12 years (19.4% of couples) counted as “wife higher”. The same happened at 13, 14, 15 and 16 years, where the gap was 6.3 to 11.3 points (another 5.5% of couples). In 1984-1993 the 12-year gap was 1.5 points, so those couples counted as equal, but at 13 to 16 years the gap was 5.5 to 7.2 points, so equal-schooling couples at those levels (8.1% of couples) still counted as “wife higher”. That is why the 1972-1983 value is minus 21.5 and why its interval reaches 0.8: in about one bootstrap resample in nine (11% in the second analyst’s resampling), the 12-year gap fell below the threshold. Ranking within each survey year instead of each period moves the 1972-1983 value to minus 12.2 and the 2014-2024 value to minus 9.7 (exploratory). The planned change test for relative education is therefore inconclusive (plus 14.1, minus 8.9 to 17.3), and the relative-education values for 1972-2013 in Table 2 should be read with this in mind.

In an exploratory analysis not in the plan (explore_hyper.py), each person’s rank was drawn at random within the share interval of their tied group, which removes the jump at the threshold. Estimates were averaged over 200 draws, and the intervals come from 300 bootstrap resamples with 50 draws each. Relative education then gave minus 7.7 points in 1972-1983 (minus 11.4 to minus 3.6) and minus 7.3 in 2014-2024 (minus 11.2 to minus 3.0), a change of 0.4 (minus 5.7 to 5.8), with minus 2.4 (minus 6.7 to 2.0), plus 2.3 (minus 1.4 to 6.3) and plus 4.3 (minus 0.3 to 8.6) in the middle periods. This method spreads the tie effect rather than removing it. Most couples with identical schooling are now drawn as unequal (in 1972-1983, 30.6% of couples had identical years but only 21.9% were drawn as equal), and because women’s 12-year group sits higher in the women’s distribution (0.29 to 0.69) than men’s does in the men’s (0.28 to 0.58), couples with 12 years each were drawn “wife higher” 52.8% of the time and “husband higher” 23.8%. Those couples alone contribute minus 5.6 of the minus 7.7 points for 1972-1983. Prestige, which has fewer ties, was almost unchanged by this method (2014-2024: minus 2.0, minus 5.8 to 1.6).

## 6. What’s new here

Absolute educational hypergamy and its reversal in the US are well documented, and separating husbands’ and wives’ distributions from their pairing is standard in log-linear and random-matching work (Schwartz and Mare 2005; Qian 2017; Eika, Mogstad and Zafar 2019). What this paper adds is the combination:

- the GSS from 1972 to 2024, including the 2021 to 2024 surveys;
- two status dimensions (education and occupational prestige), each both absolute and relative to one’s own sex, with all couples counted;
- a check of every estimate by which spouse answered. Comparing self-reports with spouse reports in the GSS goes back to Smith (1985), who found spouse reports of education about as accurate as self-reports in the early surveys; what is new here is splitting every estimate by which spouse answered, which shows that the relative-education result for 2014-2024 depends on whose report is used and that the reporter difference has grown since the 1970s;
- a plan, code and tests frozen before the data were tabulated, an independent rebuild of every estimate, and an adversarial review whose findings were checked with separate code.

## Related work, and what stays open

Esteve, García-Román and Permanyer (2012) and Esteve et al. (2016) documented the end of educational hypergamy across countries, 120 in the later study; Schwartz and Han (2014) and Qian (2017) did so for the US, and Qian found that husbands’ income advantage persisted. Schwartz and Mare (2005) and Hirschl, Schwartz and Boschetti (2024) followed US educational assortative mating from 1940, and Van Bavel, Schwartz and Esteve (2018) reviewed the consequences for family life. Grow and Van Bavel (2015) showed with an agent-based model that observed changes in educational assortative mating in Europe can follow from changing educational distributions without any change in preferences, and De Hauw, Grow and Van Bavel (2017) examined the reversed gender gap and assortative mating in Europe. Eika, Mogstad and Zafar (2019) measured assortative mating against random matching. Kalmijn (1994) studied US pairing by occupational status. Urbina, Frye and Lopus (2024) argued for judging hypergamy against all marriages and found that it had not ended in Latin America. In Sweden, Chudnovskaya and Kashyap (2020) found that in couples where only the woman was highly educated she tended to have higher class background and occupational prestige but lower income than her partner. Almås et al. (2023), defining hypergamy by rank within each sex’s distribution of parental earnings, found significant hypergamy in Norway; Clark and Cummins (2025), with 33 million English marriages from 1837 to 2021, found none by fathers’ occupational status or surname status. Alexander (2023) gave a popular review separating absolute from relative hypergamy. Rose (2005) measured net hypergamy in US censuses from 1980 to 2000; Leesch and Skopek (2025) separated the roles of educational expansion and the changing gender imbalance in education in five decades of marital sorting in France and the United States; and Chambers, Goldman and Winkelmann (2026) linked the gender gap in education to declining marriage rates. On reporting, Smith (1985) and Hout and Hastings (2016) found spouse-reported education in the GSS accurate or highly reliable, without splitting results by which spouse answered, and Murray-Close and Heggeness (2018), linking survey reports to tax records, found that when the wife earns more, husbands’ reported earnings run higher and wives’ lower than their records. What stays open here is which spouse’s report of schooling is right, income and earnings capacity, which the GSS does not record for spouses in most years, and the direction of pairing once similarity is allowed for.

## 7. What would change this

- **Both spouses’ own reports.** Data in which each spouse reports their own schooling, such as couple surveys or records linked to registers, would show which report in Table 4 is right and whether relative educational hypergamy reversed.
- **Earnings.** US data with both spouses’ earnings or parental earnings ranks (for example the Panel Study of Income Dynamics, or tax-linked data) would test relative hypergamy where Almås et al. (2023) found it.
- **Recent marriages and birth cohorts.** With dates of marriage and spouses’ birth years, pairing at marriage could be separated from survival of marriages, and ranks taken within each spouse’s own cohort.
- **A directional model.** Log-linear models with asymmetry terms, or a benchmark that keeps the observed similarity of spouses, would test direction of pairing directly.
- **Unmarried people.** Data on dating and partnering, not only marriage, would show who seeks marriage and who is chosen.

## How each claim stands

| # | Claim | Label |
|---|---|---|
| 1 | In US married couples in 2014-2024, wives more often than husbands had the higher degree, by 7.5 percentage points (minus 10.0 to minus 5.2), whichever spouse answered. | Evidence |
| 2 | That gap was plus 5.7 in 1972-1983 and still plus 2.4 in 1994-2003, a fall of 13.2 points from 1972-1983 to 2014-2024. | Evidence |
| 3 | Ranked within their own sex, wives in 2014-2024 stood higher by 7.3 points in the planned estimate, but by 0.5 points (minus 4.1 to 3.1) in couples reported by husbands and 13.9 in couples reported by wives. | Evidence |
| 4 | On self-reports, married men and married women in 2014-2024 were about equally selected on schooling (mean ranks 0.535 and 0.539). | Evidence |
| 5 | Relative occupational prestige in 2014-2024: minus 2.1 (minus 5.5 to 1.7), inconclusive; husbands ranked higher by 6.6 points in 2004-2013; the fall after 2013 also appears in the in-person surveys of 2016 and 2018. | Evidence |
| 6 | A relative status gap between spouses can arise from who is married alone, with random pairing. | Logic |
| 7 | When one sex has more of a trait, absolute and relative hypergamy can point in opposite directions. | Logic |
| 8 | Departure from random pairing is moved by sorting on similarity alone, so its sign does not show a direction of pairing. | Logic |
| 9 | Whether relative educational hypergamy changed since 1972-1983 is inconclusive because couples with equal schooling sit near the threshold; breaking ties at random spreads the problem rather than removing it. | Evidence |
| 10 | Who married whom is not the same as who wanted whom. | Distinction |
| 11 | If spouses’ earnings or parental earnings were measured, relative hypergamy by earnings capacity could differ from that by education. | Conditional |
| 12 | Which spouse’s report of schooling is accurate. | Open |

## Conclusion

In US marriages recorded by the General Social Survey, the old pattern of husbands holding the higher degree has reversed, recently: husbands still more often had the higher degree in 1994 to 2003, and in 2014 to 2024 wives did, by about 7.5 points of couples, whichever spouse answered. Ranking each spouse within their own sex gives a planned estimate of the same size in the wives’ favour, but that result rests on couples in which the wife answered; in couples in which the husband answered there is no clear gap, and on self-reports married men and women are equally selected on schooling. The comparison with random pairing cannot show which way pairing leans. By occupational prestige, husbands ranked higher in the 1990s and 2000s, but no gap is established for 2014 to 2024. These are patterns of who married whom, as reported by one spouse; they do not show what anyone wanted.

## Changes after the plan, with dates

- 7 December 2026: the exploratory tie-broken analysis of relative ranks (explore_hyper.py) was added after the second analyst reported that ties at 12 years of school drive the 1972-1983 relative-education value; it is labelled exploratory and does not replace the planned readings.
- 7 December 2026, after the adversarial review (review/review_paper9.md): exploratory analyses by which spouse answered, random pairing from self-reports, and shares of all couples (explore_reporter.py); a benchmark keeping spouses’ similarity, tie gaps at every level of schooling, the contribution of 12-year couples to the tie-broken value, prestige by survey year on common ranks, ranks within survey year, the nonresponse-adjusted weight, prestige missingness and equal-rank shares (verify_review.py). Text corrected: the “who is married” reading of E was removed as unsupported; the directional reading of D minus E was removed; “in recent decades” was narrowed to 2014-2024; the description of Urbina, Frye and Lopus (2024) and the argument drawn from it were corrected; the statement that the GSS does not record the spouse’s sex was corrected; the spouse-report limit from the plan was restored; the tie description, the survey-mode reading of prestige and the agreement of bootstrap intervals were corrected; E intervals, equal-rank shares, relative-education couple counts and the H5 sensitivity results were added; limits on marriage stocks, prestige missingness, cohabitation and early samples were added; related work was added and the novelty claim narrowed; the Hirschl et al. reference was updated to the published version. The frozen plan, code and planned results are unchanged.
- 18 December 2026, publication-day checks (check/pubday_2026-12-18.md): credits added for prior work found (Smith 1985 on GSS spouse reports; Rose 2005 for the net hypergamy measure; Bouchet-Valat 2015 for an earlier demographic sense of relative hypergamy; Leesch and Skopek 2025; Chambers, Goldman and Winkelmann 2026; Hout and Hastings 2016; Murray-Close and Heggeness 2018). No estimate or reading changed; no newer GSS release exists.

## References

Alexander, S. (2023). Hypergamy: much more than you wanted to know. *Astral Codex Ten*, 24 May 2023. https://www.astralcodexten.com/p/hypergamy-much-more-than-you-wanted

Almås, I., Kotsadam, A., Moen, E. R. and Røed, K. (2023). The economics of hypergamy. *Journal of Human Resources* 58(1), 260-281. https://doi.org/10.3368/jhr.58.3.1219-10604R1

Bouchet-Valat, M. (2015). Fewer singles among highly educated women: a gender reversal of hypergamy across cohorts in France. *Population* (English edition) 70(4), 665-688. https://doi.org/10.3917/popu.1504.0705

Chambers, C., Goldman, B. and Winkelmann, J. (2026). Bachelors without bachelor’s: gender gaps in education and declining marriage rates. NBER Working Paper 35179. https://www.nber.org/papers/w35179

Chudnovskaya, M. and Kashyap, R. (2020). Is the end of educational hypergamy the end of status hypergamy? Evidence from Sweden. *European Sociological Review* 36(3), 351-365. https://academic.oup.com/esr/article/36/3/351/5688045

Clark, G. and Cummins, N. (2025). Hypergamy reconsidered: Marriage in England, 1837-2021. *PLOS ONE* 20(2), e0316769. https://doi.org/10.1371/journal.pone.0316769

Davern, M., Bautista, R., Freese, J., Herd, P. and Morgan, S. L. (2026). *General Social Survey 1972-2024* [machine-readable data file], Release 3a. NORC, Chicago. https://gss.norc.org

De Hauw, Y., Grow, A. and Van Bavel, J. (2017). The reversed gender gap in education and assortative mating in Europe. *European Journal of Population* 33(4), 445-474. https://ideas.repec.org/a/spr/eurpop/v33y2017i4d10.1007_s10680-016-9407-z.html

Eika, L., Mogstad, M. and Zafar, B. (2019). Educational assortative mating and household income inequality. *Journal of Political Economy* 127(6), 2795-2835. https://doi.org/10.1086/702018

Esteve, A., García-Román, J. and Permanyer, I. (2012). The gender-gap reversal in education and its effect on union formation: the end of hypergamy? *Population and Development Review* 38(3), 535-546.

Esteve, A., Schwartz, C. R., Van Bavel, J., Permanyer, I., Klesment, M. and García-Román, J. (2016). The end of hypergamy: global trends and implications. *Population and Development Review* 42(4), 615-625. https://pmc.ncbi.nlm.nih.gov/articles/PMC5421994/

Grow, A. and Van Bavel, J. (2015). Assortative mating and the reversal of gender inequality in education in Europe: an agent-based model. *PLOS ONE* 10(6), e0127806. https://doi.org/10.1371/journal.pone.0127806

Hirschl, N., Schwartz, C. R. and Boschetti, E. (2024). Eight decades of educational assortative mating: a research note. *Demography* 61(5), 1293-1307. https://doi.org/10.1215/00703370-11558914

Hout, M. and Hastings, O. P. (2016). Reliability of the core items in the General Social Survey: estimates from the three-wave panels, 2006-2014. *Sociological Science* 3, 971-1002. https://doi.org/10.15195/v3.a43

Kalmijn, M. (1994). Assortative mating by cultural and economic occupational status. *American Journal of Sociology* 100(2), 422-452. https://doi.org/10.1086/230542

Leesch, J. and Skopek, J. (2025). Five decades of marital sorting in France and the United States: the role of educational expansion and the changing gender imbalance in education. *Research in Social Stratification and Mobility* 97, 101044. https://doi.org/10.1016/j.rssm.2025.101044

Murray-Close, M. and Heggeness, M. L. (2018). Manning up and womaning down: how husbands and wives report their earnings when she earns more. US Census Bureau Working Paper SEHSD-WP2018-20. https://www.census.gov/library/working-papers/2018/demo/SEHSD-WP2018-20.html

Potvin, J. (2026a). [*Labeling Claims by Kind of Support: A Claim Table for Philosophical Writing.*](/research/labeling-claims-by-kind-of-support/) Method note, version 1.0, November 2026. https://doi.org/10.5281/zenodo.24606204

Potvin, J. (2026b). [*Universal Inquiry: A Substrate-Neutral Architecture for Finite Inquiry.*](/research/universal-inquiry/) Framework and test plan, version 0.5, November 2026. https://doi.org/10.5281/zenodo.24686666

Qian, Y. (2017). Gender asymmetry in educational and income assortative marriage. *Journal of Marriage and Family* 79(2), 318-336. https://doi.org/10.1111/jomf.12372

Rose, E. (2005). Education and hypergamy, and the “success gap”. Working paper, Department of Economics, University of Washington, October 2005. https://csss.uw.edu/files/working-papers/2005/wp53.pdf

Schwartz, C. R. and Han, H. (2014). The reversal of the gender gap in education and trends in marital dissolution. *American Sociological Review* 79(4), 605-629. https://doi.org/10.1177/0003122414539682

Schwartz, C. R. and Mare, R. D. (2005). Trends in educational assortative marriage from 1940 to 2003. *Demography* 42(4), 621-646. https://doi.org/10.1353/dem.2005.0036

Smith, T. W. (1985). An analysis of the accuracy of spousal reports. GSS Methodological Report 35. Chicago: NORC. https://gss.norc.org/content/dam/gss/get-documentation/pdf/reports/methodological-reports/MR035.pdf

Urbina, D. R., Frye, M. and Lopus, S. (2024). No end to hypergamy when considering the full married population. *Population and Development Review* 50(3), 909-922. https://doi.org/10.1111/padr.12643

Van Bavel, J., Schwartz, C. R. and Esteve, A. (2018). The reversal of the gender gap in education and its consequences for family life. *Annual Review of Sociology* 44, 341-360.
