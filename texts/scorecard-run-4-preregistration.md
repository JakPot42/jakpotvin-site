---
title: Preregistration: Philosopher Scorecard Run 4, the Buddha
short: Preregistration: Scorecard Run 4, the Buddha
kind: Version 1.0, November 2026
date: November 2026
published: 2026-11-29
place: research
summary: This preregistration fixes, before any coding, how the fourth run, on the Buddha, will be done and judged.
pdf: scorecard-run-4-preregistration.pdf
doi: 10.5281/zenodo.24665699
orcid: https://orcid.org/0009-0000-1700-0435
---

## Abstract

The Philosopher Scorecard scores philosophers’ factual claims against today’s evidence by a fixed, rerunnable procedure (Potvin 2026b). This preregistration fixes, before any coding, how the fourth run, on the Buddha, will be done and judged. Its main purpose is an out-of-sample test of the scoring rules (version 0.2), which were written after seeing the disagreements of the Marx run: two blind teams of three AI scorers will each score every result, and the rules pass if the two teams agree at a Cohen’s kappa of at least 0.6. The run also gives a second blind test of the testability screen (wording v0.3, pass mark 0.6). The source texts, every instruction file, the random seeds, the measures and the decision rules are listed below with SHA-256 checksums. No prediction is made about how the Buddha’s claims will fare.

**Keywords:** preregistration; philosopher scorecard; inter-rater reliability; Cohen’s kappa; Buddha; empirical claims; history of philosophy

**Suggested citation:** Potvin, J. (2026). *Preregistration: Philosopher Scorecard Run 4, the Buddha.* Version 1.0, November 2026. https://doi.org/10.5281/zenodo.24665699

**Version.** 1.0, frozen 29 November 2026. Part of the Universal Inquiry research program (Potvin 2026a). The full checksums and instruction files are published with this record.

## 1. Status at freezing

**Done before freezing.**

- The two encyclopedia entries were saved as text on 29 November 2026 and their SHA-256 checksums recorded (section 3).
- A general version of the extraction script was written. Its only change from the script used in earlier runs is that the start of the main text is given as an argument instead of being fixed in the code. Run on the Marx entry, it returns the same 63 candidate sentences as the Marx run.
- Every instruction file for this run was written and its checksum recorded.

**Not done before freezing.** The extraction script has not been run on either Buddha entry. No candidate sentence has been read or screened, no claim has been turned into a test, and no evidence has been searched.

**Coder 1.** The run is coordinated by coder 1, the AI agent that coordinated the earlier runs. While saving the entries, coder 1 saw the opening paragraph and the bibliography of each, and it has general background knowledge of research on meditation and Buddhism. For that reason coder 1 does no screening, operationalizing, scoring or adjudicating in this run. Its role is limited to running the scripts, preparing each coder’s input folder, merging claims that are exact duplicates (each merge logged) and computing the results.

## 2. What this run tests

**Main test: the scoring rules, out of sample.** In the Marx run, two blind teams scoring under rules v0.2 agreed on 52 of 72 labels (kappa 0.61), just above the pre-set pass mark of 0.6. Those rules were written after the Marx disagreements had been seen, so the Marx result is not a clean test (Potvin 2026b). The Buddha run is the first test of rules v0.2 on claims that had not been seen when the rules were written.

**Second test: the testability screen.** Screen wording v0.3 passed its first blind test on the Marx entry (kappa 0.89). This run tests it again on a different kind of entry.

**Results.** The run also produces the Buddha’s scores, with every measure listed in section 5.

**No prediction about the Buddha’s accuracy is made.** The run is judged only by the reliability tests and by whether the plan is followed.

**Why the Buddha.** The selection rule for the Scorecard ranks thinkers who have a Stanford Encyclopedia of Philosophy entry by 12 months of English Wikipedia pageviews (November 2025 to October 2026). The Buddha is first among those not yet scored.

## 3. Sources and fixed files

**Sources.** The claims come from the Stanford Encyclopedia of Philosophy entry “Buddha” by Mark Siderits (first published 17 February 2011, substantive revision 6 March 2023). The Internet Encyclopedia of Philosophy entry “Buddha” by Abraham Velez is used as a cross-check for omissions. Both texts were saved on 29 November 2026. They are kept but not redistributed, because they are copyrighted; the checksums show that the text used is the text frozen here.

