# Workflow semantics and safe Jira transitions

## Resolve the target workflow

Read the target project's actual issue types, statuses and board mappings. For each proposed issue move, read that issue's allowed transitions for the calling user. A project's status list does not prove an edge exists or is authorized.

Keep semantic phases and installed states separate. Exact transition edges, completion semantics and optional gate branches require the target profile, owner approval where needed, actual permissions and a fresh Jira read. Do not enforce a fixed status sequence from a development example or assume a named validation state. Bug workflow must support the target's required retest path and visibility; report missing capabilities rather than inventing them.

## Generic semantic stages

`not-started`, `specifying`, `developing`, `testing-ready`, `testing`, `review/acceptance`, `deploying`, `done`, plus an orthogonal `blocked` **label + reason**, NOT an assumed status.

The profile maps these semantic stages to the project's **observed** Jira statuses where the project requires a status representation. A null mapping means unavailable, not a synonym to substitute silently. If the target requires a distinct validation phase but mapping or transition is missing, report that gap; do not invent or borrow one.

Determine phase from the work actually underway, not only from product execution. A requested analysis, evaluation review or test-plan review is active work once it begins, even when no product code changes and no product behavior has been exercised. At that start checkpoint, if the issue still maps to the project's not-started phase, use the verified active-phase mapping and the issue's available transition. An unrun product test blocks validation/completion, not active-work tracking. When both a parent issue and a child issue are actively being worked, resolve and align each through its own target-project mapping and allowed transitions; activity on one does not automatically prove the other's phase.

## Permissions and gates

For the experimental candidate's event-based execution steps and verified outcomes, use [portable phase reconciliation](phase-reconciliation.md). This reference remains authoritative for semantic workflow mappings, readiness and transition safety.

- During explicitly authorized substantive work, align the owning issue at start, resume, material phase change and completion with the verified phase. Do not ask for separate approval for each authorized transition.
- Before each move, verify the target project's policy, the issue's actual allowed transitions, and phase exit criteria. Move only to the status that represents the phase actually reached. Never skip or infer a gate from a status label alone.
- Advance through review, release or the configured completion phase when documented objective readiness is satisfied. Pause only when a live human decision, approval, or missing scope answer is required by the target policy or task. A required human gate remains in place; automation does not satisfy it.
- If the transition or mapping is unavailable, report the exact blocker and continue safe independent work. Do not invent a status or transition.
- A `blocked` label and reason is a truthful stop marker, without implying a new workflow status.
- If Jira status lags the activity already underway, tell the user the observed mismatch and intended project-mapped transition before the transition. During already-authorized work, perform the available justified move and read it back without asking for separate status approval; pause only for a real human gate or unresolved scope. Do not silently normalize an unrelated or unexpected tool side effect.
- Reopen completed parents and ancestors when a newly created, authorized open child invalidates their completion. This safety-directed correction is intended to happen without another stage-gate confirmation if genuine and supported; otherwise log a blocking inconsistency.

## QA failure loop

For completion invalidated by new child/changed acceptance, type-aware ancestor landing, deliberate pause and progress trace, apply [lifecycle reconciliation](lifecycle-reconciliation.md). No additional status-confirmation gate; actual human gates remain.

1. Record observed failure against `AC-n` and specific test case (test case result FAIL).
2. Capture a reproducible trace in the issue comment: affected AC ID and test-case/scenario ID, candidate revision/commit, environment/build, repro steps, expected versus actual and evidence. Mark unavailable identifiers/facts `MISSING`; do not omit them or invent values. For a dry-run, show the comment fields explicitly and fill unknowns with `MISSING`; a phrase such as "include reproducible evidence" is not a complete trace. Create/link Bug only if authorized and non-duplicate.
3. Find the correct **actual allowed transition** back to configured development working stage.
4. Move only if supported and in authorized scope; otherwise report inability to represent failed QA truthfully.
5. After correction, require new test execution and Bug retest. Advance automatically only after checks pass and the target policy has no remaining human decision gate.

## Completion readiness

Confirm all relevant ACs passed/approved per policy, test case results are present, blocking/required children completed, failed QA resolved, Bug retest passed, release conditions (if any) satisfied and no unresolved blocker. Move to the target's configured completion state only when these conditions are evidenced and policy does not require live human acceptance. If human acceptance is required, stop at the relevant gate and request it. A tool success message or CI pass alone is not acceptance.
