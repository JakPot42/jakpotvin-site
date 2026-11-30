---
title: When Does Compressed Control Win? A Preregistered Simulation of Emotion-Like Modes Under Compute Budgets
short: Compressed Control
kind: Version 1.0, November 2026
date: November 2026
published: 2026-11-29
place: research
also: s-tech
summary: Compression pays in the band between the smallest budgets at which each architecture can act competently, and that band widens when there is more to track.
pdf: compressed-control-simulation.pdf
doi: 10.5281/zenodo.24665714
orcid: https://orcid.org/0009-0000-1700-0435
---

## Abstract

An earlier essay in the Universal Inquiry program proposed that emotion evolved partly as control-state compression: switching the whole system into one mode trades precision for speed. It made three predictions. Compressed control should beat explicit optimization when deadlines are tight, lose when there is time to optimize, and be easier to manipulate. This paper tests all three in a simulated foraging task with predators and harmless look-alike decoys. It compares an explicit optimizer, a two-mode controller and a continuous-signal controller that share one planner and one compute budget per decision. The design, code and analysis were frozen by checksum before the confirmatory run of 12,000 episodes. All three preregistered tests passed. Exploratory breakdowns narrow the first result: the mode controller won only at budgets too small for the explicit optimizer to plan even one step ahead, and once both could plan, no difference was detected without decoys. The results support a sharper version of the hypothesis. Compression pays in the band between the smallest budgets at which each architecture can act competently, and that band widens when there is more to track. The same clutter makes compressed control easier to mislead.

**Keywords:** emotion; control-state compression; bounded computation; agent simulation; preregistration; manipulation; decoys

**Suggested citation:** Potvin, J. (2026). *When Does Compressed Control Win? A Preregistered Simulation of Emotion-Like Modes Under Compute Budgets.* Version 1.0, November 2026. https://doi.org/10.5281/zenodo.24665714

**Method.** I test predictions stated in an earlier essay with a simulation whose design, code and analysis were fixed and checksummed before any confirmatory run. Each claim is labeled by the kind of support it has: Evidence, Logic, Distinction, Conditional, Prediction or Open (Potvin 2026a). Results the preregistration did not name are marked exploratory. The paper is part of the Universal Inquiry research program (Potvin 2026b).

## The question

The essay “Does Intelligence Need Emotion?” (Potvin 2026c) states hypothesis E4. A bounded organism facing fast threats cannot work out every response from scratch, so a single coordinated state that shifts attention, valuation and action together saves time. The essay calls this control-state compression and predicts that compressed control should win when deadlines are tight and threats are fast, lose when there is time to optimize each choice, and be easier to manipulate, because whoever can trigger the threat mode redirects the whole system at once. If compressed control never wins even under time pressure, the hypothesis is weakened.

This paper asks whether those three predictions hold in a controlled setting where the only difference between agents is how they set priorities. It tests the logic of the hypothesis, not the evolutionary history.

## 1. Design

**Task.** An 11 by 11 grid, 250 steps per episode. Three food items are worth 1 point each and reappear elsewhere when eaten. Two predators chase the agent when it is within 6 cells, stepping toward it with probability *s* (threat speed) and otherwise moving at random. A capture costs 10 points and moves the agent away. Decoys look exactly like predators but always move at random. The score is food eaten minus 10 times captures.

**One planner, one budget.** All three agents use the same lookahead planner over five moves (stay or step in four directions), the same payoffs and the same cost accounting. A decision’s cost is one unit per node of the full lookahead tree times the number of entities the agent models, plus the agent’s own overhead. The planner takes the deepest full depth the budget allows, up to 5. If the budget cannot pay for depth 1, the agent moves at random. The budget per decision stands in for the deadline.

**Three architectures.**

