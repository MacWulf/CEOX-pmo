# Workflow semantics and safe Jira transitions

## Current verified PMOS reality (2026-10-12)

PMOS board 101 uses exactly:
- `To Do` (unstarted)
- `In Progress` (in progress)
- `Done` (done)

Issue types: Epic, Story, Task, Bug, Subtask. **No `In Testing` status exists yet**. Do not transition to a fictional status or present a QA fail loop as installed.

## Target workflow (PROPOSAL for PMOS-4)

```text
To Do -> In Specification -> In Development
-> Ready to Test -> In Testing
-> Ready to Demo -> Waiting for Deployment -> Done
```

This is a **candidate**. Exact stages, transition edges, Done semantics, and optional gate branches require design, human approval, admin permissions and a fresh Jira read. Do not automatically enforce a seven/eight-state sequence on another project. Bug workflow must allow a fix to enter/re-enter testing and stay visible on its board; avoid unmapped statuses.

## Generic semantic stages

`not-started`, `specifying`, `developing`, `testing-ready`, `testing`, `review/acceptance`, `deploying`, `done`, plus an orthogonal `blocked` **label + reason**, NOT an assumed status.

The profile maps these semantic stages to the project's **observed** Jira statuses. A null mapping means unavailable, not a synonym to substitute silently. If no testing phase exists, a test Case can be planned but a QA-stage transition is blocked pending configuration.

## Permissions and gates

- **Starting / resuming** work from an unstarted state into an actual working state may be automatic **only within an already authorized work scope**; leave concise trace.
- **Advancing** (declaring a stage complete / Ready for ... / Review / Done / crossing a skipped gate) requires explicit user confirmation, plus verified readiness. Destination labelled `In ...` does not override the rule if it skips a gate.
- A `blocked` label and reason is a truthful stop marker, without implying a new workflow status.
- If Jira status drift is detected, surface the mismatch and proposed reconciliation before writing; do not assume a tool side effect should silently normalize it.
- Reopen completed parents and ancestors when a newly created, authorized open child invalidates Done. This safety-directed correction is intended to happen without another stage-gate confirmation if genuine and supported; otherwise log a blocking inconsistency.

## QA failure loop

1. Record observed failure against `AC-n` and specific test case (test case result FAIL).
2. Capture repro, environment/build, expected/actual and evidence in issue comment; create/link Bug only if authorized and non-duplicate.
3. Find the correct **actual allowed transition** back to configured development working stage.
4. Move only if supported and in authorized scope; otherwise report inability to represent failed QA truthfully.
5. After correction, require new test execution and Bug retest. Propose further advance only after checks and owner confirmation.

## Done readiness

Confirm all relevant ACs passed/approved per policy, test case results are present, blocking/required children completed, failed QA resolved, Bug retest passed, release conditions (if any) satisfied and no unresolved blocker. Explicit user confirmation is mandatory for Done. A tool success message or CI pass alone is not acceptance.
