# Copyright 2026 MV2 / Munim, Inc. Licensed under the Apache License, Version 2.0 (Apache-2.0).
# Made with AI agents working in MV2's name.
"""Extension v2 of the pre-registered Gaia DR4 test (PREREG-2026-12-05-v2-extension.md).

Adds seven eclipse-timing companion claims from Baycroft, Triaud & Sahlmann (2026,
arXiv:2603.02198), Table 4, that the 22 November freeze did not test. The analysis is the
frozen v1 code in gaiaorb/etv.py, unchanged: this module only registers new STARS and
CLAIMS entries in that module's dictionaries.

Rules fixed here (see the PREREG):
  * the LTT semi-amplitude K is derived from the tabulated (M_pl, P_pl, M_bin), treating
    M_pl as a minimum mass: a_bin = M_pl / (M_bin + M_pl) * a_tot, with
    a_tot^3 = (M_bin + M_pl) P^2 (au, M_sun, yr); K = a_bin / c;
  * inc_bin = 90 deg (edge-on), so the predicted photocentre orbit is the minimum one; the
    v1 DETECTED band (factor 2) then allows sin i' down to 0.5;
  * no published phase is used: phase=None, so both injection families draw a uniform
    phase (as v1 did for V893 Sco); e = 0 with the v1 e grid (0, 0.2, 0.4);
  * sigma_K = 20% of K (Table 4 gives no errors); sigma_P = 10% of P.
"""
import math

from gaiaorb import etv

M_JUP_IN_M_SUN = 1.0 / 1047.57
K_FRAC_SIG = 0.20
P_FRAC_SIG = 0.10
INC_EDGE_ON = 90.0
TABLE = "Baycroft, Triaud & Sahlmann 2026 (arXiv:2603.02198), Table 4"

# Gaia DR3 astrometry (epoch J2016.0), fetched 2026-12-05 from the Gaia TAP (gaiadr3.gaia_source).
STARS2 = dict(
    v471tau=dict(key="v471tau", name="V471 Tau", dr3_source_id=43789772861265792,
                 dr3_ra=57.60462004191989, dr3_dec=17.24640938413766,
                 dr3_pmra=127.2782830609336, dr3_pmdec=-22.32068277832132,
                 dr3_plx=21.01286843657661, dr3_g=9.210812, dr3_ruwe=1.037, rv_kms=0.0),
    htcas=dict(key="htcas", name="HT Cas", dr3_source_id=426306363477869696,
               dr3_ra=17.554906753565046, dr3_dec=60.07646128220373,
               dr3_pmra=26.3208714132829, dr3_pmdec=-14.31421877387405,
               dr3_plx=7.043624802249802, dr3_g=16.313334, dr3_ruwe=1.003, rv_kms=0.0),
    oycar=dict(key="oycar", name="OY Car", dr3_source_id=5242787486412627072,
               dr3_ra=151.59148687486874, dr3_dec=-70.2345744699556,
               dr3_pmra=-38.82951569195795, dr3_pmdec=7.2857071899153985,
               dr3_plx=11.03897564771957, dr3_g=15.580666, dr3_ruwe=1.163, rv_kms=0.0),
    v2051oph=dict(key="v2051oph", name="V2051 Oph", dr3_source_id=4111991385628196224,
                  dr3_ra=257.0794230537472, dr3_dec=-25.8090687404389,
                  dr3_pmra=-21.800666618605707, dr3_pmdec=-58.95016642614692,
                  dr3_plx=9.206313237526397, dr3_g=15.369477, dr3_ruwe=1.084, rv_kms=0.0),
    sdss1435=dict(key="sdss1435", name="SDSS J143547.87+373338.5", dr3_source_id=1486587588165368576,
                  dr3_ra=218.94937643651136, dr3_dec=37.560612990334036,
                  dr3_pmra=-17.22298078542966, dr3_pmdec=-30.80617513724686,
                  dr3_plx=5.442438624887855, dr3_g=17.031904, dr3_ruwe=1.028, rv_kms=0.0),
    uzfor=dict(key="uzfor", name="UZ For", dr3_source_id=5084805635638179584,
               dr3_ra=53.869470960586746, dr3_dec=-25.73938583074852,
               dr3_pmra=17.86681225802653, dr3_pmdec=-1.2646983903501936,
               dr3_plx=4.178527967080996, dr3_g=16.63771, dr3_ruwe=1.129, rv_kms=0.0),
    v470cam=dict(key="v470cam", name="V470 Cam (HS 0705+6700)", dr3_source_id=1102107819544067456,
                 dr3_ra=107.67520869872719, dr3_dec=66.9287217291184,
                 dr3_pmra=-0.4542596956818892, dr3_pmdec=-7.705052864081833,
                 dr3_plx=0.7895371553007507, dr3_g=14.616244, dr3_ruwe=1.034, rv_kms=0.0),
)