- **A, explicit optimization:** models every food item and every look-alike whose estimated chance of chasing is at least 0.5, learned from its observed moves. It weighs food and capture at their true values, and pays 1 unit per look-alike per step to keep its estimates.
- **B, global modes:** a 1-unit trigger switches to THREAT mode when any look-alike is within 3 cells, and to FORAGE mode otherwise. THREAT models only nearby look-alikes and ignores food; FORAGE models only food and ignores threats.
- **C, neuromodulator-like control:** a 1-unit continuous threat signal sets how much food and capture are weighted and how far the agent attends to each.

**Grid.** Ten budgets from 8 to 4,096 units, two threat speeds (1.0 fast, 0.6 slow), 0 or 3 decoys, and seeds 1 to 100 for every cell. The same seeds are used for every architecture, so each comparison is paired. Tight budgets are 16, 32 and 64; loose budgets are 1,024, 2,048 and 4,096.

**Preregistered tests.** H1: with fast threats and no decoys, B scores higher than A at tight budgets. H2: under the same conditions, A scores higher than B at loose budgets. H3: with fast threats at loose budgets, adding decoys lowers B’s score more than A’s. Each test uses paired seed-level differences, averaged over the budgets in the set, with a percentile bootstrap (10,000 resamples) at the 98.33 percent level (0.05 divided by 3). A secondary test, H4, asked whether B’s tight-budget advantage is larger with fast threats than slow ones.

**What ran before the freeze.** Mechanics tests that do not compare architectures, a timing run on one non-confirmatory seed that printed no scores, and a pipeline smoke test whose output was discarded unread. The design, all constants and the analysis were fixed by reasoning before any comparative output was seen. No change was made after the freeze.

## 2. Preregistered results

Differences are in points per episode, paired by seed (100 seeds).

| Test | Prediction | Mean difference | 98.33% interval | Result |
|---|---|---|---|---|
| H1 | B above A, tight budgets, fast threats | 67.6 | 63.3 to 71.8 | Passed |
| H2 | A above B, loose budgets, fast threats | 2.4 | 0.6 to 4.1 | Passed |
| H3 | Decoys cost B more than A, loose budgets | 5.5 | 2.7 to 8.3 | Passed |

The secondary test H4 also passed: B’s tight-budget advantage was 25.1 points larger with fast threats than slow ones (95 percent interval 20.7 to 29.5). By the reading rule fixed in advance, H1 and H2 passing together support the trade-off E4 describes, and H3 passing supports the claim that mode-level control is easier to hijack.

## 3. What drives the results (exploratory)

The preregistered tests average over budgets, which hides where the effects come from. Breaking them down shows a clear pattern.

**H1 rests on budgets where A cannot plan at all.** A needs 27 units to look one step ahead (5 nodes times 5 entities, plus 2 units of bookkeeping). At budgets 8 and 16 it therefore moves at random and is caught about 21 times per episode. B needs at most 16 units in FORAGE mode and 6 to 11 in THREAT mode, so at budget 16 it plans every step and is caught under once per episode. That single budget produces the whole H1 effect. Restricted to budgets 32 and 64, where both can plan, B minus A is -0.6 points (95 percent interval -2.4 to 1.0): no difference detected.

| Budget | A’s mean depth, no decoys | B minus A, no decoys | A’s mean depth, 3 decoys | B minus A, 3 decoys |
|---|---|---|---|---|
| 8 | 0 | 173.6 (163.8 to 183.2) | 0 | 49.4 (38.2 to 61.0) |
| 16 | 0 | 204.1 (194.9 to 213.4) | 0 | 174.3 (165.5 to 183.3) |
| 32 | 1.00 | -1.0 (-2.8 to 0.7) | 0.86 | 21.3 (15.6 to 27.5) |
| 64 | 1.00 | -0.3 (-2.1 to 1.4) | 1.00 | -10.1 (-12.9 to -7.5) |
| 1,024 | 3.00 | -2.9 (-4.9 to -1.0) | 2.94 | -9.2 (-11.5 to -6.9) |
| 4,096 | 4.00 | -2.1 (-3.6 to -0.6) | 3.79 | -6.0 (-8.4 to -3.6) |

Fast threats; means with 95 percent bootstrap intervals over 100 paired seeds.

