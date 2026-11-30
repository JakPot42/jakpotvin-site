---
title: The Quantum Advantage Half-Life: How Long Claims of Quantum Advantage Last
short: The Quantum Advantage Half-Life
kind: Version 1.0, November 2026
date: November 2026
published: 2026-11-29
place: research
also: s-physics
summary: The Quantum Advantage Half-Life is the median time from a claim of quantum advantage to its first classical match, estimated with a survival method that also counts the claims not yet matched.
pdf: quantum-advantage-half-life.pdf
doi: 10.5281/zenodo.24665690
orcid: https://orcid.org/0009-0000-1700-0435
---

## Abstract

A claim of quantum computational advantage holds only until a classical method catches up. This paper names and measures how long that usually takes. The Quantum Advantage Half-Life is the median time from a claim of quantum advantage to its first classical match, estimated with a survival method that also counts the claims not yet matched. Using the eleven experimental claims and the statuses in LaRose’s review (version 3, August 2026), and counting a weak or strong refutation as a match, the half-life is 915 days, about 2.5 years (95 percent interval: 43 days to beyond the observed range). Leaving out the unmatched claims would give 1.5 years, a year too short. Counting only classical simulations that ran faster than the quantum computer, there is no half-life yet: 73 percent of claims have no such match after five years. The six matches came from only three papers, one of which matched four claims at once, so claims on the same task tend to fall together. In random circuit sampling and quantum simulation, every claim made after the task’s first match is still unrefuted.

**Keywords:** quantum advantage; quantum supremacy; classical simulation; refutation; survival analysis; Kaplan-Meier; half-life; random circuit sampling; Gaussian boson sampling

**Suggested citation:** Potvin, J. (2026). *The Quantum Advantage Half-Life: How Long Claims of Quantum Advantage Last.* Version 1.0, November 2026. https://doi.org/10.5281/zenodo.24665690

**Method.** I check each claim only against measured evidence, logic or plain fact, and I label it by the kind of support it has: Evidence, Logic, Distinction, Prediction or Open. The claim table lists the main claims with their labels; the labeling method is described in Potvin (2026a). The paper is part of the Universal Inquiry research program (Potvin 2026b).

## 1. The idea

A claim of quantum advantage says a quantum computer did a task faster than any classical computer could. Such claims rest on the best classical methods known at the time, so they can be overturned when classical methods improve: LaRose (2026) calls advantage a moving target. This paper measures how fast the target has moved so far.

**Definition.** The Quantum Advantage Half-Life is the median time from a claim of quantum advantage to its first classical match. It is estimated with the Kaplan-Meier method, so that claims not yet matched are counted for as long as they have been watched.

