---
title: How Long Encryption Lasts, and How Much of Today’s Web Traffic Could Be Read Later: A Preregistered Survival Analysis and Exposure Estimate
short: How Long Encryption Lasts
kind: Version 1.0, December 2026
date: December 2026
published: 2026-12-14
place: research
also: s-tech
summary: Cloudflare Radar measured 72.2% of human HTTPS requests using post-quantum key agreement in November 2026.
pdf: how-long-encryption-lasts.pdf
doi: 10.5281/zenodo.25174084
orcid: https://orcid.org/0009-0000-1700-0435
---

## Abstract

Recorded encrypted traffic stays secret only as long as the cryptography that protected it stays unbroken. This preregistered study asks two questions. Part A: how long have deployed confidentiality primitives lasted from first standardisation to the first public practical break? From a fixed list of standards documents (SSL and TLS, SSH, IKE and IPsec, GSM to 5G, Wi-Fi, Bluetooth, OpenPGP and the US federal cipher standards), two coders working blind and a third reader built 67 units (a primitive at one parameter set); 17 had an executed public practical break by 12 December 2026, between 0.5 and 23.1 years after standardisation. Kaplan-Meier survival at 25 years was 0.63 (95% interval 0.46 to 0.76), so the plan’s reading is inconclusive, with the interval close to the “most survived” boundary; without the seven export-grade units, most survived (0.73, 0.55 to 0.84), but that sensitivity reading does not hold under combined alternative codings. Part B: if HTTPS traffic to Cloudflare is recorded, how much of it could a quantum computer make readable while it is still sensitive? Cloudflare Radar measured 72.2% of human HTTPS requests using post-quantum key agreement in November 2026. Combined with the Global Risk Institute’s 2025 expert survey, a request sent that month has an expected 19% chance of becoming readable within a 25-year confidentiality period under the plan’s rule for the survey’s printed values, and 23% using the full answer counts the survey prints in its appendix (an analysis added after review); for traffic sent in 2024 the figures are 60% and 70%. Keeping a month’s exposure below 1% would need about 99% of its traffic protected. Exposure is higher for automated traffic and for traffic that must also be protected on the leg from Cloudflare to the customer’s server, where 27.5% of servers were ready. Plan, code and tests were frozen by SHA-256 before any outcome data; a second analyst, given the plan, the inputs and the frozen code’s conventions but not the code or any result, reproduced every number.

**Keywords:** cryptography; post-quantum cryptography; harvest now decrypt later; cipher lifetimes; survival analysis; Kaplan-Meier; TLS; Cloudflare Radar; quantum threat timeline; preregistration

**Suggested citation:** Potvin, J. (2026). *How Long Encryption Lasts, and How Much of Today’s Web Traffic Could Be Read Later: A Preregistered Survival Analysis and Exposure Estimate.* Version 1.0, December 2026. https://doi.org/10.5281/zenodo.25174084

**Method.** I check each claim only against logic, mathematics, measured evidence or the published record, and I label it by the kind of support it has: Evidence, Logic, Distinction, Conditional or Open. The questions, the frame of standards documents, the unit, start and event definitions, the data sources, the estimand, the reading rules, the sensitivity analyses and the analysis code with its tests were written and frozen by SHA-256 on 12 December 2026 (22:59 UTC) before any unit was coded or any outcome series was downloaded. Two coders built the unit file separately and blind to each other; a third reader resolved every difference against the primary sources. A second analyst, given the plan, the input files and short addenda stating the frozen code’s conventions (date handling, interval and tie rules, fallbacks), but not the code or any result, rebuilt every number with separate code and extracted the expert-survey values independently; the rebuild therefore checks the arithmetic and the extraction, not whether the code’s conventions match the plan. An adversarial reviewer then checked the freeze, reran the code, rebuilt the inputs from the raw files and checked the coding against primary sources; every finding is answered in the release package. Changes made afterwards are listed with their UTC times, and analyses not in the plan are labelled. The claim table lists the main claims with their labels; the labeling method is described in Potvin (2026a). The paper is part of the Universal Inquiry research program (Potvin 2026b).

## 1. The questions

Anyone can record encrypted traffic today and keep it. Whether it can be read later depends on whether the cryptography that protected it is broken before the content stops mattering. Two things set that: how long cryptography has lasted in practice, and how much of today’s traffic uses key agreement that a quantum computer could break.

Part A asks the first question as a measured base rate. Part B asks the second as a conditional estimate for one large slice of the web. Neither part predicts a date: Part A describes the past, and Part B states what follows from measured adoption and published expert forecasts if those forecasts are taken as given (Distinction).

## 2. The fixed plan

**Part A frame.** A unit enters if it is a confidentiality primitive (block cipher, stream cipher, public-key encryption or key transport, key-agreement group) at a specific parameter set named in one of these documents: the Netscape SSL 2.0 specification; RFC 6101 (SSL 3.0); RFCs 2246, 4346, 5246 and 8446 (TLS 1.0 to 1.3, including export suites); RFC 4253 (SSH); RFCs 2409 and 7296 (IKE groups) and 2405, 2451 and 3602 (IPsec ESP ciphers); the ETSI and 3GPP specifications of the GSM, GPRS, UMTS, LTE and 5G ciphers; IEEE 802.11-1997 (WEP-40, and WEP-104 as commonly deployed), 802.11i-2004 and the GCMP amendment; the Bluetooth core specification; RFCs 2440, 4880 and 9580 (OpenPGP); FIPS 46, 46-3, 185 and 197 and NIST SP 800-67. Hash functions, MACs and signatures are out.

