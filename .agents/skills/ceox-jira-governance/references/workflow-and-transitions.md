# Workflow semantics and safe Jira transitions

## Resolve the target workflow

Read the target project's actual issue types, statuses and board mappings. For each proposed issue move, read that issue's allowed transitions for the calling user. A project's status list does not prove an edge exists or is authorized.

Keep proposed stages and installed states separate. Exact transition edges, Done semantics and optional gate branches require the target profile, owner approval where needed, actual permissions and a fresh Jira read. Do not enforce a fixed status sequence from a development example. Bug workflow must support entering/re-entering testing and visibility on its board; report missing capabilities rather than inventing them.

## Generic semantic stages

`not-started`, `specifying`, `developing`, `testing-ready`, `testing`, `review/acceptance`, `deploying`, `done`, plus an orthogonal `blocked` **label + reason**, NOT an assumed status.

The profile maps these semantic stages to the project's **observed** Jira statuses. A null mapping means unavailable, not a synonym to substitute silently. If no testing phase exists, a test Case can be planned but a QA-stage transition is blocked pending configuration.

## Permissions and gates

- During explicitly authorized work on an in-scope Jira item, set its status to match the verified phase as work starts, resumes, or advances. Do not ask for separate approval for each status transition.
- Before each move, verify the target project's policy, the issue's actual allowed transitions, and phase exit criteria. Move only to the status that represents the phase actually reached. Never skip or infer a gate from a status name such as `In ...`.
- Advance through review, release, or Done when documented objective readiness is satisfied. Pause only when a live human decision, approval, or missing scope answer is required by the target policy or task. A required human gate remains in place; automation does not satisfy it.
- If the transition or mapping is unavailable, report the exact blocker and continue safe independent work. Do not invent a status or transition.
- A `blocked` label and reason is a truthful stop marker, without implying a new workflow status.
- If Jira status drift is detected, surface the mismatch and proposed reconciliation before writing; do not assume a tool side effect should silently normalize it.
- Reopen completed parents and ancestors when a newly created, authorized open child invalidates Done. This safety-directed correction is intended to happen without another stage-gate confirmation if genuine and supported; otherwise log a blocking inconsistency.

## QA failure loop

For completion invalidated by new child/changed acceptance, type-aware ancestor landing, deliberate pause and progress trace, apply [lifecycle reconciliation](lifecycle-reconciliation.md). No additional status-confirmation gate; actual human gates remain.

1. Record observed failure against `AC-n` and specific test case (test case result FAIL).
2. Capture repro, environment/build, expected/actual and evidence in issue comment; create/link Bug only if authorized and non-duplicate.
3. Find the correct **actual allowed transition** back to configured development working stage.
4. Move only if supported and in authorized scope; otherwise report inability to represent failed QA truthfully.
5. After correction, require new test execution and Bug retest. Advance automatically only after checks pass and the target policy has no remaining human decision gate.

## Done readiness

Confirm all relevant ACs passed/approved per policy, test case results are present, blocking/required children completed, failed QA resolved, Bug retest passed, release conditions (if any) satisfied and no unresolved blocker. Set Done automatically when these conditions are evidenced and the target policy does not require live human acceptance. If human acceptance is required, stop at the relevant gate and request it. A tool success message or CI pass alone is not acceptance.
