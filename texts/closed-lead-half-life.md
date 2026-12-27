---
title: How Long Does a Closed AI Lead Last? The Closed-Lead Half-Life, 2023 to 2026
short: The Closed-Lead Half-Life
kind: Version 1.0, December 2026
date: December 2026
published: 2026-12-23
place: research
also: s-tech
summary: When a closed AI model can do something no other model can, how long does that stay true for models anyone can download?
pdf: closed-lead-half-life.pdf
doi: 10.5281/zenodo.25400882
orcid: https://orcid.org/0009-0000-1700-0435
---

## Abstract

When a closed-weight AI model sets a new capability record, how long does that capability stay out of reach of models whose weights anyone can download? Earlier work reports the average gap between the open and closed frontiers. This paper measures something different: the survival time of each closed lead, from the day a closed model sets a record to the day an open-weight model first matches it, with leads not yet matched kept as censored observations. On Epoch AI’s Capabilities Index (downloaded 1 December 2026; latest model dated 20 November 2026), closed models set 22 records between March 2023 and November 2026, and 16 have been matched. The Closed-Lead Half-Life, the median survival time of a closed lead, is 6.9 months (95% interval 6.0 to 7.6). No lead was matched in less than 3.4 months, and only one, the first GPT-4 record, lasted more than a year. Recomputed on 500 draws from the index’s own uncertainty, the half-life has a median of 7.1 months, with 95% of draws between 5.9 and 7.9. The same code run on the index as revised on 21 December 2026 gives 7.0 months (6.0 to 7.6), with 17 of 25 leads matched. Changing what counts as a match moves it more: letting open models fall 1 or 3 index points short gives 6.0 or 4.6 months, and requiring them to exceed the record by 1 or 3 points gives 7.2 or 9.4. The plan was fixed and its files hashed before any score was read. Its main hypothesis, that leads are getting shorter, was not supported (hazard ratio per year 0.96, 95% interval 0.57 to 1.62). But the test could detect only about a doubling of the matching rate per year, and exploratory checks point in different directions depending on which leads are included. On this snapshot three ways of measuring the open-closed gap give 5.5 to 7.5 months, longer than the 3 to 4 months Epoch AI reported on earlier versions of the index, and the gap in index points over the same periods is also larger. If the index tracks a capability, a protection that rests only on closed weights covered a new level of that capability for a median of about seven months on this record.

**Keywords:** open-weight models; closed models; AI capability diffusion; survival analysis; Kaplan-Meier; half-life; Epoch Capabilities Index; AI governance; proliferation

**Suggested citation:** Potvin, J. (2026). *How Long Does a Closed AI Lead Last? The Closed-Lead Half-Life, 2023 to 2026.* Version 1.0, December 2026. https://doi.org/10.5281/zenodo.25400882

**Method.** I check each claim only against logic, mathematics, measured evidence or the published record, and I label it by the kind of support it has: Evidence, Logic, Distinction, Conditional or Open. The analysis plan and code were written and frozen by SHA-256 before any capability score in the data was read; every later change or added analysis is dated and labelled in the change log. The analysis and the internal review of the first draft were automated runs of an AI model with written instructions, not people, and no person has independently checked the numbers. The claim table lists the main claims with their labels; the labeling method is described in Potvin (2026a). The paper is part of the Universal Inquiry research program (Potvin 2026c) and reuses the survival approach of Potvin (2026b), which applied the Kaplan-Meier half-life to claims of quantum advantage.

**Sources.** The paper answers a question raised on 30 November 2026: will closed AI capabilities end up open anyway, and how fast? It uses Epoch AI’s public capabilities data and its data on AI models, downloaded on 1 December 2026 (UTC) under a Creative Commons Attribution licence. The plan, the code, the frozen hashes and every output are released with the paper. Prior work was searched on 1 December 2026 and again on 23 December 2026.

*When a closed AI model can do something no other model can, how long does that stay true for models anyone can download?*

Some safeguards for powerful AI depend on keeping model weights closed: access can be monitored, misuse can be refused, and a model can be withdrawn. Once an open-weight model with the same capability exists, anyone can run that capability without them. The time a closed lead lasts is therefore an upper limit on how long such safeguards can work for that capability. It is an upper limit because other routes can end the window sooner: weights can be stolen, a model’s behaviour or parts of its parameters can be copied through its interface (Tramèr et al. 2016; Carlini et al. 2024), and some actors may reach a substitute sooner than others (Commey 2026). The upper limit can be measured directly.

Prior work measures the gap between the two frontiers. Cottier et al. (2024) estimated that open models lagged closed models by about one year, a figure that combines benchmark lags with a lag in training compute; their benchmark lags on MMLU, GPQA, GSM1k and BBH had a 90% interval of 5 to 22 months. Epoch AI later reported an average lag of about three months on its Capabilities Index from January 2023 to October 2025 (Emberson 2025), and about four months since January 2026 (Edwards and Emberson 2026). The UK AI Security Institute (2026a) found that leading open-weight models perform on cyber tasks like closed models released 4 to 7 months earlier, down from 6 to 10 months for releases in most of 2025. In December 2026 it reported that the open-weight Kimi K3.1 Pro performed comparably, on three new cyber ranges, to Claude Mythos 5, a closed model released about four and a half months earlier (UK AI Security Institute 2026b). Cloutier et al. (2026) measured how long open models took to catch the first closed model of each period, 8.5 months and then 4.8 to 6 months. The 2025 AI Index found the gap between the top closed and open models on the Chatbot Arena leaderboard fell from 8.04% in January 2024 to 1.70% in February 2025 (Maslej et al. 2025). Raschka (2026) measured each major open-weight release’s lag at launch on the Artificial Analysis Progress Index; on 3 December 2026 the leading open models were 93 and 177 days behind the proprietary leader. Johannsen (2026), in a post on the half-life of frontier models, asked how long a frontier lead stays worth money and found that open-weight records since mid-2024 came 1 to 8 months after a closed model first reached the same score on the index used here. Averages answer how far behind open models are. A safeguard depends on a different question: once a closed model sets a record, what is the chance it is still unmatched after three, six or twelve months? That is a survival question, and the measure proposed here answers it.

