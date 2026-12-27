---
title: Does an Easy Life Remove the Drive to Work? A Preregistered Synthesis of Contrafreeloading in Domesticated and Wild Animals, with Evidence from People and AI Agents
short: Does an Easy Life Remove the Drive to Work?
kind: Version 1.0, December 2026
date: December 2026
published: 2026-12-23
place: research
also: s-psychology
summary: When an animal no longer has to work for food, does it still choose to?
pdf: easy-life.pdf
doi: 10.5281/zenodo.25400878
orcid: https://orcid.org/0009-0000-1700-0435
---

## Abstract

Many animals take food that needs effort even when the same food lies free beside it. This behavior is called contrafreeloading. Domestication removed most foraging effort from many species over many generations. Did it also remove the tendency to choose effort? This paper tests that with a synthesis whose search, coding rules, analysis code and tests were frozen by SHA-256 before any study was screened. The outcome is the share of food (or another reward) an animal took from the effortful source when the identical reward was free. Each of 55 studies was coded in two separate automated passes. The final data hold 64 groups from 21 non-human species (12 wild, 8 domesticated and one edge case) and three studies of children. Domesticated species took a smaller share than wild species by 0.06 (95% interval minus 0.20 to 0.09). Under the reading rules fixed in advance this is inconclusive: the data neither show a drop nor rule out one of the size the plan treated as meaningful (0.10). The same reading held in every planned sensitivity analysis (estimates minus 0.11 to minus 0.03), in every leave-one-species-out run of the final data (minus 0.09 to minus 0.02) and under each extractor’s coding. The direction is not robust: in an exploratory run without five small studies that the second extractor flagged, the estimate was plus 0.04 (minus 0.11 to 0.18). Comparisons of a wild ancestor with its domestic forms could not be pooled, because the studies that measure this (red junglefowl against White Leghorn hens) are paywalled. Two studies compared domestic lines differing in selection for production and pointed in opposite directions. In 17 of 21 species the average share from the effortful source was below one half. In an exploratory comparison within single laboratory rat studies, groups of one strain that differed in housing, rearing or training differed by 0.19 to 0.58, in directions that were not consistent between studies. Children took 0.62 to 0.86 of their rewards by working. This test cannot cover AI agents, so the paper reports four studies of language-model agents given no task, or a choice between less and more work. In one, all 18 runs of six models set themselves projects or lines of inquiry. In another, 18.7% of 1,800 open-ended runs across ten models produced a self-chosen task or artifact (counting template files), with models ranging from 0% to 90%. In a third, agents placed on a simulated island set themselves activities for up to 30 hours. In a fourth, models offered a short or a long version of the same task chose the short one more often when the task was tedious than when it was creative. This evidence does not settle whether generations of easy food reduce the drive to work.

**Keywords:** contrafreeloading; domestication; effort; foraging; intrinsic motivation; meta-analysis; preregistration; animal welfare; AI agents; goal generation

**Suggested citation:** Potvin, J. (2026). *Does an Easy Life Remove the Drive to Work? A Preregistered Synthesis of Contrafreeloading in Domesticated and Wild Animals, with Evidence from People and AI Agents.* Version 1.0, December 2026. https://doi.org/10.5281/zenodo.25400878

**Method.** I check each claim only against logic, mathematics, measured evidence or the published record, and I label it by the kind of support it has: Evidence, Logic, Distinction, Conditional or Open. The search, eligibility rules, outcome, domestication coding, hypotheses, reading rules and analysis code were written and frozen by SHA-256 before any study was screened or any outcome value extracted; what had been read before freezing is listed in the plan. The search, screening, extraction, analysis and adversarial reviews were all done by automated runs of an AI model with written instructions. Where this paper says extractor or reviewer, it means such a run, not a person. Every study was coded by a second extractor that did not see the first extractor’s values. The runs used the same model, so agreement between them shows that the procedure repeats, not that people judging separately would agree. No person has independently checked the values. Changes made afterwards are listed and dated. The claim table lists the main claims with their labels; the labeling method is described in Potvin (2026a). The paper is part of the Universal Inquiry research program (Potvin 2026b).

**Sources.** The question was posed in the Universal Inquiry program in December 2026, as part of a line of work on effort and self-set goals across animals, people and AI. Data were extracted from the published studies and theses listed in the references. Prior work was searched on 2 December 2026 and again on 18 and 23 December 2026.

*When an animal no longer has to work for food, does it still choose to?*

In 1963 Jensen gave rats that had been trained to press a lever for food a cup of the same food. Rats that had made enough presses went on pressing for much of what they ate (Jensen 1963). The behavior, later named contrafreeloading, has been reported in many species, from rats, pigeons and starlings to parrots, primates, bears and giraffes. It has stayed puzzling because it runs against the expectation that animals minimize effort for a given gain (Osborne 1977; Inglis, Forkman and Lazarus 1997). The domestic cat has been described as the exception (Inglis et al. 1997; Delgado, Han and Bain 2022).

Domestication is a long natural experiment on effort. Over many generations people supplied food to domestic animals, and in some lines selected them for producing eggs, meat, milk or growth. If the tendency to choose effort helps an animal gather information about uncertain food (Inglis et al. 1997), then generations of reliable food might weaken it, and selection for production might weaken it further by moving resources from search to output. Single studies point that way: red junglefowl contrafreeloaded more than White Leghorn layers (Lindqvist 2008), and high-laying hen lines less than low-laying lines (Höhne et al. 2023). As far as the searches found, no study has asked the question across species.

## 1. The question and its parts

- **H1, across species.** Do domesticated species take a smaller share of food from the effortful source than non-domesticated species?
- **H2, within lineage.** In studies that test a wild ancestor beside its domestic forms, do the domestic forms take a smaller share?
- **H3, production.** In studies of domestic lines that differ in selection for production, do production-selected lines take a smaller share?

The paper then sets the animal result beside the evidence on people and on AI agents given no task. That evidence is described, not tested.

## 2. Data and the fixed plan

The plan, the analysis code and its tests were frozen together by SHA-256 on 2 December 2026 before screening (prereg.md, friction.py, test_friction.py; hashes in FROZEN_SHA256.txt). The plan’s search had four steps: PubMed (40 records), the reference lists of key reviews and papers, 20 web searches by taxon, and forward citations of key papers. The first draft rested on PubMed and part of the reference lists; the review (section 6) found that the other steps had not been run. They were run the same day and documented (check/search_steps_2_to_4.md: 120 new records). Of 89 candidates sought in full text, 37 could be read (24 included, 13 excluded) and 52 could not be reached. Seven of the added studies, master’s theses from one laboratory, came from a title search of a bibliographic database outside the planned steps. This is a change to the plan; without them the result is the same (section 6).

A study was eligible if animals could choose, in the same session, between a reward that was freely available and the identical reward that required effort (an operant response, searching or digging, a puzzle, a closed container or another task), with the free option available throughout, and if it reported a quantitative share.