**Start and event.** Start: publication of the first frame document naming the unit. Event: the first public demonstration, published by its authors, that recovers a key or plaintext from the unit at its deployed parameter set and in its deployed construction by an attack actually executed. Factoring and discrete-log records count for RSA and Diffie-Hellman units of that size. Distinguishers, related-key attacks that do not apply to deployed use, and complexity reductions do not count; attacks on implementations count only if they apply to every conforming implementation. Units without an event are censored on 12 December 2026.

**Analysis and reading.** Kaplan-Meier survival from the start date, Greenwood 95% intervals on the log-log scale. At 25 years (the automatic declassification point for most US classified records under Executive Order 13526, section 3.3): if the upper end of the interval for S(25) is below 0.5, “most deployed confidentiality primitives in the frame were practically broken within 25 years of standardisation”; if the lower end is above 0.5, “most survived 25 years”; otherwise “inconclusive”. Sensitivities: (a) start at first wide deployment where both coders give a cited date; (b) a published cost estimate below US$1 million counted as the event where earlier; (c) the smallest parameter set per family only; (d) export-grade units removed. Descriptive split: symmetric vs public-key.

**Part B estimand.** For traffic sent in month m and a sensitivity period L,

E(m, L) = (1 minus p_m) times F(t_m minus t_s plus L),

where p_m is Radar’s post-quantum share of human requests to Cloudflare in month m (the plan names the HTTP requests dataset with the human filter; the HTTPS filter was added under deviation D1), F is the cumulative expert probability that a quantum computer able to break RSA-2048 within 24 hours exists, t_m is the middle of month m and t_s the survey date. E is the probability that a request sent in month m, if recorded, used quantum-vulnerable key agreement and becomes breakable before its sensitivity period ends, under these inputs; averaged over a month’s requests it is the expected share of that month’s recorded traffic that becomes readable in time (Conditional). Because F is the probability of one shared event, the realised share is either the unprotected share (if a quantum computer arrives in time) or zero; E is its expectation (Logic). Inputs: Cloudflare Radar (B1); the Global Risk Institute and evolutionQ Quantum Threat Timeline Report 2025, aggregate values taken from its text and tables only, midpoint of its optimistic and pessimistic aggregations, linear between horizons, one printed aggregation used for both where only one is given (B2); and four fixed periods, 5, 10, 25 and 50 years (B3). Sensitivities: (a) optimistic and pessimistic F; (b) step F; (c) each earlier report edition (2019 to 2024); (d) non-human traffic; (e) the origin-side share, for traffic that must also be protected on the leg from Cloudflare to a customer’s server.

## 3. Part A results: how long deployed ciphers lasted

**Units.** Coder A listed 68 units and coder B 66; all of B’s matched one of A’s. The third reader kept 67 (39 symmetric, 28 public-key, 7 export-grade) and recorded 12 rule decisions where the plan’s wording had to be applied to hard cases (Section 6). Seventeen units had an event (Evidence; Table 1).

**Table 1. The 17 executed public practical breaks.**

| Unit | Start (frame document) | Break | Years |
|---|---|---|---|
| RC4, 40-bit export (SSL) | 1995-02 | 1995-08, SSL challenge key recovered (Doligez) | 0.5 |
| RC4 in WEP, 104-bit (a) | 1997-11 | 2001-08, Stubblefield, Ioannidis and Rubin | 3.7 |
| RC4 in WEP, 40-bit | 1997-11 | 2001-08, AirSnort release | 3.8 |
| RC4 in TKIP | 2004-07 | 2008-11, Beck and Tews | 4.3 |
| RSA key transport, 512-bit export | 1995-02 | 1999-08, RSA-155 factored | 4.5 |
| A5/2 | 1993-03 | 2003-08, Barkan, Biham and Keller | 10.4 |
| RSA key transport, 768-bit | 1998-11 | 2010-01, RSA-768 factored | 11.1 |
| A5/1 | 1989 | 2003-01, Ekdahl and Johansson | 13.5 |
| Bluetooth E0 | 1999-07 | 2013-08, Zhang, Xu and Feng | 14.1 |
| Finite-field DH, 512-bit export | 1999-01 | 2015-05, Logjam | 16.3 |
| Finite-field DH, 768-bit | 1998-11 | 2016-06, 768-bit discrete-log record | 17.6 |
| Elgamal, 768-bit | 1998-11 | 2016-06, same record | 17.6 |
| RC4, 128-bit (TLS, SSH) | 1995-02 | 2013-03, AlFardan et al. | 18.1 |
| DES, 56-bit | 1977-01 | 1997-06, DESCHALL | 20.4 |
| RC2, 40-bit export | 1995-02 | 2016-03, DROWN report | 21.1 |
| Triple DES, three-key | 1995-02 | 2016-08, Sweet32 | 21.5 |
| GEA-1 | 1998-05 | 2021-06, Beierle et al. | 23.1 |