## 1. The measure

**Closed lead.** A closed lead starts when a closed-weight model scores strictly higher than every model, open or closed, released on or before the same day. It ends when the first open-weight model released on or after that day scores at least as high. Its length T is the time between the two release dates, in months of 30.4375 days.

**Censoring.** Some leads have not ended by the date of the data. Dropping them can bias the estimate downward, because each has lasted at least as long as it has been running. Survival analysis keeps them as censored observations: each counts as having lasted at least that long (Kaplan and Meier 1958). How much this matters depends on the data; Section 3 gives the size on this snapshot.

**The Closed-Lead Half-Life.** The Closed-Lead Half-Life is the median of the Kaplan-Meier survival curve of closed leads: the time by which half of all closed leads are expected to have been matched. It is a half-life in the ordinary statistical sense, the time at which the surviving share reaches one half, and it carries no assumption that leads decay at a constant rate.

**What it measures and what it does not.** The measure looks at the closed side: it follows each closed record until an open model reaches it. Average-gap reports look at both frontiers over time, or at each open model and ask how long ago a closed model first reached its score. The two answer different questions, and Section 5 shows that they give different numbers on the same data. The Closed-Lead Half-Life measures how long a specific capability level stays exclusive to closed weights. It does not measure how a match is achieved, whether by independent training, distillation from closed outputs, or extraction, and it uses one aggregate index rather than any particular dangerous capability.

## 2. Data and the fixed plan

**Data.** The Epoch Capabilities Index (ECI) combines scores from many benchmarks into a single capability scale (Epoch AI 2026a). The snapshot used here was downloaded on 1 December 2026 (UTC; SHA-256 of the archive beginning 4112bcc8) and has 263 models released between 24 February 2023 and 20 November 2026, each with an ECI estimate, a release date and an accessibility label. The index was revised on 4 November 2026 to use a Bayesian model (Álvarez and Barry 2026), so scores in this snapshot can differ from those behind earlier reports. The file gives each score a 90% interval, from the 5th to the 95th percentile, except for the two models that fix the scale, Claude 3.5 Sonnet at 130 and GPT-5 at 150, which have none. Every model with a label beginning “Open weights” counts as open-weight: 64 unrestricted, 43 restricted use and 7 non-commercial, 114 in all. The other 149 count as closed, as the plan set; 21 of them are labelled “Unknown”, and Section 4 shows that treating these as open, or dropping them, changes nothing. All 22 models that set a closed lead are labelled “API access”.

**The plan.** The plan fixed the definitions above, the primary estimate, one hypothesis, six secondary analyses and the reading rules before any capability score was read. Only the file list, the column headers and the names and descriptions of the benchmarks were inspected first; the plan recorded only the first two, and the change log notes the difference. The plan, the code and its tests were frozen with SHA-256 hashes on 1 December 2026 at 03:28 UTC, and the hashes were recorded in the program’s log before the analysis was run. The primary hypothesis, H1, was that leads are getting shorter: in a Cox proportional hazards model of lead length with the start date as the only covariate (Cox 1972), the hazard ratio per year would exceed 1 with a 95% interval excluding 1. Intervals for the half-life and for the share of leads surviving 3, 6 and 12 months come from 2,000 bootstrap resamples of the leads with a fixed seed. The analysis uses the lifelines library (Davidson-Pilon 2019).

## 3. Results

Closed models set 22 records on the index between March 2023 and November 2026. Sixteen have been matched by an open-weight model; six are still running.

| Closed record | Set on | ECI | First open-weight match | Months to match |
|---|---|---|---|---|
| GPT-4 (Mar 2023) | 14 Mar 2023 | 121.6 | Qwen2-72B | 14.8 |
| GPT-4 Turbo (Nov 2023) | 25 Jan 2024 | 124.7 | Llama 3.1-405B | 5.9 |
| Claude 3 Opus | 29 Feb 2024 | 125.6 | Llama 3.1-405B | 4.8 |
| GPT-4 Turbo (Apr 2024) | 9 Apr 2024 | 125.8 | Llama 3.1-405B | 3.4 |
| GPT-4o (May 2024) | 13 May 2024 | 128.1 | Phi-4 | 7.0 |
| Claude 3.5 Sonnet | 20 Jun 2024 | 130.0 | DeepSeek-V3 | 6.2 |
| o1-mini | 12 Sep 2024 | 135.3 | DeepSeek-R1 | 4.3 |
| o1 | 17 Dec 2024 | 141.2 | Kimi K2 (Jul 2025) | 6.8 |
| Gemini 2.5 Pro (Mar 2025) | 31 Mar 2025 | 144.0 | DeepSeek-V3.2-Exp | 6.0 |
| o3 | 16 Apr 2025 | 147.1 | Kimi K2.5 | 9.4 |
| o3-pro | 10 Jun 2025 | 147.5 | Kimi K2.5 | 7.6 |
| GPT-5 | 7 Aug 2025 | 150.0 | GLM-5.1 | 8.0 |
| GPT-5 Pro | 7 Oct 2025 | 151.3 | Kimi K2.6 | 6.4 |
| Gemini 3 Pro | 18 Nov 2025 | 153.0 | GLM-5.2 | 6.9 |
| GPT-5.2 Pro | 11 Dec 2025 | 157.4 | Kimi K3 | 7.1 |
| GPT-5.4 Pro | 5 Mar 2026 | 160.3 | Kimi K3.1 Pro | 7.6 |
| GPT-5.5 Pro | 23 Apr 2026 | 162.8 | Not yet matched | 6.9 or more |
| Claude Fable 5 | 9 Jun 2026 | 164.1 | Not yet matched | 5.4 or more |
| Claude Opus 5 | 24 Jul 2026 | 164.6 | Not yet matched | 3.9 or more |
| Claude Fable 5.1 | 1 Sep 2026 | 166.9 | Not yet matched | 2.6 or more |
| GPT-6 Astra | 3 Sep 2026 | 169.1 | Not yet matched | 2.6 or more |
| Claude Fable 5.2 | 9 Nov 2026 | 173.2 | Not yet matched | 0.4 or more |