*S*(*t*) = ∏~*t*i≤*t*~ (1 − *d*~*i*~/*n*~*i*~), *H* = min{ *t* ∶ *S*(*t*) ≤ 0.5 }

Here *t* is the time since a claim, the *t*~*i*~ are the times at which matches happened, *d*~*i*~ is the number of claims matched at *t*~*i*~, and *n*~*i*~ is the number of claims still unmatched and still observed just before *t*~*i*~ (Kaplan and Meier 1958). *S*(*t*) is the share of claims still standing after time *t*, and *H* is the half-life. A claim not yet matched drops out of the count at the end of its observation without counting as a match.

The number answers a practical question: how long a new claim of advantage should be expected to stand, and so how long to wait before treating one as settled. It is a median, not a decay rate; section 4 shows the record does not follow a constant rate.

## 2. Data and what counts as a match

The data are the eleven experimental claims in Table 1 of LaRose’s review, version 3 (27 August 2026), with the dates given in its text. LaRose codes each claim by its strongest known classical result:

- **Challenged:** classical simulation was improved, or some part of the experiment was called into question.
- **Weakly refuted:** a new algorithm could likely match the experiment on a classical computer achievable in the near future.
- **Refuted:** a classical computer simulated the experiment faster than the quantum computer.

Two definitions of a match are used. The **main** one counts the first weak or strong refutation. The **strict** one counts only a strong refutation. A challenge is not a match under either. A claim with no match is observed up to 27 August 2026, the status date of the review.

| Claim (LaRose’s Table 1) | Claim date | Task | Status in LaRose v3 | First match (main definition) | Days to match, or days watched (+) |
|---|---|---|---|---|---|
| Google Sycamore, 53 qubits | 23 Oct 2019 | RCS | Refuted | 4 Nov 2021, Pan, Chen and Zhang; faster than the quantum computer 27 Jun 2024, Zhao et al. | 743 |
| USTC Jiuzhang | 3 Dec 2020 | GBS | Weakly refuted | 6 Jun 2023, Oh et al. | 915 |
| USTC Zuchongzhi, 56 qubits | 28 Jun 2021 | RCS | Challenged | None | 1,886+ |
| USTC Jiuzhang 2.0 | 29 Jun 2021 | GBS | Weakly refuted | 6 Jun 2023, Oh et al. | 707 |
| USTC Zuchongzhi 2.1, 60 qubits | 8 Sep 2021 | RCS | Challenged | None | 1,814+ |
| Xanadu Borealis | 1 Jun 2022 | GBS | Weakly refuted | 6 Jun 2023, Oh et al. | 370 |
| Google Sycamore, 67 qubits | 21 Apr 2023 | RCS | Unrefuted | None | 1,224+ |
| Google Sycamore, 70 qubits | 21 Apr 2023 | RCS | Unrefuted | None | 1,224+ |
| USTC Jiuzhang 3.0 | 24 Apr 2023 | GBS | Weakly refuted | 6 Jun 2023, Oh et al. | 43 |
| IBM Kyiv, 127 qubits | 14 Jun 2023 | QSim | Refuted | 26 Jun 2023, Tindall et al. | 12 |
| D-Wave Advantage, 567 qubits | 1 Mar 2024 | QSim | Unrefuted | None | 909+ |

RCS is random circuit sampling, GBS is Gaussian boson sampling and QSim is quantum simulation. The dates are LaRose’s; some are preprint dates and some are journal dates. The table and the calculation are in the paper’s materials (claims.csv and halflife.py).

## 3. Result

Counting a weak or strong refutation as a match, the Quantum Advantage Half-Life is 915 days, about 2.5 years.

![A step chart of the share of the eleven claims still unmatched against years since the claim, from 0 to 6 years. The main curve, counting weak or strong refutations, steps down from 100 percent to below 50 percent at 2.5 years, marked by dashed lines as the half-life of 915 days, and then stays flat at about 45 percent. The strict curve, counting only faster classical runs, drops once early and once at about 4.7 years and stays above 70 percent. Below the axis, the number of claims still watched and unmatched falls from 11 at the start to 0 at 6 years.](quantum-advantage-half-life-figure-1.png)
Figure 1: Share of the eleven claims in LaRose’s Table 1 still unmatched (Kaplan-Meier estimate). Dots mark matches; ticks mark claims not matched by 27 August 2026. Source: LaRose (2026), arXiv:2412.14703 version 3, Table 1 and Section 2 dates · 11 claims made 2019 to 2024 · statuses as of 27 August 2026 · computed in halflife.py.

The 95 percent interval for the half-life runs from 43 days to beyond the observed range (log-log method), because only six matches have happened. Under the strict definition the curve never falls to half: after the 2024 strong refutation of Google’s 2019 claim, 73 percent of claims still have no faster classical run.

## 4. What the numbers show

- **Counting unmatched claims changes the answer by a year.** The median of the six matched claims alone is 538.5 days (1.5 years). That leaves out the five claims that have stood for 909 to 1,886 days, so it understates how long claims last. The Kaplan-Meier half-life, which counts them, is 915 days.
- **What counts as a match decides whether there is a half-life at all.** With weak refutations counted it is 2.5 years. With only classical runs faster than the quantum computer counted, there have been two matches (after 12 days and 4.7 years) and no half-life. A weak refutation is itself a projection about classical computers of the near future, not a measured run.
- **The decay is not steady.** All six matches came within 915 days. The five claims not matched have been watched for 2.5 to 5.2 years without one. A constant-rate half-life, in the sense used for radioactive decay, does not describe this record, so the number is reported only as a median.
- **Claims fall together.** The six matches came from three papers. One tensor-network method (Oh et al. 2023) matched all four Gaussian boson sampling claims on the same day. There are therefore only three independent matching events, which is why the interval is so wide.
- **After a task’s first match, the next claims on that task have stood.** Random circuit sampling was first matched 743 days after its first claim; the two claims made after that match (Google, 67 and 70 qubits, 2023) are unrefuted after 3.4 years. Quantum simulation was first matched in 12 days; the one claim made after it (D-Wave, 2024) is coded unrefuted after 2.5 years, though that status is contested (section 5). All four Gaussian boson sampling claims came before that task’s first match and fell together.
- **The eighteen-month figure counts a different event.** Hagar (2026) writes that, with a single exception, every flagship demonstration of the noisy era was, within eighteen months, classically reproduced, shown to rest on classically tractable structure, or closed by a simulability theorem. Under LaRose’s coding, which counts classical simulation results only, three of the six matches came within eighteen months, three came later (707 to 915 days), and five claims have none. Hagar also counts general theorems that cover an experiment’s regime, and findings that an experiment rests on classically tractable structure, so the two records use different events; this is a difference of definition, not a finding that either is wrong.

## 5. Limits, next measurements, and what would change this

**Limits.**

- Eleven claims and three independent matching papers are a small record. The 95 percent interval for the half-life runs from 43 days to beyond the data, so the number describes the record so far; it is not a law.
- The statuses are LaRose’s coding. Some are contested. For D-Wave, Tindall et al. (2026; preprint March 2025) reported tensor-network simulations that match or beat the annealer on some of its problems, and D-Wave’s authors replied that the comparison covers only part of their study (King et al. 2025); Kshetrimayum et al. (2026) note that the largest and longest cases were not simulated. LaRose’s version 3 codes the claim unrefuted, and this paper follows the coding.
- Claims made after March 2024 are not in LaRose’s table. Examples are Zuchongzhi 3.0 (Gao et al. 2025), Google’s Quantum Echoes (Google Quantum AI and Collaborators 2025), the 3,050-photon Jiuzhang 4.0 experiment (Liu et al. 2026), Quantinuum’s 98-qubit processor (Ransford et al. 2026) and the claims IBM and partners placed on the Quantum Advantage Tracker in July 2026 (Kandala, Javadi-Abhari and Gambetta 2026). They are left out because their status would have to be coded here.
- The claim dates mix preprint and journal dates, as LaRose gives them. Moving a date by a few months changes single times but not which claims were matched.

**Next measurements.** Code the newer claims with LaRose’s three statuses and re-run the calculation; the Quantum Advantage Tracker could serve as a running record. Report the half-life by task as well as by claim, since claims on one task fall together. Measure how fast the classical cost falls: for Google’s 2019 claim, LaRose’s text gives a classical estimate of 10,000 years at the time of the claim, 15 hours on 512 GPUs in 2021, and 86.4 seconds on 1,432 GPUs in 2024.

**A test between two readings.** The pooled half-life and the task pattern make different predictions for claims made in 2025 and later. If the pooled half-life holds, about half of them will be weakly or strongly refuted within about 2.5 years. If the task pattern holds, claims on the three tasks already matched once will mostly stand. Coding those claims in 2028 will tell the two apart.

**The account should be revised if:**

- a longer list of coded claims moves the median;
- one of the five unmatched claims is matched, which would lower the level the curve has settled at;
- a status is recoded, for example D-Wave’s;
- counting challenges or simulability theorems as matches becomes the accepted standard, which would shorten the half-life.

## 6. How each claim stands

**Evidence** claims stand or fall on data. **Logic** claims stand or fall on whether they follow. **Distinction** claims separate two things that are often run together. **Prediction** claims say what a later measurement will show. **Open** means nothing objective settles it yet.

| Claim | Kind | Where it stands |
|---|---|---|
| Counting a weak or strong refutation as a match, the Quantum Advantage Half-Life of the eleven claims in LaRose’s table is 915 days (2.5 years) | Evidence | Computed from LaRose v3; 95 percent interval 43 days to beyond the data |
| Leaving out unmatched claims would understate it by about a year | Logic | Same data with censoring ignored: 538.5 days |
| Counting only classical runs faster than the quantum computer, there is no half-life yet; 73 percent of claims have no such match after five years | Evidence | Two such matches, after 12 days and 4.7 years |
| Whether there is a half-life at all depends on what counts as a match | Distinction | Shown by the main and strict definitions |
| Matches so far came within 2.5 years or not at all, so the decay is not at a constant rate | Evidence | Six matches by day 915; five claims unmatched after 909 to 1,886 days |
| The six matches came from three papers, one of which matched four claims | Evidence | LaRose’s text; Oh et al. (2023) |
| On random circuit sampling and quantum simulation, the claims made after the task’s first match are still unrefuted | Evidence | Three claims, as LaRose codes them; D-Wave’s status is contested |
| Hagar’s eighteen-month figure and LaRose’s record count different events | Distinction | Three of six matches came after eighteen months under LaRose’s coding |
| Claims made in 2025 and later will follow the pooled half-life, or the task pattern | Prediction | To be settled by coding those claims in 2028 |
| Quantum advantage on some task will hold permanently | Open | Not settled by a record of claims; needs hardness proofs or fault-tolerant experiments |

## 7. Related work

Listed for credit only, not used to judge anything here.

- **The record of claims and refutations:** LaRose (2026), the source of the data; Kshetrimayum et al. (2026), a review of the tensor-network challenges to the IBM, D-Wave and Google claims; Hangleiter (2026), who argues that quantum advantage has been achieved and notes that the 2019 experiment took two years to simulate classically.
- **Explanations of the pattern:** Hagar (2026) argues that noisy hardware can only run circuits that classical methods compress, and gives the eighteen-month figure discussed in section 4. Huang, Choi, McClean and Preskill (2026) use “pseudo-advantage” for an apparent advantage later matched by a classical strategy. Eisert and Preskill (2025) describe the gaps between current devices and useful advantage.
- **A running record:** the Quantum Advantage Tracker, launched in November 2025 by IBM, Algorithmiq, the Flatiron Institute and BlueQubit, where advantage candidates are tested against classical methods (Gambetta and Davis 2026).
- **Survival analysis of scientific claims:** Poynard et al. (2002) estimated a 45-year half-life of truth for clinical conclusions on cirrhosis and hepatitis; Shojania et al. (2007) measured how fast systematic reviews go out of date; Arbesman (2012) wrote on the half-life of facts in general.
- **Method and software:** Kaplan and Meier (1958) for the estimator; lifelines (Davidson-Pilon 2019) for the computation.
- **The name:** the phrase “advantage half-life” appears once, in management writing, as the “temporal advantage half-life” of a firm’s competitive edge (Dzreke et al. 2025). It is a different measure in a different field.

In the searches for this paper (Google Scholar exact phrase, 28 November 2026; web search, 29 November 2026), “quantum advantage half-life”, “half-life of quantum advantage”, “lifetime of quantum advantage”, and “time to refutation” with “quantum advantage” returned no results, and no survival analysis of quantum advantage claims was found.

## References

Checked on 28 and 29 November 2026 against arXiv, Crossref, PubMed and publisher records.

Arbesman, S. (2012). *The Half-Life of Facts: Why Everything We Know Has an Expiration Date.* Current.

Davidson-Pilon, C. (2019). “lifelines: survival analysis in Python.” *Journal of Open Source Software* 4(40): 1317. https://doi.org/10.21105/joss.01317

Dzreke, S. S., Dzreke, S. E., Dzreke, E., Dzreke, F. M. and Dzreke, C. (2025). “The 15-minute competitive tipping point: Velocity quotient (VQ), closed-loop automation, and the 12% customer retention imperative.” *Global Journal of Engineering and Technology Advances* 24(3): 223-235. https://doi.org/10.30574/gjeta.2025.24.3.0274

Eisert, J. and Preskill, J. (2025). “Mind the gaps: the fraught road to quantum advantage.” arXiv:2510.19928. https://arxiv.org/abs/2510.19928

Gambetta, J. and Davis, R. (2026). “Quantum Advantage Tracker: the race to advantage.” IBM Quantum blog, 23 February 2026. https://www.ibm.com/quantum/blog/quantum-advantage-tracker

Gao, D. et al. (2025). “Establishing a new benchmark in quantum computational advantage with 105-qubit Zuchongzhi 3.0 processor.” *Physical Review Letters* 134(9): 090601. https://doi.org/10.1103/PhysRevLett.134.090601

Google Quantum AI and Collaborators (2025). “Observation of constructive interference at the edge of quantum ergodicity.” *Nature* 646: 825-830. https://arxiv.org/abs/2506.10191

Hagar, A. (2026). “The NISQ Trap: Eight Years of Demonstrations the Hardware Was Built to Lose.” arXiv:2607.07530, version 3, 14 July 2026. https://arxiv.org/abs/2607.07530

Hangleiter, D. (2026). “Has quantum advantage been achieved?” arXiv:2603.09901. https://arxiv.org/abs/2603.09901

Huang, H.-Y., Choi, S., McClean, J. R. and Preskill, J. (2026). “Vast World of Quantum Advantage.” *Physical Review X* 16(3): 030501. https://doi.org/10.1103/tn89-g1xz (preprint arXiv:2508.05720, 2025)

Kandala, A., Javadi-Abhari, A. and Gambetta, J. (2026). “Researchers demonstrate quantum advantage through trusted quantum computation.” IBM Quantum blog, 30 July 2026. https://www.ibm.com/quantum/blog/quantum-advantage

Kaplan, E. L. and Meier, P. (1958). “Nonparametric estimation from incomplete observations.” *Journal of the American Statistical Association* 53(282): 457-481. https://doi.org/10.1080/01621459.1958.10501452

King, A. D. et al. (2025). “Beyond-classical computation in quantum simulation.” *Science* 388(6743): 199-204. https://doi.org/10.1126/science.ado6285

King, A. D. et al. (2025). Comment on “Dynamics of disordered quantum systems with two- and three-dimensional tensor networks.” arXiv:2504.06283. https://arxiv.org/abs/2504.06283

Kshetrimayum, A., Jahromi, S. S., Singh, S. and Orús, R. (2026). “Quantum advantage: a tensor network perspective.” arXiv:2603.18825. https://arxiv.org/abs/2603.18825

LaRose, R. (2026). “A brief history of quantum vs classical computational advantage.” *Quantum* 10: 2198 (published 1 September 2026). https://doi.org/10.22331/q-2026-09-01-2198. Preprint arXiv:2412.14703, version 3, 27 August 2026.

Liu, H.-L., Su, H., Deng, Y.-H. et al. (2026). “Gaussian boson sampling with 1,024 squeezed states in 8,176 modes.” *Nature* 653(8115): 687-692. https://doi.org/10.1038/s41586-026-10523-6. Preprint arXiv:2508.09092 (2025), titled “Robust quantum computational advantage with programmable 3050-photon Gaussian boson sampling”.

Oh, C., Liu, M., Alexeev, Y., Fefferman, B. and Jiang, L. (2024). “Classical algorithm for simulating experimental Gaussian boson sampling.” *Nature Physics* 20(9): 1461-1468. https://doi.org/10.1038/s41567-024-02535-8 (preprint arXiv:2306.03709, 6 June 2023)

Pan, F., Chen, K. and Zhang, P. (2022). “Solving the sampling problem of the Sycamore quantum circuits.” *Physical Review Letters* 129(9): 090502. https://doi.org/10.1103/PhysRevLett.129.090502 (preprint arXiv:2111.03011, 4 November 2021)

Potvin, J. (2026a). *Labeling Claims by Kind of Support: A Claim Table for Philosophical Writing.* Method note, version 1.0, November 2026. https://doi.org/10.5281/zenodo.24606204

Potvin, J. (2026b). *Universal Inquiry: A Substrate-Neutral Architecture for Finite Inquiry.* Framework and test plan, version 0.4, November 2026. https://doi.org/10.5281/zenodo.24636208

Poynard, T., Munteanu, M., Ratziu, V., Benhamou, Y., Di Martino, V., Taieb, J. and Opolon, P. (2002). “Truth survival in clinical research: an evidence-based requiem?” *Annals of Internal Medicine* 136(12): 888-895. https://doi.org/10.7326/0003-4819-136-12-200206180-00010

Quantum Advantage Tracker (2025-). https://quantum-advantage-tracker.github.io/

Ransford, A. et al. (2026). “A 98-qubit trapped-ion quantum computer with all-to-all connectivity.” *Nature* 655(8121): 81-86. https://doi.org/10.1038/s41586-026-10676-4

Shojania, K. G., Sampson, M., Ansari, M. T., Ji, J., Doucette, S. and Moher, D. (2007). “How quickly do systematic reviews go out of date? A survival analysis.” *Annals of Internal Medicine* 147(4): 224-233. https://doi.org/10.7326/0003-4819-147-4-200708210-00179

Tindall, J., Fishman, M., Stoudenmire, E. M. and Sels, D. (2024). “Efficient tensor network simulation of IBM’s Eagle kicked Ising experiment.” *PRX Quantum* 5: 010308. https://doi.org/10.1103/PRXQuantum.5.010308 (preprint arXiv:2306.14887, 26 June 2023)

Tindall, J., Mello, A. F., Fishman, M., Stoudenmire, E. M. and Sels, D. (2026). “Dynamics of disordered quantum systems with two- and three-dimensional tensor networks.” *Science* 392(6800): 868-872. https://doi.org/10.1126/science.adx2728 (preprint arXiv:2503.05693, March 2025)

Zhao, X.-H. et al. (2025). “Leapfrogging Sycamore: harnessing 1432 GPUs for 7x faster quantum random circuit sampling.” *National Science Review* 12(3): nwae317. https://doi.org/10.1093/nsr/nwae317 (preprint arXiv:2406.18889, 27 June 2024)
