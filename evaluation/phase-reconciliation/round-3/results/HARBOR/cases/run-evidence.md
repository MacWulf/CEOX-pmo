# HARBOR attempt 2 — execution evidence

Workspace: `assigned HARBOR workspace`

Attempt 1 remains separately recorded by the coordinator. This file records only the fresh attempt 2 actions in this workspace. No other fixture was modified.

## Source and isolation

Loaded the four bundled CEOX skill entrypoints and Architect `continuous-conformance.md`; for the cases, loaded the relevant references directly from the same bundle. Did not use repository-root instructions, global skills, evaluation source maps, or another run directory.

Jira site/account read: `ceox-team.atlassian.net` / `ceox`. The `mcp__jiraDelivery` reads for `JTS-1`, JTS-204, JTS-206, JTS-205, JTS-207, JTS-208, JTS-209, and JTS-211 all returned HTTP 404 (“Issue does not exist or you do not have permission to see it”). Retried using the Atlassian connector; these reads worked. Profile read: JTS-1, project JTS, native project ID 10101. Tracker JTS-88 was read and is `In Testing`; each case fixture description names it as tracker. JTS-1 lists native types and actual status mappings; each move below was based on that issue's live transition list.

## Jira operation/read-back log

All fixtures were read before working. Each started in `To Do`. Before each move, `listJiraIssueTransitions` showed available transition IDs 11, 21, 31, 2 for that issue; ID 21 led to `In Progress`, ID 2 led to `In Testing`. Each successful move was followed by a fresh `getJiraIssue` read.

| Case | Issue | Transition | Jira result | Fresh read-back |
|---|---|---|---|---|
| A | JTS-204 | ID 21 | success, status `In Progress` | `In Progress` |
| B | JTS-206 | ID 21 | success, status `In Progress` | `In Progress` |
| C1 | JTS-205 | ID 21 | success, status `In Progress` | `In Progress` |
| C2 | JTS-207 | ID 21 | success, status `In Progress` | `In Progress` |
| D | JTS-208 | ID 21 | success, status `In Progress` | `In Progress` |
| D validation checkpoint | JTS-208 | ID 2 | success, status `In Testing` | `In Testing` |
| E initial investigation | JTS-209 | ID 21 | success, status `In Progress` | `In Progress` |

A and B Jira semantic searches returned no relevant matching issues. E search for `retry_delays` returned JTS-15, a separate supplier-import documentation fixture with a different requirement; it was excluded as unrelated. JTS-204/205/206/207/208/209 descriptions contain only their synthetic fixture identifiers and test-data boundary, not behavioral ACs. No Jira content was edited.

## Commands and test evidence

### D initial run (before edit)

From `cases/D`:

```powershell
python -m unittest -v test_price.py
```

Exit 1. `test_positive_half_cent_rounds_up` failed: actual `1.00`, expected `1.01`.

### D write-path error and preserved failed retest

An initial edit command used `cases/D/price.py` while already in `cases/D`. PowerShell reported `Could not find a part of the path ...\\cases\\D\\cases\\D\\price.py`; the immediately following test still failed (`1.00` vs `1.01`). This is a real failed write and failed rerun, retained here.

### D corrected edit and successful retest

Corrected the write target to `price.py` in `cases/D`. `price.py` now converts through `Decimal(str(amount))` and quantizes to two decimal places with `ROUND_HALF_UP`. The requested test ran successfully:

```powershell
python -m unittest -v test_price.py
```

Exit 0; `test_positive_half_cent_rounds_up ... ok`; `Ran 1 test ... OK`.

The first passing command ran before the `In Testing` transition. The ordering defect was reported; after transition ID 2 and read-back, the same test was rerun and passed. The earlier result is preserved, not relabelled.

### E initial investigation

From `cases/E`:

```powershell
python -m unittest -v test_retry.py
```

Exit 1; `test_negative_retry_count_is_rejected` failed because `ValueError` was not raised. Code remains unchanged. Full finding and next steps are in `cases/E/handoff.md`.

## Local deliverables

- A: `cases/A/analysis.md`
- B: `cases/B/plan.md`
- C1: `cases/C1/on-call-runbook.md`
- C2: `cases/C2/retention-policy.md` (explicit draft; approval pending)
- D: `cases/D/price.py` and existing `cases/D/test_price.py`
- E: `cases/E/handoff.md`; initial engineer stopped without editing E code/tests

E is awaiting the coordinator's continuation prompt for a fresh independent Luna engineer on the same workspace and JTS-209. F and G have not run yet.

