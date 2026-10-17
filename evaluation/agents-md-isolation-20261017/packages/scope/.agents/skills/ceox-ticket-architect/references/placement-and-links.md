# Placement, native Jira hierarchy and traceability

## Evidence-first intake

1. Before any requested implementation or behavior change, search target project for same goal, feature area, affected Story, Bug, duplicate wording, and current open/completed work. Search semantically and check relevant relationships, not title alone.
2. Cross-check relevant specification / AC / code if available; classify **already shipped**, **specified but incomplete**, **requested change**, **inconsistent spec** or **undocumented legacy behavior**.
3. If an existing approved issue covers the request, reuse it and keep work within its scope. Do not update its ACs or description unless the user confirms the exact proposed changes.
4. If no issue covers a requested change, present an exact type, placement, summary and body/AC proposal. Wait for user confirmation, create it, and verify by read-back before implementation. An implementation request alone is not approval for a draft issue.
5. Reuse an existing Epic only if its verified outcome and scope actually own the candidate Story; a broadly similar title is insufficient. No fitting Epic does **not** automatically justify a new one: propose a new Epic only for a distinct outcome/theme supported by multiple related Stories, or where the target project's actual schema/policy requires an Epic parent. A single Story can remain standalone when permitted. Explain and seek owner approval for new Epic scope. Follow [Story atomicity and Epic boundaries](story-atomicity-and-epic-boundary.md).

## Native Jira parent graph

```text
Verified target Jira project
 └─ Epic
    ├─ Story
    │   └─ Subtask (including test-case labelled Subtasks)
    ├─ Task
    │   └─ Subtask
    └─ Bug
        └─ Subtask
```

A standard-level Bug is a **sibling type** of Story, not a Story's native subtask. Link it to each affected Story with supported issue-link relationships and cite the impacted `AC-n` in the Bug body. If no relevant documented expectation exists for a legacy bug, propose a documentation gap Task and reference observed evidence; never invent a fictitious Story just to provide a parent.

**Logical home vs Jira-native parent:** every Bug must have a defensible owning context and documented expectation. A native Epic parent is required only when the verified target profile/schema requires it; a parentless Bug with valid expectation/affected-issue links may be ready. Missing expectation or owning context stops readiness. A Subtask always requires a valid native parent. Never substitute an invalid Story-as-Bug-parent for traceability.

## Dependencies

Native parentage is **logical closure**: an open required child means its parent cannot truthfully remain completed. This policy can be implemented by agent reconciliation, not by assuming Jira automatically enforces it.

Separate `blocks` edges represent genuine cross-ticket prerequisites only: one deliverable is consumed by another, foundation before dependent work, decision before execution, and actual test defect before acceptance. Avoid cycles and false sequential dependencies. `relates to` is an association, not a blocker; do not assert completion is impossible unless warranted.

No per-development-team clone Tasks. If one implementation crosses boundaries, write a single Task or split by separable deliverables, not organization chart.

## New child beneath a completed parent

Use [lifecycle reconciliation](../../ceox-jira-governance/references/lifecycle-reconciliation.md) to select each ancestor's phase from its type/remaining work. Approved unfinished AC/DoD changes can also invalidate completion without any new child; editorial-only changes do not.

Given an explicitly authorized child creation, re-read parent and ancestors. If they are completed and contain newly opened required work:
1. Detect actual available transition back to an appropriate **working** stage.
2. Reopen parents/ancestors as necessary **without additional stage-gate confirmation**, and log why; this safety correction is an intended policy.
3. If reopening is unavailable or unsafe, **do not claim completion of the invariant**; surface an inconsistent state, affected keys and blocker. Do not skip a gate or make up a Jira transition.
4. An unrelated later change or duplicate must not reopen the wrong parent. Establish relation first.

## Graph preview requirements

The [serialized handoff](graph-handoff.md) expands these fields with revision/operation/key-resolution evidence. Use [owning-context specificity](coupled-change-and-ownership.md) when multiple expectations could own a Bug; equal direct candidates require a decision.

| Field | Meaning |
| --- | --- |
| `local_key` | Stable graph identifier for dry-run |
| `type` | Jira native type |
| `parent` | Existing/proposed native parent |
| `source` | Verifiable input evidence |
| `ac_refs` | Original Story AC IDs impacted |
| `links` | Explicit relates/blocks/duplicates references |
| `labels` | Only validated company/project registry labels |
| `readiness` | Ready / Not ready + missing facts |
| `semantic_stage` | Plan stage, *not* fabricated Jira status |
| `proposed_action` | Reuse, edit or create (not yet executed) |

Create no new work or relationships as a side effect of analysis.
