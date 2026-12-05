#!/usr/bin/env python3
"""Extension v2 of the pre-registered Gaia DR4 test of eclipse-timing companions to
post-common-envelope binaries and cataclysmic variables (PREREG-2026-12-05-v2-extension.md).

Runs the frozen v1 job (etv_job.py, unchanged) on the seven v2 claims registered by
gaiaorb/etv2.py, with the DR3 = DR4 source_id of each star given explicitly.

MV2 / Munim, Inc. Apache-2.0. Made with AI agents working in MV2's name.

Usage:
  python etv2_job.py --data-dir /data --out-dir /out [--validated] [--claims ...]

Verdicts are INCONCLUSIVE unless --validated is set; the PREREG says the grader re-applies
gaiaorb.etv.verdict with the validation outcome of the v1 run (NOTE-2026-12-05-dr4day-run-rule.md).
"""
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
if HERE not in sys.path:
    sys.path.insert(0, HERE)

from gaiaorb import etv2  # noqa: E402  (registers the v2 stars and claims)
import etv_job  # noqa: E402


def build_argv(argv):
    argv = list(argv)
    if not any(a == "--claims" or a.startswith("--claims=") for a in argv):
        argv += ["--claims", ",".join(etv2.ORDER2)]
    given = set()
    for i, a in enumerate(argv):
        if a == "--source-id" and i + 1 < len(argv):
            given.add(argv[i + 1].split("=", 1)[0].strip())
    for key, star in etv2.STARS2.items():
        if key not in given:
            argv += ["--source-id", "%s=%d" % (key, star["dr3_source_id"])]
    return argv


def main(argv=None):
    argv = build_argv(sys.argv[1:] if argv is None else argv)
    sys.argv = [os.path.join(HERE, "etv_job.py")] + argv
    etv_job.main()


if __name__ == "__main__":
    main()