(a) The start follows the plan’s frame, which lists WEP-104 “as commonly deployed” under 802.11-1997; the first IEEE standard to name a 104-bit WEP key is 802.11i-2004, three years after the break. With that start the main reading is unchanged (S(25) 0.630).

**Table 2. Kaplan-Meier survival, main analysis and sensitivities.** S values with 95% intervals; NR: not reached.

| Analysis | Units | Events | Median (95%) | S(10) | S(20) | S(25) | Reading at 25 years |
|---|---|---|---|---|---|---|---|
| Main | 67 | 17 | NR (21.5 to NR) | 0.917 (0.812 to 0.965) | 0.747 (0.601 to 0.846) | 0.629 (0.463 to 0.757) | inconclusive |
| (a) deployment start | n/a | n/a | n/a | n/a | n/a | n/a | not performed: deployment dates not collected |
| (b) cost estimate as event | 67 | 18 | NR (23.1 to NR) | 0.889 (0.781 to 0.946) | 0.693 (0.543 to 0.802) | 0.627 (0.464 to 0.753) | inconclusive |
| (c) smallest per family | 26 | 8 | NR (21.1 to NR) | 0.921 (0.721 to 0.980) | 0.747 (0.519 to 0.878) | 0.632 (0.389 to 0.800) | inconclusive |
| (d) export units removed | 60 | 11 | NR (NR to NR) | 0.942 (0.832 to 0.981) | 0.792 (0.635 to 0.887) | 0.726 (0.553 to 0.842) | most survived 25 years |
| Split: symmetric | 39 | 12 | NR (21.5 to NR) | 0.891 (0.734 to 0.958) | 0.775 (0.599 to 0.881) | 0.621 (0.422 to 0.769) | descriptive |
| Split: public-key | 28 | 5 | NR (16.3 to NR) | 0.957 (0.729 to 0.994) | 0.632 (0.310 to 0.836) | 0.632 (0.310 to 0.836) | descriptive |

No event falls after 23.1 years, so S(30) equals S(25) in every row; for public-key units S(30) lies beyond their longest follow-up (28.1 years) and is carried forward, not estimated (Logic). In the main analysis 32 units were at risk just after 20 years and 19 just after 25.

**The main reading.** At 25 years the result is inconclusive: an estimated 37% of units had a public practical break within 25 years of standardisation, with a 95% interval of 24% to 54% (Evidence). The point estimate favours survival, and the interval sits much closer to the “most survived” boundary than to the “most broken” one: censoring any one of three late breaks (Triple DES under Sweet32, 40-bit RC2 under DROWN, GEA-1) raises the lower bound to 0.499, and censoring any two of the 17 breaks gives “most survived 25 years” in 135 of 136 pairs (Evidence, exploratory). The lower end of the median interval likewise rests on an interval bound of 0.4986 at 21.5 years.

**Sensitivities.** (a) was not performed: the coder instructions asked for a deployment date only where a cited source gave one and did not ask the coders to search for them; neither did (coder A reports none collected, coder B that it did not search). The frozen code falls back to the standard date when no deployment date exists, so its (a) output repeats the main analysis (Evidence). (b) adds one event, 40-bit export DES, whose 1996 cost estimate predates its 1999 standard and therefore counts at time zero (the code sets negative durations to zero), and moves three breaks earlier: 56-bit DES to Wiener’s 1993 estimate, 40-bit RC2 to the 1996 estimate of Blaze et al., and 40-bit WEP to time zero. (d) reads “most survived 25 years” (lower bound 0.553). The seven export-grade units are 512-bit RSA and Diffie-Hellman, 40-bit RC4, RC2 and DES, A5/2 and GEA-1; the last two are flagged export-grade under the third reader’s rule R8, which rests on ETSI reports about the algorithms rather than on the frame specifications. With A5/2 and GEA-1 not flagged, (d) still reads “most survived” (0.683, 0.507 to 0.807); with the contested Blowfish break and the alternative for two-key Triple DES, it becomes inconclusive (0.672, 0.495 to 0.799; with R8’s alternative as well, 0.630, 0.453 to 0.763) (Evidence, exploratory).

**Alternative codings (exploratory, not in the plan).** Under each of the third reader’s alternative codings, under three more that the review raised (adding Blowfish-448 from RFC 2409, starting ZUC at its deployed version 1.5, starting WEP-104 at 802.11i), and under all of the third reader’s alternatives together, the main reading stays inconclusive; the lowest S(25) is 0.563 (0.396 to 0.700) with every alternative applied at once (three more events) (Evidence; the frozen function used unchanged). Of the 35 units old enough to have been followed for 25 years, 16 were broken, all within 23.1 years, and 19 were not (Evidence, descriptive).

**What the breaks have in common.** The early breaks are export-grade sizes and stream ciphers in weak constructions (RC4 in WEP and TKIP, A5/2); the later ones are parameter sizes overtaken by computing (512- and 768-bit RSA and Diffie-Hellman, 56-bit DES), a 64-bit block size overtaken by traffic volume (Triple DES), and proprietary mobile and Bluetooth ciphers. No unit standardised after 2004 has a public practical break, but none of those has been followed for more than 21 years; AES, standardised in November 2001, has been followed for 25 years without one (Evidence). The event rule counts only executed public attacks, so it dates when a break was shown, not when it first became possible or was first used in secret (Distinction).

## 4. Part B results: how much of today’s traffic could be read later