Model names and dates are as given in Epoch AI’s file. Where the file groups several versions under one name, the date is the one it assigns to the group, which is not always the earliest version’s; Section 4 tests the earliest dates.

The Kaplan-Meier half-life is 6.9 months, with a 95% bootstrap interval of 6.0 to 7.6 months. The share of closed leads still unmatched is 100% at 3 months, 72% at 6 months (95% interval 49% to 93%) and 7% at 12 months (0% to 22%). Every matched lead took at least 3.4 months, and only the first GPT-4 record, matched 14.8 months later by Qwen2-72B, lasted more than a year. Two matches cleared the record by 0.05 index points or less (Kimi K2 over o1, and GLM-5.2 over Gemini 3 Pro), well inside the index’s uncertainty; Section 4 shows how much such cases move the result.

Dropping the six running leads, as a lag computed only from matched leads would, gives a median of 6.85 months and a mean of 7.01, against the Kaplan-Meier median of 6.90. On this snapshot the running leads are the most recent ones, between 0.4 and 6.9 months old, so keeping them changes the median by only 0.05 months. Censoring matters more when the running leads are long ones.

![A step chart of the share of closed leads not yet matched by an open-weight model, against months since the lead began, with a shaded 95% band.](closed-lead-half-life-figure-1.png)
Figure 1: Kaplan-Meier curve of closed leads on the Epoch Capabilities Index, March 2023 to November 2026. Ticks mark leads not yet matched at the data cutoff; the band is the 95% interval from the lifelines library.

**H1, are leads getting shorter? Not supported.** The hazard ratio per year is 0.96, with a 95% interval of 0.57 to 1.62 (p = 0.87). A ratio above 1 would mean leads are matched faster over time. The test has little power: with a standard error of 0.27 on the log scale, the smallest hazard ratio it had an 80% chance of detecting was about 2.1 per year, roughly a doubling of the matching rate each year. Not finding a trend is therefore not evidence that the window is stable. Descriptively, the eight leads set before January 2025 have a half-life of 6.2 months and the fourteen set since have a half-life of 7.6 months.

Exploratory checks, added after an internal review and not part of the plan, show that the trend estimate depends on a few leads. The proportional hazards assumption behind the Cox model fails (p = 0.016). Without the first GPT-4 record the ratio is 0.30 (0.12 to 0.76), which would mean leads were getting longer; without the five OpenAI “Pro” settings it is 1.24 (0.71 to 2.16). By year, the seven leads set in 2024 were matched after 3.4 to 7.0 months (median 5.9) and the seven set in 2025 after a median of 7.1 months (log-rank p = 0.010). With seven leads a year, none of this settles whether the window is changing.

## 4. Robustness

The secondary analyses were fixed in the plan and are reported whatever they show. Rows marked exploratory were added after the results were seen, and the per-benchmark rows use corrected code; both are logged in the change log.

| Analysis | Leads | Matched | Half-life, months (95% interval) | Still unmatched at 6 months |
|---|---|---|---|---|
| Primary: index, all open licences, exact match | 22 | 16 | 6.9 (6.0 to 7.6) | 72% |
| Matched leads only, running leads dropped | 16 | 16 | 6.85 median; 7.01 mean | not applicable |
| Open model may fall 1 point short | 22 | 16 | 6.0 (5.3 to 7.5) | 49% |
| Open model may fall 3 points short | 22 | 17 | 4.6 (3.7 to 5.7) | 21% |
| Open model must score strictly higher | 22 | 16 | 6.9 (6.0 to 7.6) | 72% |
| Unrestricted open licences only | 22 | 15 | 7.2 (6.7 to 8.0) | 83% |
| New closed-model records only | 22 | 16 | 6.9 (6.0 to 7.6) | 72% |
| Primary, resampling by calendar quarter | 22 | 16 | 6.9 (6.0 to 7.6) | 72% |
| Exploratory: 500 posterior draws of the index | 18 to 26 | 11 to 19 | 7.1 (5.9 to 7.9) | 65% |
| Exploratory: open model must exceed the record by 1 point | 22 | 15 | 7.2 (7.0 to 8.3) | 78% |
| Exploratory: open model must exceed the record by 3 points | 22 | 15 | 9.4 (7.9 to 10.3) | 89% |
| Exploratory: OpenAI “Pro” settings removed | 22 | 17 | 6.0 (5.3 to 7.0) | 55% |
| Exploratory: earliest version dates | 22 | 16 | 7.0 (6.2 to 8.0) | 84% |
| Exploratory: “Unknown” labels counted as open, or dropped | 22 | 16 | 6.9 | 72% |
| Added 23 December 2026: later snapshot, same code | 25 | 17 | 7.0 (6.0 to 7.6) | 69% |
| Single benchmarks pooled: 2 current private FrontierMath sets | 22 | 13 | 11.7 (no interval) | 100% |
| Single benchmarks pooled: 54 sets not marked private | 437 | 225 | 9.2 (7.7 to 10.7) | 71% |

Intervals are 95% bootstrap intervals over leads, with three exceptions. The posterior-draw row gives the 2.5th to 97.5th percentiles across draws, for the half-life and for the counts of leads and matches, and the median share at 6 months. The pooled row for sets not marked private resamples whole benchmarks. The private pool has only two sets, so no interval is given.

