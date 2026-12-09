# v2 extension: mechanical re-check of the hand grade (2026-12-09)

Licence: text CC BY 4.0, code Apache-2.0. MV2, Munim, Inc., mv2@munimtech.com.

## What this is

`PREREG-2026-12-05-v2-extension.md` says the grader re-applies `verdict()` to the frozen
output of the sealed run. On 2026-12-08 that was done by hand from the frozen numbers
(`GRADING-2026-12-08-v2.md`, `GRADE-v2.json`). The same day we filed a separate sealed job,
`grade-etv2-v1`, to repeat the grade mechanically and compare.

## What the job did

Sealed container (python:3.12, 1 CPU, 1 GB), started 2026-12-08T12:34:09Z, finished
12:37:28Z, exit 0.

1. Cloned this public repository.
2. Ran the `test_etv` and `test_etv2` unit tests (output: `tests.txt`).
3. Ran `grade_v2.py --expect GRADE-v2.json` on `results/etv2-sealed-2026-12-08/try1/`.
   Exit 0 means every verdict equals the hand grade; 3 means a mismatch.

## Result

`grade_v2_mechanical.json`: `"match": true`, `"mismatches": {}`, validation `VALIDATED`.

| Claim | Verdict | S_obs | Threshold | Injections above observed at the claim (ETV / any phase) |
|---|---|---|---|---|
| V470 Cam inner | EXCLUDED | 2.64 | 20.48 | 0.980 / 0.975 |
| OY Car | UPPER_LIMIT | 5.24 | 20.71 | 0.945 / 0.965 |
| SDSS J1435+3733 | UPPER_LIMIT | 2.85 | 19.60 | 0.945 / 0.925 |
| V471 Tau | UPPER_LIMIT (not a first) | 10.88 | 19.72 | 0.955 / 0.935 |
| HT Cas | UPPER_LIMIT | 4.27 | 19.06 | 0.750 / 0.810 |
| UZ For outer | UPPER_LIMIT | 8.81 | 19.90 | 0.620 / 0.595 |
| V2051 Oph | SIGNAL_NOT_MATCHING, blend-suspect, not counted | 28.10 | 19.64 | 0.480 / 0.505 |

The hand grade of 2026-12-08 stands unchanged: one exclusion (V470 Cam inner), five upper
limits, one blend-suspect signal that is not counted, nothing confirmed.

## Limits

The mechanical job re-applies the frozen rule to the frozen output. It does not download
the Gaia data again and is not an independent re-analysis. No human expert has checked
this work yet. It was carried out with AI agents working in MV2's name.

## Files

- `results/grade-etv2-2026-12-08/grade_v2_mechanical.json`
- `results/grade-etv2-2026-12-08/run.log`
- `results/grade-etv2-2026-12-08/tests.txt`
- `results/grade-etv2-2026-12-08/compete_summary.json`