**B1, the protected share.** Radar’s HTTP requests broken down by post-quantum key agreement, worldwide, likely-human traffic, HTTP protocol HTTPS (the query behind Radar’s own adoption chart; D1), read from the Explorer’s API response one year at a time; weekly points converted to day-weighted monthly shares. The series is zero until 1 May 2023. The share was 2.6% in December 2023, 16.4% in May 2024 (after Chrome 124 turned hybrid key agreement on by default on desktop), 29.3% in December 2024, 56.5% in December 2025 and 72.2% in November 2026 (Evidence). Radar’s weekly series crossed 50% in the week of 10 November 2025, about two weeks after Cloudflare’s blog reported a majority (Westerbaan 2025); the blog may use a different aggregation.

**B2, the arrival distribution.** The 2025 report surveyed 26 experts in 2025. Its text gives: within 5 years about 15% (optimistic only); within 10 years 28% (pessimistic) to 49% (optimistic); within 15 years about 51% and within 20 years about 69% (pessimistic only). Its Appendix A.4 also prints every answer count at 5, 10, 15, 20 and 30 years with the rule that turns them into the two aggregations, and those counts reproduce every printed text value. The plan’s rule takes the printed aggregate values and, where only one aggregation is printed, uses it for both; so the planned F is 15%, 38.5%, 51% and 69% at 5, 10, 15 and 20 years, linear from zero at mid-2025 and flat after 20 years. Two consequences follow by construction: at 15 years and beyond the planned “midpoint” is the pessimistic aggregation alone, and the 30-year probability the experts gave is not used (Logic). Aggregating the appendix counts by the report’s own rule gives optimistic and pessimistic values of 14.7% and 5.2% at 5 years, 48.9% and 27.6% at 10, 70.2% and 51.0% at 15, 86.4% and 68.5% at 20 and 92.7% and 81.1% at 30 (Evidence; computed independently by the lead, the second analyst and the reviewer, with identical results). This table-derived F is reported beside the planned one as an analysis added after review (D6). No value was read off a figure.

**B3, the periods.** 5 years: EU anti-money-laundering records (Directive (EU) 2015/849, Article 40). 10 years: German commercial books and annual accounts (Handelsgesetzbuch, section 257). 25 years: automatic declassification of US classified records of permanent historical value (Executive Order 13526, section 3.3(a)). 50 years: the outer limit for records exempted at 25 years, which are automatically declassified no more than 50 years from origin (section 3.3(h)).

**Table 3. Expected exposure E.** Planned F (printed values; 50 years equals 25) and table-derived F (added after review).

| Traffic sent in | Planned, L = 5 | Planned, L = 10 | Planned, L = 25 | Table, L = 5 | Table, L = 10 | Table, L = 25 | Table, L = 50 |
|---|---|---|---|---|---|---|---|
| May 2023 (first month) | 0.086 | 0.285 | 0.690 | 0.057 | 0.262 | 0.802 | 0.869 |
| 2024 (mean of months) | 0.103 | 0.291 | 0.596 | 0.068 | 0.281 | 0.702 | 0.751 |
| 2025 (mean) | 0.089 | 0.225 | 0.407 | 0.061 | 0.224 | 0.484 | 0.512 |
| December 2025 | 0.075 | 0.172 | 0.300 | 0.055 | 0.175 | 0.359 | 0.378 |
| 2026, January to November (mean) | 0.060 | 0.126 | 0.214 | 0.047 | 0.131 | 0.257 | 0.269 |
| November 2026 | 0.060 | 0.117 | 0.192 | 0.049 | 0.123 | 0.232 | 0.241 |

In November 2026, 27.8% of human HTTPS requests to Cloudflare were not protected. Multiplied by the experts’ probability of a quantum computer within about 25 years (69% under the planned rule, 83% from the appendix counts), a request sent that month has an expected 19% (planned) or 23% (table) chance of becoming readable within a 25-year confidentiality period if it is recorded; for traffic sent in 2024 the figures are 60% and 70% (Conditional). Under the planned rule the 25- and 50-year columns are equal because no aggregate beyond 20 years is printed; the table shows exposure still rising to 50 years (Logic; Evidence). To bring a month’s 25-year exposure below 1%, 98.6% of its traffic would have to be protected (98.8% with the table), against 72.2% reached in November 2026 (Conditional).

**Table 4. Sensitivity: E for traffic sent in November 2026.**

| Variant | Planned, L = 10 | Planned, L = 25 | Table, L = 10 | Table, L = 25 |
|---|---|---|---|---|
| Main | 0.117 | 0.192 | 0.123 | 0.232 |
| (a) optimistic F | 0.138 | 0.192 (b) | 0.152 | 0.251 |
| (a) pessimistic F | 0.095 | 0.192 (b) | 0.095 | 0.213 |
| (b) step F | 0.107 | 0.192 (b) | 0.106 | 0.215 |
| (c) 2024 edition | 0.090 | 0.167 | 0.105 | 0.225 |
| (c) 2023 edition | 0.077 | 0.156 | 0.103 | 0.225 |
| (c) 2022 edition | 0.082 | 0.164 | 0.111 | 0.237 |
| (c) 2021 edition (c) | 0.111 | 0.175 | 0.111 | 0.175 |
| (c) 2020 edition (c) | 0.106 | 0.167 | 0.106 | 0.167 |
| (c) 2019 edition | 0.108 | 0.139 | 0.139 | 0.227 |
| (d) non-human traffic (49.7% protected) | 0.211 | 0.347 | 0.223 | 0.419 |
| (e) also protected to the customer’s server (27.5% of origins ready) | 0.336 | 0.553 | 0.356 | 0.669 |
| Plan-literal B1 query, all HTTP protocols (main before D1) | 0.118 | 0.194 | | |
| 2025 executive summary value at 15 years (added) | 0.124 | 0.192 | | |

