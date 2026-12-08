# Copyright 2026 MV2 / Munim, Inc. Apache-2.0. Made with AI agents working in MV2's name.
"""Run rule of PREREG-2026-12-05-v2-extension.md (pceb-planets-dr4), sealed job pceb-etv2-v2.

Same as pceb-etv2-v1 except for one change, explained in NOTE-2026-12-08-etv2-test-isolation.md:
the v1 unit tests (test_etv) and the v2 unit tests (test_etv2) run in two separate Python
processes. In -v1 they ran in one process; importing gaiaorb.etv2 registers the seven v2 claims
in gaiaorb.etv.CLAIMS, so the v1 invariant test_tables_consistent (ORDER == CLAIMS, which is
about the unextended v1 tables) failed. No analysis code, threshold, band or target changes.

1. Gate: clone the public repo until it holds the frozen v2 PREREG, code and the 12-08 note
   (every 10 min, up to 6 h).
2. Build the same merged code tree as the v1 dr4day run (gj3512, proxima, radio, pceb; first wins).
3. Run test_etv, then test_etv2, each in its own process; if either fails, stop (not graded).
4. Run etv2_job.py up to 4 times, 30 min apart, until every claim has status "ok".
Only public code is run; nothing here changes the analysis.
"""
import glob
import json
import os
import shutil
import subprocess
import sys
import time

JOB = "pceb-etv2-v2"
ORG = "https://github.com/munimtechnologies/"
REPOS = (("g", "gj3512-giants-dr4"), ("p", "proxima-c-dr4"), ("r", "radio-planets-dr4"), ("e", "pceb-planets-dr4"))
NEED = ("PREREG-2026-12-05-v2-extension.md", "etv2_job.py", "test_etv2.py", "gaiaorb/etv2.py",
        "NOTE-2026-12-08-etv2-test-isolation.md")
OUT = sys.argv[1] if len(sys.argv) > 1 else "/out"
DATA = sys.argv[2] if len(sys.argv) > 2 else "/data"
TMP = "/tmp/mv2etv2"
WORK = os.path.join(TMP, "work")


def now():
    return time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime())


def log(msg):
    print("%s %s" % (now(), msg), flush=True)


def clone(name, dst):
    shutil.rmtree(dst, ignore_errors=True)
    r = subprocess.run(["git", "clone", "--depth", "1", ORG + name, dst], capture_output=True, text=True)
    return r.returncode == 0


def head(dst):
    r = subprocess.run(["git", "-C", dst, "log", "-1", "--format=%H %cI"], capture_output=True, text=True)
    return r.stdout.strip()


def statuses(out_dir):
    st = {}
    for p in sorted(glob.glob(os.path.join(out_dir, "results_*.json"))):
        try:
            with open(p) as f:
                d = json.load(f)
            st[d.get("target", os.path.basename(p))] = d.get("status")
        except Exception as e:  # unreadable file counts as not ok
            st[os.path.basename(p)] = "unreadable: %s" % e
    return st


def save(summary):
    with open(os.path.join(OUT, "wrapper_summary.json"), "w") as f:
        json.dump(summary, f, indent=1)


def main():
    os.makedirs(OUT, exist_ok=True)
    os.makedirs(DATA, exist_ok=True)
    os.makedirs(TMP, exist_ok=True)
    summary = dict(job=JOB, started=now(), attempts=[], graded_attempt=None)
    e = os.path.join(TMP, "e")
    for k in range(1, 37):
        if clone("pceb-planets-dr4", e) and all(os.path.exists(os.path.join(e, n)) for n in NEED):
            log("GATE_OPEN try %d" % k)
            break
        log("gate closed, try %d" % k)
        time.sleep(600)
    else:
        summary["outcome"] = "GATE_NEVER_OPENED"
        save(summary)
        sys.exit(2)
    for short, name in REPOS[:3]:
        if not clone(name, os.path.join(TMP, short)):
            log("clone failed: %s" % name)
    commits = {name: head(os.path.join(TMP, short)) for short, name in REPOS}
    summary["public_commits"] = commits
    with open(os.path.join(OUT, "public_commit.txt"), "w") as f:
        for name, h in commits.items():
            f.write("%s %s\n" % (name, h))
    shutil.rmtree(WORK, ignore_errors=True)
    os.makedirs(WORK)
    for short, _ in REPOS:  # same merge as the v1 dr4day job: the first repo to hold a path wins
        src = os.path.join(TMP, short)
        for root, _, files in os.walk(src):
            if ".git" in root:
                continue
            for fn in files:
                rel = os.path.relpath(os.path.join(root, fn), src)
                dst = os.path.join(WORK, rel)
                if not os.path.exists(dst):
                    os.makedirs(os.path.dirname(dst) or WORK, exist_ok=True)
                    shutil.copy2(os.path.join(root, fn), dst)
    subprocess.run([sys.executable, "-m", "pip", "install", "-q", "astropy"], cwd=WORK)
    exits = {}
    with open(os.path.join(OUT, "tests.txt"), "w") as f:
        for mod in ("test_etv", "test_etv2"):  # separate processes: see the 12-08 note
            f.write("===== %s =====\n" % mod)
            f.flush()
            t = subprocess.run([sys.executable, "-m", "unittest", "-v", mod],
                               cwd=WORK, stdout=f, stderr=subprocess.STDOUT)
            exits[mod] = t.returncode
            f.flush()
    summary["tests_exit"] = exits
    log("tests exit %s" % exits)
    if any(v != 0 for v in exits.values()):
        summary["outcome"] = "TESTS_FAILED_NOT_GRADED"
        save(summary)
        sys.exit(1)
    for a in range(1, 5):
        out_a = os.path.join(OUT, "try%d" % a)
        with open(os.path.join(OUT, "run%d.log" % a), "w") as f:
            r = subprocess.run([sys.executable, "etv2_job.py", "--data-dir", DATA, "--out-dir", out_a],
                               cwd=WORK, stdout=f, stderr=subprocess.STDOUT)
        st = statuses(out_a)
        all_ok = len(st) == 7 and all(v == "ok" for v in st.values())
        summary["attempts"].append(dict(attempt=a, exit=r.returncode, finished=now(), statuses=st, all_ok=all_ok))
        save(summary)
        log("attempt %d exit %d all_ok %s %s" % (a, r.returncode, all_ok, st))
        if all_ok:
            summary["graded_attempt"] = a
            break
        if a < 4:
            time.sleep(1800)
    if summary["graded_attempt"] is None and summary["attempts"]:
        summary["graded_attempt"] = summary["attempts"][-1]["attempt"]
        summary["note"] = "no attempt had epochs for all seven stars; per the PREREG, stars with epochs are graded from the last attempt"
    summary["finished"] = now()
    summary["outcome"] = "DONE"
    save(summary)


if __name__ == "__main__":
    main()
