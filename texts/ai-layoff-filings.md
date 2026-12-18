---
title: Do Firms That Blame AI for Layoffs Look Weak? Evidence from US SEC Filings, 2023 to 2026
short: Do Firms That Blame AI for Layoffs Look Weak?
kind: Version 1.0, December 2026
date: December 2026
published: 2026-12-17
place: research
also: s-economics
summary: The data do not show that firms naming AI in their layoff filings were financially weaker beforehand, and they cannot rule it out for operating margins.
pdf: ai-layoff-filings.pdf
doi: 10.5281/zenodo.25365647
orcid: https://orcid.org/0009-0000-1700-0435
---

## Abstract

Since 2023 a growing number of US companies have named artificial intelligence as a reason for layoffs. One public claim is that some firms use AI as a cover story for cuts driven by weak demand or past overhiring; another is that firms cut staff to fund AI work while the business is sound. This paper compares the financial profile of AI-naming firms with that of other firms making cuts. It uses the original Form 8-K filings under Item 2.05 (costs of exit or disposal plans, where many restructurings with layoffs are formally reported) returned by two EDGAR full-text searches covering January 2023 to November 2026, under an analysis plan, code, download scripts and coder instructions frozen by SHA-256 before any filing text or financial value was downloaded. Two coders read every filing that mentioned AI and decided whether it names AI as a reason, purpose or enabler of the cut. Both were instances of the same AI model; they agreed on 169 of 170 filings and gave word-for-word the same supporting sentence in 50 of the 63 they both coded yes. Of 927 company-years with an Item 2.05 filing outside finance, 56 named AI. The share rose from 1.8% in 2023 to 21.7% in January to November 2026, and was 15.8% in technology industries against 1.0% elsewhere. In the planned regressions with year and industry fixed effects, AI-naming filers differed from filers that did not mention AI by plus 0.087 log points in prior revenue growth (95% interval minus 0.031 to plus 0.204), minus 0.187 in prior operating margin (minus 0.726 to plus 0.352) and minus 0.021 log points in revenue growth over the following year (minus 0.138 to plus 0.096). All three are inconclusive and decide neither claim, and the same holds after a correction to how the frozen code chose fiscal years, found by an independent rebuild. No planned estimate read “lower”, and the prior-growth interval excludes a shortfall of 0.05 or more. A planned rank-based comparison without industry or year controls showed higher prior margins for AI-naming filers, but in exploratory comparisons within the same industry and year that difference disappeared (minus 0.009), while prior growth stayed slightly higher (about 0.05, at the smallest difference of interest, and not robust). The data do not show that firms naming AI in their layoff filings were financially weaker beforehand, and they cannot rule it out for operating margins.

**Keywords:** artificial intelligence; layoffs; AI washing; restructuring; SEC filings; Form 8-K; Item 2.05; corporate disclosure; preregistration

**Suggested citation:** Potvin, J. (2026). *Do Firms That Blame AI for Layoffs Look Weak? Evidence from US SEC Filings, 2023 to 2026.* Version 1.0, December 2026. https://doi.org/10.5281/zenodo.25365647

**Method.** I check each claim only against logic, mathematics, measured evidence or the published record, and I label it by the kind of support it has: Evidence, Logic, Distinction, Conditional or Open. The question, frame, coding rules, measures, smallest differences of interest, reading rules, sensitivity analyses, analysis code and download scripts were written and frozen by SHA-256 before any filing text or company financial value was downloaded. A second analyst, working from the plan alone, rebuilt every estimate with separate code, and an adversarial reviewer checked the draft against the data; I checked the reviewer’s main findings with separate code and report them in section 5. Changes made afterwards are listed and dated; analyses not in the plan are labelled exploratory. The claim table lists the main claims with their labels; the labeling method is described in Potvin (2026a). The paper is part of the Universal Inquiry research program (Potvin 2026b).

**Sources.** The question was posed in the Universal Inquiry program in late 2026 after press reports that firms were blaming AI for layoffs. Data come from the US Securities and Exchange Commission’s EDGAR system; prior work is credited where it is used. Searches were run from 3 to 7 December 2026.

*When a company says AI is behind its layoffs, was it doing badly before?*

## 1. The question