**Extra depth did not help B once A could plan.** At budget 64 with fast threats and no decoys, B searched almost twice as deep as A (mean depth 1.95 against 1.00) and still scored the same. Compression spends its savings on a narrower problem: in THREAT mode it ignores food entirely.

**Decoys raise A’s floor and widen the band where B wins.** With 3 decoys, A must model every look-alike it has not yet judged harmless and pays bookkeeping for all five. Its cost for one step of lookahead rises to between 30 and 45 units. At budget 32, A fell back to random moves on 14 percent of steps, and B beat it by 21.3 points. By budget 64 both could plan, and B lost.

**Decoys also mislead B above the floor (H3).** At loose budgets with fast threats, decoys cut B’s score by 6.8 points and A’s by 1.3. B’s trigger cannot tell a decoy from a predator, so decoys keep it in THREAT mode and inside its threat model. A learns which look-alikes chase and stops modeling the rest. With slow threats the gap was larger: decoys cost B 10.0 points and A 1.7.

**The precision cost of modes is large when threats are slow.** With slow threats and no decoys at loose budgets, A beat B by about 14 points (at 1,024: 15.0, 95 percent interval 12.6 to 17.6). A ate about 23 food items per episode and B about 13, because B spent three quarters of its steps in THREAT mode and ignored food there. With fast threats every architecture spent most of the episode escaping, ate about 3 items, and the differences above the floor were small. H4’s result comes mostly from budget 16, where A moves at random and fast predators punish that more; at 32 and 64 it reflects B losing less to A when threats are fast.

**C, reported without a hypothesis.** The continuous-signal controller was never best at loose budgets, and with slow threats it scored between A and B. It was best in two tight cells with decoys (budget 32, both speeds), where its shrinking attention radii kept its planning cost lowest.

## 4. What this changes

The preregistered result stands: in this task, compressed control won under tight deadlines, lost when there was time to optimize, and was easier to mislead. But the first prediction holds in a narrower form than the essay states it. Call the smallest budget at which an architecture can plan at least one step on every decision its **competence floor**. Here, compression did not use a tight budget better. It lowered the floor. Its advantage appeared only between the two floors and vanished once explicit optimization could act.

A sharper statement of E4 follows, as a prediction for other tasks: **compressed control wins when the time available per decision falls between what a mode-based controller needs and what full explicit optimization needs. The band widens as the number of things to track grows. Above it, compression loses, and loses most when harmless look-alikes are common.** Clutter therefore cuts both ways. It is what makes compression worth having, by pushing explicit optimization’s floor up, and it is also what makes compression exploitable.

This restatement is testable. It predicts that adding more tracked entities should move the crossover budget upward in proportion to the explicit optimizer’s per-entity cost, and that a mode controller with any means of discounting look-alikes should lose less to decoys.

## 5. Limits, and what would change this

- **One task and one cost model.** Every architecture’s cost grows linearly with the number of entities it models. Under a cost model where explicit optimization is cheap per entity, for example a learned policy that does not plan, the gap between floors could close, and with it B’s advantage.
- **Where the tight set fell.** The tight budgets (16, 32, 64) were chosen before the run without working out that A’s floor would be 27 units, although that follows from the design. A test limited to budgets where A can plan would have failed. Readers should give H1 the narrower reading in Section 4.
- **H3’s direction is partly built in.** B’s trigger cannot distinguish decoys by construction, and A can learn to. The test measures how large the cost is in this design, not whether a mode controller must be fooled. A also treated decoys as threats at first and paid for that.
- **Fast threats dominate.** With fast threats, scores above the floor ranged from about -2 to -15 and the H2 difference was a few points, so H2 rests on a small effect.
- **Hand-set constants.** Trigger radii, attention radii and weights were set by reasoning and not tuned. Other settings could change the sizes of the effects.
- **Public timestamp.** The freeze was recorded by SHA-256 checksums in the program’s dated log before the confirmatory run, not with a public registry. The deposited files match those checksums, so readers can confirm the code that produced the results is the code described, but the timing of the freeze rests on that log.
- **Not tested here:** whether emotion evolved this way. The simulation shows the trade-off is coherent and has the predicted shape in one setting.

