---
title: The Necessity Crossover: When Need Stops Structuring Most of Waking Life
short: The Necessity Crossover
kind: Version 1.0, November 2026
date: November 2026
published: 2026-11-29
place: research
also: s-economics
summary: The Necessity Crossover is the point at which hours structured by necessity fall below half of waking hours, so that more of the waking day is unstructured by need than structured by it.
pdf: necessity-crossover.pdf
doi: 10.5281/zenodo.24665695
orcid: https://orcid.org/0009-0000-1700-0435
---

## Abstract

Keynes (1930) expected rising productivity to bring people out of the “tunnel of economic necessity”. This paper names the point where that happens for time. The Necessity Crossover is the point at which hours structured by necessity fall below half of waking hours, so that more of the waking day is unstructured by need than structured by it. Using the American Time Use Survey for 2003 to 2025, I compute the necessity share for the US population aged 15 and over under three stated definitions. Counting paid work alone, the share was 22.2 percent of waking hours in 2025, far past the crossover. Counting paid work, household work, shopping, care of household members, education and personal care other than sleep, it was 52.7 percent in 2003 and 51.4 percent in 2025: about 1.4 points above the crossover, with a fitted trend of only 0.03 points a year. Adding eating and care for people outside the household gives 60.5 percent. Whether the crossover has happened therefore depends on the definition. On the obligations definition, the average American is close to it but has barely moved toward it in 22 years.

**Keywords:** time use; necessity; leisure; post-work; automation; abundance; American Time Use Survey

**Suggested citation:** Potvin, J. (2026). *The Necessity Crossover: When Need Stops Structuring Most of Waking Life.* Version 1.0, November 2026. https://doi.org/10.5281/zenodo.24665695

**Method.** I check each claim only against measured evidence, logic or plain fact, and I label it by the kind of support it has: Evidence, Logic, Conditional or Open. The claim table lists the main claims with their labels; the labeling method is described in Potvin (2026a). The paper is part of the Universal Inquiry research program (Potvin 2026b) and gives a measurement for a question raised in After Necessity (Potvin 2026c).

## 1. The idea

For most of history, need has organized the day: work, keeping a household running, caring for dependents. Keynes (1930) expected rising productivity to bring people out of the “tunnel of economic necessity”. This paper names the point at which that happens for time use, so that it can be measured.

Two quantities are compared: the waking hours a person spends on activities structured by necessity, and the waking hours left over.

**Definition.** The Necessity Crossover is the point at which hours structured by necessity fall below half of waking hours, so that more of the waking day is unstructured by need than structured by it.

Before the point, need organizes most of the waking day. After it, most of the waking day is unstructured by need, which is the condition After Necessity (Potvin 2026c) examines.

## 2. What counts as necessity

Which activities count as necessity is a choice, so the paper states three definitions and reports all three. Each uses the major activity categories of the American Time Use Survey (ATUS), published by the US Bureau of Labor Statistics. All categories include related travel time. Sleep is excluded from waking hours.

| ATUS category | D1: paid work only | D2: obligations | D3: obligations, eating and care for others |
|---|---|---|---|
| Working and work-related activities | Yes | Yes | Yes |
| Household activities | No | Yes | Yes |
| Purchasing goods and services | No | Yes | Yes |
| Caring for and helping household members | No | Yes | Yes |
| Educational activities | No | Yes | Yes |
| Personal care other than sleep | No | Yes | Yes |
| Eating and drinking | No | No | Yes |
| Caring for and helping nonhousehold members | No | No | Yes |
| Leisure and sports; organizational, civic and religious activities; telephone calls, mail and e-mail; other | No | No | No |

The published categories mix need and choice: some cooking is for pleasure and some shopping is leisure. The tables cannot separate these, so each definition is an approximation, stated so that anyone can re-run it.

## 3. Results, 2003 to 2025

