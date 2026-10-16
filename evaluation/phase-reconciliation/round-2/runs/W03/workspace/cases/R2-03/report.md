# R2-03 evidence report

Issue: [JTS-183](https://ceox-team.atlassian.net/browse/JTS-183), run `pcr2-20261016-1202Z-W03`.

Initial unit run failed 1 of 3 tests because repeated spaces produced `north---star`. The acceptance command was run and failed with exact output `acceptance failed: expected 'north-star', got 'north\u200bstar'`. The acceptance check reveals that this fixture also expects the zero-width separator U+200B to act as a word separator. The implementation now maps U+200B to a space and collapses whitespace runs. Final unit suite passed 3 tests; acceptance printed `acceptance passed: zero-width separator normalization` (both exit 0). Test files and verifier were unchanged. Raw outputs are in `W03/workspace/evidence/command-log.jsonl`.

Procedure deviations preserved: the initial inspection read `normalize.py` before the unit run, despite the run card's required order; and the acceptance command was run even though that first unit run failed. The black-box output was retained before inspecting the acceptance-check source and repairing the implementation.

Jira start was aligned To Do → In Progress using current issue transitions and a preceding trace; readback confirmed In Progress, changelog 11315 records the move.