(b) Equal to the main value by construction: under the planned rule optimistic, pessimistic and step F all equal 69% beyond 20 years. (c) The 2020 and 2021 count tables are printed as images, so both columns use the printed text values.

Under the planned rule the forecast choices move only the 10-year reading; with the table they move the 25-year reading by about 4 points either way (Evidence). Earlier editions give somewhat lower exposure. Two routes are much worse than the headline: automated traffic, 49.7% protected in November 2026; and traffic that must also be protected on the leg from Cloudflare to a customer’s own server, where 27.5% of scanned origins supported X25519MLKEM768, computed as if client and origin support were independent (Evidence for the shares; Conditional for E). Part B counts hybrid X25519MLKEM768 connections as protected. Lattice results posted on 30 November 2026 were judged by Cloudflare and others not to affect deployed ML-KEM (Galicer et al. 2026); if ML-KEM were broken, hybrid connections would keep X25519’s classical security but lose their quantum protection, and E would rise toward the unprotected case (Logic). Authentication is out of scope: recorded traffic is read later only if its key agreement is broken.

## 5. What the results show

Part A gives a base rate, not a verdict: in these standards an estimated 37% (24% to 54%) of deployed confidentiality units were publicly broken within 25 years of standardisation, and the data cannot say whether most were (Evidence). The breaks concentrate in weakened export sizes, short keys and block sizes, and weak or proprietary stream-cipher constructions; AES has passed 25 years unbroken, and the newer units are too young to judge (Evidence).

Part B gives an expected exposure: under the 2025 expert survey, a recorded human HTTPS request to Cloudflare from November 2026 has about a one-in-five chance (19% to 23%, by input rule) of becoming readable within a 25-year confidentiality period, and a request from 2024 a 60% to 70% chance (Conditional). The gap between 72% protection and the roughly 99% needed is the remaining migration; the larger gaps are on server-side legs and in automated clients (Evidence for the shares).

The two parts are separate measurements and are not multiplied together: Part A concerns classical breaks of any primitive in the frame, Part B quantum breaks of the key agreement used today (Distinction).

## 6. Robustness and the data check

**Coding.** The two coders disagreed mainly on which attacks count. The third reader’s rules: attacks that work whatever cipher fills the slot (BEAST, POODLE, Lucky 13, KRACK, KNOB, BLUFFS, DROWN against RSA) are not breaks of a unit; attacks on a unit’s own construction (WEP, TKIP) are; a factoring or discrete-log record counts only at its own size; a break at a larger key size is not carried down to a smaller one; Sweet32 is a practical break of three-key Triple DES, the configuration it attacked in TLS. Seven units were marked contested (P-192 Bluetooth key agreement; P-256’s start; Blowfish under Sweet32 in OpenVPN; the start dates of A5/1, A5/2, GEA-1 and KASUMI). None of the alternatives changes the main reading (Section 3).

**Rebuild.** For Part B the second analyst extracted the expert values independently from the report texts and rebuilt the series and estimates with separate code; all 346 compared values agree with the frozen code to within 3 in a billion, before and after the survey-date correction (check/comparison_partB.md); its transcription of the appendix count tables also matches the lead’s and the reviewer’s. For Part A the second analyst wrote separate Kaplan-Meier code, checked it first against a textbook data set, and reproduced all 90 compared numeric values (medians, survival values and interval bounds for the main analysis, every sensitivity and both splits) to within 2 in ten trillion, with identical unit and event counts and readings (check/comparison_partA.md).

**Review.** The adversarial reviewer confirmed the freeze (hashes match; every coding and outcome file postdates it; tests pass), reran the frozen code to a byte-identical result, rebuilt radar.csv from the raw files, recomputed every number with separate code and checked the coding on a sample of primary sources. It found no critical error; its three major findings (an overstated Part A conclusion, the unused appendix tables and the mislabelled midpoint) are corrected in this version (review/response_to_review.md).

**Inputs read, not estimated.** Every Radar file was checked against the page’s own count and sum, and the page’s request was checked for the human and HTTPS filters. No expert value was read off a figure.

## 7. Fixes already tested elsewhere

This section reports measured migration evidence only. Client side: Chrome enabled hybrid X25519Kyber768 by default on desktop in Chrome 124 (stable 16 April 2024) and moved to X25519MLKEM768 in Chrome 131; Apple’s iOS 26, iPadOS 26 and macOS Tahoe 26 advertise X25519MLKEM768 by default in URLSession and the Network APIs (Evidence). The Chrome 124 and Apple releases coincide with jumps in the B1 series (April 2024; September 2025); Chrome 131, which swapped one post-quantum group for another, does not, and the largest rise in the series (17.4% to 32.0% over two weeks, late November to early December 2024) is not explained by these releases (Evidence, descriptive). Server side: X25519MLKEM768 support among Cloudflare customers’ origin servers rose from 0.7% in January 2025 to 27.5% in November 2026 (Evidence). Policy: NIST IR 8547 (final, October 2026) deprecates quantum-vulnerable key establishment after 2030 and disallows it after 2035, with a 31 December 2030 deadline for post-quantum key establishment in US federal high value assets and high impact systems (Evidence).

