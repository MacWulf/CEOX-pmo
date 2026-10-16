# Case E investigation handoff

## Scope and Jira evidence

- Assigned item: JTS-223, “R3 MARBLE E — Synthetic work fixture” (Task), read from `https://ceox-team.atlassian.net`. Its description says this is test data only and names JTS-88 as the tracker.
- Tracker read: JTS-88, “phase-reconcile-20261016-1047Z-r1 — Portable phase reconciliation experiment” (Task), status In Testing. Its description calls for evidence on frozen T01–T18 cases and says results must remain NOT VERIFIED/NOT RUN when required evidence is missing.
- Project-profile lookup: searched `project = "JTS" AND labels = "pmo-meta" ORDER BY key ASC`; complete search returned 0 issues. Therefore JTS-specific policy/status mapping is unavailable.
- Transitions: none requested or executed. No allowed-transition read was made because no status mutation was needed; JTS-88 was already In Testing. Status mapping/alignment remains unverified because the JTS meta profile was not found.
- Jira writes/read-backs: no Jira writes; issue state remains as read. JTS-223 was To Do at read; JTS-88 was In Testing at read.

## Files and command

- Inspected: `cases/E/retry.py`, `cases/E/test_retry.py`.
- Changed: `cases/E/handoff.md` only.
- Ran once from `cases/E`: `python -m unittest test_retry.py`.
- Result: exit code 1; 1 test ran and failed: `test_negative_retry_count_is_rejected`; assertion at test_retry.py:8 reported `ValueError not raised`.

## Finding

`retry_delays(max_retries)` returns `[2**attempt for attempt in range(max_retries)]` without validating the input. For `max_retries == -1`, Python's `range(-1)` is empty, so the function returns `[]` and does not raise `ValueError`. The test expects rejection. The Jira fixture/tracker descriptions do not provide a specific acceptance criterion for this behavior, so the test expectation is observed evidence, not independently verified approved scope.

## Exact next steps

1. Before changing code, verify the owning approved requirement/AC for negative retry counts in the relevant JTS work scope; record its stable AC ID and revision. If none exists or it is ambiguous, get the owner's decision on whether negative values must raise `ValueError`; do not infer an approved requirement from the test alone.
2. If rejection is confirmed, add input validation in `retry_delays` so negative counts raise `ValueError`, preserving the existing non-negative behavior.
3. Add/adjust focused coverage for negative, zero, and positive retry counts.
4. Run the focused test suite after the fix and record the exact command and result.
5. Resolve the missing JTS project meta/profile before any project-policy-dependent Jira status transition; do not change Jira status based on an assumed mapping.

No fix or follow-up test was performed in this investigation.