## 6. How each claim stands

Kinds: Evidence, Logic, Distinction, Conditional, Prediction, Open.

| # | Claim | Kind | Basis | Status |
|---|---|---|---|---|
| 1 | Mode control beat explicit optimization at tight budgets (H1) | Evidence | Preregistered test, Section 2 | Passed |
| 2 | H1’s effect comes from budgets below A’s competence floor; above it no difference was detected without decoys | Evidence | Exploratory breakdown, Section 3 | Holds in this task |
| 3 | Explicit optimization beat mode control at loose budgets (H2) | Evidence | Preregistered test; small with fast threats, large with slow (exploratory) | Passed |
| 4 | Decoys cost mode control more than explicit optimization (H3) | Evidence | Preregistered test | Passed; direction partly built in |
| 5 | Compression lowers the competence floor rather than using a tight budget better | Evidence | Section 3; depth at budget 64 | Holds in this task |
| 6 | Clutter both widens the band where compression wins and makes it easier to mislead | Evidence | Section 3, with and without decoys | Holds in this task |
| 7 | Compression wins between the two floors, and the band widens with what must be tracked | Prediction | Section 4 | Open in other tasks |
| 8 | Emotion evolved partly as control-state compression | Open | Not tested by a simulation | Open |

**Open points.** Claims 2, 5 and 6 are exploratory and should be confirmed with their own preregistration. Claim 7 is the restated hypothesis.

## 7. Data and code

Deposited with this paper: the frozen preregistration (prereg.md), the simulation (sim.py), its mechanics tests (test_sim.py), the grid runner (run.py), the preregistered analysis (analyze.py), the exploratory breakdown (explore.py), the raw results for all 12,000 episodes (results.csv), the analysis outputs and checksums.txt. Running run.py and then analyze.py reproduces every number in Section 2. SHA-256 of the five files frozen before the run, and of the results file the run wrote:

- prereg.md: 6ebded6b30c39aa35d5eb210d8e5149a8e3187f33bae65f82e5bd6a965f9f779
- sim.py: 9053645d65fad076c43a4820e1db601612d0b149977712abd7cedc8ff7eca928
- test_sim.py: c9065e2cca24d562c82dbb659c7e5a4e66915a97bc6887f01a67e8c6dc155c49
- run.py: e496a1a32a84f5b4c83cc9bbc6a870e4fcb7fcefc66af8fbba86a6787588357a
- analyze.py: c02e87037a9edf528e8f9e3a035b518d178336a1dacd36bf069739c8c55230b2
- results.csv: 94e00e8a8fcbbca17e9d0b8554c0733a7a6d6135d729f3a1871499bd42074c21

## 8. What’s new here

The labels say what the searches found, not how good each idea is.

- **A matched, preregistered test of all three E4 predictions under one compute budget: new combination.** Earlier simulations show that emotion-like control can save computation (Broekens, Kosters and Verbeek 2007; Antos and Pfeffer 2011) and that simple affective states evolve under limited resources (Scheutz 2001). A single design that matches the planner and budget across architectures and measures the speed gain, the precision loss and the cost of decoys together was not found. Searched on 29 November 2026.
- **The competence-floor band: new combination.** That deliberation costs time and that cheap heuristics pay when time is short is established (Simon 1967; Russell and Wefald 1991; Lieder and Griffiths 2020). Locating compression’s advantage in the gap between two architectures’ minimum workable budgets, and predicting that the gap widens with the number of tracked entities, was not found. The term was not found in this sense.
- **Clutter cuts both ways: not found.** That one variable, the number of look-alikes, both creates compression’s advantage and creates its exploitability was not found in the searches.
- **Mode triggers are costly when false alarms are common: known in substance.** The cost side of a cheap, sensitive trigger is the smoke-detector principle (Nesse 2005). H3 measures it in one design.