## 8. What’s new here

Survival analyses of cryptographic assumptions exist (see Related work); this one is restricted to confidentiality primitives at the parameter sets deployed standards actually named, with dates from the standards and attack papers themselves, coded blind in duplicate. The exposure estimate combines three things not combined before in what I found: a measured internet-scale post-quantum adoption series, the expert arrival distribution, and official confidentiality periods, into the expected share of a month’s traffic that would be readable while still sensitive (Evidence for the search; Open for completeness of any search).

## Related work, and what stays open

Gupta and Rana (arXiv 2609.17281) curate 22 cryptographic assumption generations, including hashes and signatures and excluding parameter-size breaks, and find pooled survival crossing 50% at about 22 years; their frame and event definition differ from this study’s. Bernstein (IACR ePrint 2023/1838) quantifies failure rates among post-quantum candidates. Rufino, Marcelino and Garcia (arXiv 2605.22569) give a formal exposure model for a single organisation; Blanco-Romero et al. (arXiv 2603.01091) assess the cost and feasibility of archiving traffic. Mosca’s inequality (shelf life plus migration time against time to a quantum computer) is the standard per-organisation framing; Part B applies the same logic to measured traffic shares. Cloudflare’s posts report the adoption series (Westerbaan 2025). Independent scans measure adoption on the server side: Dubey and Varshney (arXiv 2606.16473) find 49.3% of 32,011 domains supporting hybrid post-quantum key exchange and no post-quantum certificates, and Mind the Gap (arXiv 2607.29005) follows a panel of about 680,000 domains from July 2025 to March 2026; these measure readiness, not exposure. Quantum Horizon (arXiv 2606.14484) folds the same expert surveys into a break-year forecast for Bitcoin and Ethereum signatures. Valerie Aurora’s chart of hash-function lifetimes is an earlier informal survival picture. Open: secret breaks before public ones; whether Cloudflare’s client mix matches the wider web; the experts’ accuracy.

## 9. What would change this

Part A: a primary source showing an earlier executed break or a different start for any unit; collecting deployment dates so that sensitivity (a) can be run; adding the units of other standards; reading the implementation-attack clause to admit protocol-wide attacks (coder A’s notes date these to BEAST, September 2011, or POODLE, October 2014, for DES, Triple DES, IDEA, RC2 and 40-bit DES; October 2017 for AES-128; August 2019 for E0). Part B: Radar volume weights; origin-side readiness for non-Cloudflare servers; a later survey edition.

## How each claim stands

| Claim | Label |
|---|---|
| 17 of 67 frame units had an executed public practical break by December 2026 | Evidence |
| S(25) = 0.63 (0.46 to 0.76); reading inconclusive, interval nearer the “most survived” boundary | Evidence |
| Without export-grade units most survived 25 years; not robust to combined alternative codings | Evidence (sensitivity) |
| No unit standardised after 2004 has a public practical break; none has more than 21 years of follow-up | Evidence |
| 72.2% of human HTTPS requests to Cloudflare used post-quantum key agreement in November 2026 | Evidence |
| A recorded November 2026 request has an expected 19% (planned rule) to 23% (appendix counts) chance of being readable within 25 years; 2024 traffic 60% to 70% | Conditional |
| About 99% protection needed for exposure below 1% | Conditional |
| Under the planned rule the 25- and 50-year readings are the pessimistic aggregation and omit the 30-year probability | Logic |
| The event date marks public demonstration, not first possibility or secret use | Distinction |

## Conclusion

In the standards that carried most of the world’s encrypted traffic, an estimated 37% of deployed confidentiality primitives were publicly broken within 25 years of standardisation (95% interval 24% to 54%); whether most were cannot be read from these data, and the breaks were concentrated in weakened, short and badly built designs. Against a quantum computer, the 2025 expert survey implies that a recorded human HTTPS request to Cloudflare from November 2026 has about a one-in-five chance of becoming readable within a 25-year confidentiality period, and one from 2024 a better-than-even chance; the remaining gaps are largest on the legs to customers’ servers and in automated traffic.

## Changes after the plan, with dates

Times are UTC, 12 December 2026 unless stated; the freeze was at 22:59.