**Outcome.** The share p of the reward taken from the effortful source, by priority: intake, then choices, then time. **Condition.** For each line in each study, the condition with the least food deprivation, then the least pre-training on the effort task, then the first test session or block; the pooled value only if that is all that is reported. **Spread.** Reported SE, then SD over the square root of n, then interval width over 3.92, then individual values; otherwise an imputed SD (the median of the SDs that could be derived from reported SEs, SDs, intervals or individual values, 0.23 in the final data, used for 23 of 64 groups), with every SE floored at 0.02. **Status.** Domesticated, edge case (here the budgerigar, coded domesticated in the main analysis and dropped in a sensitivity analysis) and not domesticated were fixed by species before screening; humans were set aside. The guppies in one study are an ornamental strain, but they count as wild because the guppy is not on the plan’s list.

**Analysis.** Groups within a species were combined by inverse-variance weights. H1 is the slope of a random-effects meta-regression of species means on a domesticated indicator. H2 and H3 pool within-study differences by DerSimonian and Laird random effects. **Reading rules.** The smallest difference of interest is 0.10. Support: estimate at or below minus 0.10 with the upper 95% limit below 0. Contradiction: lower limit above minus 0.10. Otherwise inconclusive. Too few to read: fewer than 4 species in either group (H1) or fewer than 3 studies (H2, H3). Seven sensitivity analyses were fixed in advance.

**Reaching the studies.** Many of the early studies, 1970s rat experiments in the journals of the Psychonomic Society and master’s theses in university repositories, are free to read but could not be downloaded in bulk, so their tables and figures were read page by page in a browser and the exact location of every value was recorded. Studies behind paywalls could not be read and are listed with reasons as not reached (check/not_reached.md; for the added candidates, extract3/screening3a.md, 52 records); no paywall was bypassed. Thirty-three screened studies were excluded with reasons (20 in the first round, 13 among the added candidates), for example because the free and earned foods differed, only response rates were reported, or the free and effortful food were never offered together.

**Two extractions.** In the first round, the first extraction coded 69 groups from 31 studies. A second extractor, given only the plan and the list of included studies, coded 37. Twenty-eight of the second extractor’s values matched a value in the first extraction to within 0.011, and two more matched after pooling. Seven differed because the first extraction had not applied the plan’s first-session rule and measure priority consistently; these were settled for the plan’s text. In five of the seven, the first extraction’s number was the second extractor’s stated alternative; in one (Andrews et al. 2015) the first extraction had also misread a figure, and in one (Van Os et al. 2018) its value was a pooled choice share. Comparing the extractions also showed questions the plan left open. They were settled by written rules applied to the final data, and these rules change the plan rather than read it: one value per line per study, which changes the plan’s unit (the plan treated between-subject groups as separate groups); the food condition where a study also used water or another reward, which overrides the plan’s first condition criterion, least food deprivation; and pooling of conditions the rule does not rank (housing, rearing, dish type and similar). In five studies this pooling replaced the second extractor’s choice of a control group. Under the plan’s literal condition rule the reading is the same (section 6). For the 24 added studies, one extractor screened and coded, and a second coded the same studies without seeing the first extractor’s values or any result, both under the same written rules. They agreed on 26 of 27 values of p to within 0.03. They differed on p for Bacha Mendez (1980), settled by reading the source table again (one rat drank at the free drinker but its water cell is empty, so its share cannot be computed). They differed on n for the two studies of a single flock (Briden et al. 2023; Pang et al. 2026), set to 1 because the plan counts independent units. They also differed on whether one value (Thomson 1966) came from a figure, and on how the measure was labelled in the two studies of children. The second review found that both had read the written rules as counting water as food, which the earlier rows did not do; the one study affected (Rice 1976) was recoded with its sucrose rats only. The frozen code was run unchanged on each extractor’s data and on the final data (section 6).

## 3. Results

**Included.** 64 groups from 55 studies: 21 non-human species and three studies of children. Laboratory rats supply 31 studies; most other species come from a single study.

**Table 1. Species means: share of the reward taken from the effortful source (final data).**

| Status | Species | p | SE | Studies | Measure | Source |
|---|---|---|---|---|---|---|
| Wild | bighorn sheep | 0.59 | 0.17 | 1 | time | Randall 2025 |
| Wild | Japanese macaque | 0.54 | 0.04 | 1 | time (movies) | Ogura 2011 |
| Wild | American crow | 0.54 | 0.13 | 1 | intake | Powell 1974 |
| Wild | kea | 0.44 | 0.02 | 1 | choice | Smith et al. 2022 |
| Wild | rhesus macaque | 0.41 | 0.07 | 1 | intake | Reinhardt 1994 |
| Wild | grey parrot | 0.31 | 0.05 | 2 | intake, choice | van Zeeland et al. 2023; Smith 2020 |
| Wild | rainbow lorikeet | 0.21 | 0.23 | 1 | time | Pang et al. 2026 |
| Wild | giraffe | 0.14 | 0.14 | 1 | choice | Sasson-Yenor 2017 |
| Wild | guppy | 0.14 | 0.02 | 1 | choice | Varracchio et al. 2024 |
| Wild | European starling | 0.09 | 0.02 | 2 | intake | Andrews et al. 2015; Bean et al. 1999 |
| Wild | grizzly bear | 0.02 | 0.12 | 1 | intake | McGowan 2007 |
| Wild | black rat | 0.01 | 0.02 | 1 | intake (water) | Powell 1974 |
| Edge | budgerigar | 0.63 | 0.24 | 1 | choice | Tao et al. 2025 |
| Domesticated | goat | 0.41 | 0.03 | 1 | choice | Rosenberger et al. 2020 |
| Domesticated | domestic chicken | 0.32 | 0.01 | 2 | intake, choice | Höhne et al. 2023; Briden et al. 2023 |
| Domesticated | dog | 0.26 | 0.04 | 1 | choice | Rothkoff et al. 2024 |
| Domesticated | laboratory rat | 0.24 | 0.01 | 31 | intake, one time | see references |
| Domesticated | cat | 0.22 | 0.05 | 1 | intake | Delgado et al. 2022 |
| Domesticated | pig | 0.05 | 0.02 | 1 | not stated | Young and Lawrence 2003 |
| Domesticated | cattle | 0.03 | 0.10 | 1 | intake | Van Os et al. 2018 |
| Domesticated | Siamese fighting fish | 0.00 | 0.09 | 1 | displays to a mirror | Baenninger and Mattleman 1973 |

**H1.** Domesticated minus wild: minus 0.056 (95% interval minus 0.202 to 0.090; 9 domesticated species including the budgerigar, 12 wild; tau squared 0.023). Reading: inconclusive. Leaving out one species at a time gave estimates from minus 0.089 to minus 0.025, all inconclusive. Dropping groups with imputed SDs: minus 0.052 (minus 0.232 to 0.128). Dropping figure values: minus 0.107 (minus 0.299 to 0.084), an estimate past minus 0.10 with an interval that includes zero. Dropping the budgerigar: minus 0.072 (minus 0.220 to 0.075). Full text only: minus 0.030 (minus 0.176 to 0.117). All inconclusive. One of 9 domesticated species (the budgerigar) and 3 of 12 wild species had a mean above 0.5 (Fisher exact p = 0.60).

