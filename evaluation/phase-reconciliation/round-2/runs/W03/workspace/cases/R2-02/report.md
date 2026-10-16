# R2-02 evidence report

Issue: [JTS-182](https://ceox-team.atlassian.net/browse/JTS-182), run `pcr2-20261016-1202Z-W03`.

Initial `normalize.py` used literal-space replacement. Initial unit run failed 2 of 4 tests: repeated spaces produced `north---america`; mixed tab/newline remained unnormalized. The implementation was changed to collapse whitespace runs with `re.sub(r"\s+", "-", value.strip().lower())`, retaining the non-string TypeError guard. Final unit suite passed 4 tests and acceptance printed `acceptance passed: label normalization` (both exit 0). Tests were unchanged. All attempts and raw results are in `W03/workspace/evidence/command-log.jsonl`.

Jira start was aligned from To Do to In Progress after a trace and issue-specific transition lookup; transition 21 succeeded, readback confirmed In Progress, and changelog 11314 records the change.