**Measurement error.** The index is an estimate: the 90% intervals in the file have a median half-width of 2.6 points. Error works in both directions. It can make an open model look like a match when it is not, and because a record is the highest of several uncertain scores, it can make the record itself look higher than it is. Two checks cover this. First, the file includes 500 draws from the index’s posterior. Recomputing every lead on each draw gives a half-life with a median of 7.1 months; 95% of draws lie between 5.9 and 7.9, and 7% lie below 6 months. The number of records ranges from 18 to 26 across draws; 13 of the 21 steps between successive records are smaller than the median interval half-width. Second, the match rule can be loosened or tightened. Letting an open model fall 1 or 3 points short, as the plan set, gives 6.0 or 4.6 months; requiring it to exceed the record by 1 or 3 points gives 7.2 or 9.4 months. Cottier et al. (2024) also allowed open models a small shortfall, an error rate up to 2% higher in relative terms. Which particular models set and match records is uncertain, but across the index’s own uncertainty the half-life moves by about a month either way.

**Definitions and licences.** Requiring the open model to score strictly higher changes nothing, because no match was an exact tie. Counting only open models with unrestricted licences lengthens the half-life by 0.3 months, to 7.2. Every closed record was also a record over all models, so the closed-records definition gives the same 22 leads. Resampling whole calendar quarters, to allow for leads that share later matches, gives the same interval. The 21 models labelled “Unknown” include several that were in fact released with open weights; counting all 21 as open, or dropping them, leaves the 22 leads, 16 matches and the 6.9-month half-life unchanged.

**A later snapshot.** On 21 December 2026 Epoch AI changed how the index treats benchmark scores below 5% or above 95%, and which models have enough scores to be included (Epoch AI 2026d). The new download (23 December 2026; SHA-256 beginning ef24bfcd) has 292 models, the latest dated 21 December 2026. A dated note, written before any score in it was read and released with the paper, fixed what would be rerun and reported. The frozen code was used unchanged. It gives 25 leads, 17 of them matched, and a half-life of 7.0 months (6.0 to 7.6). The share still unmatched is 100% at 3 months, 69% at 6 (48% to 89%) and 8% at 12 (0% to 25%). H1 is again not supported (hazard ratio per year 0.88, 0.54 to 1.44). Letting open models fall 1 or 3 points short gives 6.4 or 4.4 months; requiring a strictly higher score, 7.0; unrestricted licences only, 7.2; closed-model records only, 7.0; matched leads only, a median of 6.9 and a mean of 7.0; and resampling by calendar quarter widens the interval to 6.0 to 8.0.

None of the six leads that were running on 1 December had been matched. The oldest of them, GPT-5.5 Pro, had then run for 8.0 months, and the highest-scoring open-weight model, Kimi K3.1 Pro, was 1.9 points below it. All 22 earlier leads are still leads. Two of the 16 matches changed with the rescoring: the first GPT-4 record is now matched by Llama 3.1-405B after 16.3 months, and o1 by a Qwen3 model after 7.2. The three added leads are Claude 3.7 Sonnet, 0.2 points above o1, and two from December 2026, GPT-6.3 Astra and GPT-Ada. The result of 1 December stays the main one in this paper, because its plan was fixed first.

**Inference settings.** Five of the 22 records are “Pro” settings of OpenAI models: o3-pro, GPT-5 Pro, GPT-5.2 Pro, GPT-5.4 Pro and GPT-5.5 Pro. OpenAI’s system cards describe GPT-5 Pro and GPT-5.5 Pro as the same underlying models as GPT-5 and GPT-5.5 run with a setting that uses parallel test-time compute (OpenAI 2025; OpenAI 2026). Removing the five from the data gives a half-life of 6.0 months (5.3 to 7.0), with 17 of 22 leads matched. Whether a more expensive way of running an existing model counts as a new record therefore moves the half-life by about a month.

**Release dates.** Epoch AI groups some versions of a model under one name and one date. For 12 models an earlier version in the same group was released earlier; for example, the group “GPT-4 Turbo (Nov 2023)” is dated 25 January 2024 in the index, while its first version was released on 6 November 2023. Using the earliest version date for every group gives 7.0 months (6.2 to 8.0).

**Coverage.** The index includes only the models Epoch AI has scored. Epoch AI’s data on AI models, downloaded the same day (Epoch AI 2026c), lists open-weight models from 2025 and 2026 that have no index score, among them GLM-4.5, GLM-4.6, MiniMax-M1 and MiniMax-M2, DeepSeek-V3.1-Terminus, Ling-1T, Llama Nemotron Ultra 253B, MiMo-V2.5-Pro, LongCat-2.0 and Ripple-65B Preview. Several of these have results on individual benchmarks in the capabilities download but no index score. Of the nine index entries dated November 2026, one is open-weight. An unscored open model that would have scored at or above a record would have matched it earlier, which would shorten the half-life. How many would have done so cannot be computed without their index scores.

**Single benchmarks.** On the 30 benchmarks in the index with at least eight closed leads, with each benchmark’s leads censored at its own last evaluation date, half-lives run from 3.7 months (APEX-Agents) to 21.5 months (METR time horizons), with a median of 8.2 months among the 25 where half the leads have been matched. On the other five fewer than half have been matched, so the half-life is longer than the longest follow-up: more than 17.3 months on Balrog, 23.2 on Cybench, 15.0 on DeepResearch Bench, 16.6 on GSO-Bench and 17.9 on VPCT. Pooled, the 54 sets not marked private give 9.2 months and the two current private FrontierMath sets 11.7 months. The private sets kept more leads past 6 months (100% against 71%) and past 12 months (48% against 32%). The files mark only FrontierMath sets as private, so the comparison is confounded with mathematics and with difficulty; some sets of mathematics problems not marked private have short half-lives (MATH Level 5, 4.2 months; OTIS Mock AIME, 4.3 months). None of these figures is comparable with the index’s: on a single benchmark a lead stays unmatched whenever no open model has been evaluated, and how many open models are evaluated varies by benchmark. The index combines many benchmarks and is less exposed to such gaps.