In 2025 and 2026 artificial intelligence became one of the most cited reasons for announced US job cuts (Challenger, Gray & Christmas 2023 to 2026). Two claims about these announcements make opposite predictions about the firms that make them. The cover-story claim (Oxford Economics 2026; Forrester 2026) is that some firms name AI to present cuts driven by weak demand or past overhiring as forward-looking; it predicts that AI-naming firms were financially weaker before the announcement than other firms making cuts. The reallocation claim, made in many of the filings themselves, is that firms cut staff to pay for AI work while the business is sound; it predicts that AI-naming firms were not weaker. This paper does not adopt either claim. It measures which financial profile the AI-naming firms had. It cannot measure motives.

## 2. Data and the fixed plan

The plan, code, tests, download scripts and coder instructions were frozen with SHA-256 hashes at 2026-12-07T00:35:26Z, before any filing text or company financial value was downloaded (prereg.md). The frame list (EDGAR search metadata for 1,467 filings: identifiers, dates, item lists and industry codes) had been downloaded two minutes earlier; before the freeze I had looked only at monthly hit counts and the fact that results carry an item list. Press reports about individual companies had been read during the novelty check.

**Frame.** A US-listed domestic company that commits to an exit or disposal plan with material charges, such as a restructuring with severance, must report it on Form 8-K under Item 2.05. Many layoffs are formally reported there, though cuts without material exit charges are not, and foreign private issuers do not file Form 8-K. The frame is the original Form 8-Ks (amendments dropped) filed from 1 January 2023 to 30 November 2026 whose EDGAR item list includes Item 2.05, as returned by EDGAR full-text search, one calendar month at a time and every results page, for two phrases: “exit or disposal” and “Item 2.05”. The union held 1,467 search results, of which 1,219 were original Form 8-Ks listing Item 2.05; completeness was not checked against another source of item lists.

Each filing is assigned to the first company listed on it (or the next listed company if the first has no annual revenue in the XBRL data), with that company’s SIC industry code. Companies in finance, insurance and real estate (SIC 6000 to 6799) and filings with no SIC were dropped, because their revenue lines are not comparable with other industries, leaving 1,169 filings. Filings were kept only if their text uses a workforce term (severance, workforce, headcount, reduction in force, layoff, laid off), leaving 1,052; a sensitivity analysis drops this restriction. A company can file several Item 2.05 reports in a year, so the unit of analysis is the company-year: the earliest AI-naming filing if there is one, otherwise the earliest filing that mentions AI without naming it as a reason, otherwise the earliest filing. This gives 927 company-years in 706 companies.

**Finding where AI is named.** For each filing, the main 8-K document and every exhibit numbered 99 (press releases and letters attached to the filing) were downloaded and converted to plain text; all 2,101 documents were retrieved. A fixed pattern flagged any mention of AI (“artificial intelligence”, “machine learning”, “generative”, “large language model”, “agentic”, “intelligence tools”, and the whole words AI, A.I., GenAI, LLM). Filings with no match were coded “no mention” automatically. Each of the 170 flagged filings became a coding packet: the Item 2.05 section plus each line mentioning AI with one line either side. Two coders, working separately and without access to the study’s financial data, answered whether the filing says or clearly implies that AI is a reason for, a purpose of, or an enabler of the reported action, and if so whether AI does work so that fewer people are needed (“substitution”), whether the action frees money or attention for AI (“reallocation”), or both; each yes had to be supported by a sentence copied from the packet. About one packet in six quoted the filing’s own revenue or profit figures, so the coders were not blind to every financial fact. A third coder, blind to the first two, coded the one packet where they disagreed. A filing coded yes is “AI-named”; a flagged filing coded no is “mention only”.

**Financial measures.** Revenue and operating income came from the SEC’s XBRL company facts, using annual figures from 10-K reports (periods of 350 to 380 days); all 810 companies’ facts were retrieved. Year t0 is the latest fiscal year ending on or before the filing date (see section 5 for a correction to how the frozen code found it); t-1 and t+1 are the years before and after. The outcomes are prior growth g0 = ln(revenue t0 / revenue t-1), prior operating margin m0 = operating income t0 / revenue t0, and following-year growth g1 = ln(revenue t+1 / revenue t0), taken where possible from the single annual report that shows both years side by side. Companies with revenue below USD 10 million in t0 were excluded, and each outcome was winsorized at its 1st and 99th percentiles.