# (claim key, star key, M_bin [M_sun], M_pl [M_Jup], P_pl [d], original reference as cited in Table 4)
TABLE4_ROWS = (
    ("v471tau", "v471tau", 1.61, 41.9, 11130.0, "Guinan & Ribas 2001 (Table 4 notes evidence against: Hardy+2015, Baycroft+2023)"),
    ("htcas", "htcas", 0.70, 13.6, 11000.0, "Han et al. 2023"),
    ("oycar", "oycar", 0.75, 8.9, 5110.0, "Basturk et al. 2023"),
    ("v2051oph", "v2051oph", 0.93, 7.6, 7880.0, "Basturk et al. 2023"),
    ("sdss1435", "sdss1435", 0.71, 17.8, 4770.0, "Wolf et al. 2021"),
    ("uzfor_outer", "uzfor", 0.84, 10.5, 5400.0, "Basturk et al. 2023 (outer of two companions)"),
    ("v470cam_inner", "v470cam", 0.61, 28.3, 2870.0, "Sale et al. 2020 (inner of two companions)"),
)
ORDER2 = tuple(r[0] for r in TABLE4_ROWS)


def a_bin_au(m_bin, m_pl_mjup, p_days):
    """Semi-major axis (au) of the binary's orbit about the system barycentre."""
    m_pl = m_pl_mjup * M_JUP_IN_M_SUN
    m_tot = m_bin + m_pl
    p_yr = p_days / etv.YR
    a_tot = (m_tot * p_yr ** 2) ** (1.0 / 3.0)
    return m_pl / m_tot * a_tot


def k_seconds(m_bin, m_pl_mjup, p_days):
    """LTT semi-amplitude (s) for an edge-on orbit."""
    return a_bin_au(m_bin, m_pl_mjup, p_days) / etv.C_AU_PER_S


def build_claims():
    out = {}
    for key, star, m_bin, m_pl, p_d, ref in TABLE4_ROWS:
        k = k_seconds(m_bin, m_pl, p_d)
        out[key] = dict(
            key=key, star=star,
            claim="%s companion (%.1f M_Jup, %.0f d)" % (STARS2[star]["name"], m_pl, p_d),
            ref="%s; values as tabulated by %s" % (ref, TABLE),
            K_s=k, K_lo_sig=K_FRAC_SIG * k, K_hi_sig=K_FRAC_SIG * k,
            P=p_d, P_sig=P_FRAC_SIG * p_d, e=0.0, e_sig=0.0, omega=0.0, omega_sig=0.0,
            phase=None, inc_bin=INC_EDGE_ON, m_bin=m_bin,
            e_grid=(0.0, 0.2, 0.4), e_max=0.5, n_P=9,
            m_pl_mjup=m_pl, extension="v2")
    return out


CLAIMS2 = build_claims()


def register():
    """Add the v2 stars and claims to the frozen v1 dictionaries (v1 entries are never changed)."""
    for k in STARS2:
        if k in etv.STARS and etv.STARS[k] is not STARS2[k]:
            raise KeyError("star key clash with v1: %s" % k)
    for k in CLAIMS2:
        if k in etv.CLAIMS and etv.CLAIMS[k] is not CLAIMS2[k]:
            raise KeyError("claim key clash with v1: %s" % k)
    etv.STARS.update(STARS2)
    etv.CLAIMS.update(CLAIMS2)


register()