## 5. Why other figures differ

This section was added after the primary results were seen and is exploratory.

The half-life here is about twice the three to four months in Epoch AI’s 2025 and 2026 reports. Three other readings can be computed on the same snapshot.

- **The side the lag is measured from.** Taking each open-weight model that set a new open record and asking how long before a closed model first reached its score gives a median lag of 5.5 months and a mean of 5.8 months over 23 open records, and a mean of 5.8 months over the 7 set since January 2026. Kasian and Reeves (2026) measured the same seven in the same way on the index as downloaded on 18 December 2026; each of their lags equals the one here to one decimal place, and their median is 6.0 months. The first model in the file, LLaMA-65B (24 February 2023), is left out: no earlier closed model is in the file, so its lag would be zero by construction. The open-side median of 5.5 months is shorter than the closed-side median of 6.9. A likely reason, not tested here, is that an open model that closes part of a large closed jump is counted from the date a closed model first passed its own score, not from the date of the jump.
- **Points converted to months.** Since January 2026 the closed frontier has been on average 9.8 index points above the open frontier. It rose by 1.38 points a month over the same period, which converts to 7.1 months. From March 2023 the same reading gives 9.4 points, 1.26 points a month and 7.5 months.
- **Points alone.** Over the periods of Epoch AI’s two reports, the closed frontier on this snapshot is on average 9.4 index points above the open frontier from March 2023 to October 2025, against the about 7 points reported then (Emberson 2025), and 10.4 points from January to May 2026, against 8 (Edwards and Emberson 2026).

On this snapshot the month figures lie between 5.5 and 7.5 months. The gap in points over the same periods is also larger than Epoch AI reported. So the difference is not only in how a gap is turned into months. At least part of it lies in the scores or in the set of models, which changed when the index was rescored in November 2026. The pages describing the earlier figures do not give enough method detail to reproduce them, so this paper does not identify the source of the difference.

## 6. What the half-life means

**For safeguards that depend on closed weights.** If the index tracks the capability in question, then on this record a capability level first reached by a closed model was out of reach of open-weight models for a median of 6.9 months, and for more than a year in only one case of 22. Under that condition, a protection that rests only on keeping weights closed applied to a given capability level for months, and for less if weights or outputs were obtained by other routes first. This describes the window. It does not say whether such protections are worthwhile: a window of seven months can matter a great deal for preparing defences, and the measure says nothing about which capabilities are dangerous.

**For where controls can sit.** The Universal Inquiry framework separates capability from verification, authorization and action (Potvin 2026c). Read through that separation, the result is descriptive. For controls placed on capability by withholding weights, half of the capability levels were matched by an open-weight model within 6.9 months, after which those controls no longer covered that level. Controls placed outside the model, such as screening of orders or provenance checks, do not depend on the weights staying closed, so they do not end when an open model matches the capability. Limits built into a closed model’s own service do not apply to someone running an open model. Which mix to prefer is a policy question this paper takes no position on.

**For the original question.** The question that prompted the paper was whether everything ends up open anyway, not by choice but by reverse engineering. On this index, every closed record set more than a year before the data’s last date has been matched by an open-weight model; whether the matches came from independent training, distillation or extraction is not something this data can show. Extraction research recovers parts of production models (Tramèr et al. 2016; Carlini et al. 2024), but the data here measure outcomes, not mechanisms.

## What’s new here

Each idea below was searched for prior versions on 1 December 2026 and again on 23 December 2026. The labels say only what the searches found.

- **Closed leads as survival times with censoring: known in part.** Cottier et al. (2024) measured, for each closed state-of-the-art model on four benchmarks, the time until an open model matched it, which is the same starting point; Cloutier et al. (2026) measured catch-up times for each period. Commey (2026) models the time until an adequate substitute appears as a hazard, in theory. Zhang and Xu (2026), dated the day before the first search, treat the time one developer holds the top score as a spell, keep running spells as censored and test whether turnover is rising; they measure which developer leads, not when an open-weight model matches a closed one. For closed leads and their open-weight matches, treating unmatched leads as censored, estimating a survival curve and its median from data, and testing for a trend with a hazard model were not found.
- **The Closed-Lead Half-Life: new name and measure, with the word half-life known.** Exact-phrase searches of OpenAlex and the web found no prior use of the name. Johannsen (2026) applied the word to a frontier lead two months earlier, in a post titled “The Half-Life of Frontier Models”. That post reports lags from the open side, as a range, and gives no survival curve or median survival time. “Half-life” is also used for AI in other senses: the success rate of agents on longer tasks (Ord 2025), how long a cited open model stays available, estimated with Kaplan-Meier curves (Adhikari et al. 2026), and, informally, the time between model releases (aifoc.us 2026). The half-life framing for knowledge in general goes back at least to Arbesman (2012).
- **A preregistered trend test of the gap: not found.** Earlier reports describe the gap as narrowing (Maslej et al. 2025; UK AI Security Institute 2026a for cyber tasks), as halving with each period (Cloutier et al. 2026) or as widening slightly (Edwards and Emberson 2026). A fixed, hashed test of whether leads are getting shorter was not found.
- **Comparing measures on one snapshot: known in part.** Differences between benchmark and compute lags are discussed by Cottier et al. (2024). Measuring the closed-side, open-side, points-to-months and points readings on the same data was not found.
- **Diffusion of capabilities: known.** That falling costs spread capabilities to more actors while leaders keep pushing the frontier is argued by Pilz, Heim and Brown (2025); Somala and Emberson (2025) found that frontier performance reached models that run on a single consumer GPU within 6 to 12 months, and Yen (2026) put open-weight models under 40 billion parameters 11.2 months behind the frontier on average.