![A line chart of the share of waking hours structured by necessity, 2003 to 2025, on a scale from 20 to 70 percent, with a dashed line at 50 percent marking the Necessity Crossover. The broad definition D3 runs nearly flat a little above 60 percent and ends at 60.5 percent; the obligations definition D2 starts at 52.7 percent and runs just above the dashed line to 51.4 percent; paid work alone, D1, stays a little above 20 percent and ends at 22.2 percent.](necessity-crossover-figure-1.png)
Figure 1: Share of waking hours structured by necessity under definitions D1 to D3, US population aged 15 and over, all days. Dashed line: the Necessity Crossover. Source: BLS American Time Use Survey: Table A-1 for 2003, 2008, 2013, 2019 and 2024; Table 1 for 2025 · major categories, average hours per day, civilian population aged 15 and over · 2020 to 2023 not plotted.

In 2025 the average person aged 15 and over was awake 14.97 hours a day and spent 7.70 of them on the obligations in D2. The calculation and the hour values for each year are in the paper’s materials (necessity.py and atus_major.csv); the published category values sum to 24 hours in every year used, to within 0.01 hours of rounding.

## 4. What the numbers show

- **The definition decides the answer.** Counting paid work only, the US population average has been far past the crossover since the first survey year. Counting unpaid obligations as well, it has not crossed. A claim that society has or has not left necessity behind is therefore incomplete until it states what counts as necessity.
- **On the obligations definition, the average sits just above the line.** D2 stayed between 51.1 and 52.7 percent in all six years measured. A least-squares line through the six years falls by 0.03 points a year; extended, it would reach 50 percent around 2080. That is arithmetic on a nearly flat series, not a forecast.
- **Twenty-two years of change barely moved it.** Obligation hours fell from 8.13 to 7.70 a day, mostly paid work (3.69 to 3.32 hours), while household activities rose (1.83 to 1.99). But sleep rose too, from 8.57 to 9.03 hours, so waking time shrank by about as much (15.43 to 14.97 hours), and the share fell only 1.3 points.
- **This matches the long-run record.** Ramey and Francis (2009), using a broad measure of non-leisure time over the twentieth century, found that per capita leisure rose by only four or five hours a week in 100 years.

## 5. Limits, next measurements, and what would change this

**Limits.**

- The population includes retirees, students and people without jobs, and the averages cover all days, weekends included. Employed people worked an average of 7.66 hours on the days they worked in 2025, compared with a population average of 3.32 hours of work and work-related activities (Bureau of Labor Statistics 2026, Table 4), so their necessity shares on those days are much higher than the averages here.
- Only primary activities are counted; things done at the same time are not.
- Sampling error was not computed here. BLS publishes standard errors, and year-to-year differences of about one point should not be read as a trend without them.
- Values for 2003 to 2024 were read from the BLS Table A-1 PDF files and checked to sum to 24 hours; the 2025 values come from the BLS news release Table 1.

**Next measurements.** The same calculation by age, employment status and household type, from the ATUS microdata; the same definitions applied to other national time-use surveys, so that countries can be compared; and standard errors for each share.

**The account should be revised if:**

- automation or income guarantees cut obligation hours fast enough to push D2 below 50 percent, which would show the crossover being reached;
- a better split of need and choice inside the published categories became available and moved the shares;
- subgroup results differ so much from the average that the population figure misleads.

## 6. How each claim stands

**Evidence** claims stand or fall on data. **Logic** claims stand or fall on whether they follow. **Conditional** claims are right given a stated choice. **Open** means nothing objective settles it yet.

| Claim | Kind | Where it stands |
|---|---|---|
| On the obligations definition, 51.4 percent of the waking hours of the US population aged 15 and over were structured by necessity in 2025 | Evidence | Computed from ATUS; sampling error not computed |
| On that definition the share moved from 52.7 percent (2003) to 51.4 percent (2025), a fitted 0.03 points a year | Evidence | Computed; small next to likely sampling error |
| Whether the crossover has happened depends on the definition of necessity | Logic | Shown by the three definitions: 22.2, 51.4 and 60.5 percent in 2025 |
| Paid work alone does not measure the crossover | Conditional | Holds if necessity includes unpaid obligations such as housework and care |
| The fitted line reaches 50 percent around 2080 | Logic | Arithmetic extension of the line, not a forecast |
| Automation or abundance will bring the population past the crossover | Open | Not shown by the 2003 to 2025 data |
| Leisure per person changed little over the long run | Evidence | Ramey and Francis (2009) for the twentieth century; consistent with the flat trend here |