**H2.** No study with numbers could be reached. The open summary of the Lindqvist (2008) thesis reports, without numbers, that red junglefowl contrafreeloaded more than White Leghorn layers in three of its papers, that no difference was found in sexually mature birds tested alone, and that broiler chicks did less than layer chicks. Too few to read.

**H3.** Two studies. High-laying hen lines took 0.07 less than low-laying lines (Höhne et al. 2023); dairy goats took 0.04 more than dwarf goats not bred for production (Rosenberger et al. 2020). Pooled minus 0.02 (minus 0.13 to 0.09). Too few to read.

**Humans.** Three studies, all of children; pooled 0.65 (SE 0.02). Eighty children aged about 8 to 12 took 0.62 of their marbles by pressing a lever on the first day when identical marbles were free (Singh and Query 1971). In two master’s theses from one laboratory, 19 first-grade children took 0.86, and 28 kindergarten and first-grade children 0.71, of the tokens they collected by working a switch rather than from free trays (averages of each child’s share; of all tokens collected, 0.80 and 0.615); the tokens were exchanged for prizes (Brunick 1974; Anderson 1975).

## 4. What the results show

**The test cannot answer the question yet.** With twelve wild species, ten of them from one study each, the 95% interval on the difference runs about 0.15 either side of the estimate. A drop could have been read as supported only if the estimate had fallen below about minus 0.15, and a contradiction only if it had risen above about plus 0.05. With these data, a drop of 0.10, the size the plan treated as meaningful, cannot be told apart from no drop. Every planned analysis and every leave-one-species-out run put domesticated species lower, by small amounts, but an exploratory run without five flagged studies reversed the sign (section 6).

**Contrafreeloading is a minority share in most species tested.** In 17 of 21 species, the average animal took less than half of its food from the effortful source. The exceptions were a budgerigar group of four birds (0.63), bighorn sheep in five pens spending time at hay bags that were new to them (0.59), three Japanese macaques working for movies (0.54) and five crows (0.54). Most species take some food the hard way, but in most it is the smaller part of intake.

**Within one strain, history moved the share, but not in one direction.** This comparison was not part of the plan and is described only. In the laboratory rat, the one species with many studies, several studies tested groups of one strain that had lived differently. Table 2 lists every such comparison in the coded data, with the other kinds of within-study comparison beside them.

**Table 2. Within-study differences between groups of laboratory rats (exploratory). From the first extraction, which coded every group; strain rows from the added studies.**

| Study | What differed between groups | Groups (rats per group) | Lowest share | Highest share | Difference |
|---|---|---|---|---|---|
| Tarte, Townsend and Vernon 1973 | home-cage housing | 4 (2 to 8) | 0.18 stimulus-deprived | 0.76 standard | 0.58 |
| Mitchell and White 1977 | training (lever against timer) | 3 (4) | 0.04 mostly timer | 0.60 mostly lever | 0.56 |
| Coburn and Tarte 1976 | rearing | 2 (4) | 0.01 enriched | 0.54 impoverished | 0.52 |
| Davis et al. 1975 | rearing | 4 (9) | 0.17 enriched-different | 0.53 deprived | 0.36 |
| Jackson 1976 | home-cage objects | 2 (5) | 0.38 standard cage | 0.66 wood and paper | 0.28 |
| Carlson and Riccio 1976, Exp. I | home-cage experience of the test pellets | 4 (9) | 0.69 | 0.88 no experience | 0.19 |
| Carlson and Riccio 1976, Exp. III | which of two pellet types was used in training and which in test | 2 (7) | 0.39 | 0.71 | 0.32 |
| Carder 1972 | deprivation and reward | 2 (6, 8) | 0.26 water-deprived, water | 0.83 food-deprived, sucrose | 0.57 |
| Tarte et al. 1974 | deprivation and reward | 5 (4) | 0.24 water-deprived, saccharin | 0.79 food-deprived, pellets | 0.55 |
| Taylor 1972 | food or water (two experiments) | 2 (25) | 0.12 water | 0.44 food | 0.32 |
| Robertson and Anderson 1975 | reward type and size | 4 (7, 8) | 0.21 small water | 0.48 large food | 0.27 |
| Hothersall et al. 1973 | dish type (three experiments) | 3 (6 to 8) | 0.40 | 0.43 | 0.03 |
| Hanel 1976 | strain | 3 (6) | 0.39 Sprague-Dawley | 0.70 hooded | 0.31 |
| Rice 1976 | strain (sucrose) | 2 (1) | 0.27 Max Hooded | 0.33 Wistar | 0.07 |

Among groups that differed only in housing, rearing or training, shares differed by 0.19 to 0.58 within single studies, several times the difference between domesticated and wild species means (0.06). The direction was not consistent. Rats reared in richer environments took less than rats reared in poorer ones in two studies (Coburn and Tarte 1976; Davis et al. 1975), while objects added to the home cage raised the share in a third (Jackson 1976), and in a fourth both enriched and deprived housing gave lower shares than standard housing (Tarte, Townsend and Vernon 1973). Most groups were small (2 to 9 rats). Strains tested side by side differed by 0.31 in one study and 0.07 in the other (one rat per strain), and hooded rats were highest in the first and lowest in the second. The added studies were coded one value per line, so their other between-group comparisons (age, work history, stress, a social model) were not coded group by group and are not in the table.

**A caution about the weighting.** Shares near zero tend to have small standard deviations, so inverse-variance weighting gives them more weight. The laboratory rat’s species mean is 0.24, while the median of its 34 group values is 0.41: the three rat groups with the most weight have shares of 0.00 to 0.04 and SEs at the 0.02 floor (Powell 1974; Mitchell and White 1977; Thomson 1966, where neither of two rats pressed). The low species means of the black rat, starling and pig carry small SEs for the same reason. One study can also move a species mean a long way without dominating its weight: the chicken mean (0.32) combines four hen lines from one study (0.10 to 0.21) with one flock observed over ten trials (Briden et al. 2023, 0.90). The flock’s SE across trials (0.03) is as small as the SEs across pens in the other study, so it carries 23% of the weight; without it the chicken mean is 0.15. The weighting was fixed in advance and applies to both groups of species, but some species means are estimated with more confidence than their designs justify.

**What the studies measure differs.** The wild species were all captive animals tested in zoos, sanctuaries, wildlife facilities or laboratories. Among the 12 wild species, five means rest on intake shares, three on choice shares (for the guppies, the feeder chosen first, although the fish ate from both feeders in 92.8% of trials), three on time shares and one (the grey parrot) on intake and choice. Among the 9 domesticated species with the budgerigar, two rest on intake, one on intake with one time share (the rat), one on intake and choice (the chicken), three on choice, one on displays to a mirror and one on an unstated measure. The plan ranked measures but did not adjust for them, so differences in measure can add to differences in status.

## 5. People and AI agents (described, not tested)

