# Pre-registration, extension v2: seven more eclipse-timing companion claims tested with Gaia DR4 epoch astrometry

Frozen on 5 December 2026 (v2), before any Gaia DR4 epoch astrometry of these seven stars was read.
MV2, Munim, Inc. (mv2@munimtech.com). Code Apache-2.0, text CC BY 4.0. Written by AI agents working
in MV2's name; no human expert has checked it yet.

## Why

The frozen v1 test (PREREGISTRATION.md, 22 November 2026) covers QS Vir, DE CVn, RR Cae, HW Vir and
V893 Sco. Baycroft, Triaud & Sahlmann (2026, arXiv:2603.02198, Table 4) list 28 eclipse-timing
companion claims around post-common-envelope binaries and cataclysmic variables and forecast which
of them Gaia DR5 could test. Gaia DR4 (2 December 2026) is out now, with 66 months of epoch
astrometry for every source. This extension applies the same frozen fitter, unchanged, to the seven
Table 4 claims that v1 left out and that have the largest forecast signals (DR5 SNR > 25): V471 Tau,
HT Cas, OY Car, V2051 Oph, SDSS J143547.87+373338.5, UZ For (outer) and V470 Cam (inner).
Taken with v1, the result is a test of 12 of the claims, including every Table 4 claim with a
forecast DR5 SNR above 40. The question behind it: does the eclipse-timing method find real
circumbinary companions around evolved binaries? (Schaefer 2024, arXiv:2404.12525, argues that the
cataclysmic-variable signals are timing jitter, not companions.)

## Claims and predictions (code: gaiaorb/etv2.py)

Inputs are Table 4's (M_bin, M_pl, P_pl) and the Gaia DR3 parallax. M_pl is treated as a minimum
mass and the orbit as edge-on (inc_bin = 90 deg), so a0_pred is the smallest photocentre orbit the
claim allows: a_tot^3 = (M_bin + M_pl) P^2 [au, M_sun, yr], a_bin = M_pl/(M_bin + M_pl) a_tot,
K = a_bin / c, a0_pred = a_bin x parallax. sigma_K = 20% of K and sigma_P = 10% of P (Table 4 gives no
errors). e = 0, e grid (0, 0.2, 0.4), e_max 0.5, 9 trial periods in the v1 box (P +/- 30%).
No published phase is used (phase = None), so both injection families draw a uniform phase, as v1
did for V893 Sco. Values computed by hand before the code ran:

| key | star | source_id (DR3 = DR4) | M_pl (M_Jup) | P (d) | a0_pred (mas) | Table 4 reference |
|---|---|---|---|---|---|---|
| v471tau | V471 Tau | 43789772861265792 | 41.9 | 11130 | 5.87 | Guinan & Ribas 2001 (Table 4 notes evidence against) |
| htcas | HT Cas | 426306363477869696 | 13.6 | 11000 | 1.109 | Han et al. 2023 |
| oycar | OY Car | 5242787486412627072 | 8.9 | 5110 | 0.655 | Basturk et al. 2023 |
| v2051oph | V2051 Oph | 4111991385628196224 | 7.6 | 7880 | 0.540 | Basturk et al. 2023 |
| sdss1435 | SDSS J1435+3733 | 1486587588165368576 | 17.8 | 4770 | 0.634 | Wolf et al. 2021 |
| uzfor_outer | UZ For | 5084805635638179584 | 10.5 | 5400 | 0.281 | Basturk et al. 2023 |
| v470cam_inner | V470 Cam | 1102107819544067456 | 28.3 | 2870 | 0.114 | Sale et al. 2020 |

## Analysis (unchanged from v1)

etv2_job.py imports gaiaorb/etv2.py, which only adds these entries to the v1 STARS and CLAIMS
dictionaries, and then runs etv_job.main() exactly as in v1: per-transit normal points from DR4
per-CCD epoch astrometry, 5-parameter base model with one jitter term, S = max delta-chi^2 of an added
Thiele-Innes orbit over the (P, e, Tp) grid, threshold = larger 99.9% quantile of 2,000 Gaussian and
2,000 permutation nulls, 200 injections per cell at 0.05-2 x a0_pred in the "etv" and "anyphase"
families, verdicts from gaiaorb.etv.verdict (DETECTED band 0.4-3.2 x a0_pred here, because
sigma_K = 20% and sin i' >= 0.5).

## Validation and run rule

* Verdicts count only if the v1 run's validation (proxima-dr4-validate, graded under
  NOTE-2026-12-05-dr4day-run-rule.md) is VALIDATED. The v2 job runs without --validated, so its own
  files say INCONCLUSIVE; the grader re-applies gaiaorb.etv.verdict(res, True, claim) to each
  results file only if v1 validated, and otherwise reports every v2 verdict as INCONCLUSIVE.
* Graded run: the sealed job `pceb-etv2-v1`, which clones this public repository, checks that this
  file is present, runs test_etv2 and test_etv, then runs etv2_job.py. It retries the download up to
  4 times, 30 minutes apart, while any star has no epochs; the first attempt in which all seven stars
  have epochs is graded. If none does, stars with epochs are graded from the last attempt and the rest
  are INCONCLUSIVE.
* Unit tests failing = the run is not graded; the code is fixed and the job re-filed as -v2, with the
  fix described in a dated NOTE.

## Extra rules for this extension

* V2051 Oph: DR4 shows a G = 19.2 source 0.66 arcsec away (source_id 4111991385585610752, RUWE 9.5)
  and ipd_frac_multi_peak = 24 for V2051 Oph itself. A DETECTED or SIGNAL_NOT_MATCHING verdict for
  v2051oph is reported as "blend-suspect" and is not counted as a detection. EXCLUDED and UPPER_LIMIT
  stand (a blend adds noise; it does not hide a real orbit).
* Any DETECTED verdict is only a candidate astrometric confirmation, as in v1.
* A null for a claim already disfavoured (V471 Tau: Hardy et al. 2015; Baycroft, Triaud & Kervella
  2023) is reported as an independent confirmation of that earlier result, not as a first.

## What was seen before freezing (declared)

On 5 December 2026, before writing this file, we read DR4 catalogue values for the 12 stars of v1 and
v2 (data/dr4_catalogue_2026-12-05.csv): RUWE, astrometric excess noise, and whether
gaiadr4.nss_acceleration_astro or gaiadr4.nss_two_body_orbit holds a solution. Of the 12, only RR Cae
has an acceleration solution (JerkColour, significance 5.79), and only V2051 Oph has a two-body orbit:
an OrbitalAlternative solution with P = 1271 +/- 64 d, a0 = 0.65 +/- 0.08 mas, significance 8.5
(strict_sample true, gold_sample false). That period is far outside the v2 box for the V2051 Oph
claim (7880 d +/- 30%), so it neither confirms nor counts against the claim, and the box was not
changed after seeing it. The seven v2 stars have DR4 RUWE 0.99-1.45. No DR4 epoch astrometry of any v2
star was read.

## Credit

The claim list and the idea that Gaia astrometry can test these companions independently of the
timing data come from Baycroft, Triaud & Sahlmann (2026, arXiv:2603.02198), building on Sahlmann,
Triaud & Martin (2015). Original claims: Guinan & Ribas (2001), Han et al. (2023), Basturk et al.
(2023), Wolf et al. (2021), Sale et al. (2020); V2051 Oph timing: Baptista et al. (2003), Qian et al.
(2015). The Gaia DR4 catalogue is ESA/Gaia/DPAC.