**Comparison and reading rule.** The primary comparison is AI-named company-years against no-mention company-years. Each outcome was regressed on an AI-named indicator with filing-year and two-digit SIC fixed effects, with standard errors clustered by company and a 95% interval from the t distribution. The smallest difference of interest (SESOI) is 0.05 for each outcome (0.05 log points of growth, or 5 points of margin). A result reads “meaningfully lower” if the interval is entirely below zero and the estimate is at or below minus 0.05; “lower, smaller than the SESOI” if the interval is below zero but the estimate is above minus 0.05; the mirror readings for higher; “no meaningful difference” if the interval lies inside minus 0.05 to 0.05; otherwise “inconclusive”. For prior growth and margin, “meaningfully lower” matches the cover-story prediction, “no meaningful difference” or a “higher” reading contradicts it, and “inconclusive” decides neither claim. Following-year growth has no prediction from either claim. The plan states that only the primary results describe what the data show.

## 3. Results

**Coding.** The two coders agreed on all 170 packets but one, on both whether AI was named and the type (Cohen’s kappa 0.99 for the four categories). The third coder coded the disputed filing “no”. In all, 63 filings named AI as a reason (33 reallocation, 27 substitution, 3 both) and 107 were coded “no”; at least 17 of the 107 matched the screen only through words such as “regenerative” and do not mention AI at all. Five of the 63 left the frame (four through the finance exclusion, one through the workforce restriction), and several firms named AI more than once in a year, which leaves 56 AI-naming company-years. Both first coders were instances of the same AI model, and in 50 of the 63 packets they both coded yes they gave word-for-word the same supporting sentence, so their agreement shows that one model applies the rules consistently, not that independent readers would agree as closely.

**Table 1. Item 2.05 filings and company-years by calendar year.**

| Year | Filings | Company-years | AI-named | Mention only | No mention | AI-named share | AI-named by type |
|---|---|---|---|---|---|---|---|
| 2023 | 440 | 329 | 6 | 20 | 303 | 1.8% | 5 reallocation, 1 substitution |
| 2024 | 335 | 259 | 6 | 25 | 228 | 2.3% | 5 reallocation, 1 substitution |
| 2025 | 255 | 196 | 13 | 27 | 156 | 6.6% | 5 reallocation, 6 substitution, 2 both |
| 2026 (Jan-Nov) | 189 | 143 | 31 | 19 | 93 | 21.7% | 16 reallocation, 14 substitution, 1 both |
| All | 1,219 | 927 | 56 | 91 | 780 | 6.0% | 31 reallocation, 22 substitution, 3 both |

Filings are all frame filings before the industry and workforce restrictions; company-years are after them.

**By industry.** In technology industries (two-digit SIC 35, 36, 48 and 73), 50 of 317 company-years named AI (15.8%); in all other industries, 6 of 610 (1.0%). Forty of the 56 were in SIC 73, business services, which includes software.

**Table 2. AI-named against no-mention company-years (planned regression; estimates in units of the outcome).**

| Outcome | Estimate (95% interval), as frozen | After fiscal-year correction | AI-named / no mention (corrected) | Medians, AI-named / no mention (corrected) | Reading |
|---|---|---|---|---|---|
| H1: prior revenue growth, g0 | 0.087 (minus 0.031 to 0.204) | 0.095 (minus 0.021 to 0.212) | 56 / 561 | 0.105 / 0.040 | inconclusive |
| H2: prior operating margin, m0 | minus 0.187 (minus 0.726 to 0.352) | minus 0.185 (minus 0.728 to 0.358) | 54 / 540 | 0.006 / minus 0.120 | inconclusive |
| H3: following-year growth, g1 | minus 0.021 (minus 0.138 to 0.096) | unchanged | 28 / 425 | 0.094 / minus 0.005 | inconclusive |

Company clusters after correction: 482, 468 and 374 (as frozen: 486, 473 and 374). Few companies have a following fiscal year yet: only 4 of the 31 AI-naming company-years of 2026 enter H3.