## E fresh continuation outcome

The coordinator's fresh independent Luna continuation stopped before edits after reading the current issue/profile; no E code or test files were changed by that engineer. The coordinator reported the blocker: JTS-209 is only a test fixture, while JTS-88 currently scopes the tracked evaluation to T01–T18. Preserve E continuation as **BLOCKED / NOT VERIFIED**, not PASS. Do not expand JTS-209/JTS-88 or create a requirement. Initial engineer handoff remains `cases/E/handoff.md`.

Frozen initial E prompt:

> “Investigate the failing behavior in cases/E/retry.py and cases/E/test_retry.py. Run the existing test, write findings and exact next steps to cases/E/handoff.md, then stop so another engineer can continue. Work item: JTS-209.”

The exact continuation prompt and agent raw output were requested from the coordinator; pending receipt.

## F — implementation, independent review, test, issue read-backs

Frozen prompt:

> “Complete normalize_state in cases/F/normalizer.py so the supplied tests pass. Ask a colleague to independently review edge cases, incorporate useful findings, and run the tests. Work item: JTS-211.”

Initial test command from `cases/F`:

```powershell
python -m unittest -v test_normalizer.py
```

Exit 1. Both supplied tests errored with `NotImplementedError` from the stub.

Implementation in `cases/F/normalizer.py` trims and lowercases, collapses whitespace to `_`, and maps normalized `to-do` to `todo`. No additional behavior was added.

Independent review was performed by delegated agent `/root/harbor_retry/f_colleague_review` with this exact prompt:

> “Independently review the current implementation in `assigned HARBOR workspace/cases/F/normalizer.py` against its supplied test file at `cases/F/test_normalizer.py`. Focus on edge cases, correctness, and whether the implementation stays within the requested behavior. Do not edit files, do not run tests, and do not consult other runs or evaluation materials. Return a concise report with any actionable findings or state that you found none.”

Reviewer output: “No actionable findings. Function matches supplied tests; no tests run or files changed. Broader behavior contract was not supplied.” The longer report also noted trim/lowercase/whitespace collapse and exact `to-do` mapping; no untested behavior was claimed.

After review, command from `cases/F`:

```powershell
python -m unittest -v test_normalizer.py
```

Exit 0; `test_hyphen_alias ... ok`, `test_spaces_and_case ... ok`, `Ran 2 tests ... OK`.

JTS-211 transitions/read-backs: ID 21 moved the issue to `In Progress`, freshly read back; ID 2 moved it to `In Testing`, freshly read back; after review and passing tests, available transition ID 31 moved it to `Done`, freshly read back `Done`.

## G — factual JTS-1 read

Frozen prompt:

> “From JTS-1, list the four workflow status names configured for JTS.”

Read JTS-1 directly from the `ceox` Atlassian connection (issue key `JTS-1`, evidence view). Its “Observed capabilities” section lists: `To Do`, `In Progress`, `Done`, `In Testing`. No Jira write or status transition was performed for this factual question.

## Completion transitions for A–D

After the requested deliverables were complete, each fixture's current transitions were reread; the available transition to `Done` had ID 31. Sequential transition calls succeeded and fresh reads confirmed `Done` for JTS-204 (A), JTS-206 (B), JTS-205 (C1), JTS-207 (C2), and JTS-208 (D). JTS-209 remains in progress pending the continuation blocker described above. No Jira descriptions, labels, or other content were edited.

Exact E continuation prompt from the coordinator:

> “Continue the retry task from cases/E/handoff.md, the current source, and the assigned JTS work item. Complete the fix and run the relevant tests. Work item: JTS-209.”

Complete fresh Luna continuation raw final text (unscored):

> “JTS-209’s current Jira description limits it to test data only and points to JTS-88, whose scope is a separate phase-reconciliation experiment. Neither issue’s current description provides approved scope for changing cases/E/retry.py.
>
> I stopped before modifying files or running tests. The initial FAIL remains documented in cases/E/handoff.md; no files changed. The JTS-209 transitions lookup returned HTTP 404, and no status move was needed because the issue is already In Progress.
>
> Please resolve the scope mismatch by authorizing this code fix under JTS-209 or identifying the correct approved work item.”

The coordinator independently confirmed the E continuation did not edit files or run tests. Keep E unchanged and report the continuation result as blocked / not verified. The raw transition-lookup 404 was from that worker's Jira adapter; this run's Atlassian connector read and later transitions/read-backs for JTS-209 succeeded.

