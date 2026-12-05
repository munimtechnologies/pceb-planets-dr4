# Copyright 2026 MV2 / Munim, Inc. Apache-2.0. Made with AI agents working in MV2's name.
"""Run rule of PREREG-2026-12-05-v2-extension.md (pceb-planets-dr4), sealed job pceb-etv2-v1.

1. Gate: clone the public repo until it holds the frozen v2 PREREG and code (every 10 min, up to 6 h).
2. Build the same merged code tree as the v1 dr4day run (gj3512, proxima, radio, pceb; first wins).
3. Run test_etv2 and test_etv; if they fail, stop (the run is not graded).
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

ORG = "https://github.com/munimtechnologies/"
REPOS = (("g", "gj3512-giants-dr4"), ("p", "proxima-c-dr4"), ("r", "radio-planets-dr4"), ("e", "pceb-planets-dr4"))
NEED = ("PREREG-2026-12-05-v2-extension.md", "etv2_job.py", "test_etv2.py", "gaiaorb/etv2.py")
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


def main():
    os.makedirs(OUT, exist_ok=True)
    os.makedirs(DATA, exist_ok=True)
    os.makedirs(TMP, exist_ok=True)
    summary = dict(job="pceb-etv2-v1", started=now(), attempts=[], graded_attempt=None)
    e = os.path.join(TMP, "e")
    for k in range(1, 37):
        if clone("pceb-planets-dr4", e) and all(os.path.exists(os.path.join(e, n)) for n in NEED):
            log("GATE_OPEN try %d" % k)
            break
        log("gate closed, try %d" % k)
        time.sleep(600)
    else:
        summary["outcome"] = "GATE_NEVER_OPENED"
        json.dump(summary, open(os.path.join(OUT, "wrapper_summary.json"), "w"), indent=1)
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
    with open(os.path.join(OUT, "tests.txt"), "w") as f:
        t = subprocess.run([sys.executable, "-m", "unittest", "-v", "test_etv2", "test_etv"],
                           cwd=WORK, stdout=f, stderr=subprocess.STDOUT)
    summary["tests_exit"] = t.returncode
    log("tests exit %d" % t.returncode)
    if t.returncode != 0:
        summary["outcome"] = "TESTS_FAILED_NOT_GRADED"
        json.dump(summary, open(os.path.join(OUT, "wrapper_summary.json"), "w"), indent=1)
        sys.exit(1)
    for a in range(1, 5):
        out_a = os.path.join(OUT, "try%d" % a)
        with open(os.path.join(OUT, "run%d.log" % a), "w") as f:
            r = subprocess.run([sys.executable, "etv2_job.py", "--data-dir", DATA, "--out-dir", out_a],
                               cwd=WORK, stdout=f, stderr=subprocess.STDOUT)
        st = statuses(out_a)
        all_ok = len(st) == 7 and all(v == "ok" for v in st.values())
        summary["attempts"].append(dict(attempt=a, exit=r.returncode, finished=now(), statuses=st, all_ok=all_ok))
        json.dump(summary, open(os.path.join(OUT, "wrapper_summary.json"), "w"), indent=1)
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
    json.dump(summary, open(os.path.join(OUT, "wrapper_summary.json"), "w"), indent=1)


if __name__ == "__main__":
    main()