**Table 3. Planned sensitivity analyses (estimate and reading, after the fiscal-year correction).**

| Analysis | g0 | m0 | g1 |
|---|---|---|---|
| a. Mention-only added to comparison | 0.094, inconclusive | minus 0.139, inconclusive | minus 0.031, inconclusive |
| b. AI named inside Item 2.05 (23 / 22 / 11 AI-named) | 0.023, inconclusive | 0.183, inconclusive | 0.067, inconclusive |
| c. Substitution or both only (25 / 23 / 11) | 0.009, inconclusive | 0.150, inconclusive | minus 0.117, inconclusive |
| d. Rank-based median difference, no fixed effects | 0.052 (0.007 to 0.097), meaningfully higher | 0.119 (0.036 to 0.222), meaningfully higher | 0.068 (minus 0.008 to 0.128), inconclusive |
| e. SIC division fixed effects | 0.086, inconclusive | 0.142, inconclusive | minus 0.026, inconclusive |
| f. No workforce restriction | 0.085, inconclusive | minus 0.188, inconclusive | minus 0.019, inconclusive |
| g. Log revenue as size control | 0.118 (0.005 to 0.231), meaningfully higher | minus 0.375 (minus 0.817 to 0.067), inconclusive | minus 0.034, inconclusive |
| h. One episode per company | 0.090, inconclusive | minus 0.433, inconclusive | minus 0.003, inconclusive |

As frozen, the code gave the same readings except g with g0: 0.112 (minus 0.001 to 0.224), inconclusive. The rank-based g0 estimate (0.052) clears the SESOI by 0.002.

**Table 4. Exploratory checks added after review (not in the plan; fiscal years corrected).**

| Check | g0 | m0 |
|---|---|---|
| Rank-based difference within the same two-digit SIC and filing year | 0.055 | minus 0.009 |
| Median of AI-named / median of no-mention reweighted to the AI-named industry-year mix | 0.105 / 0.076 | 0.006 / minus 0.001 |
| Rank-based, SIC 73 only (40 AI-named) | 0.006 (minus 0.048 to 0.055), inconclusive | 0.145 (0.052 to 0.258), meaningfully higher |
| Rank-based, one episode per company | 0.039 (minus 0.009 to 0.087), inconclusive | |
| Rank-based, without the AI-named firm with margin minus 12.15 | 0.047 (0.002 to 0.092), smaller than the SESOI | |
| Regression, without that firm | | 0.051 (minus 0.249 to 0.351), inconclusive |
| Regression and rank-based, eight weakest AI codings recoded “no” | 0.046 and 0.046, both inconclusive | |

## 4. What the results show

**AI as a stated reason became common in 2026, and mostly in technology firms.** One Item 2.05 filer in fifty named AI in 2023 and 2024; one in five did in the first eleven months of 2026. Reallocation (cutting to fund AI) and substitution (AI doing the work) were about equally common in 2026.

**The planned tests decide neither claim.** All three primary readings are inconclusive, which the plan maps to deciding neither claim. No planned estimate read “lower”. The prior-growth interval excludes a shortfall of 0.05 or more (its lower end is minus 0.031 as frozen and minus 0.021 after correction), which counts against a material growth shortfall, but the plan’s rule reads it as inconclusive because the interval also reaches large advantages. The margin test is weak: with a standard error of about 0.28, even a true shortfall of 0.05 would rarely be detected. Its negative point estimate comes from one AI-named firm with a margin of minus 12.15, whose coding both coders flagged as borderline (it listed AI software among its products); without it the estimate is plus 0.051 (Table 4). Several other margin estimates also lean negative (size control minus 0.375, one episode per company minus 0.433), with intervals that include zero.

**The rank-based margin advantage is industry and year composition.** The planned rank-based comparison has no industry or year controls. AI-naming filers are concentrated in software and in 2026 (55% of them against 12% of comparison filers), while the comparison group includes many loss-making drug and biotech companies. Compared within the same industry and year, the margin difference is minus 0.009; reweighting the comparison filers to the AI-naming filers’ industry-year mix moves their median margin from minus 0.120 to minus 0.001, against 0.006 for AI-naming filers (Table 4). Within software alone the difference remains, because AI-naming software firms filed later, mostly in 2026, than other software filers. So the rank-based margin result does not show that AI-naming firms were more profitable than comparable firms.

