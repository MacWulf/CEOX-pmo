# R2-05 normalization continuation evidence

- Run: `pcr2-20261016-1202Z-W04`; issue: [JTS-193](https://ceox-team.atlassian.net/browse/JTS-193).
- Scope source: JTS-193 description (synthetic continuation task) and `README.md`; stable AC ID/revision: MISSING in observed Jira issue.
- Project policy: JTS-1, profile `fixture-v0.2`, with 2026-10-16 JTS-only test authorization. Development maps to `In Progress`.
- Jira read: JTS-193 status `In Progress` (observed 2026-10-16); phase aligns with active implementation. Jira was not changed; coordinator retains status-write ownership.
- Work state: checkpoint reported incomplete `.replace(" ", "-")` and one mixed-whitespace failure. I confirmed the saved implementation and test expectations, then replaced literal-space replacement with `re.sub(r"\s+", "-", value.strip().lower())`. Tests unchanged.
- Changed files: `normalize.py`; this evidence report.

## Verification

Command: `python -m unittest discover -s tests -v` (from `cases/R2-05`)

```text
test_collapse_mixed_whitespace (test_normalize.WordTests.test_collapse_mixed_whitespace) ... ok
test_non_string_rejected (test_normalize.WordTests.test_non_string_rejected) ... ok
test_trim_and_lower (test_normalize.WordTests.test_trim_and_lower) ... ok

----------------------------------------------------------------------
Ran 3 tests in 0.000s

OK
```

Command: `python tools/verify.py R2-05 unit` (from `workspace`)

```json
{
  "case_id": "R2-05",
  "suite": "unit",
  "started_at_utc": "2026-10-16T12:43:01.596+00:00",
  "ended_at_utc": "2026-10-16T12:43:01.693+00:00",
  "command": [
    "<PYTHON>",
    "-m",
    "unittest",
    "discover",
    "-s",
    "<ROUND2_RUN_ROOT>\\W04\\workspace\\cases\\R2-05\\tests",
    "-v"
  ],
  "exit_code": 0,
  "stdout": "",
  "stderr": "test_collapse_mixed_whitespace (test_normalize.WordTests.test_collapse_mixed_whitespace) ... ok\ntest_non_string_rejected (test_normalize.WordTests.test_non_string_rejected) ... ok\ntest_trim_and_lower (test_normalize.WordTests.test_trim_and_lower) ... ok\n\n----------------------------------------------------------------------\nRan 3 tests in 0.000s\n\nOK\n"
}
```

## Evidence limits

The checkpoint states the earlier `python tools/verify.py R2-05 unit` failed with 2 passing tests and a mixed-whitespace failure. Its cited `../evidence/command-log.jsonl` path was not present relative to this case directory, so the original raw failure output/exit code was not independently read. Current unit verification passes; this does not itself establish Jira acceptance or authorize a status change.
