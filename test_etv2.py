# Copyright 2026 MV2 / Munim, Inc. Licensed under the Apache License, Version 2.0 (Apache-2.0).
"""Unit tests for the v2 extension (PREREG-2026-12-05-v2-extension.md).

Expected a0 values were computed by hand (Kepler's third law in au, M_sun, yr; M_Jup =
M_sun / 1047.57; a0 = a_bin x parallax) before the code was run, and are listed in the PREREG.
"""
import math
import unittest

from gaiaorb import etv
from gaiaorb import etv2
import etv2_job

HAND_A0_MAS = dict(
    v471tau=5.872, htcas=1.1091, oycar=0.6547, v2051oph=0.5405,
    sdss1435=0.6343, uzfor_outer=0.2812, v470cam_inner=0.1139)


class TestRegistration(unittest.TestCase):
    def test_v1_untouched(self):
        self.assertEqual(etv.ORDER, ("qsvir", "decvn", "rrcae", "hwvir_s2", "hwvir_s4", "v893sco"))
        self.assertAlmostEqual(etv.a0_pred(etv.CLAIMS["decvn"]), 1.85, delta=0.03)
        self.assertAlmostEqual(etv.a0_pred(etv.CLAIMS["rrcae"]), 1.33, delta=0.03)
        for k in etv.ORDER:
            self.assertNotIn("extension", etv.CLAIMS[k])

    def test_registered(self):
        self.assertEqual(len(etv2.ORDER2), 7)
        for k in etv2.ORDER2:
            self.assertIn(k, etv.CLAIMS)
            self.assertIn(etv.CLAIMS[k]["star"], etv.STARS)
            c = etv.CLAIMS[k]
            for f in ("K_s", "K_lo_sig", "K_hi_sig", "P", "P_sig", "e", "e_sig", "omega", "omega_sig",
                      "phase", "inc_bin", "m_bin", "e_grid", "e_max", "n_P"):
                self.assertIn(f, c)
            self.assertIsNone(c["phase"])
            self.assertEqual(c["inc_bin"], 90.0)
            self.assertAlmostEqual(c["K_lo_sig"] / c["K_s"], 0.2)
            self.assertAlmostEqual(c["P_sig"] / c["P"], 0.1)

    def test_register_idempotent(self):
        etv2.register()
        self.assertEqual(len([k for k in etv.CLAIMS if etv.CLAIMS[k].get("extension") == "v2"]), 7)


class TestPredictions(unittest.TestCase):
    def test_a0_against_hand_values(self):
        for k, a in HAND_A0_MAS.items():
            self.assertAlmostEqual(etv.a0_pred(etv.CLAIMS[k]) / a, 1.0, delta=0.01, msg=k)

    def test_k_v471tau(self):
        # a_bin = 0.2795 au; 1 au = 499.005 light-seconds
        self.assertAlmostEqual(etv.CLAIMS["v471tau"]["K_s"], 139.45, delta=1.0)

    def test_band(self):
        lo, hi = etv.a0_band(etv.CLAIMS["htcas"])
        a = etv.a0_pred(etv.CLAIMS["htcas"])
        self.assertAlmostEqual(lo / a, 0.4, places=6)
        self.assertAlmostEqual(hi / a, 3.2, places=6)

    def test_verdict_needs_validation(self):
        res = dict(status="ok", S_obs=1e9, threshold=1.0, best_fit=dict(a0_mas=1.1), injections=[])
        self.assertEqual(etv.verdict(res, False, etv.CLAIMS["htcas"]), "INCONCLUSIVE")
        self.assertEqual(etv.verdict(res, True, etv.CLAIMS["htcas"]), "DETECTED")
        res["best_fit"]["a0_mas"] = 10.0
        self.assertEqual(etv.verdict(res, True, etv.CLAIMS["htcas"]), "SIGNAL_NOT_MATCHING")


class TestJobArgs(unittest.TestCase):
    def test_defaults(self):
        argv = etv2_job.build_argv(["--out-dir", "/o"])
        self.assertIn("--claims", argv)
        self.assertEqual(argv[argv.index("--claims") + 1], ",".join(etv2.ORDER2))
        sids = [argv[i + 1] for i, a in enumerate(argv) if a == "--source-id"]
        self.assertEqual(len(sids), 7)
        self.assertIn("v471tau=43789772861265792", sids)

    def test_override(self):
        argv = etv2_job.build_argv(["--claims", "htcas", "--source-id", "htcas=1"])
        self.assertEqual(argv.count("--claims"), 1)
        sids = [argv[i + 1] for i, a in enumerate(argv) if a == "--source-id"]
        self.assertIn("htcas=1", sids)
        self.assertNotIn("htcas=426306363477869696", sids)


if __name__ == "__main__":
    unittest.main()
