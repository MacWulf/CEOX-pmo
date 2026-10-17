# Pre-implementation requirement verification

Use this gate for every requested development or product-behavior change, including a concrete bug fix or fully specified implementation. Read-only factual questions, translations, summaries, and reviews without a requested change do not trigger ticket creation or implementation planning.

## Verify approved scope

1. Resolve the exact target Jira project and read its own PMO profile/meta issue through Governance. Search Jira semantically for the request, affected behavior, related issues, and existing ACs. Cross-check relevant repository specifications and current behavior. A supplied issue key narrows the search; it does not replace checking the issue's scope and relevant links.
2. If a matching approved issue fully covers the requested work, identify its key and applicable AC/DoD. Reuse it; do not create a duplicate or silently expand its scope. The requested implementation may proceed within that approved scope. Align its Jira status with the verified work phase through Governance, using an actual allowed transition.
3. If no approved issue covers the requested change, prepare an exact Jira proposal: target project, issue type, summary, placement/links, source, scope, and candidate AC/DoD. Ask the user to approve that proposal. An implementation request or a request to “fix” a behavior does not approve details the user has not seen. After approval, create the issue, read it back, and verify its scope before implementation.
4. If an existing issue is relevant but needs a scope, AC, or description change, show the exact proposed changes and why they are needed. Wait for user confirmation before editing. After approval, edit and read back the issue; begin implementation only once the approved scope is recorded.
5. If the request conflicts with documented behavior, the implementation matches its documented expectation, or the expected behavior is missing or ambiguous, explain the evidence and ask for the needed human decision. Do not label a change a bug, invent an AC, edit the requirement, or start implementation until the user resolves the scope.

## Stop conditions

For evidence-backed new work contradicting an existing live AC, use the [coupled old/new change proposal](coupled-change-and-ownership.md); a user must choose retirement or an explicit retained variant. Do not implement one half while the conflicting requirement remains unapproved.

- Target project is unknown: stop before implementation and request the target decision; only read-only discovery to identify the target and existing work may continue. If the target is known but no tracker permitted by the [company work-tracking rule](../../ceox-jira-governance/references/company-core.md#substantive-work-tracking) can be verified, pause substantive work. If that permitted tracker is verified but its target profile/meta is unavailable or incomplete, stop before implementation; only source-grounded offline drafts within the tracked scope or authorized read-only inspection may continue, with the profile gap recorded. If Jira search/read access is unavailable, do not infer that no issue exists: request the access decision needed to complete discovery. In all cases, profile-dependent Jira writes remain blocked until the target profile and required capabilities are verified.
- No issue exists and the user has not approved the exact proposal: no issue write and no implementation.
- Existing issue must change and the user has not approved the exact edit: no issue write and no implementation.
- A matching approved issue exists and no content change is needed: do not ask for ticket-content approval again; proceed only within its accepted scope.

This gate does not create Jira work for discussion-only requests. It does not authorize changes outside the resolved project or scope, skip target quality gates, or treat a status transition as a substitute for user approval of requirement content.