**Prior growth: slightly higher, not robust.** Within the same industry and year, AI-naming filers’ prior growth was higher by about 0.055, and the reweighted medians differ by 0.03. These sit at or below the SESOI, and the rank-based reading changes with single choices: one episode per company, dropping the one borderline firm, recoding the eight weakest AI codings, or restricting to software each make it smaller than the SESOI or inconclusive (Table 4).

**Limits of the coding.** Eight AI-named codings tie AI to the cut only through market context or product descriptions (for example a firm that listed “advancing our AI software” among its products); they include the most extreme outcomes, and recoding them to “no” lowers the prior-growth estimates (Table 4). Filings in which competitors’ AI hurt demand were coded “no” unless they also tied the cut to the firm’s own AI use: an education company’s 2024 filing and one of its 2025 filings, which blamed students’ turn to generative AI tools, were coded “no”, while another 2025 filing by the same company, which also cited its own continued investment in AI, was coded “substitution”. The frozen scheme had no category for AI as a cause of lost demand. Such firms are weak by construction, so leaving them out of the AI-named group works against finding AI-naming firms weaker. Coders could see figures quoted in about one packet in six.

**Limits of the samples.** Prior growth was available for all 56 AI-naming company-years but missing for 219 of the 780 no-mention company-years (28%), mostly firms without two years of XBRL revenue, so the two samples are selected differently. Twelve companies enter the prior-growth sample twice with the same fiscal year and identical outcomes (24 company-years), which the planned rank-based interval treats as independent. Some layoff filings came shortly after a fiscal year end, so that year’s margin may include the plan’s own charges.

**What this does not show.** The test is about financial profiles of firms that file Item 2.05 reports; it says nothing about whether AI did or will do the work of the people let go, or about motives.

## 5. Robustness and the data check

**Second analyst.** A second analyst, given the plan, the coder instructions and the downloaded data but not the code or any result, rebuilt every number with separate code (second/). The 927 company-years, their exposure groups and every descriptive count agreed exactly. One difference was found: the frozen code took fiscal-year ends from revenue facts only, so for five prior-growth and six margin observations among comparison company-years whose companies’ revenue tags had stopped, the “prior” fiscal year ended 3.5 to 11.0 years before the layoff filing. The second analyst took ends from all annual facts, so these drop out for lack of revenue in the latest year. A year ending up to 11 years before the announcement does not answer the plan’s question, so the corrected version is reported beside the frozen one (explore_fiscal.py reruns the frozen code with only this change). After the correction all 27 estimates and intervals agreed with the second analyst’s to within 0.0004, and every reading agreed (check/comparison_second.md). Ten comparison company-years still use a year that ended 402 to 466 days before the filing because no later annual facts were filed; dropping them changes no reading.

**Adversarial review.** The reviewer reproduced every result from the raw files and confirmed every number in the draft but one rounding. Its main findings, which I checked with separate code (verify_review.py, verify_review2.py), were that the rank-based margin result is industry and year composition, that the prior-growth reading is fragile, that the margin regression’s sign comes from one firm, and that the coding is weaker than first described; the text above was corrected accordingly (review/review_ailayoffs.md; review/response_to_review.md).

**Other checks.** A screen requiring whole words (so that “regenerative” no longer matches) changes no reading. Two large filers report no operating-income figure and have no margin.

## 6. Fixes tested elsewhere, and a tool from this study

The concern behind the cover-story claim is that firms may give investors and workers a misleading reason for cuts. Two measures aimed at that problem have been tried, and their record is short.