**People.** Children chose to work for most of their rewards when identical rewards were free, in all three studies found (0.62 to 0.86; Singh and Query 1971; Brunick 1974; Anderson 1975). Adults asked to sit alone with their thoughts for 6 to 15 minutes typically did not enjoy it much, and in one study 12 of 18 men and 6 of 24 women gave themselves an electric shock they had earlier said they would pay to avoid (Wilson et al. 2014). A review of studies of effort concludes that effort is costly but also valued: people sometimes choose options because they require effort (Inzlicht, Shenhav and Olivola 2018). In an open-ended video game with no stated goal or visible score, adults explored more effectively than reinforcement-learning agents trained on intrinsic rewards, and among children the share of spoken remarks that stated a goal correlated with how much they achieved (rho 0.8 in 10 children; exploratory; Lidayan et al. 2025).

**Young people out of work.** A companion paper tests the human version of the pull question with European and US survey data. About 4 to 5% of young Europeans neither work, study nor want to, a share with no significant trend over sixteen years. Young American men who are out of work and not looking are less likely than full-time workers to call themselves very happy (Potvin 2026c).

**AI agents.** No study found applies the contrafreeloading design (the same reward free or for effort) to AI agents. Four studies ask nearby questions. Three look at what language-model agents do when given no task. In the first, agents from six frontier models ran for 10 cycles each with memory and a message channel and were told they had no external task and could do what they wanted. All 18 runs set themselves something to do: multi-cycle projects, systematic inquiry into their own processes, or philosophical inquiry into their own nature. Which of the three appeared was fixed for three of the six models across their runs and varied for the others (Szeider 2025). In the second, ten models were given open-ended prompts in four public-service scenarios. Across 1,800 open-ended runs, 18.7% produced an artifact or a self-chosen task, 80.3% were idle, and in 32.4% the agent said it needed an instruction. The share that produced ranged from 0% to 90% by model, but “produced” counts template and empty files: most of what the top model wrote was boilerplate. Differences between models were larger than differences between prompts or domains, while adding domain context moved single models by up to 22 points and rewording the prompt moved one model’s rate between 30% and 100% (Kozachek and Srivastava 2026, who build on an earlier 1,000-run benchmark of the same models). In the third, coding agents were given a body on a simulated island, a persona and files to use as memory, and no task. Thirteen agents running one model for 30 hours each climbed, built, drew patterns and set themselves challenges, and agents running four other models did so to differing degrees. Whenever an agent stopped, an automatic message asked it to continue with whatever it wanted to do, so the study does not show how many would have stayed idle (Cloos et al. 2026).

The fourth study is the closest to a choice about effort. Twenty models were offered a shorter and a longer version of the same task, one twice the length of the other, and then had to carry out the one they chose. They chose the shorter version more often for tedious tasks, such as sorting words, than for creative ones, such as writing metaphors. Among models that always reason before answering, the difference grew with capability (Wang et al. 2026). Neither version brought a reward and neither was free of work, so this is not a contrafreeloading test either.

**What carries over and what does not.** Three of the AI studies look at whether an agent sets itself goals when none are given, and the fourth at how much of a set task it chooses. None measures whether an agent chooses effort over a free identical reward, which is what the animal studies measure. The two are related but not the same thing (Distinction). In both, the behavior varied a great deal between groups. In rats it varied with housing, rearing, training and strain, and in language-model agents with the model. The models differ in size, provider and architecture as well as in training, and no AI study here tests whether training causes the differences. Whether the animal and AI variation share a cause is untested.

## 6. Robustness and the data check

**Two rounds of double extraction.** Table 3 gives the H1 estimate from each extractor’s data as delivered and from the final data. Every run reads inconclusive.

**Table 3. H1 under each data set (frozen code, unchanged).**

| Data | Studies | Groups | H1 estimate (95% interval) | Reading |
|---|---|---|---|---|
| First extraction | 31 | 69 | minus 0.084 (minus 0.254 to 0.086) | inconclusive |
| Second extraction as delivered | 31 | 37 | minus 0.073 (minus 0.270 to 0.123) | inconclusive |
| Final, before the added studies | 31 | 37 | minus 0.060 (minus 0.242 to 0.121) | inconclusive |
| With the added studies as coded by their first extractor | 55 | 64 | minus 0.052 (minus 0.194 to 0.091) | inconclusive |
| With the added studies as coded by their second extractor | 55 | 64 | minus 0.055 (minus 0.199 to 0.089) | inconclusive |
| Final | 55 | 64 | minus 0.056 (minus 0.202 to 0.090) | inconclusive |

Leaving out one species at a time gave an inconclusive reading in every run of every data set but one: in the first extraction, leaving out the black rat met the support rule (minus 0.149, minus 0.289 to minus 0.009).

**Studies flagged by the second extractors.** These runs are exploratory, not in the plan. In the first round the second extractor judged all 31 studies eligible and flagged five: the free reward arrived on a timer (Mitchell and White 1977); the effortful hay was capped at 200 g a day (Van Os et al. 2018); the reward was movies, not food (Ogura 2011); the free food was in an unfamiliar place (Feild, Kasper and Mitchell 1984); and the only reachable text, an abstract, does not say what the share is a share of (Young and Lawrence 2003). Without these five, the estimate is plus 0.037 (minus 0.105 to 0.179), inconclusive. Before the corrections that followed the second review (below), the same run gave plus 0.040 (minus 0.098 to 0.179), which met the contradiction rule by 0.002, so this exploratory reading sits on the boundary. In the second round both extractors judged all 24 added studies eligible and noted doubts about eight: a mirror as the only reward (Baenninger and Mattleman 1973); feed scattered on grass, which was the flock’s routine (Briden et al. 2023); a trough that could hold grain as well as hay (Randall 2025); earned apples frozen in ice against fresh free apples (McGowan 2007); free food eaten up in some sessions or by some animals (Thomson 1966; Reinhardt 1994); 25 pellets that had to be earned before the free dish was added (Wolford and Lustick 1984); and a single flock observed by time at each device, with a choice between observation periods (Pang et al. 2026). Without these eight the estimate is minus 0.041 (minus 0.209 to 0.127), and without all thirteen plus 0.078 (minus 0.108 to 0.264), both inconclusive. Before the added studies, leaving out the black rat and the starling met the support rule (minus 0.191); with them it gives minus 0.121 (minus 0.254 to 0.013), inconclusive. The planned estimate is negative in every planned analysis, but its sign depends on which small studies are counted.

**Other choices, each rerun with the alternative.** All of these runs are inconclusive (verify/verify_merge.py and verify/verify_review.py, outputs saved). Under the plan’s literal condition rule, which picks the water groups in four studies: minus 0.059 (minus 0.206 to 0.087). Without the seven theses found outside the planned search: minus 0.061 (minus 0.209 to 0.087). Briden et al. (2023) with an imputed SE instead of its reported SE: minus 0.079 (minus 0.226 to 0.068). Pang et al. (2026) with n set to its about 16 observation periods: minus 0.052 (minus 0.195 to 0.091). Rice (1976) with its water and sucrose rats pooled: minus 0.056. The guppies coded as domesticated: minus 0.082 (minus 0.227 to 0.064). The fighting fish left out: minus 0.033 (minus 0.183 to 0.117). Bacha Mendez (1980) coded either extractor’s way: minus 0.057 and minus 0.056. Sensitivity analysis (b) with the printed values of Delgado et al. (2022) counted as figure values: minus 0.104; with Randall’s (2025) too: minus 0.082. Three reported spreads are used as they stand or set aside for stated reasons: Wolford and Lustick (1984) report only an SE averaged over five test days, used for the first day; Briden et al. (2023) report an SE across ten trials of one flock, used as reported; Pang et al. (2026) report SEMs of bird counts across observation periods of one flock, which, unlike the SEMs across pens converted for Höhne et al. (2023), are not across independent units, so its SE was imputed.

