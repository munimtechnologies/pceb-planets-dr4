# NOTE 2026-12-05: run rule for the DR4 epoch test, and a catalogue-level lead (reported, not graded)

Written 5 December 2026 (~09:30 UTC) by AI agents working in MV2's name (MV2, Munim, Inc.).
Not checked by a human expert. Text CC BY 4.0. PREREGISTRATION.md (frozen 22 November 2026) is unchanged.

## 1. Run rule (written before any DR4 epoch fit of these stars has run)

The frozen test runs inside the combined job `dr4day.py` (repo gj3512-giants-dr4; it also runs
validate, proxima, radio, gj3512 steps). Its first sealed run (near-misses-dr4day-v1, 3 December) stopped at
the preflight (ESA TAP answered HTTP 429) and ran nothing. A second sealed run, `near-misses-dr4day-v2`, is
queued. Because ESA's DataLink service has been failing intermittently since the release, a second copy now
runs on MV2's Inspiron machine (systemd user unit `mv2-dr4day`, folder `~/mv2-near-misses/dr4day/`), from the
public repositories at their commits recorded in `public_commit.txt`, only after this note is public.

- The Inspiron copy runs `dr4day.py --ce-outcome NOT_RUN` up to 4 times, reusing its download cache. It stops
  at the first attempt whose log says `VALIDATED True`. It tries again (after 45 min) only if the attempt printed
  `OUTCOME DR4_NOT_AVAILABLE` or did not reach `VALIDATED True`. All attempts are kept and reported.
- **Graded run:** whichever finishes first with `VALIDATED True`: the sealed job, or the Inspiron copy's first
  validated attempt. The other is a replication. If neither validates, every verdict is INCONCLUSIVE, as frozen.
- A verdict that differs between the two runs is reported as **unstable** and is not claimed.
- Verdicts, thresholds, bands and injections are exactly those of PREREGISTRATION.md.

## 2. A catalogue-level lead (reported only; it does not change or replace the frozen test)

Gaia DR4 catalogue values, ESA TAP, 5 December 2026 (gaiadr4.gaia_source, gaiadr4.all_source_flags,
gaiadr4.nss_acceleration_astro; DR3 values from gaiadr3.gaia_source):

| System | DR4 G | DR4 RUWE | DR4 NSS solution | DR3 RUWE | DR3 NSS | predicted a0 (frozen) |
|---|---|---|---|---|---|---|
| RR Cae | 13.67 | 1.655 | **JerkColour acceleration, significance 5.79** | 1.842 | none | 1.33 mas, 16.6 yr |
| QS Vir | 13.63 | 1.680 | none | 1.949 | none | 6.13 mas, 16.7 yr, e 0.91 |
| DE CVn | 11.99 | 1.375 | none | 1.469 | none | 1.85 mas, 11.2 yr |
| HW Vir | 10.61 | 0.827 | none | 1.143 | none | 0.25 (s2) and 1.74 (s4) mas |
| V893 Sco | 14.48 | 1.124 | none | 1.132 | none | 0.37 mas, 10.2 yr |

RR Cae's DR4 acceleration solution (solution_id 4329405996008423489; catalogue epoch; mas/yr^2 and mas/yr^3):
acceleration RA -0.0723 +- 0.0129, Dec -0.0194 +- 0.0140; jerk RA -0.1471 +- 0.0261, Dec +0.0156 +- 0.0310;
gof 15.1, astrometric jitter 0.177 mas, flags 1. DR3 had no such solution. Some jitter is expected from the
7.3-hour white-dwarf + M-dwarf binary itself (photocentre motion of order 0.2 mas, averaged over random phases).

Simple arithmetic, not part of the frozen test: for any circular orbit of period P (n = 2 pi / P) seen from any
direction, |acc|^2 / n^4 + |jerk|^2 / n^6 = a0^2 (1 + cos^2 i). With P = 16.6 yr (n = 0.3785 /yr) the DR4
values give a0 sqrt(1 + cos^2 i) = 2.78 mas, i.e. a0 between about 2.0 and 2.8 mas, against the claim's
1.33 mas for a coplanar orbit. A circular coplanar 16.6-yr planet of the claimed size can make a jerk of at most
a0 n^3 = 0.072 mas/yr^3; DR4's is 0.148 +- 0.026 (about 2.9 sigma more). So DR4 sees curvature of the right
order of magnitude where a planet was claimed, but larger than the claimed orbit gives, unless the planet's
orbit is inclined to the binary (the frozen band allows a0 up to 2x) or the period is shorter. A polynomial over
5.5 years is a crude model of a 16-year orbit; only the pre-registered epoch fit, with the eclipse-timing phase
fixed and injections, can grade the claim. The other four systems have no DR4 NSS solution.

Setup papers to credit in any write-up: Qian et al. 2012 (RR Cae planet claim, arXiv:1201.4205); Rattanamala
et al. 2023 (MNRAS 523, 5086; the orbit tested here); Giuppone et al. 2024 (QS Vir); Han et al. 2018 (DE CVn);
Baycroft et al. 2023 (arXiv:2309.05716; HW Vir); Bruch 2014 and Souza & Baptista 2024 (arXiv:2408.07850;
V893 Sco); Pulley et al. 2025 (arXiv:2507.06748); Baycroft, Triaud & Sahlmann 2026 (arXiv:2603.02198), who
forecast which of these claims Gaia can test. Data: ESA/Gaia/DPAC.