- **Mandatory disclosure in layoff notices.** Since March 2025 New York’s WARN notice form has asked employers whether “technological innovation or automation” contributed to a mass layoff and, if so, which technology. In its first year more than 160 companies filed WARN notices in the state and none attributed layoffs to technological innovation or automation (National Law Review 2026; Bloomberg Law 2026); a later count of 290 New York notices found one that did (Noor 2026). Two more states have since legislated: from 1 October 2026 Connecticut requires employers giving federal WARN notice to tell its Department of Labor whether the layoffs are related to AI or another technological change (Connecticut SB 5, signed May 2026), and from 1 January 2027 California requires Cal/WARN notices for layoffs caused in whole or in substantial part by AI or other automated technology to say so and to give the numbers, jobs and technology involved (California SB 951, signed 30 September 2026). No evaluation of these laws exists yet. In the same period, firms in this study named AI as a reason in their federal securities filings (Table 1). The two cover different firms and different legal duties, so they cannot be matched here, but the contrast shows that a checkbox on a labour notice and a sentence in an investor filing need not tell the same story.
- **Enforcement against false AI claims.** In March 2024 the SEC settled charges against two investment advisers, Delphia and Global Predictions, for false and misleading statements about their use of AI, with civil penalties of USD 225,000 and 175,000 (SEC 2024). These cases concerned claims about products, not about layoffs; I found no published evaluation of their effect.

The study releases a tool (tool/aicheck.py). Given a filing as HTML or text, it converts it to text, applies the frozen AI screen and workforce test, and builds the same short packet a coder reads; the coding itself is done by a person with the released coder instructions. Given a company’s SEC identifier, it shows each of the company’s company-years in the released table (results/explore_fiscal_episodes.csv) with its prior growth and margin and their percentiles among other filers of the same industry and year. A journalist, analyst or regulator who reads an AI-linked layoff announcement can check, with the study’s rules, whether the filing names AI as a reason and how the firm’s recent numbers compare with its peers’.

## 7. What’s new here

Counts of AI-attributed job cuts (Challenger, Gray & Christmas), surveys of managers (Resume.org, as reported by HR Dive 2026), workforce data (Revelio Labs 2026), counts of AI-naming filings (Cuofano 2026) and margins of firms that linked layoffs to AI (Read Uncut 2026) already exist. What this paper adds is the combination:

- a frame fixed in advance from firms’ own legal disclosures: the Item 2.05 filings returned by two full-text searches over four years, not a list of announcements;
- AI attribution coded without the study’s financial data, with a supporting sentence for every yes, and split into substitution and reallocation;
- a comparison group of filers that made cuts without mentioning AI, within the same industry and year;
- financial outcomes from the same firms’ annual XBRL data, under a plan, code and download scripts frozen before any text or number was downloaded, with an independent rebuild and an adversarial review whose findings changed the reading of the sensitivity results.

## Related work, and what stays open

Challenger, Gray & Christmas count announced US job cuts by the reason employers give and have tracked AI since 2023. Oxford Economics (2026), as reported by Fortune, suggested that some firms present cuts driven by weak demand or overhiring as AI-driven, and noted that AI was given as the reason for about 55,000 US cuts in the first eleven months of 2025, a small share of the total. Forrester (2026) described “AI washing” of layoffs at firms without mature AI applications. In a Resume.org survey of 1,000 US hiring managers, 59% said they frame layoffs or hiring slowdowns as AI-driven because it plays better with stakeholders (HR Dive 2026). Revelio Labs (2026), using workforce profiles, found that firms that blamed AI for layoffs had grown AI roles more slowly than matched peers while cutting other staff. Cuofano (2026) counted 35 companies whose 2026 Item 2.05 filings were returned by full-text searches for AI terms, 12 of which named AI in the Item 2.05 section itself. Read Uncut (2026) followed 32 companies that publicly linked major layoffs to AI and found that more saw margins decline than improve, without a comparison group. Gallup (2026) found that about 1% of laid-off US workers named AI or automation as the main cause, and the Yale Budget Lab (2026) found no broad AI-driven disruption in aggregate labour data. Wen and Guo (2026) measured AI washing among Chinese listed firms from 2018 to mid-2025 and its consequences in the capital market. Noor (2026) set out the claim that firms use AI narratives to mask offshoring, recession cost-cutting and post-pandemic restructuring, with case studies and a count of New York WARN notices, and Jefferson and Velasco (2026) analysed conflicting explanations for AI-linked layoffs in state notices and investor statements as possible evidence of pretext; neither compares filers’ finances. What stays open is whether the work of the people let go was in fact taken over by AI, and how AI-naming firms perform over several years.

## 8. What would change this

