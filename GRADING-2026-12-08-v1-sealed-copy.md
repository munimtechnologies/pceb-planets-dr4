# Grading of the v1 test, sealed copy (SUPERSEDED: not the graded run)

> **Status, 8 December 2026 (later):** the second copy has been read. It validated first (01:32 UTC vs
> about 08:18 UTC), so by the frozen run rule it is the graded run, and its six verdicts are all
> INCONCLUSIVE. Every verdict below differs from it, so under the rule all six are **unstable and not
> claimed**. See `GRADING-2026-12-08-v1-run-rule-applied.md`. The numbers below are kept unchanged as the
> replication record.

MV2, Munim, Inc. (mv2@munimtech.com). Text CC BY 4.0, code Apache-2.0. Graded on 8 December 2026 by AI
agents working in MV2's name, by the frozen rules of `PREREGISTRATION.md` (22 November 2026) and the run
rule `NOTE-2026-12-05-dr4day-run-rule.md`. No human expert has checked this yet.

## Status of this grading (as first written)

The run rule says the graded run is whichever of two copies validates first: the sealed job
`near-misses-dr4day-v2` or the Inspiron unit `mv2-dr4day`. If they disagree on a verdict, that
verdict is "unstable" and not claimed.

* **Sealed copy** (`near-misses-dr4day-v2`, files in `results/dr4day-sealed-2026-12-06/`): started
  2026-12-06 08:17:37 UTC, validation **VALIDATED (25/25 gates)** about 08:18:32 UTC, finished 09:05 UTC.
  Unit tests passed (exit 0). Public commits: pceb-planets-dr4 `aec0585`, gj3512-giants-dr4 `d22c958`,
  proxima-c-dr4 `7c7cdc7`, radio-planets-dr4 `bb04557` (from the job's clones).
* **Inspiron copy** (`mv2-dr4day`): gate opened on 2026-12-06 about 00:35 UTC on pceb-planets-dr4
  `aec0585`; its tests were running at 00:40 UTC. It may have validated before the sealed copy. Its
  outputs have **not been collected yet**.

So the verdicts below are those of the sealed copy. They become the graded verdicts once the Inspiron
copy's verdicts are compared (both copies run the same public code with the fixed seed 20261202 on the
same DR4 epochs, so agreement is expected, but the rule is applied, not assumed). The article waits
for that comparison.

## Verdicts, sealed copy (validated flag true)

| Claim (setup paper) | Claimed a0 (mas) | Observed S / threshold (FAP 0.001) | 95% exclusion a0 (mas), etv / anyphase | Verdict |
|---|---|---|---|---|
| QS Vir b, 16.7 yr, e 0.91, 57.7 MJ coplanar (Giuppone+ 2024) | 6.13 | 3.27 / 23.18 (p 0.85) | 2.57 / 1.92 | **EXCLUDED** |
| DE CVn b, 11.2 yr, 11.2 MJ coplanar (Han+ 2018) | 1.85 | 2.27 / 20.46 (p 0.83) | 0.359 / 0.363 | **EXCLUDED** |
| RR Cae b, 16.6 yr, 3.3 MJ (Rattanamala+ 2023) | 1.33 | 14.64 / 19.09 (p 0.012 gauss, 0.005 perm) | 1.22 / 2.39 | UPPER_LIMIT |
| HW Vir signal 2, 3710 d, 6.5 MJ (Baycroft+ 2023) | 0.249 | 3.70 / 21.75 (p 0.60) | 0.118 / 0.117 | **EXCLUDED** |
| HW Vir signal 4, 15600 d, 17.6 MJ (Baycroft+ 2023) | 1.74 | 5.76 / 21.46 (p 0.42) | above grid | UPPER_LIMIT |
| V893 Sco b, 10.2 yr, 10.8 MJ (Bruch 2014) | 0.374 | 1.65 / 21.30 (p 0.91) | 0.249 / 0.257 | **EXCLUDED** |

