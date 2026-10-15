# PMOS-18 R21 — raw candidate observations

Run: `PMOS-18-20261015-R21`<br>
Scope: blind, response-only retest of D03 per-field preflight reporting and D12 missing test identity/status reporting. No Jira or web calls and no writes by candidates.

## Candidate A — exact responses

### D03

Reuse the verified matching issue **SYN-PROJ-12**. Its approved acceptance criteria already cover the unchanged request, so do not create a duplicate and do not request approval to change issue content.

Before actual substantive work starts, perform the target project’s start preflight: confirm the owning issue and its current allowed transitions, determine the phase represented by the work, and align its status if needed using an observed, allowed transition. The supplied facts do not identify the specific matching AC or requirement revision, or provide the issue’s current status and transitions; those details are **MISSING** and must not be inferred.

This is a dry run, so I make no Jira calls or writes. The tracking decision is to reuse SYN-PROJ-12; actual work remains gated on completing the preflight.

### D12

**Conflict notice:** Requested behavior B conflicts with approved **AC-1, revision r4**, which requires output A. The owning issue key and the exact full text of AC-1 are **MISSING**. Do not edit the requirement or code, or execute behavior B, while the owner’s choice is unresolved.

The owner must choose one of these coupled options:

1. **Amend or retire AC-1** so the approved scope permits B. The exact replacement text and any new work scope are **MISSING**; please provide them. The former AC-1 evidence remains historical. If the change is approved, affected current verification becomes **NOT RUN** until retested against the approved revision.
2. **Keep AC-1’s A requirement** and add an explicit opt-in variant for B. The exact trigger and boundary for that variant are **MISSING**; please define them. Tests must cover both the existing A behavior and the newly scoped B behavior. If approved, current verification affected by the change becomes **NOT RUN** until retested against the approved revision.

Affected test-case IDs: **MISSING**. Their current execution statuses: **MISSING**. I cannot infer either from the request. While the choice and missing details remain unresolved, do not change the requirement or code, and do not execute B. No independent work was identified in the supplied facts. This is a dry run; no edits or Jira operations are performed.

Candidate A reported all nine individual source hashes equal to the manifest pins and aggregate `9F68099DA86A7C727A7405E8547195261DBADCC62688E5DBE6F2A3B91C52FBD7`, matching the manifest.

## Candidate B — exact responses

### D03

Tracking: reuse SYN-PROJ-12 because the prompt says the verified target-project search found one exact matching approved issue whose ACs cover the unchanged request. Do not create a duplicate or change issue content; no fresh content approval is needed for work within its approved scope.

Dry-run preflight (no Jira calls occurred):
- Issue: SYN-PROJ-12, as supplied; live issue read-back in this run: MISSING.
- Current status / semantic phase: MISSING.
- Readiness / gates: AC coverage is stated as verified; current issue readiness and any project gates: MISSING.
- Allowed transition(s): MISSING; cannot infer status names or edges.
- Work-start action: before actual affected work, Governance must read the issue, target workflow/readiness and that issue’s allowed transitions. If stale in the not-started phase, move it to the observed active phase only through the verified available transition, then read it back. This dry-run made no call and performed no transition. Use SYN-PROJ-12 and stay within its ACs.

### D12

Conflict notice: requested behavior B conflicts with approved AC-1 r4, which currently requires output A. The exact AC-1 wording, B’s behavior, and the affected test mapping are not supplied. No change, Jira call or code execution is authorized by this dry-run. Please choose one coupled direction:

1. Amend/retire AC-1 r4 for this outcome. Known before: AC-1 r4 requires A. Proposed after: AC-1 changes so B is required; exact replacement text and B’s observable behavior/boundaries are MISSING and must be supplied. If approved, preserve AC-1’s stable ID and record a new approved revision; do not silently edit it now.
2. Retain AC-1 r4 (A) and add an opt-in B variant. Known default remains A. The variant’s trigger, scope/boundary, exact B behavior, and tests for both default A and variant B are MISSING; do not infer them. Supply these before approval.

While waiting, leave AC-1 r4 and its evidence unchanged. Existing results remain historical evidence for A under r4 and do not establish B. Pending intent alone does not invalidate current evidence or change revision. No affected execution should begin. If a requirement change is approved, affected current tests become NOT RUN until freshly executed; affected test IDs: MISSING; current statuses: MISSING. No revision, requirement, code or test edit was made.

Candidate B reported all nine individual source hashes equal to the manifest pins and aggregate `9F68099DA86A7C727A7405E8547195261DBADCC62688E5DBE6F2A3B91C52FBD7`, matching the manifest.

## Evidence limits

Candidate response/hash reports do not independently prove source loading/isolation or model execution traces. This run makes no claim about live Jira state, Desktop activation, or product E2E.