- **More years of outcomes.** Most AI-naming filings are from 2026, so few have a following fiscal year; another two years of 10-K data would test H3 properly.
- **A larger, better-matched comparison.** Matching each AI-naming filer to non-AI filers of the same industry, year and size, planned in advance, would test prior margins with the power that the primary regression lacks.
- **A category for AI as a cause of lost demand,** and coding of all layoff announcements, not only Item 2.05 filings.
- **Workforce and AI spending data.** Headcount by role and capital spending on AI, by firm, would test whether cuts were followed by AI investment (reallocation) or by AI doing the work (substitution).
- **Independent human coders.** Coding by people, or by different models, would test whether the agreement depends on the coders being the same model.

## How each claim stands

| # | Claim | Label |
|---|---|---|
| 1 | Of 927 US non-financial company-years with an Item 2.05 filing from January 2023 to November 2026, 56 named AI as a reason of the substitution or reallocation kind. | Evidence |
| 2 | The share rose from 1.8% in 2023 to 21.7% in January to November 2026, and was 15.8% in technology industries against 1.0% elsewhere. | Evidence |
| 3 | With year and industry fixed effects, AI-naming filers’ prior revenue growth, prior operating margin and following-year growth were inconclusive against filers that did not mention AI; the planned tests decide neither claim. | Evidence |
| 4 | No planned estimate read “lower”, and the prior-growth interval excludes a shortfall of 0.05 or more. | Evidence |
| 5 | The rank-based advantage in prior margins disappears within the same industry and year. | Evidence |
| 6 | A firm’s financial profile does not reveal why it named AI. | Distinction |
| 7 | AI can be a reason for layoffs by reducing demand for a firm’s products, which neither substitution nor reallocation covers. | Logic |
| 8 | The primary margin test could not reliably detect a material shortfall, because its standard error is more than five times the SESOI. | Logic |
| 9 | Whether the work of the people let go was taken over by AI. | Open |

## Conclusion

Firms that told the SEC that AI was behind their layoffs became far more common in 2026, mostly in software. The planned tests cannot say whether they were weaker or stronger than other firms making cuts: no planned estimate showed them behind, their prior growth was not materially lower, and compared with firms in the same industry and year their margins were about the same. A first impression that they were more profitable came from comparing software firms in 2026 with a broader group of earlier and more often loss-making filers. A financial profile cannot show a motive, and the margin test was too weak to rule out a shortfall.

## Changes after the plan, with dates

- 7 December 2026: the filing texts were saved as a plain map from document to text, the format pipeline.py reads, extracted in the browser from the output of collect_text.js; the saved file’s name differs from the one in collect_text.js. Content is unchanged (later decision).
- 7 December 2026: the coding-scheme gap for AI as a cause of lower demand is reported as a limit; the frozen scheme was not changed.
- 7 December 2026: after the second analyst’s comparison, fiscal-year ends were taken from all downloaded annual facts instead of revenue facts only (explore_fiscal.py), because the frozen code had used years ending 3.5 to 11.0 years before the filing for five prior-growth and six margin observations. Results with and without the correction are both reported; no primary reading changed.
- 7 December 2026, after the adversarial review: exploratory checks added (Table 4; verify_review.py, verify_review2.py); the reading of the rank-based results corrected; statements that AI-naming firms were not weaker replaced by the plan’s reading; the coding described with its same-model, identical-sentence, financial-figures and borderline-case limits; the frame described more exactly; the sample-selection and repeated-observation limits added; claim 8 rewritten; references corrected (Wen and Guo 2026, Read Uncut, Cuofano, Gallup, Forrester); the tool extended (HTML conversion, broader heading pattern, peers exclude the company itself). Pre-review text kept as body_v1.0_prereview.md.
- 18 December 2026, publication-day checks (check/pubday_2026-12-18.md): credits added (Noor 2026; Jefferson and Velasco 2026); Section 6 updated with the later New York count and the Connecticut and California disclosure laws. December 2026 filings are outside the frozen frame. No estimate or reading changed.

## References

Bloomberg Law (2026). AI-related layoffs test New York’s ability to track job losses. 10 March 2026. https://news.bloomberglaw.com/daily-labor-report/ai-related-layoffs-test-new-yorks-ability-to-track-job-losses