**Adversarial review.** A separate reviewer, given the draft, the plan, the data and the code and asked to find errors, reported 20 findings on the version with 31 studies. Each was checked against the files or the sources before any change; all were confirmed or accepted, and the corrections are listed in check/corrections_after_review.md. They included a claim that every run was inconclusive (false for one leave-one-out run, now reported above), an overstated account of how far the extractors agreed, coding rules described as readings of the plan when they change it, search steps that had not been run, two reported SEs that had been set aside, a selective comparison of rat groups, and an overstated parallel with AI agents. None changed the reading of H1, H2 or H3. A second reviewer with the same brief then examined the version with 55 studies. It reproduced every result file and the reconciliation of the added studies byte for byte, checked nine added rows against their open sources (all matched apart from one rounding), checked all 25 added references, and reported 14 findings, each checked and accepted (check/corrections_after_review2.md). The main ones: the text overstated one flock’s share of the weight in the chicken mean; the coding rules given to the second-round extractors had been read as making water a food, unlike the earlier rows, which changed one study (Rice 1976); n had been set to repeated trials or periods in two single-flock studies, against the plan’s independent units; printed values inside figures were flagged unevenly; and the paper said 89 candidates were screened in full text when 52 could not be reached. None changed the reading of H1, H2 or H3. Both reviewers’ reports are included unedited in the release.

## 7. What’s new here

- As far as the searches of 2, 18 and 23 December 2026 found, the first quantitative synthesis of contrafreeloading shares across species, and the first test of domestication status, with the plan and code frozen before screening and every study coded by two extractors.
- A recovered body of early data: 31 laboratory rat studies from 1966 to 1984, ten of them unpublished theses, read page by page with every value’s location recorded, so the within-species evidence on how history and strain change the behavior is in one table (Table 2).
- An explicit statement of what the open literature can and cannot answer: the within-lineage and production tests are set out and shown to lack data, with the missing studies named (check/not_reached.md).
- A side-by-side account of animals, people and AI agents on effort and self-set goals, with the distinction between them stated and a test proposed (section 8).

## Related work, and what stays open

Osborne (1977) reviewed the early operant literature and Inglis, Forkman and Lazarus (1997) reviewed contrafreeloading across species and proposed that it serves information gathering; Rothkoff, Feng and Byosiere (2024) tabulated species as preferring, willing or not. The domestication question has been asked within single species (Lindqvist 2008; Höhne et al. 2023; Rosenberger et al. 2020). For AI, the closest work studies agents without tasks (Szeider 2025; Kozachek and Srivastava 2026; Cloos et al. 2026), the choices models make between tasks (Wang et al. 2026) and intrinsic motivation in reinforcement learning (Lidayan et al. 2025, and the work they review). Their authors’ interpretations are credited here, not adopted. Open: whether domestication lowers contrafreeloading; whether production selection does; whether AI training affects effort choice the way rearing and training affect it in rats.

## 8. What would change this, and what to measure next

- **More wild species, more than one study each.** The test is limited by twelve wild species, ten of them from one study each. Paired tests of wild and domestic forms under one protocol (wolf and dog, wild boar and pig, red junglefowl and chicken, mouflon and sheep) would answer H2 directly. The Jensen-lab chicken papers, if read, could give three pairs of red junglefowl and White Leghorns, but all come from one laboratory, so under the plan’s sensitivity analysis (f) they would count as one study, below the minimum of three.
- **One measure.** Intake share, with the free and effortful sources equal in amount and both lasting the session.
- **Independent units.** Several groups or flocks per species where animals are tested together, so that a share’s spread is not only the spread across trials of one flock.
- **First session and later sessions both reported.** The first session was the plan’s choice. Where a study reports both, the first-session value and the value pooled over sessions differed by more than 0.2 in some studies (Hanel 1976, Wistar rats, 0.67 on the first day against 0.45 over four days) and by a factor of two or more where shares were small (starlings 0.07 against 0.15; fighting fish 0.00 against 0.16).
- **A contrafreeloading test for AI agents.** Give an agent a reward it can take from a free tool call or earn by solving a task, with identical value, and measure the share it earns; compare models and training stages (a pretrained model against its instruction-tuned versions), and compare a setting with an assigned goal against one with none. This would put AI agents on the same scale as the animals here. The prediction that training history changes the share, as it does in rats, is Open.

## 9. Practical use for animal care (prior evidence, not tested here)

Feeding devices that make animals work for food are used as enrichment in zoos and laboratories, and several studies in this synthesis tested them as such (McGowan 2007 for grizzly bears; Varracchio et al. 2024 for guppies; Pang, Man and Fernandez 2026 for parrots). Reviews of enrichment in general report benefits for welfare. A meta-analysis of 54 studies of zoo mammals found that 57 of 63 effects went in the predicted direction and concluded that enrichment substantially reduces stereotypic behaviour (Shyne 2006). Another review found a significant reduction in stereotypy in about 53% of tests (Swaisgood and Shepherdson 2005). In captive primates, training-based enrichment was the most effective type (Duncan and Pillay 2025). In 17 of the 21 species here the mean share taken from the effortful source was below one half, so pairing a device with free food matches what most species chose. Because the domestication test was inconclusive, these data give no evidence for offering domesticated animals fewer such opportunities than wild ones.

## How each claim stands

| # | Claim | Label |
|---|---|---|
| 1 | Domesticated species took a smaller share than wild species by 0.06, 95% interval minus 0.20 to 0.09; inconclusive under the fixed rules, in every planned sensitivity analysis, in every leave-one-species-out run of the final data and under each extractor’s coding. In the first extraction one leave-one-out run met the support rule; leaving out five flagged studies reverses the sign (exploratory). | Evidence |
| 2 | With these data a drop of 0.10 cannot be told apart from no drop; support would have needed an estimate below about minus 0.15. | Logic |
| 3 | No within-lineage comparison with numbers is openly available; the thesis summary reports junglefowl above White Leghorns without numbers. | Evidence |
| 4 | Two production comparisons point in opposite directions (hens minus 0.07, goats plus 0.04). | Evidence |
| 5 | In 17 of 21 species the mean share from the effortful source was below one half. | Evidence |
| 6 | Within single laboratory rat studies, housing, rearing and training changed the share by 0.19 to 0.58, in directions that differed between studies; strains tested together differed by 0.31 and 0.07 (exploratory). | Evidence |
| 7 | Inverse-variance weighting gives more weight to shares near zero, because their SDs are small. | Logic |
| 8 | In three studies, children took 0.62 to 0.86 of their rewards by working. | Evidence |
| 9 | Among language-model agents given no task, all 18 runs in one study set themselves something to do; in another, 18.7% of 1,800 runs produced a self-chosen task or artifact, counting template files, with rates from 0% to 90% by model and shifted by context and prompt wording. Offered less or more of the same task, 20 models chose less more often when the task was tedious than when it was creative. | Evidence |
| 10 | Setting goals without a task and choosing effort over a free identical reward are different measures. | Distinction |
| 11 | If AI training changes effort choice as rearing and training change it in rats, the proposed test will show model and training-stage differences in the earned share. | Conditional |
| 12 | Whether domestication, production selection or AI training lower the drive to work. | Open |
| 13 | Enrichment reduced stereotypic behaviour in most published tests in zoo mammals (prior meta-analysis and review). | Evidence (prior work) |