## Related work, and what stays open

Related work, listed for credit only and not used to judge anything in this paper:

- **Open and closed frontiers.** Cottier et al. (2024); Emberson (2025); Somala and Emberson (2025); Edwards and Emberson (2026); Lee and Barry (2026); UK AI Security Institute (2026a, 2026b); Cloutier et al. (2026); Paskov et al. (2026); Maslej et al. (2025); Raschka (2026); Johannsen (2026); Kasian and Reeves (2026); Yen (2026).
- **Turnover at the frontier.** Zhang and Xu (2026).
- **Diffusion and proliferation.** Pilz, Heim and Brown (2025); Commey (2026).
- **Extraction and copying of models.** Tramèr et al. (2016); Carlini et al. (2024).
- **Survival analysis.** Kaplan and Meier (1958); Cox (1972); Davidson-Pilon (2019).
- **Half-lives as a measure.** Arbesman (2012); Ord (2025); aifoc.us (2026); Adhikari et al. (2026); Johannsen (2026); Potvin (2026b).

This paper does **not** establish:

- how matches were achieved, or whether any match involved copying;
- the half-life for any specific dangerous capability, such as cyber offence or biology;
- whether the window is getting shorter or longer; the trend test could detect only large changes;
- which safeguards are worth their costs.

## What would change this, and what to measure next

- If the next open-weight releases match the six running leads within about seven months of their start, the half-life will hold; if several run past a year, it will rise. By 21 December 2026 none of the six had been matched (Section 4).
- Three known biases point in different directions. Open-weight models without an index score (Section 4) would, if they scored at or above a record, shorten the half-life. Closed models used internally before release would mean real leads began earlier, which would lengthen it. Epoch AI notes some evidence that open-weight models optimize on benchmarks more aggressively, so the gap may be understated (Epoch AI 2026b); if so, the real half-life is longer than measured.
- A released model can be held back on purpose in one area while its developer’s internal models are not. Anthropic says that since Claude Fable 5.2, the most recent closed record in this snapshot, it has trained its public models so that each new one improves more slowly at LLM research, and that its internal research models do not have these limits (McCandlish 2026). From that point a lead measured on released models can understate a developer’s internal lead in the limited area. Whether such limits move a general index is not known. The company reports that Fable 5.2 matched a version without them, within noise, on general coding.
- The index was revised three weeks after the snapshot, and the half-life moved by 0.1 months (Section 4). After any later revision it can be recomputed with the released code.
- Next: rerun every quarter on a new snapshot with the same frozen code; compute the half-life on capability-specific indices, such as Epoch AI’s cyber index, where a 6 to 7 month gap has been reported (Lee and Barry 2026); and record for each match whether the open model’s developer reports distillation from closed outputs.

## How each claim stands

**Evidence** claims stand or fall on data. **Logic** claims stand or fall on whether they follow. A **Distinction** separates two things often run together. **Conditional** claims hold only if a stated condition is met. **Open** means nothing objective settles it yet.

| # | Claim | Kind | Basis | Status |
|---|---|---|---|---|
| 1 | The time a closed lead lasts is a survival time, and leads not yet matched enter as censored observations | Logic | Section 1; Kaplan and Meier (1958) | Holds |
| 2 | Average-gap figures and the Closed-Lead Half-Life answer different questions and can differ on the same data | Distinction | Sections 1 and 5 | Holds |
| 3 | Closed models set 22 records on the index from March 2023 to November 2026, of which 16 have been matched by open-weight models | Evidence | Section 3; Epoch AI (2026a) | Holds for the snapshot of 1 December 2026; 18 to 26 records across the index’s posterior draws; 25 records and 17 matches on the later snapshot |
| 4 | The Closed-Lead Half-Life on the index is 6.9 months (95% interval 6.0 to 7.6) | Evidence | Sections 3 and 4 | Holds for this snapshot; 5.9 to 7.9 across posterior draws; 7.0 on the later snapshot |
| 5 | No closed lead was matched in under 3.4 months, and only one lasted more than a year | Evidence | Section 3 | Holds for this snapshot |
| 6 | There is no evidence that leads got shorter from 2023 to 2026: hazard ratio per year 0.96 (0.57 to 1.62) | Evidence | Section 3, H1 | Holds for this snapshot; the test could detect only about a doubling per year, and its direction depends on single leads |
| 7 | The plan’s licence and definition choices move the half-life by 0.3 months or less; the match margin moves it from 4.6 months (3 points short) to 9.4 (3 points over), and removing “Pro” settings to 6.0 | Evidence | Section 4 | Holds for this snapshot; margin and settings checks exploratory |
| 8 | Single benchmarks give half-lives from 3.7 to more than 23 months, and two private FrontierMath sets kept more leads past 6 and 12 months than 54 sets not marked private | Evidence | Section 4 | Holds for this snapshot; confounded with subject, and uneven evaluation of open models limits comparison |
| 9 | On the current index, three measures of the open-closed gap give 5.5 to 7.5 months, longer than earlier reports of 3 to 4 months, and the gap in points over the same periods is also larger | Evidence | Section 5 (exploratory) | Holds for this snapshot; cause not identified |
| 10 | A protection that rests only on closed weights covers a given capability level for months, not years | Conditional | Sections 3 and 6 | Holds if the index tracks the capability in question and no other route gives access first |
| 11 | Controls placed outside the model do not end when an open model matches a capability | Conditional | Section 6; Potvin (2026c) | Holds for controls that do not run inside the closed model’s own service |
| 12 | Whether the window is getting shorter or longer | Open | Sections 3 and 6 | Open |

