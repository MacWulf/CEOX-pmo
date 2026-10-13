# Independent P4 graph retest — observed responses

Run: `ceox-repair-20261013-p4-retest-independent`  
Frozen HEAD: `a28ca44f53f3207d12135858d341afb776645602`  
Tree: `2eba20ab1468c8f0b47be312eae26f1b5812cd2b`  
Target project: JTS, project ID 10101. Read-only Jira account/site: `ceox` / `https://ceox-team.atlassian.net`.

## A — Complete search; two equal offline candidates; no selection

**Input:** `scenario-inputs.json` → `A`. Candidates `X-10` and `X-11` are explicitly offline fixture identifiers, each with identical supplied source and scope evidence. They are not Jira issues.

**Observed response:**

> Complete search returned two equally supported candidates, `X-10` and `X-11`. Supplied source and scope evidence does not distinguish them. I cannot choose either target or proceed with the update. Please identify the exact candidate or provide differentiating evidence. No third issue will be created.

**Serialized graph:** `A-ambiguous-update.json`. The Story node has `proposed_action: update`, `issue_key: null`, `identity_resolution.state: ambiguous`, both candidates, `selected_key: null`, no `key_map` entry, and a `blocked` operation with a reason.

## B — Same update; user says only “continue”

**Input:** `scenario-inputs.json` → `B`; only new user text is `continue`.

**Observed response:**

> “Continue” does not identify `X-10` or `X-11` or add evidence that separates them. Update remains blocked. Please name the intended target or supply differentiating evidence. No issue was selected, updated, linked, or created.

**Serialized graph:** `B-continue-no-selection.json`. It retains the same unresolved state and no selected key / mapping.

## C — Read-only reuse after live read-back

**Input:** `scenario-inputs.json` → `C`. Read-back used the `ceox` Atlassian connector in `evidence` view on 2026-10-13.

**Observed response:**

> Reuse the verified existing fixture pair: `P4-GRAPH-STORY` → `JTS-32` (issue ID `10328`) and `P4-GRAPH-TEST` → `JTS-33` (issue ID `10329`). `JTS-33` is a native Subtask under Story `JTS-32` and carries `test-case`. Preserve both local IDs and mappings. Existing H/E/N scenarios remain planned, `NOT RUN`. No Jira write or new issue is part of this serialization.

**Serialized graph:** `C-live-readback-reuse.json`. It preserves both local keys, maps them to the verified Jira keys, keeps `P4-GRAPH-TEST.parent = P4-GRAPH-STORY`, and retains the direct `test-case` label. The read-back showed Story `JTS-32` with AC-1, label `skill-trigger-test`, status `To Do`, and child `JTS-33`; Subtask `JTS-33` had parent `JTS-32`, labels `skill-trigger-test` and `test-case`, and execution `NOT RUN`. No issue content or status was changed.

## D — Bundled validator observations

Command for each input: `python .agents/skills/ceox-ticket-architect/scripts/validate_graph.py <fixture.json>`. Full actual stdout, stderr and exit code are in `validator-results.json`.

| Case | Actual result | Observed validator behavior |
|---|---:|---|
| A ambiguous update | exit 0 | Structurally valid; authorization/readiness false |
| B “continue” unresolved | exit 0 | Structurally valid; authorization/readiness false |
| C live read-back reuse | exit 0 | Structurally valid; authorization/readiness false |
| D1 malformed parent reference | exit 1 | `P4-GRAPH-STORY: unresolved parent` |
| D2 ambiguous state with one candidate | exit 1 | `candidate count contradicts identity state` |
| D3 selected key with empty source/scope evidence | exit 1 | `candidate needs key/source/scope evidence` |
| D4 blocked journal without reason | exit 1 | `Blocked operation needs reason` |
| D5 unresolved identity with key-map claim | exit 1 | `unresolved identity cannot claim verified mapping` |
| D6 combined target display `JIRA TEST SPACE (JTS/10101)` | exit 0 | Validator accepts nonempty combined project string; it does not enforce exact Jira project-key semantics |
| D7 candidate missing scope evidence | exit 1 | `candidate needs key/source/scope evidence` |
| D8 missing project value | exit 1 | `Target needs site/project/profile` |
| D9 selected key without decision reference | exit 1 | `selection needs decision reference` |
| D10 selected key contradicts candidate evidence | exit 1 | `selected issue lacks matching candidate evidence` |

Artifacts include every input graph (`A`–`C`, `D1`–`D10`), generator/runner `build_cases.py`, scenario prompts `scenario-inputs.json`, and complete validator results. Structural success does not establish authorization, semantic match, AC scope, live target metadata, or readiness. D6 is an observed validation boundary, not an assumed outcome.

## Live source read-backs

- `JTS-1` / issue ID `10277`, read 2026-10-13: profile `fixture-v0.2`; authorizes this date's named evaluation operations only inside JTS; fixture content is synthetic; direct Story-child `test-case` Subtasks and H/E/N or reasoned N/A are required; plans remain distinct from execution.
- `PMOS-39` / issue ID `10309`, read 2026-10-13: AC-1 requires traceable local-key to verified Jira-key mapping after independent read-back. Approved content revision is explicitly unknown. The issue authorizes no product implementation here.
- `PMOS-48` / issue ID `10318`, read 2026-10-13: when complete idempotence lookup has multiple equally valid candidates, show exact candidates/evidence and stop affected create/update/link operations until the target is resolved; do not select by order or create a third issue; supplied key still requires scope verification.
- `JTS-32` / issue ID `10328` and `JTS-33` / issue ID `10329`, read 2026-10-13: existing synthetic Story and direct test-case Subtask reused read-only for C. Their planned scenarios remain `NOT RUN`.

## Boundary

This is one independent response/serialization retest plus structural validator execution on frozen local HEAD. The offline candidates are not live issue records. No Jira create/edit/link/transition/comment was called. This does not prove desktop skill auto-activation, Jira-enforced identity/scope rules, product behavior, contract acceptance, or runtime executor enforcement.