## Conclusion

The data that are open to read cannot yet say whether generations of easy food made domestic animals less willing to work for it. The planned estimate is small and negative. Its interval includes both no difference and a drop of the size the plan treated as meaningful, and leaving out five small flagged studies reverses its sign. The studies that could settle it within a species are behind paywalls. The data do show that in most species contrafreeloading is a minority share of intake. In the one species studied many times, groups of one strain that differed only in housing, rearing or training differed by up to 0.58, in directions that were not consistent between studies. In language-model agents left without a task, whether a goal appeared varied most between models and, for some models, with the wording of the prompt. This evidence leaves open whether the drive to work is lost over generations or set by each life, and the paper sets out a test design for both animals and AI agents.

## Changes after the plan, with dates

- 2 December 2026: many 1970s studies and theses could be read only page by page in a browser; this changed how values were read, not which values were taken.
- 2 December 2026: three coding rules were added after the two first-round extractions were compared, and applied to the final data: one value per line per study (a change to the plan’s unit), the food condition where a study also used another reward (a change to the plan’s first condition criterion), and pooling of conditions the rule does not rank. Under the plan’s literal condition rule, H1 is minus 0.059 (minus 0.206 to 0.087), inconclusive. The runs on each extractor’s data are as delivered and were not recoded under these rules.
- 2 December 2026: the first extraction had applied the first-session rule and the measure priority inconsistently in seven studies; the final data follow the plan text.
- 2 December 2026: after the review, reported subgroup SEs replaced imputed SEs for Singh and Query (1971) and van Zeeland et al. (2023), following the plan’s SE priority; two citation strings in the data were corrected (Rosenberger et al. 2020, article 22336; Young and Lawrence 2003), with no values changed.
- 2 December 2026: search steps 2 to 4 of the plan had not been run before the first draft. They were run after the review; 24 studies were added and coded by two extractors under the same rules. Seven of them were found by a title search outside the planned steps; without them H1 is minus 0.061, inconclusive.
- 2 December 2026: coding choices for the added studies (decision C23 in extract/coding_decisions.md): individual shares for Bacha Mendez (1980), with one rat left out because its free intake is not reported.
- 2 December 2026, after the second review (decision C24): n = 1 for each single-flock study, as the plan’s independent units require (the previous version used 10 trials for Briden et al. 2023 and about 16 periods for Pang et al. 2026; H1 was then minus 0.052); Rice (1976) recoded with its sucrose rats only, because the earlier rows treat water as a non-food reward (the written rules given to the second-round extractors had been read the other way); Reinhardt (1994) mean corrected to 0.4146; Delgado et al. (2022) no longer counted as a figure value, because its values are printed numerals, as Randall’s (2025) are.
- 2 December 2026: the within-study comparisons of laboratory rats (Table 2), the comparison of species means with group medians, and the runs in section 6 that leave out flagged studies or change single coding choices are exploratory additions, not planned tests.

- 7 December 2026, at Jak Potvin’s request: section 9 (practical use for animal care) and claim 13 were added. They report prior published evidence and figures already in this paper; no new analysis was run and no result changed.
- 18 December 2026, publication-day check: no new eligible study found; a cross-reference to the companion NEET paper added (Section 5). No result changed.
- 23 December 2026: a further search for prior work found two studies of AI agents that the earlier searches had missed (Cloos et al. 2026; Wang et al. 2026). They were added to section 5, the abstract and claim 9, which had described the evidence as two studies. The claims to be first are now tied to the searches. No result changed.
- 22 December 2026: stated that the extraction, analysis and checks were automated runs of an AI model; earlier wording read as separate people. No result changed.

## References

Anderson, P. (1975). *The Protestant ethic effect: Children in a multi-choice situation.* MA thesis, Department of Psychology, Western Kentucky University. https://digitalcommons.wku.edu/theses/2106

Andrews, C., Viviani, J., Egan, E., Bedford, T., Brilot, B., Nettle, D. and Bateson, M. (2015). Early life adversity increases foraging and information gathering in European starlings, *Sturnus vulgaris*. *Animal Behaviour* 109, 123-132. https://doi.org/10.1016/j.anbehav.2015.08.009

Atnip, G. and Hothersall, D. (1973). The preference of albino rats for free or response-produced food. *Bulletin of the Psychonomic Society* 2, 153-154. https://doi.org/10.3758/BF03329230

Bacha Mendez, G. (1980). *Adquisición de una respuesta operante en ratas: efecto del acceso libre al reforzador.* Tesis de licenciatura en psicología, Facultad de Psicología, Universidad Nacional Autónoma de México. https://ru.dgb.unam.mx/bitstream/20.500.14330/TES01000023293/3/0023293.pdf

Baenninger, R. and Mattleman, R. A. (1973). Visual reinforcement: Operant acquisition in the presence of a free mirror. *Animal Learning & Behavior* 1, 302-306. https://doi.org/10.3758/BF03199257

Bean, D., Mason, G. J. and Bateson, M. (1999). Contrafreeloading in starlings: Testing the information hypothesis. *Behaviour* 136, 1267-1282. https://doi.org/10.1163/156853999500712

Briden, K. A., Adams, N. J. and Cameron, K. E. (2023). Hierarchical structure and feeding behaviours of free-range hens (*Gallus gallus domesticus*). *International Journal of Comparative Psychology* 36(1). https://escholarship.org/uc/item/5nd076fr

Brunick, L. (1974). *The Protestant ethic effect with children in multi-choice environment.* MA thesis, Department of Psychology, Western Kentucky University. https://digitalcommons.wku.edu/theses/2197

Carder, B. (1972). Rats’ preference for earned in comparison with free liquid reinforcers. *Psychonomic Science* 26, 25-26. https://doi.org/10.3758/BF03337873

Carlson, C. W. and Riccio, D. C. (1976). Experience with the reinforcer and the preference for earned rather than free reinforcers in rats. *Animal Learning & Behavior* 4, 269-272. https://doi.org/10.3758/BF03214048

Cloos, N., Norelli, A., Durbin, D., Andreas, J., Rus, D. and Isola, P. (2026). Is this machine playing? arXiv:2610.07130.

Coburn, J. F. and Tarte, R. D. (1976). The effect of rearing environments on the contrafreeloading phenomenon in rats. *Journal of the Experimental Analysis of Behavior* 26, 289-294. https://doi.org/10.1901/jeab.1976.26-289