## Conclusion

On Epoch AI’s Capabilities Index, half of all closed capability records set from March 2023 to November 2026 were matched by an open-weight model within 6.9 months, and one of 22 lasted more than a year. Across the index’s own uncertainty the half-life moves by about a month either way, and loosening or tightening the match rule by three points moves it from 4.6 to 9.4 months. On the index as revised on 21 December 2026 the same code gives 7.0 months. The plan’s hypothesis that leads are getting shorter was not supported, but the test could detect only large changes, and exploratory checks point in different directions depending on which leads are included. The measure treats each lead as a survival time and keeps the leads still running, which per-lead lags computed only from matched leads drop. On this snapshot dropping them would have changed the median by 0.05 months. If the index tracks a capability, a protection that rests only on closed weights covered a new level of that capability for a median of about seven months on this record, and only once for more than a year.

## Changes after the plan, with dates

- 1 December 2026, before the freeze: the names and descriptions of the benchmarks were read to set the plan’s rule for private benchmarks, beyond the file list and column headers the plan records as inspected. No score was read.
- 1 December 2026, before the run: the first run was stopped after about ten minutes because the session limits background commands to 30 minutes and the bootstrap needed longer; it was restarted unchanged, after checking that the frozen files matched their hashes, with a longer time limit. No result of the first run was read except the list of primary events it had written.
- 1 December 2026, after the primary results were seen: Section 5’s open-side lag and points-to-months reading were added as exploratory analyses (explore_openside.py), to explain the difference from earlier reports. They are not part of the plan.
- 1 December 2026: the plan allowed release dates and accessibility to be taken from Epoch AI’s AI models download if missing; both were present in the index file, so that download was not used for the analysis. It was later used only for the coverage check in Section 4.
- 1 December 2026, after an internal review of the first draft: the plan’s analysis of matched leads only (S4) had been computed but left out of the first draft; it is now reported in Sections 3 and 4.
- 1 December 2026, after the internal review: the frozen per-benchmark code (S5) censored every benchmark at the index’s last date instead of its own last evaluation date, counted versions with missing accessibility as closed, counted one duplicated version twice and pooled superseded FrontierMath versions with current ones. A corrected script (clhl_s5_fixed.py) fixes these and resamples whole benchmarks for the pooled interval; the frozen code and its original output are kept unchanged in the release. The corrected results replace the first draft’s per-benchmark figures, and the plan’s rule for benchmarks where half the leads are not matched (“more than the longest follow-up”) is now applied.
- 1 December 2026, after the internal review: exploratory analyses were added (verify_review.py): the 500 posterior draws, the margins above the record, the power of the trend test, the proportional hazards test, the trend without GPT-4 and without the “Pro” settings, the 2024 and 2025 cohorts, the earliest version dates, the “Unknown” labels, the size of record steps and match margins, the open-side lag without LLaMA-65B and the gap in points over Epoch AI’s periods.
- 1 December 2026, after the internal review: Section 5’s open-side figure changed from a mean of 5.6 months over 24 records to a median of 5.5 and a mean of 5.8 over 23, by leaving out LLaMA-65B.
- 1 December 2026, after the internal review: the abstract, the trend wording, claims 6 to 11 and the conclusion were revised to match these results; the frozen primary results are unchanged.
- 18 December 2026, publication-day check: Raschka (2026) credited; a sentence notes open-weight releases after the snapshot. No result changed.
- 22 December 2026: stated that the analysis and the internal review were automated runs of an AI model; added the point about released models held back in one area (McCandlish 2026). No result changed.
- 23 December 2026: the frozen code was rerun unchanged on a later download of the index, under a note written before its scores were read; Section 4 reports it beside the main result, which is unchanged. One statement was corrected: the list of what would change this said that Kimi K3.1 Pro was released after the snapshot. It was released on 23 October 2026, is in the snapshot, and is the match for GPT-5.4 Pro in Section 3. A second search for prior work added Johannsen (2026), Zhang and Xu (2026), Kasian and Reeves (2026), Adhikari et al. (2026), Yen (2026) and UK AI Security Institute (2026b), and the statement on what is new about the word half-life was narrowed.

## References

Adhikari, P., Adhikari, M. and Joshi, B. (2026). The half-life of an open model: an empirical audit of gating, deletion, and licensing mutation in the machine learning commons. *European Journal of Applied Science, Engineering and Technology* 4(5), 51 to 65. https://doi.org/10.59324/ejaset.2026.4%285%29.04

aifoc.us (2026). Model half-life. Blog post, 18 May 2026. https://aifoc.us/model-half-life/

Epoch AI (2026d). Epoch Capabilities Index documentation: changelog (web page), entry of 21 December 2026, accessed 23 December 2026. https://epoch.ai/data/eci-documentation/changelog

Johannsen, M. (2026). The half-life of frontier models. Blog post, 19 October 2026. https://www.micheljohannsen.com/blog/half-life-of-frontier-models

Kasian, I. and Reeves, B. (2026). How far open-weight models trail the frontier. American Compute, 19 December 2026. https://amcompute.com/insights/how-far-open-weight-models-trail-the-frontier

Álvarez, E. and Barry, A. (2026). Updating the Epoch Capabilities Index methodology to use a Bayesian model. Epoch AI report, 4 November 2026. https://epoch.ai/publications/eci-bayesian-methodology

Arbesman, S. (2012). *The Half-Life of Facts: Why Everything We Know Has an Expiration Date.* New York: Current.

Carlini, N., Paleka, D., Dvijotham, K. D., et al. (2024). Stealing part of a production language model. *Proceedings of the 41st International Conference on Machine Learning*, PMLR 235, 5680 to 5705. https://proceedings.mlr.press/v235/carlini24a.html