**Fixed files.** The first 16 characters of each SHA-256 checksum are shown; the full values are in checksums.txt, published with this record. Files marked “same” are byte-for-byte the files used in the Marx run.

| File | Used for | SHA-256 (first 16) |
|---|---|---|
| SEP entry text | Claims | 808048bb6d752c3f |
| IEP entry text | Cross-check | fa8f429fc14e4865 |
| extract_v2.py | Candidate sentences | 163cd3d7c583fd24 |
| screen_v0.3_instructions.md (same) | Testability screen | 532654355eb186c9 |
| run_notes_buddha.md | Era cutoff, attribution rule | 09b8a17f68ec942e |
| screen_task_buddha.md | Screening coders’ task | dfe507a9346e1bbe |
| tiebreak_task_buddha.md | Held pool and era ties | d50e5e8afd562eaf |
| operationalization_instructions_v1.md | Writing the tests | da4b9250f4679f0e |
| wording_check_instructions_v1.md | Checking the tests | 9f3553288f75be13 |
| scoring_instructions_v0.2_buddha.md | Scoring | b6988f4ffa0e2365 |
| adjudicator_instructions_v0.2.md (same) | Adjudication | 495dd33737ea9e0d |

The scoring instructions are the Marx file (SHA-256 beginning a6067a4ad41f84c0) with one change: the name of the entry file in the input folder. The two instruction files for writing and checking the tests are new: in earlier runs those instructions were given in the task message and not saved as files.

**Era cutoff.** The Stanford entry dates the Buddha “fl. circa 450 BCE”. For the era rule, which asks whether a fair test was possible before the philosopher’s death, the cutoff is set at 400 BCE. This is a convention; with either cutoff, the methods that existed (records, observation, simple counts) are the same kind.

**Attribution.** A claim counts as the Buddha’s if the entry attributes it to him or to the early teachings it treats as his. Claims the entry attributes only to later Buddhist schools or philosophers do not count.

## 4. Procedure

**Coders.** Every coder is a fresh AI agent (Claude, made by Anthropic), started with only its own input folder and instructions, and blind to the other coders and to all earlier Scorecard work. Coder numbers continue from the earlier runs.

| Step | Who | Rule |
|---|---|---|
| 1. Extraction | Script | extract_v2.py on the Stanford text, name “Buddha”, start of main text “1. Buddha as Philosopher” |
| 2. Screen and reading passes | Coders 21 and 22, separately | Screen the candidates under wording v0.3; read the whole Stanford entry, then the whole Internet Encyclopedia entry, and list claims the candidates missed |
| 3. Cross-screen | Coders 21 and 22 | Each screens the other’s reading-pass claims without seeing the other’s codes |
| 4. Consensus | Rule | Core: yes from one coder and not no from the other. Held pool: borderline from both. Excluded: no from either, logged |
| 5. Pool and era ties | Coder 23 | A held-pool claim is scored only if coder 23 codes it yes; coder 23 also settles era disagreements |
| 6. Merge and ids | Coder 1 | Exact duplicates merged, each merge logged. Ids: B for Stanford claims, I for claims found only in the Internet Encyclopedia entry, P for pool claims that enter |
| 7. Tests | Coder 24 | Writes the test for every claim, with parts and two readings where needed; no web access |
| 8. Wording check | Coder 25 | Checks only that each test is neither easier nor harder than the claim’s words; changes applied and logged |
| 9. Freeze | Coder 1 | SHA-256 of the tests recorded before any evidence search |
| 10. Item split | Seed | Items shuffled with Python random.seed(20261210); each item, with all its parts and readings, goes to the coder with the fewest rows so far (ties to the lower coder number). Team 2 uses the same split |
| 11. Scoring | Team 1: coders 26, 27, 28. Team 2: coders 29, 30, 31 | Scoring instructions v0.2; each scorer runs its own evidence search |
| 12. Adjudication | Coders 32 and 33 separately; split decider coder 34 | Adjudicator instructions v0.2. Both scorers’ notes cut to their first 90 words and first five sources; order shown as X and Y set by random.seed(20261211); the two adjudications shown to coder 34 as P and Q in an order set by random.seed(20261212) |

**Merge rule.** Where the two teams give the same label, it stands; if their grades are one step apart, the weaker grade is kept. Every label disagreement, and every grade gap of two or more steps, goes to both adjudicators. Where the two adjudicators give the same label and grade, that result stands; otherwise coder 34 chooses between them.

