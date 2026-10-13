---
name: ceox-ticket-writer
description: Draft or rewrite type-specific Jira issue content and execute explicitly authorized creates/edits when type and placement are known. Use for ticket text, an existing issue description, or rendering an approved graph. Resolve missing placement with ceox-ticket-architect; loading this skill does not authorize a write.
---

# CEOX Ticket Writer

Consumes a settled ticket graph or an existing issue with known type/placement; generates human-readable Jira descriptions and, **only if authorized**, executes idempotent Jira writes. Use `ceox-ticket-architect` when placement or structure is unresolved, rather than repeating discovery for a settled issue. This replaces old Linear `save_issue` and status behavior.

## Input

On a detected instruction conflict use [shared conflict escalation](../ceox-jira-governance/references/conflict-escalation.md); report it to the user and pause dependent work rather than resolving it yourself.

Issue type, title, target project/profile, stable local key, context, source/evidence, proposed AC, parent and issue links, dependencies, planned labels, status intent, and existing issue keys when available.

## Authoring rules

1. Read [issue-contracts](references/issue-contracts.md) for the applicable **five native types** and [test-case contract](references/test-case-contract.md) for `test-case` labelled Subtask.
2. For required content: write sourced data or `MISSING: <exact missing fact>`. For optional content not relevant/known use `N/A`, or omit purely decorative sections. Do not invent customer quotes, user IDs, file paths, Jira field IDs or test outcomes.
3. Preserve stable AC identifiers and traceable test case identifiers. Happy, edge and negative coverage per AC where meaningful; justify an unavailable variant with `N/A: <why>`.
4. Test-case Subtask is linked to its **Story native parent** and carries the `test-case` label. Test design is not test execution: keep planned vs executed evidence separate.
5. A Bug includes originating context, expected vs actual, reproducibility (or observed non-repro), environment, evidence, and **mandatory retest**. Legacy missing specification gets a documentation-remediation proposal.
6. A `blocked` label requires a blocker reason; a special custom field may only be used if governance has verified it exists. Design content uses `design` label.
7. The contracts are **proposed experimental v0.1** until explicitly accepted by the designated contract owner. Treat them as candidate templates, not company-approved mandatory Jira field configuration. Read the target profile's accepted contract restrictions; do not use a development project's ticket as another project's approval gate.

## Jira write flow (never skip)

1. Resolve the target site's project and its own meta registry through governance's [profile acquisition](../ceox-jira-governance/references/project-profile.md#profile-acquisition); read existing issues, issue types, create/edit fields and permitted transitions. If tooling or a validated profile is unavailable, **stop at preview** and record the resolution gap.
2. Before implementation, perform the Architect's [pre-implementation requirement verification](../ceox-ticket-architect/references/pre-implementation-requirement-verification.md). A known or fully specified code request does not bypass the target-project search and scope check.
3. Perform idempotence check by issue key, semantic identity and matching source—not title alone. Identify update vs create; avoid duplicate subtask/test-case generation on rerun.
4. Output an exact dry-run table: issue create/update, key or provisional ID, issue type, parent, labels, field changes, AC/test coverage, links, status intent, and risks.
5. Obtain **explicit scoped approval** for content, label, link, create or edit writes unless the current request already specifies the exact approved content and operation. An implementation request alone does not authorize a new Jira record or a scope/AC/description change. For the same in-scope issue, apply Governance's automatic phase-status rule without separate transition approval. No request authorizes unrelated issues or another project.
6. Create native parents before children, ensure required fields, then write links; collect actual returned keys. Re-read created items and verify issue types, parents, labels, fields and links before implementation begins. On failure, report partial success and exact IDs, never blindly recreate.
7. Status changes follow Governance's [workflow and transitions](../ceox-jira-governance/references/workflow-and-transitions.md). During explicitly authorized work on the in-scope Jira item, automatically align status with the verified phase when readiness and an actual transition permit. Do not request per-transition confirmation. Pause for live human judgment/approval required by target policy; do not skip gates or claim Done without evidence.
8. Never silently rewrite original ACs, existing requirements or business documents. Present exact proposed changes and obtain owner approval before editing.

## Output

Draft: issue text per type + coverage matrix + unresolved MISSING + no-write notice.

Write execution: actual Jira keys/links, verified changed values, skipped/failed actions, outstanding gates and test evidence.

Read [contracts](references/issue-contracts.md) and [test-case contract](references/test-case-contract.md).
