# Copyright 2026 MV2 / Munim, Inc. Licensed under the Apache License, Version 2.0 (Apache-2.0).
# Made with AI agents working in MV2's name.
"""Grader for the v2 extension (PREREG-2026-12-05-v2-extension.md).

The v2 job runs without --validated, so its own results files say INCONCLUSIVE. The PREREG
says the grader re-applies gaiaorb.etv.verdict(res, True, claim) to each results file, but
only if the v1 validation run is VALIDATED; otherwise every v2 verdict is INCONCLUSIVE.
V2051 Oph: a DETECTED or SIGNAL_NOT_MATCHING verdict is labelled blend-suspect and is not
counted as a detection. V471 Tau: a null is an independent confirmation, not a first.

This script changes no analysis: it only calls the frozen verdict() on the frozen files.

Usage:
  python grade_v2.py --results-dir results/etv2-sealed-2026-12-08/try1 \
      --validation results/dr4day-inspiron-2026-12-06/out2/validate/validation.json \
      [--expect results/etv2-sealed-2026-12-08/GRADE-v2.json] [--out grade_v2_mechanical.json]
Exit code 0 when graded (and, with --expect, when every verdict matches); 3 on a mismatch.
"""
import argparse
import glob
import json
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
if HERE not in sys.path:
    sys.path.insert(0, HERE)

from gaiaorb import etv  # noqa: E402
from gaiaorb import etv2  # noqa: E402,F401  (registers the v2 claims in etv.CLAIMS)

BLEND_SUSPECT = {"v2051oph"}
NOT_FIRST = {"v471tau"}


def grade(results_dir, validation_ok):
    out = {}
    for key in etv2.ORDER2:
        path = os.path.join(results_dir, "results_%s.json" % key)
        if not os.path.exists(path):
            out[key] = dict(verdict="INCONCLUSIVE", why="no results file")
            continue
        with open(path) as f:
            res = json.load(f)
        claim = etv.CLAIMS[key]
        v = etv.verdict(res, validation_ok, claim)
        row = dict(verdict=v, status=res.get("status"))
        if res.get("status") == "ok":
            at1 = {r["family"]: r["frac_above_observed"] for r in res["injections"]
                   if abs(r["scale"] - 1.0) < 1e-9}
            lo, hi = etv.a0_band(claim)
            row.update(S_obs=res["S_obs"], threshold=res["threshold"],
                       frac_above_observed_at_claim=at1,
                       a0_pred_mas=etv.a0_pred(claim), a0_band_mas=[lo, hi],
                       best_fit_a0_mas=res["best_fit"]["a0_mas"],
                       n_transits=res["n_transits"])
        if key in BLEND_SUSPECT and v in ("DETECTED", "SIGNAL_NOT_MATCHING"):
            row["label"] = "blend-suspect (not counted as a detection)"
        if key in NOT_FIRST and v in ("EXCLUDED", "UPPER_LIMIT"):
            row["label"] = "independent confirmation of Hardy+2015 and Baycroft+2023, not a first"
        out[key] = row
    return out


def main(argv=None):
    ap = argparse.ArgumentParser()
    ap.add_argument("--results-dir", required=True)
    ap.add_argument("--validation", required=True)
    ap.add_argument("--expect", default=None)
    ap.add_argument("--out", default=None)
    a = ap.parse_args(argv)
    with open(a.validation) as f:
        val = json.load(f)
    validation_ok = val.get("verdict") == "VALIDATED"
    verdicts = grade(a.results_dir, validation_ok)
    report = dict(validation_verdict=val.get("verdict"), validation_ok=validation_ok,
                  verdicts=verdicts)
    code = 0
    if a.expect:
        with open(a.expect) as f:
            exp = json.load(f)["verdicts"]
        mism = {k: (exp.get(k, {}).get("verdict"), verdicts[k]["verdict"]) for k in verdicts
                if exp.get(k, {}).get("verdict") != verdicts[k]["verdict"]}
        report["expect_file"] = a.expect
        report["mismatches"] = mism
        report["match"] = not mism
        code = 0 if not mism else 3
    text = json.dumps(report, indent=1)
    print(text)
    if a.out:
        with open(a.out, "w") as f:
            f.write(text + "\n")
    return code


if __name__ == "__main__":
    sys.exit(main())
