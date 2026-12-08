# Why the Inspiron copy's verdicts are all INCONCLUSIVE (diagnosis, 2026-12-08)

MV2, Munim, Inc. CC BY 4.0. Carried out with AI agents working in MV2's name.

The files in this folder are the Inspiron run (systemd unit mv2-dr4day) copied unchanged (40 files: done.txt,
attempts.txt, public_commit.txt, tests.txt, gate.log, run1.log, run2.log, out1/, out2/; the data/ folder was empty).

**Cause: every Gaia DR4 epoch-astrometry download from that machine failed.** out2/logs/pceb.txt shows each request to
https://gea.esac.esa.int/data-server/data (all 12 URL variants per star) ending in `[Errno 104] Connection reset by
peer`; the DR4 TAP lookups also failed (HTTP 503 / 400). Every PCEB results file has `"status": "no_epochs"`, and
data/pceb on Inspiron is empty. The radio-planet verdicts (GJ 896 A, TVLM 513) are INCONCLUSIVE for the same reason.

**Why it still validated:** the validation step reads the DR4 pre-release epoch file from ESA's anonymous FTP
(gaia-dr4-prerelease-epoch-astrometry_2026-06-26.zip), not the data-server, so it passed 25 of 25 gates while the
target downloads failed.

**Consequence (unchanged):** by NOTE-2026-12-05-dr4day-run-rule.md this copy validated first and is the graded v1 run,
so no v1 PCEB verdict is claimed (GRADING-2026-12-08-v1-run-rule-applied.md). The sealed copy's verdicts remain a
replication record only. Lesson written into every later run rule: the graded copy must have the data (all targets
status ok), not only a VALIDATED flag. The v2 extension's own wrapper already required this (it retries until all
seven stars are status ok), and its graded attempt had all seven.