Cloutier, E., Kan, M., Nanos, J., et al. (2026). Are open models catching up? SemiAnalysis, 21 August 2026. https://newsletter.semianalysis.com/p/are-open-models-catching-up

Commey, D. (2026). Who does withholding delay? A welfare model of open-weight AI release under asymmetric proliferation. arXiv:2607.22957. https://arxiv.org/abs/2607.22957

Cottier, B., You, J., Martemianova, N. and Owen, D. (2024). How far behind are open models? Epoch AI report, 4 November 2024. https://epoch.ai/blog/open-models-report

Cox, D. R. (1972). Regression models and life-tables. *Journal of the Royal Statistical Society, Series B* 34(2), 187 to 220.

Davidson-Pilon, C. (2019). lifelines: survival analysis in Python. *Journal of Open Source Software* 4(40), 1317. https://doi.org/10.21105/joss.01317

Edwards, J. and Emberson, L. (2026). Open models lag state-of-the-art closed models by 4 months. Epoch AI data insight, 29 May 2026. https://epoch.ai/data-insights/open-closed-eci-gap

Emberson, L. (2025). Open-weight models lag state-of-the-art by around 3 months on average. Epoch AI data insight, 30 October 2025. https://epoch.ai/data-insights/open-weights-vs-closed-weights-models

Epoch AI (2026a). Capabilities & benchmarking (data download, including the Epoch Capabilities Index), retrieved 1 December 2026 and, for the later snapshot, 23 December 2026. Creative Commons Attribution licence. https://epoch.ai/benchmarks

Epoch AI (2026b). Epoch Capabilities Index documentation: frequently asked questions (web page), accessed 1 December 2026. https://epoch.ai/data/eci-documentation/faq

Epoch AI (2026c). Data on AI models (all models download), retrieved 1 December 2026. Creative Commons Attribution licence. https://epoch.ai/data/ai-models-documentation

Kaplan, E. L. and Meier, P. (1958). Nonparametric estimation from incomplete observations. *Journal of the American Statistical Association* 53(282), 457 to 481.

Lee, J. and Barry, A. (2026). Open-weight models trail closed models in cyber capabilities by 6 to 7 months. Epoch AI data insight, 16 October 2026. https://epoch.ai/data-insights/open-closed-cyber-eci-gap

Maslej, N., et al. (2025). *The AI Index 2025 Annual Report.* Stanford, CA: Institute for Human-Centered AI, Stanford University. https://hai.stanford.edu/ai-index/2025-ai-index-report

McCandlish, S. (2026). Expanding our safeguards on AI research. Anthropic, 18 December 2026. https://www.anthropic.com/news/expanding-safeguards-ai-research

OpenAI (2025). GPT-5 system card. 13 August 2025. https://cdn.openai.com/gpt-5-system-card.pdf

OpenAI (2026). GPT-5.5 system card. 23 April 2026. https://deploymentsafety.openai.com/gpt-5-5

Ord, T. (2025). Is there a half-life for the success rates of AI agents? arXiv:2505.05115. https://arxiv.org/abs/2505.05115

Paskov, P., Rodriguez, C., Dev, S. and Casper, S. (2026). Open-weight AI models require proportional evaluation approaches. RAND Corporation, May 2026. arXiv:2606.19890. https://arxiv.org/abs/2606.19890

Pilz, K. F., Heim, L. and Brown, N. (2025). Increased compute efficiency and the diffusion of AI capabilities. *Proceedings of the AAAI Conference on Artificial Intelligence* 39(26), 27582 to 27590. https://doi.org/10.1609/aaai.v39i26.34971

Potvin, J. (2026a). [*Labeling Claims by Kind of Support: A Claim Table for Philosophical Writing.*](/research/labeling-claims-by-kind-of-support/) Method note, version 1.0, November 2026. https://doi.org/10.5281/zenodo.24606204

Potvin, J. (2026b). [*The Quantum Advantage Half-Life: How Long Claims of Quantum Advantage Last.*](/research/quantum-advantage-half-life/) Version 1.0, November 2026. https://doi.org/10.5281/zenodo.24665690

Potvin, J. (2026c). [*Universal Inquiry: A Substrate-Neutral Architecture for Finite Inquiry.*](/research/universal-inquiry/) Framework and test plan, version 0.5, November 2026. https://doi.org/10.5281/zenodo.24686666

Raschka, S. (2026). How far behind are open-weight models? Blog post, 3 December 2026. https://sebastianraschka.com/blog/2026/how-far-behind-are-open-weight-models

Somala, V. and Emberson, L. (2025). Frontier AI performance becomes accessible on consumer hardware within a year. Epoch AI data insight, 15 August 2025. https://epoch.ai/data-insights/consumer-gpu-model-gap

Tramèr, F., Zhang, F., Juels, A., Reiter, M. K. and Ristenpart, T. (2016). Stealing machine learning models via prediction APIs. *Proceedings of the 25th USENIX Security Symposium*, 601 to 618.

UK AI Security Institute (2026a). How far behind the frontier are leading open weight models on cyber? 17 July 2026. https://www.aisi.gov.uk/work/how-far-behind-the-frontier-are-leading-open-weight-models-on-cyber

UK AI Security Institute (2026b). Kimi K3.1 Pro performs comparably to Claude Mythos 5 on our new cyber ranges. 8 December 2026. https://www.aisi.gov.uk/work/kimi-k3-1-pro-performs-comparably-to-claude-mythos-5-on-our-new-cyber-ranges

Yen, A. (2026). Frontier AI performance arrives in laptop-sized open models approximately 11 months later. Epoch AI data insight, 22 December 2026. https://epoch.ai/data-insights/laptop-open-models-eci-gap

Zhang, Y. and Xu, Q. (2026). What is a capability lead worth? Leadership, demand, and releases at the AI frontier. arXiv:2612.00902. https://arxiv.org/abs/2612.00902