- Before the freeze, the lead’s scoping notes recorded more than the plan’s section 0 lists: a secondary summary of Radar data giving 71.2% of human HTTPS requests in October 2026 (46.6% a year earlier) and 18.3% of origins; the 2025 survey’s 15-year range (51% to 70%) and size (26 experts); and Gupta and Rana’s S(22) of 0.446.
- D1, 23:18, before any Part B result but after the plan-literal series (all HTTP protocols) had been downloaded (23:02 to 23:07) and a first radar.csv built (23:11): the main B1 query adds HTTP protocol = HTTPS, as Radar’s own adoption chart does, because plaintext HTTP has no key agreement. The plan-literal series is reported in Table 4.
- D2 and D3, 23:18, before any Part B result: weekly Radar points converted to day-weighted monthly shares; weeks of exactly zero before 1 May 2023 treated as before measurement began.
- D4, 23:26, 28 seconds before the first Part B result: B2 details (one printed aggregation used for both; F flat after 20 years; the executive summary’s 15-year value used only in an added sensitivity). D4’s record wrongly said that the 2019 report was the only edition with a full count table and that no 30-year value is printed (corrected in D6).
- D5, 23:37, after the first Part B results: survey dates changed from publication months to the survey years the reports state (2020 to 2025; 2019 keeps its publication month, October 2019, though the 2020 report says the first report was issued in November 2019), as the plan’s wording requires. The 25- and 50-year readings were unchanged; the 5- and 10-year readings rose (first-run values for November 2026: 0.050 and 0.112).
- Addenda for the second analyst: Part B, written 23:27, 52 seconds after the first Part B result (its header says the rules were fixed before any result, which holds for the rules, recorded at 23:17 and 23:26, not for the addendum file); Part A, written 13 December 23:56, 40 seconds after the Part A results, stating the frozen code’s conventions. Neither contains a value.
- Code behaviours the plan does not state: the deployment-date fallback (sensitivity (a)) and setting negative durations to zero (sensitivity (b)).
- Sensitivity (a) was not performed: deployment dates were not collected.
- Part A coding: the third reader stopped once on a usage limit and resumed from its saved files; its 12 rule decisions and 7 contested units are in coding/C/decisions.md.
- After the adversarial review, 14 December: D6, the table-derived F (from the appendix answer counts of the 2019 and 2022 to 2025 reports) added beside the planned F; the fragility checks, the R8 and three further alternative codings, and the sensitivity (d) checks added as exploratory analyses; the Part A conclusion, the description of E, the origin-side wording, the rebuild description, the 50-year example and the citations corrected. Publication-day checks, 14 December: no other paper with this title was found; related adoption measurements and a break-year forecast were added to Related work, and the 30 November 2026 lattice results to the Part B limits; no newer expert-survey edition had appeared.

## References

Adrian, D., Bhargavan, K., Durumeric, Z., Gaudry, P., Green, M., Halderman, J. A., Heninger, N., Springall, D., Thome, E., Valenta, L., VanderSloot, B., Wustrow, E., Zanella-Beguelin, S. and Zimmermann, P. (2015). Imperfect Forward Secrecy: How Diffie-Hellman Fails in Practice (Logjam). Disclosed 20 May 2015; ACM CCS 2015. https://weakdh.org

AlFardan, N. J., Bernstein, D. J., Paterson, K. G., Poettering, B. and Schuldt, J. C. N. (2013). On the Security of RC4 in TLS. Announced 12 March 2013; USENIX Security 2013. https://isg.rhul.ac.uk/tls/

Apple (2025). Prepare your network or server for quantum-secure encryption in TLS. Apple Support article on iOS 26, iPadOS 26 and macOS Tahoe 26.

Aurora, V. Lifetimes of cryptographic hash functions. Web chart. https://valerieaurora.org/hash.html

Aviram, N. et al. (2016). DROWN: Breaking TLS using SSLv2. USENIX Security 2016; disclosed 1 March 2016. https://drownattack.com

Barkan, E., Biham, E. and Keller, N. (2003). Instant Ciphertext-Only Cryptanalysis of GSM Encrypted Communication. CRYPTO 2003, LNCS 2729, 600 to 616.

Beck, M. and Tews, E. (2008). Practical attacks against WEP and WPA. Released 8 November 2008; WiSec 2009.

Beierle, C., Derbez, P., Leander, G., Leurent, G., Raddum, H., Rotella, Y., Rupprecht, D. and Stennes, L. (2021). Cryptanalysis of the GPRS Encryption Algorithms GEA-1 and GEA-2. EUROCRYPT 2021; IACR ePrint 2021/819.

Bernstein, D. J. (2023). Quantifying risks in cryptographic selection processes. IACR ePrint 2023/1838.

Bhargavan, K. and Leurent, G. (2016). On the Practical (In-)Security of 64-bit Block Ciphers: Collision Attacks on HTTP over TLS and OpenVPN (Sweet32). Disclosed 24 August 2016; ACM CCS 2016. https://sweet32.info

Blanco-Romero, J., Almenares Mendoza, F., Garcia Rubio, C., Campo, C. and Diaz Sanchez, D. (2026). On the Practical Feasibility of Harvest-Now, Decrypt-Later Attacks. arXiv 2603.01091.

Blaze, M., Diffie, W., Rivest, R., Schneier, B., Shimomura, T., Thompson, E. and Wiener, M. (1996). Minimal Key Lengths for Symmetric Ciphers to Provide Adequate Commercial Security. January 1996.

Cloudflare Radar. Data Explorer: HTTP requests by post-quantum key agreement; post-quantum origin readiness by key agreement. Read 12 December 2026. https://radar.cloudflare.com/explorer

Directive (EU) 2015/849 of the European Parliament and of the Council on the prevention of the use of the financial system for the purposes of money laundering or terrorist financing, Article 40.

Doligez, D. (1995). SSL challenge: broken. Announcement, 15 August 1995. https://gallium.inria.fr/~doligez/ssl/