**If the screen test fails** (kappa below 0.6 on the script candidates), the screen wording is rewritten as v0.4 before any scoring, the disputed candidates go to coder 23 under v0.4 with the other codes hidden, and the majority code decides; three different codes count as borderline.

**Analysis scripts.** The agreement and merge scripts are copies of those used in the Marx run (team_agreement.py and merge_v03.py) with only file paths, coder numbers and seeds changed. Their checksums are recorded before any team output exists.

## 5. Measures, pass marks and decisions

**Main measure.** Cohen’s kappa (Cohen 1960), unweighted, over five labels (Supported, Partly supported, Not supported, Mixed, Untested), between team 1 and team 2 across all results, where a result is one reading or part of one claim. Pass mark: 0.60. Also reported: raw agreement, chance agreement, a 95 percent bootstrap interval for kappa (2,000 resamples of claims, each with all its results, random.seed(20261213)), and kappa within each of the three item groups.

**Other reliability measures.**

- Screen: three-category kappa (yes, borderline, no) between coders 21 and 22 on the script candidates, pass mark 0.60; also testable versus not.
- Era codes: agreement and kappa between coders 21 and 22.
- Grades: exact agreement, and agreement within one step, between the teams.
- Adjudicators: kappa between coders 32 and 33.

**Scores**, reported for reading A and reading B (a result with one reading counts under both):

- **Accuracy** = (Supported + half of Partly supported) divided by results labeled Supported, Partly supported, Not supported or Mixed. Also strict accuracy (Partly supported counted as 0) and lenient accuracy (counted as 1).
- **Worst and best reading per claim**: accuracy taking the lower, or the higher, scoring reading of each two-reading claim.
- **Coverage** = labeled results divided by all results (Untested results are not labeled).
- **Foresight** = accuracy on E2 results; **E1 accuracy** = accuracy on E1 results.
- Label counts and grade counts.
- Each team’s own scores, beside the adjudicated scores.
- Every score with and without IEP-only claims.

**Decisions.**

- Team kappa of 0.60 or more: the adjudicated labels become the Buddha scores, version 1.0, and rules v0.2 are reported as passing an out-of-sample test.
- Team kappa below 0.60: version 1.0 is still reported, marked provisional for label reliability, and the scoring rules are revised before the next run. No Buddha label is changed by a later rule revision without a new, dated version.
- Screen kappa below 0.60: the v0.4 path in section 4.
- All results are published, whether the tests pass or fail.

## 6. Deviations, limits and release

**Deviations.** Any departure from this plan is logged with its date, its reason, and whether it was made before or after the output it could affect. The log is published with the results.

**Interrupted coders.** If a coder stops on a usage or search limit, it is resumed with the same inputs, and no label is guessed. A coder that cannot finish is replaced by a fresh coder for its unfinished rows, and the replacement is logged.

**Limits.**

- All coders are AI systems from one model family, so their agreement may be higher than agreement between human coders would be. Scoring a sample by a human coder is not part of this plan.
- The Stanford entry’s emphasis decides which claims are scored; the second encyclopedia reduces this but does not remove it.
- The Buddha’s dates are uncertain, and the era cutoff of 400 BCE is a convention.

**Release.** With the results, the record will include the candidate list, every coder’s output, the frozen tests, the adjudication packets with their sealed key maps, the scripts, the deviation log and all checksums. The encyclopedia texts are not redistributed.

## References

Cohen, J. (1960). “A Coefficient of Agreement for Nominal Scales.” *Educational and Psychological Measurement* 20(1): 37-46. https://doi.org/10.1177/001316446002000104

Potvin, J. (2026a). *Universal Inquiry: A Substrate-Neutral Architecture for Finite Inquiry.* Framework and test plan, version 0.4, November 2026. https://doi.org/10.5281/zenodo.24636208

Potvin, J. (2026b). *The Philosopher Scorecard: A Rerunnable Method for Scoring Philosophers’ Factual Claims Against Current Evidence.* Version 1.0, November 2026. https://doi.org/10.5281/zenodo.24665697

Siderits, M. (2011; substantive revision 2023). “Buddha.” *Stanford Encyclopedia of Philosophy.* https://plato.stanford.edu/entries/buddha/

Velez, A. “Buddha.” *Internet Encyclopedia of Philosophy.* https://iep.utm.edu/buddha/