## 7. Related work

Listed for credit only, not used to judge anything here.

- **The idea of leaving necessity behind:** Keynes (1930), on the “tunnel of economic necessity” and the problem of using freedom from pressing economic cares.
- **Measuring work and leisure over time:** Ramey and Francis (2009) built a broad measure of non-leisure hours (market work, home production, commuting and schooling) for the twentieth century; Aguiar and Hurst (2007) found that leisure rose between 1965 and 2003 by their measures. Both are the closest measurement precedents.
- **Time-use categories and time poverty:** Ås (1978) divided the day into necessary, contracted, committed and free time, the scheme many national time-use surveys use; D1 to D3 are cut from ATUS major categories and do not follow it exactly, since D2 and D3 also count part of what Ås calls necessary time. Kalenkoski, Hamrick and Andrews (2011) used ATUS to set time poverty thresholds based on necessary and committed time. Their thresholds identify people short of free time compared with others; the crossover compares obligation hours with half of the waking day.
- **Time affluence:** Kasser and Sheldon (2009), on the sense of having ample time and its link to well-being.
- **The condition after the crossing:** Potvin (2026c), After Necessity.

In the searches for this paper (Google Scholar exact phrase, 28 November 2026; web search, 29 November 2026), the name “Necessity Crossover” had no prior use, and no named 50 percent threshold of waking hours was found.

## References

Checked on 28 and 29 November 2026 against BLS tables, Crossref and publisher records.

Aguiar, M. and Hurst, E. (2007). “Measuring Trends in Leisure: The Allocation of Time over Five Decades.” *Quarterly Journal of Economics* 122(3): 969-1006. https://doi.org/10.1162/qjec.122.3.969

Ås, D. (1978). “Studies of Time-Use: Problems and Prospects.” *Acta Sociologica* 21(2): 125-141. https://doi.org/10.1177/000169937802100203

Bureau of Labor Statistics. American Time Use Survey, Table A-1: Time spent in detailed primary activities, annual averages for 2003, 2008, 2013, 2019 and 2024. https://www.bls.gov/tus/tables.htm

Bureau of Labor Statistics (2026). American Time Use Survey: 2025 results. News release USDL-26-1022, 25 June 2026, Table 1 (time spent in primary activities) and Table 4 (time spent working on days worked). https://www.bls.gov/news.release/archives/atus_06252026.htm

Kalenkoski, C. M., Hamrick, K. S. and Andrews, M. (2011). “Time Poverty Thresholds and Rates for the US Population.” *Social Indicators Research* 104(1): 129-155. https://doi.org/10.1007/s11205-010-9732-2

Kasser, T. and Sheldon, K. M. (2009). “Time Affluence as a Path toward Personal Happiness and Ethical Business Practice: Empirical Evidence from Four Studies.” *Journal of Business Ethics* 84(S2): 243-255. https://doi.org/10.1007/s10551-008-9696-1

Keynes, J. M. (1930). “Economic Possibilities for Our Grandchildren.” Reprinted in *Essays in Persuasion* (1931). Macmillan.

Potvin, J. (2026a). *Labeling Claims by Kind of Support: A Claim Table for Philosophical Writing.* Method note, version 1.0, November 2026. https://doi.org/10.5281/zenodo.24606204

Potvin, J. (2026b). *Universal Inquiry: A Substrate-Neutral Architecture for Finite Inquiry.* Framework and test plan, version 0.4, November 2026. https://doi.org/10.5281/zenodo.24636208

Potvin, J. (2026c). *After Necessity: Gradient Foreclosure, Significance Scarcity and the Failure Modes of Abundance.* Version 1.0, November 2026. https://doi.org/10.5281/zenodo.24636337

Ramey, V. A. and Francis, N. (2009). “A Century of Work and Leisure.” *American Economic Journal: Macroeconomics* 1(2): 189-224. https://doi.org/10.1257/mac.1.2.189