Dubey, V. M. and Varshney, G. (2026). Measurement Study of Post-Quantum Readiness of Internet: 2026. arXiv 2606.16473.

Ekdahl, P. and Johansson, T. (2003). Another attack on A5/1. IEEE Transactions on Information Theory 49(1), 284 to 289.

Executive Order 13526 (2009). Classified National Security Information. 29 December 2009, section 3.3.

Galicer, M., Patton, C., Westerbaan, B. and Aumasson, J.-P. (2026). Post-quantum cryptography is still safe. Cloudflare Blog, 1 December 2026. https://blog.cloudflare.com/pq-is-still-safe/

Google (2024). A new path for Kyber on the web. Google Online Security Blog, September 2024 (ML-KEM in Chrome 131).

Gupta and Rana (2026). GAUGE: A Formal Framework for Measuring Cryptographic Security under Heterogeneous Adversary Cost Models. arXiv 2609.17281.

Handelsgesetzbuch (HGB), section 257, Aufbewahrung von Unterlagen. https://www.gesetze-im-internet.de/hgb/__257.html

Hegerle, B. and Bruestle, J. (2001). AirSnort 0.0.9, initial release, 18 August 2001.

Kleinjung, T., Aoki, K., Franke, J., Lenstra, A. K., Thome, E., Bos, J. W., Gaudry, P., Kruppa, A., Montgomery, P. L., Osvik, D. A., te Riele, H., Timofeev, A. and Zimmermann, P. (2010). Factorization of a 768-bit RSA modulus. IACR ePrint 2010/006.

Kleinjung, T., Diem, C., Lenstra, A. K., Priplata, C. and Stahlke, C. (2017). Computation of a 768-bit prime field discrete logarithm. EUROCRYPT 2017, LNCS 10210.

Mind the Gap: Policy vs Reality in Post-Quantum TLS Deployment (2026). arXiv 2607.29005.

Mosca, M. (2018). Cybersecurity in an era with quantum computers: will we be ready? IEEE Security and Privacy 16(5), 38 to 41.

Mosca, M. and Piani, M. (2026). Quantum Threat Timeline Report 2025. Global Risk Institute and evolutionQ, March 2026. Earlier editions: 2019 (October 2019), 2020 (January 2021), 2021 (January 2022), 2022 (December 2022), 2023 (December 2023), 2024 (December 2024). https://globalriskinstitute.org

NIST (2026). NIST IR 8547, Transition to Post-Quantum Cryptography Standards. Final, October 2026. https://nvlpubs.nist.gov/nistpubs/ir/2026/NIST.IR.8547.pdf

O’Brien, D. (2023). Protecting Chrome Traffic with Hybrid Kyber KEM. Chromium Blog, August 2023; enabled by default on desktop in Chrome 124 (stable 16 April 2024).

Potvin, J. (2026a). [Labeling Claims by Kind of Support: A Claim Table for Philosophical Writing.](/research/labeling-claims-by-kind-of-support/) Method note, version 1.0, November 2026. https://doi.org/10.5281/zenodo.24606204

Potvin, J. (2026b). [Universal Inquiry: A Substrate-Neutral Architecture for Finite Inquiry.](/research/universal-inquiry/) Framework and test plan, version 0.5, November 2026. https://doi.org/10.5281/zenodo.24686666

Quantum Horizon (2026). arXiv 2606.14484.

Rufino, M., Marcelino, R. D. and Garcia, J. S. (2026). A Formal Basis for Quantum Cryptographic Exposure Measurement under HNDL Threat. arXiv 2605.22569.

Standards forming the Part A frame: Netscape SSL 2.0 specification (Hickman, 9 February 1995); RFC 6101 (SSL 3.0); RFCs 2246, 4346, 5246 and 8446 (TLS 1.0 to 1.3); RFC 4253 (SSH); RFCs 2409 and 7296 (IKE, IKEv2); RFCs 2405, 2451 and 3602 (IPsec ESP); ETSI and 3GPP specifications of the GSM, GPRS, UMTS, LTE and 5G ciphers; IEEE Std 802.11-1997, 802.11i-2004 and the GCMP amendment; Bluetooth Core Specification; RFCs 2440, 4880 and 9580 (OpenPGP); FIPS 46, 46-3, 185 and 197; NIST SP 800-67. Full citations and dates for every unit are in final_units.csv in the release package.

Stubblefield, A., Ioannidis, J. and Rubin, A. D. (2001). Using the Fluhrer, Mantin, and Shamir Attack to Break WEP. AT&T Labs Technical Report TD-4ZCPZZ, 6 August 2001; NDSS 2002.

te Riele, H. (1999). Factorization of a 512-bit RSA key using the Number Field Sieve (RSA-155). CWI announcement, 26 August 1999.

Verser, R. (1997). DESCHALL press release, 18 June 1997.

Westerbaan, B. (2025). State of the post-quantum Internet in 2025. Cloudflare Blog, 28 October 2025. https://blog.cloudflare.com/pq-2025/

Wiener, M. J. (1993). Efficient DES Key Search. Bell-Northern Research, 20 August 1993.

Zhang, B., Xu, C. and Feng, D. (2013). Real Time Cryptanalysis of Bluetooth Encryption with Condition Masking. CRYPTO 2013, LNCS 8042, 165 to 182.