## 9. Related work

Listed for credit only, not used to judge anything here.

- **Emotion as coordination and interrupt:** Cosmides and Tooby (2000); Simon (1967). E4 builds on both.
- **Emotion-like control that saves computation:** Broekens, Kosters and Verbeek (2007) let affect decide how much anticipatory simulation an agent runs and found it reduced the simulation needed. Antos and Pfeffer (2011) model emotions as shifts in goal priority and find near-optimal foraging at a fraction of the computation. Scheutz (2001) studies how simple affective states evolve in agents with limited resources. Gros (2011) argues emotional control may be needed when information, computing power and time are scarce.
- **Computation as a cost:** Russell and Wefald (1991) on metareasoning; Lieder and Griffiths (2020) on resource-rational analysis.
- **False alarms and defenses:** Nesse (2005), the smoke-detector principle.
- **Survey:** Moerland, Broekens and Jonker (2018) on emotion in reinforcement learning agents.

## References

Checked on 29 November 2026 against Crossref and publisher records.

Antos, D. and Pfeffer, A. (2011). “Using emotions to enhance decision-making.” In *Proceedings of the Twenty-Second International Joint Conference on Artificial Intelligence (IJCAI 2011)*, pp. 24-29. https://doi.org/10.5591/978-1-57735-516-8/IJCAI11-016

Broekens, J., Kosters, W. A. and Verbeek, F. J. (2007). “Affect, anticipation, and adaptation: affect-controlled selection of anticipatory simulation in artificial adaptive agents.” *Adaptive Behavior* 15(4): 397-422. https://doi.org/10.1177/1059712307084686

Cosmides, L. and Tooby, J. (2000). “Evolutionary psychology and the emotions.” In M. Lewis and J. M. Haviland-Jones (eds), *Handbook of Emotions*, 2nd edition, pp. 91-115. Guilford.

Gros, C. (2011). “Emotional control - conditio sine qua non for advanced artificial intelligences?” arXiv:1112.1330.

Lieder, F. and Griffiths, T. L. (2020). “Resource-rational analysis: understanding human cognition as the optimal use of limited computational resources.” *Behavioral and Brain Sciences* 43: e1. https://doi.org/10.1017/S0140525X1900061X

Moerland, T. M., Broekens, J. and Jonker, C. M. (2018). “Emotion in reinforcement learning agents and robots: a survey.” *Machine Learning* 107(2): 443-480. https://doi.org/10.1007/s10994-017-5666-0

Nesse, R. M. (2005). “Natural selection and the regulation of defenses: a signal detection analysis of the smoke detector principle.” *Evolution and Human Behavior* 26(1): 88-105. https://doi.org/10.1016/j.evolhumbehav.2004.08.002

Potvin, J. (2026a). *Labeling Claims by Kind of Support: A Claim Table for Philosophical Writing.* Method note, version 1.0, November 2026. https://doi.org/10.5281/zenodo.24606204

Potvin, J. (2026b). *Universal Inquiry: A Substrate-Neutral Architecture for Finite Inquiry.* Framework and test plan, version 0.4, November 2026. https://doi.org/10.5281/zenodo.24636208

Potvin, J. (2026c). *Does Intelligence Need Emotion? Separating Control from Feeling.* Essay, version 1.0, November 2026. https://doi.org/10.5281/zenodo.24665705

Russell, S. and Wefald, E. (1991). “Principles of metareasoning.” *Artificial Intelligence* 49(1-3): 361-395. https://doi.org/10.1016/0004-3702(91)90015-C

Scheutz, M. (2001). “The evolution of simple affective states in multi-agent environments.” AAAI Fall Symposium, Technical Report FS-01-02. AAAI Press. https://cdn.aaai.org/Symposia/Fall/2001/FS-01-02/FS01-02-024.pdf

Simon, H. A. (1967). “Motivational and emotional controls of cognition.” *Psychological Review* 74(1): 29-39. https://doi.org/10.1037/h0024127