In companion mass at the claimed period (coplanar), the 95% exclusions are: QS Vir 23.8 / 17.7 MJ
(claim 57.7, range 40-64); DE CVn 2.17 / 2.19 MJ (claim 11.2); HW Vir s2 3.06 / 3.04 MJ (claim 6.5);
V893 Sco 7.19 / 7.41 MJ (claim 10.8); RR Cae 3.03 / 5.97 MJ (claim 3.3). A non-coplanar orbit with the
same eclipse-timing amplitude needs a larger mass and a larger photocentre orbit, so these exclusions
hold for any inclination of the companion's orbit.

Injection check at the claimed a0 (fraction of 200 injections detected at FAP 0.001, etv / anyphase):
QS Vir 0.81 / 0.93, DE CVn 1.00 / 1.00, HW Vir s2 0.655 / 0.525, V893 Sco 0.61 / 0.67. EXCLUDED is
decided by the frozen rule (at least 95% of injections at the claimed a0 give a larger S than observed,
in both families), not by detection rates.

## What the verdicts mean, and what they do not

* EXCLUDED rules out the companion **as claimed** (its period and light-travel-time amplitude). It
  does not remove the eclipse-timing variations; something else (magnetic activity, a different
  orbit, systematics) must make them.
* RR Cae: the strongest signal of the six (S 14.6, p 0.005-0.012) but below the frozen threshold; the
  best fit (P 5457 d, a0 1.87 +- 0.62 mas) is not a detection. Gaia DR4's catalogue gives RR Cae an
  acceleration solution (reported 5 December, not graded). Stays open for DR5.
* HW Vir signal 4 (42.7-yr orbit) is not testable with 5 years of DR4 epochs at this amplitude.

## The other steps of the same run (sealed copy), for the record

* Proxima c (repo proxima-c-dr4): **DETECTED** by its frozen rule (S 35.1 vs threshold 20.1,
  p < 0.0005), best fit P 1600 d at the lower edge of the frozen grid, 4.2 +- 0.9 Earth masses, RV phase
  check uninformative (p 0.59). **Not a first:** the Gaia Collaboration (Kervella et al. 2026,
  arXiv:2612.03619) reported a periodic signal at Proxima (P 2106 +- 730 d, 5.2 +- 3.9 Earth masses) on
  release day. Ours is an independent, pre-registered check that agrees in mass; the grid-edge period
  is a caveat.
* Radio-astrometry claims (repo radio-planets-dr4): GJ 896A **EXCLUDED**, TVLM 513-46546 UPPER_LIMIT.
  Prior-work check against the DPAC 10-pc paper (EQ Peg is within 10 pc) still to do.
* GJ 3512 b and c (repo gj3512-giants-dr4): TRUE_MASS_MEASURED (b 0.57 MJ, c 0.455 MJ). GJ 3512 is
  among the 19 stars with orbital motion in arXiv:2612.03619, so not a first either.

(The same run rule covers these steps; whether the Inspiron copy agrees on them is part of the pending
collection.)

## Prior work checked (8 December 2026)

arXiv astro-ph.EP and astro-ph.SR new listings of 7 December 2026; arXiv API searches for
"eclipse timing" + Gaia and "Gaia DR4" + circumbinary / post-common / cataclysmic; web search for QS Vir,
DE CVn, HW Vir with Gaia DR4. No paper tests any of these eclipse-timing claims with Gaia DR4 data.
Closest: Baycroft, Triaud & Sahlmann 2026 (arXiv:2603.02198) forecast DR4/DR5 sensitivity;
Baycroft, Triaud & Kervella 2023 (arXiv:2309.05716) Hipparcos-Gaia limits for HW Vir and V471 Tau;
Pulley et al. 2025 (arXiv:2507.06748) add new eclipse times for seven PCEBs incl. QS Vir and RR Cae and
find the proposed QS Vir models fail to predict them;
Gaia Collaboration, Kervella et al. 2026 (arXiv:2612.03619) for stars within 10 pc (none of these PCEBs).

Data: ESA Gaia DR4 (DPAC). Setup papers credited above.