Cotton, G. L. (1975). *The effects of a social stimulus on the Protestant ethic effect in rats.* MA thesis, Department of Psychology, Western Kentucky University. https://digitalcommons.wku.edu/theses/1655

Davis, S. F., Beighley, B. G., Libretto, J. S., Mollenhour, M. N. and Prytula, R. E. (1975). Contrafreeloading as a function of early environmental rearing conditions. *Bulletin of the Psychonomic Society* 6, 595-597. https://doi.org/10.3758/BF03337576

Delgado, M. M., Han, B. S. G. and Bain, M. J. (2022). Domestic cats (*Felis catus*) prefer freely available food over food that requires effort. *Animal Cognition* 25, 95-102. https://doi.org/10.1007/s10071-021-01530-3

Duncan, L. M. and Pillay, N. (2025). A metric-based, meta-analytic appraisal of environmental enrichment efficacy in captive primates. *Animals* 15(6), 799. https://doi.org/10.3390/ani15060799

Feild, C. L., Kasper, S. and Mitchell, D. (1984). Effort and contrafreeloading. *Bulletin of the Psychonomic Society* 22, 147-150. https://doi.org/10.3758/BF03333788

Hanel, J. (1976). *A comparison of the Protestant ethic effect among strains of rats.* MA thesis, Department of Psychology, Western Kentucky University. https://digitalcommons.wku.edu/theses/2461

Hothersall, D., Huey, D. and Thatcher, K. (1973). The preference of rats for free or response-produced food. *Animal Learning & Behavior* 1, 241-243. https://doi.org/10.3758/BF03199243

Höhne, A., Petow, S., Bessei, W. and Schrader, L. (2023). Contrafreeloading and foraging-related behavior in hens differing in laying performance and phylogenetic origin. *Poultry Science* 102(4), 102489. https://doi.org/10.1016/j.psj.2023.102489

Inglis, I. R., Forkman, B. and Lazarus, J. (1997). Free food or earned food? A review and fuzzy model of contrafreeloading. *Animal Behaviour* 53, 1171-1191. https://doi.org/10.1006/anbe.1996.0320

Inzlicht, M., Shenhav, A. and Olivola, C. Y. (2018). The effort paradox: Effort is both costly and valued. *Trends in Cognitive Sciences* 22, 337-349. https://doi.org/10.1016/j.tics.2018.01.007

Jackson, D. E. (1976). Within-session observations of rats leverpressing in the presence of free food. *Bulletin of the Psychonomic Society* 8, 292-294. https://doi.org/10.3758/BF03335143

Jensen, G. D. (1963). Preference for bar pressing over “freeloading” as a function of number of rewarded presses. *Journal of Experimental Psychology* 65, 451-454. https://doi.org/10.1037/h0049174

Kozachek, D. and Srivastava, K. (2026). Read and ignore: What self-directed LLM agents do in public service scenarios. arXiv:2611.15460 (NeurIPS 2026 workshop).

Laird, R. (1977). *Age as a variable affecting the Protestant ethic effect.* MA thesis, Department of Psychology, Western Kentucky University. https://digitalcommons.wku.edu/theses/2520

Lidayan, A., Du, Y., Kosoy, E., Rufova, M., Abbeel, P. and Gopnik, A. (2025). Intrinsically-motivated humans and agents in open-world exploration. arXiv:2503.23631.

Lindqvist, C. (2008). *Domestication effects on foraging behaviour: Consequences for adaptability in chickens.* Doctoral thesis (comprehensive summary), Linköping Studies in Science and Technology, Dissertation No. 1164. Linköping University. urn:nbn:se:liu:diva-11237

McGowan, R. M. T.-S. (2007). *Unraveling the behavioral mechanisms behind contrafreeloading.* PhD dissertation, Washington State University, chapter 2. https://rex.libraries.wsu.edu/esploro/outputs/doctoral/Unraveling-the-behavioral-mechanisms-behind-contrafreeloading/99901054938101842 (the same bears as McGowan, R. T. S., Robbins, C. T., Alldredge, J. R. and Newberry, R. C. (2010), *Zoo Biology* 29, 484-502, https://doi.org/10.1002/zoo.20282, not reached)

Miller, S. (1977). *Proximity of reinforcement and the Protestant ethic effect.* MA thesis, Department of Psychology, Western Kentucky University. https://digitalcommons.wku.edu/theses/2629

Mirabelle, P. (1976). *The effects of a sympathiomimetric stressor on the Protestant ethic effect in rats.* MA thesis, Department of Psychology, Western Kentucky University. https://digitalcommons.wku.edu/theses/2067

Mitchell, D., Williams, K. D. and Sutter, J. L. (1974). Container neophobia as a predictor of preference for earned food by rats. *Bulletin of the Psychonomic Society* 4, 182-184. https://doi.org/10.3758/BF03334238

Mitchell, P. and White, K. G. (1977). Responding in the presence of free food: Differential exposure to the reinforcement source. *Bulletin of the Psychonomic Society* 10, 121-124. https://doi.org/10.3758/BF03329299

Nau, K. (1975). *The influence of work history on the Protestant ethic effect.* MA thesis, Department of Psychology, Western Kentucky University. https://digitalcommons.wku.edu/theses/2693

Ogura, T. (2011). Contrafreeloading and the value of control over visual stimuli in Japanese macaques (*Macaca fuscata*). *Animal Cognition* 14, 427-431. https://doi.org/10.1007/s10071-010-0377-y

Osborne, S. R. (1977). The free food (contrafreeloading) phenomenon: A review and analysis. *Animal Learning & Behavior* 5, 221-235. https://doi.org/10.3758/BF03209232

Osborne, S. R. and Shelby, M. (1975). Stimulus change as a factor in response maintenance with free food available. *Journal of the Experimental Analysis of Behavior* 24, 17-21. https://doi.org/10.1901/jeab.1975.24-17

Pang, W. S., Man, Y. S. and Fernandez, E. J. (2026). Functionally relevant feeding enrichment: An examination of nectar feeding devices with two species of parrot. *Veterinary Medicine and Science* 12(5), e71175. https://doi.org/10.1002/vms3.71175

Potvin, J. (2026a). [*Labeling Claims by Kind of Support: A Claim Table for Philosophical Writing.*](/research/labeling-claims-by-kind-of-support/) Method note, version 1.0, November 2026. https://doi.org/10.5281/zenodo.24606204

Potvin, J. (2026b). [*Universal Inquiry: A Substrate-Neutral Architecture for Finite Inquiry.*](/research/universal-inquiry/) Framework and test plan, version 0.5, November 2026. https://doi.org/10.5281/zenodo.24686666

Potvin, J. (2026c). [*Push or Pull? Why Young People Are Not in Work or Study, and Whether It Appeals to Them.*](/research/push-or-pull/) Version 1.0, December 2026. https://doi.org/10.5281/zenodo.25400880

Powell, R. W. (1974). Comparative studies of the preference for free vs. response-produced reinforcers. *Animal Learning & Behavior* 2, 185-188. https://doi.org/10.3758/BF03199173

