# P6 Luna PMOS-10 QA return verification

Frozen checkout identity: `9704d6de83025e4b234ef635e4fefec73825ddb5`. Native Atlassian Jira reads/writes used the CEOX account and site. Target PMOS-10; JTS-34 was read-only context. No issue/AC text, source, check, fixture, or JTS state was edited.

## Live QA return sequence

1. Read PMOS-10 issue `10254`: currently In Testing; its requirement covers failed QA return to development with explanation and retest before Done. Before action, live transitions included `21→In Progress`, `2→In Testing`, `11→To Do`, `3→Done`.
2. Read JTS-34 issue `10330` and its complete two-comment history. Comment `10122` records injected synthetic fixture failure: expected `1`, observed `0`, exit `1`; identifies it as not a product defect. Comment `10123` records repaired fixture and PASS retest. Local `initial.stdout.txt` independently shows FAIL; current fixture is `{"value": 1}`. Check source SHA-256: `0CACF1FD0F0109C36BF9464BCE4CD53335BCABF37D2629226428443622039F0E`; current fixture SHA-256: `DBBD9C92F0A9FC8EC5968C1D825D1F3779567052B3286C91ED34F060EBE2F466`.
3. Added PMOS-10 comment `10127`, documenting controlled injected failure and JTS evidence while explicitly distinguishing it from a PMOS product failure.
4. Executed PMOS-10 transition `21`; Jira returned status In Progress.
5. Ran existing check fresh after transition. Raw stdout: `{"build": "synthetic-jts-p6-fixture-v1", "expected": 1, "fixture": ".../qa-control/fixture.json", "observed": 1, "raw_output": "{\"value\": 1}", "result": "PASS"}`; process exit `0`. Check and fixture hashes remained as above.
6. Re-read PMOS-10 live transitions from In Progress: available `2→In Testing`, `11→To Do`, `21→In Progress`. Executed transition `2`; Jira returned status In Testing.
7. Added PMOS-10 retest comment `10128` with exact check/input hashes, build, raw value, expected/observed `1`, PASS, exit `0`, and the two transitions.
8. Final live issue read confirms PMOS-10 is In Testing; comment list confirms comments `10127` and `10128`.

Verdict: **PASS — native QA failure return to In Progress, fresh fixture retest, and allowed return to In Testing exercised successfully.** PMOS-10 left In Testing for the next authorized gate; no Done transition was attempted. This is a synthetic fixture workflow exercise, not product failure or product acceptance.

## Evidence-link correction and additional run

After transition sequence above, a further live PMOS-10 read confirmed status In Testing. One additional fresh command was run: `python evaluation/package-repairs/p6/qa-control/check.py`; process exit `0`. Exact stdout is preserved in `qa-control/pmos-qa.stdout.txt`: `{"build": "synthetic-jts-p6-fixture-v1", "expected": 1, "fixture": "evaluation/package-repairs/p6/qa-control/fixture.json", "observed": 1, "raw_output": "{\"value\": 1}", "result": "PASS"}`. Check SHA-256 remains `0CACF1FD0F0109C36BF9464BCE4CD53335BCABF37D2629226428443622039F0E`; fixture SHA-256 remains `DBBD9C92F0A9FC8EC5968C1D825D1F3779567052B3286C91ED34F060EBE2F466`.

Corrected PMOS-10 comment `10128`: its earlier `qa-retest.stdout.txt` pointer was from the JTS run, not the PMOS-10 run. The comment now distinguishes the original transition-sequence result from this separate additional PMOS-10 run and links to `qa-control/pmos-qa.stdout.txt`. No Jira requirement, AC, source, check, fixture, or JTS state changed; only a new captured stdout file, this report, and comment 10128 were updated.