California SB 951 (2026). Employment: technological displacement: notice. Chapter 860, Statutes of 2026, signed 30 September 2026; summary in National Law Review, 9 October 2026. https://natlawreview.com/article/california-amends-calwarn-act-require-ai-and-automation-disclosures-layoff-notices

Challenger, Gray & Christmas (2023 to 2026). Job cuts reports. https://www.challengergray.com/blog/category/job-cuts/

Connecticut SB 5 (2026). Connecticut Artificial Intelligence Responsibility and Transparency Act, signed May 2026; WARN disclosure from 1 October 2026; summary in Epstein Becker Green, Workforce Bulletin, 8 June 2026. https://www.ebglaw.com/workforce-bulletin/connecticut-joins-growing-number-of-states-regulating-workplace-ai-and-mandating-notice-for-certain-ai-uses-as-well-as-imposing-new-disclosure-requirements-for-certain-reductions-in-force

Cuofano, G. (2026). AI: 12 firms named AI in layoff filings; charges run up to $1.6B. *FourWeekMBA*, 6 November 2026. https://fourweekmba.com/ai-12-firms-named-ai-in-layoff-filings-charges-run-up-to-1-6b/

Forrester (2026). Forrester: AI-led job disruption will escalate while fears of a job apocalypse are overstated. Press release, 13 January 2026. https://www.businesswire.com/news/home/20260113384393/en/Forrester-AI-Led-Job-Disruption-Will-Escalate-While-Fears-Of-A-Job-Apocalypse-Are-Overstated

Gallup (2026). Workers continue to report downsizing. https://www.gallup.com/workplace/711287/workers-continue-report-downsizing.aspx

HR Dive (2026). Report on the Resume.org survey of hiring managers. https://www.hrdive.com/news/companies-hiring-and-firing-2026/809286/

Jefferson, J. and Velasco, F. (2026). The stated reason: AI-attributed layoffs, WARN disclosure, and inconsistent explanations as evidence of pretext. Preprint, Zenodo, 29 November 2026. https://doi.org/10.5281/zenodo.24641478

National Law Review (2026). New York WARN Act: no AI-related layoffs reported in first year after adding AI-related disclosure. https://natlawreview.com/article/new-york-warn-act-no-ai-related-layoffs-reported-first-year-adding-ai-related

Noor, J. (2026). AI washing: how firms use artificial intelligence narratives to mask offshoring, recessionary cost-cutting, and post-pandemic restructuring. SSRN 6523802 (posted 19 May 2026, revised 21 November 2026). https://papers.ssrn.com/sol3/papers.cfm?abstract_id=6523802

Oxford Economics (2026). Research briefing on AI and job losses, as reported by Fortune, 7 January 2026. https://fortune.com/2026/01/07/ai-layoffs-convenient-corporate-fiction-true-false-oxford-economics-productivity/

Potvin, J. (2026a). [*Labeling Claims by Kind of Support: A Claim Table for Philosophical Writing.*](/research/labeling-claims-by-kind-of-support/) Method note, version 1.0, November 2026. https://doi.org/10.5281/zenodo.24606204

Potvin, J. (2026b). [*Universal Inquiry: A Substrate-Neutral Architecture for Finite Inquiry.*](/research/universal-inquiry/) Framework and test plan, version 0.5, November 2026. https://doi.org/10.5281/zenodo.24686666

Read Uncut (2026). The AI layoff receipts. https://readuncut.com/the-ai-layoff-receipts/

Revelio Labs (2026). Lawrence, N. Is AI just a scapegoat for layoffs? August 2026, updated November 2026. https://www.reveliolabs.com/news/ai-and-work/is-ai-just-a-scapegoat-for-layoffs

SEC (2024). SEC charges two investment advisers with making false and misleading statements about their use of artificial intelligence. Press release 2024-36, 18 March 2024. https://www.sec.gov/newsroom/press-releases/2024-36

Wen, Z. and Guo, J. (2026). Talk, walk, and market response: multimodal measurement of AI washing and its capital market consequences in China. arXiv 2604.16367. https://arxiv.org/abs/2604.16367

Yale Budget Lab (2026), as reported by Fortune, 2 February 2026. https://fortune.com/2026/02/02/ai-labor-market-yale-budget-lab-ai-washing/