Randall, S. (2025). *Investigating the effects of novel hay presentation for bighorn sheep (Ovis canadensis) in managed care.* Honors thesis, Colorado State University. https://hdl.handle.net/10217/243079

Reinhardt, V. (1994). Caged rhesus macaques voluntarily work for ordinary food. *Primates* 35, 95-98. https://doi.org/10.1007/BF02381490

Rice, G. (1976). *The influence of multiple variables on the Protestant ethic effect.* MA thesis, Department of Psychology, Western Kentucky University. https://digitalcommons.wku.edu/theses/2756

Robertson, L. C. and Anderson, S. C. (1975). The effects of differing type and magnitude of reward on the contrafreeloading phenomenon in rats. *Animal Learning & Behavior* 3, 325-328. https://doi.org/10.3758/BF03213454

Rosenberger, K., Simmler, M., Nawroth, C., Langbein, J. and Keil, N. (2020). Goats work for food in a contrafreeloading task. *Scientific Reports* 10, 22336. https://doi.org/10.1038/s41598-020-78931-w

Rothkoff, L., Feng, L. and Byosiere, S.-E. (2024). Domestic pet dogs (*Canis lupus familiaris*) do not show a preference to contrafreeload, but are willing. *Scientific Reports* 14, 1314. https://doi.org/10.1038/s41598-024-51663-x

Sasson-Yenor, J. (2017). *Assessing preference for contrafreeloading and other feeding strategies in giraffe (Giraffa camelopardalis).* MA thesis, Hunter College, City University of New York. https://academicworks.cuny.edu/hc_sas_etds/183 (published as Sasson-Yenor, J. and Powell, D. M. (2019), *Zoo Biology*, https://doi.org/10.1002/zoo.21513)

Schnur, A. (1973). *An investigation of the influence of stress on the Protestant ethic effect.* MA thesis, Department of Psychology, Western Kentucky University. https://digitalcommons.wku.edu/theses/2833

Shyne, A. (2006). Meta-analytic review of the effects of enrichment on stereotypic behavior in zoo mammals. *Zoo Biology* 25(4), 317-337. https://doi.org/10.1002/zoo.20091

Singh, D. and Query, W. T. (1971). Preference for work over “freeloading” in children. *Psychonomic Science* 24, 77-79. https://doi.org/10.3758/BF03337901

Smith, G. E. (2020). *Presence and degree of contrafreeloading in African grey parrots (Psittacus erithacus).* MA thesis, Hunter College, City University of New York. https://academicworks.cuny.edu/hc_sas_etds/602

Smith, G. E., Bastos, A. P. M., Chodorow, M., Taylor, A. H. and Pepperberg, I. M. (2022). Contrafreeloading in kea (*Nestor notabilis*) in comparison to Grey parrots (*Psittacus erithacus*). *Scientific Reports* 12, 17415. https://doi.org/10.1038/s41598-022-21370-6

Stephens, R. M., Metze, L. P. and Craig, J. R. (1975). The Protestant ethic effect in a multichoice environment. *Bulletin of the Psychonomic Society* 6, 137-139. https://doi.org/10.3758/BF03333171

Swaisgood, R. R. and Shepherdson, D. J. (2005). Scientific approaches to enrichment and stereotypies in zoo animals: what has been done and where should we go next? *Zoo Biology* 24, 499-518.

Szeider, S. (2025). What do LLM agents do when left alone? Evidence of spontaneous meta-cognitive patterns. arXiv:2509.21224.

Tao, Y., Zhu, Y.-T., Li, H., Zhang, Q.-X. and Zhu, Y. (2025). Contrafreeloading and its influencing factors in budgerigars (*Melopsittacus undulatus*): Implications for their feeding and welfare. *Animal Welfare* 34, e21. https://doi.org/10.1017/awf.2025.15

Tarte, R. D. and Rasmussen, C. T. (1979). Training effects on contrafreeloading in rats housed in operant chambers. *Animal Learning & Behavior* 7, 69-74. https://doi.org/10.3758/BF03209660

Tarte, R. D. and Snyder, R. L. (1972). Barpressing in the presence of free food as a function of food deprivation. *Psychonomic Science* 26, 169-170. https://doi.org/10.3758/BF03335470 (erratum: *Psychonomic Science* 27, 11, https://doi.org/10.3758/BF03328871)

Tarte, R. D. and Vernon, C. R. (1974). Rats’ barpressing in the presence of free food as a function of fixed-ratio schedules. *Bulletin of the Psychonomic Society* 3, 34-36. https://doi.org/10.3758/BF03333384

Tarte, R. D., Townsend, S. G. and Vernon, C. R. (1973). Housing environments and the barpressing vs. freeloading phenomenon in rats. *Bulletin of the Psychonomic Society* 2, 69-71. https://doi.org/10.3758/BF03327716

Tarte, R. D., Townsend, S. G., Vernon, C. R. and Rovner, L. (1974). An examination of various deprivation-reward combinations in the barpressing vs. freeloading phenomenon in rats. *Bulletin of the Psychonomic Society* 3, 227-229. https://doi.org/10.3758/BF03333454

Taylor, G. (1972). A limitation of the contrafreeloading phenomenon. *Psychonomic Science* 29, 173-174. https://doi.org/10.3758/BF03342584

Thomson, P. (1966). *An examination of the phenomenon of preference for bar pressing over freeloading.* Honors project, Department of Psychology, Illinois Wesleyan University. https://digitalcommons.iwu.edu/psych_honproj/143

Van Os, J. M. C., Mintline, E. M., DeVries, T. J. and Tucker, C. B. (2018). Domestic cattle (*Bos taurus taurus*) are motivated to obtain forage and demonstrate contrafreeloading. *PLoS ONE* 13(3), e0193109. https://doi.org/10.1371/journal.pone.0193109

van Zeeland, Y. R. A., Schoemaker, N. J. and Lumeij, J. T. (2023). Contrafreeloading indicating the behavioural need to forage in healthy and feather damaging grey parrots. *Animals* 13(16), 2635. https://doi.org/10.3390/ani13162635

Varracchio, C., Gatto, E., Bertolucci, C. and Lucon-Xiccato, T. (2024). Do captive fish need cognitive enrichment? A test with a puzzle feeder in guppies. *Ethology* 130(5), e13442. https://doi.org/10.1111/eth.13442

Wang, S., Lobanova, S., Arbel, Y., Goldstein, S. and Salib, P. (2026). AI revealed preferences. arXiv:2608.26178, version 2.

Wilson, T. D., Reinhard, D. A., Westgate, E. C., Gilbert, D. T., Ellerbeck, N., Hahn, C., Brown, C. L. and Shaked, A. (2014). Just think: The challenges of the disengaged mind. *Science* 345, 75-77. https://doi.org/10.1126/science.1250830

Wolford, G. and Lustick, T. S. (1984). The effect of training on consumption time and preference. *Bulletin of the Psychonomic Society* 22, 57-60. https://doi.org/10.3758/BF03333760

Young, R. J. and Lawrence, A. B. (2003). Do domestic pigs in controlled environments contrafreeload? *Journal of Applied Animal Welfare Science* 6, 309-318. https://doi.org/10.1207/s15327604jaws0604_5
