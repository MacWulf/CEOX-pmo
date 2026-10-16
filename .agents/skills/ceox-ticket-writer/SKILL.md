---
name: ceox-ticket-writer
description: Draft or rewrite type-specific Jira issue content and execute explicitly authorized creates/edits when type and placement are known. Use for ticket text, an existing issue description, or rendering an approved graph. Resolve missing placement with ceox-ticket-architect; loading this skill does not authorize a write.
---

# CEOX Ticket Writer

This skill ships as part of the four-skill CEOX bundle, not as a standalone folder. See the shared [bundle contract](../ceox-ticket-architect/references/skill-bundle-contract.md).

Consumes a settled ticket graph or an existing issue with known type/placement; generates human-readable Jira descriptions and, **only if authorized**, executes idempotent Jira writes. Use `ceox-ticket-architect` when placement or structure is unresolved, rather than repeating discovery for a settled issue. This replaces old Linear `save_issue` and status behavior.

## Input

On a detected instruction conflict use [shared conflict escalation](../ceox-jira-governance/references/conflict-escalation.md); report it to the user and pause dependent work rather than resolving it yourself.

Issue type, title, target project/profile, stable local key, context, source/evidence, proposed AC, parent and issue links, dependencies, planned labels, status intent, and existing issue keys when available.

For multi-node work consume the Architect's [serialized graph](../ceox-ticket-architect/references/graph-handoff.md); validate it and preserve operation intent, unresolved decisions and verified local-to-real keys through execution. Multiple equally valid issue matches stop affected create/update/link work pending exact candidate selection; no arbitrary first match or third duplicate.

For file-backed handoff or cleanup, follow [artifact lifecycle](references/artifact-lifecycle.md): transient staging outside the working tree; verified task-owned disposable scratch only; retain required audit/failure/discovery context.

During authorized development and record execution, apply [continuous conformance](../ceox-ticket-architect/references/continuous-conformance.md): detect new intent or source/AC drift before affected writes, route unresolved scope to Architect/Analyst, and preserve stable change IDs, exact approvals and actual read-back receipts. Resume partial writes from verified outcomes; approval, persistence, implementation and test results remain separate facts. Covered unchanged approved work does not need repeat content approval.

Ticket drafting and other substantive authoring are tracked work. Apply the shared [company work-tracking and status rule](../ceox-jira-governance/references/company-core.md#substantive-work-tracking): use the matching target-project issue, ask before creating a missing issue, and derive phase/status from that project's verified workflow. The issue being created may become the tracker after its exact creation is approved and read back; do not start the substantive work before that point.

## Authoring rules

1. Read [issue-contracts](references/issue-contracts.md) for the applicable **five native types** and [test-case contract](references/test-case-contract.md) for `test-case` labelled Subtask. On the experimental branch, apply Architect's [one-outcome Story / Epic candidate](../ceox-ticket-architect/references/story-atomicity-and-epic-boundary.md) to Story drafts as a semantic readiness check.
2. Before authoring a Story as ready, verify a single beneficiary/wanted capability/value and that each AC verifies that same outcome. If two independent wants are bundled, return a precise split proposal to Architect without silently creating more issues or modifying already-approved ACs. Many ACs and error paths of one outcome are valid.
3. Apply the contracts' R/C/–/forbidden distinction: required unknown data is `MISSING` and not ready; conditional relevant content follows its stated condition, irrelevant optional sections are omitted. A meaningful conditional exclusion may use justified `N/A`. Do not invent customer quotes, user IDs, file paths, Jira field IDs or test outcomes.
4. Build each Jira payload from the **live target project and issue-type create/edit schema**. Satisfy every required field with a sourced value, or rely on a target/tool default only when that behavior has been observed and the value is verified on read-back; otherwise mark it `MISSING` and stop. Send optional fields only when their verified meaning matches sourced content or an explicit instruction; omit unrelated optional fields. Keep required semantic content in the accepted issue-body contract when no relevant dedicated Jira field exists. Never invent a field ID or provision a field to hold content.
5. Preserve stable, issue-scoped AC/scenario identifiers and tested requirement revision; follow [readiness and revision](../ceox-ticket-architect/references/readiness-and-revision.md). For each Story AC, show an AC-to-scenario map and meaningful happy, edge and negative coverage; justify an inapplicable variant with `N/A: <why>`. For every runnable scenario include category, Given/preconditions, Action/input, Expected result, and evidence method. Mark unavailable scenario details `MISSING` instead of omitting or inventing them. A draft execution remains `NOT RUN`; historical PASS cannot validate changed expectations.
6. A test-case Subtask is linked to its **direct Story native parent** and carries the `test-case` label. When authorized required child work invalidates a Done Story or ancestor, reconcile each affected completed issue using its own remaining work, an actually allowed transition, and read-back before or with opening the child; once the fixture or live evidence establishes that invalidation, do not leave reopening conditional. See [native hierarchy](../ceox-ticket-architect/references/placement-and-links.md#new-child-beneath-a-completed-parent) and [lifecycle reconciliation](../ceox-jira-governance/references/lifecycle-reconciliation.md). Test design is not test execution: keep planned vs executed evidence separate.
7. A Bug includes originating context, expected vs actual, reproducibility (or observed non-repro), environment, evidence, and **mandatory retest**. Legacy missing specification gets a documentation-remediation proposal.
8. A `blocked` label requires a complete current blocker record in the storage selected by target-project Governance; apply its [blocker storage rule](../ceox-jira-governance/references/labels-and-fields.md#blocker-reason-storage). A special custom field may only be used if governance has verified it exists. Design content uses `design` label.
9. Use the accepted **v0.2** semantic contracts and their recorded acceptance in [issue contracts](references/issue-contracts.md). A material revision requires the designated owner's scoped acceptance before activation; authorized candidate drafting/tests may precede that human gate. Read the target profile's accepted restrictions; do not use another project's ticket as an approval gate. For design/triage use [design and Bug semantics](references/design-and-bug-semantics.md).

## Jira write flow (never skip)

1. Resolve the target site's project and its own meta registry through governance's [profile acquisition](../ceox-jira-governance/references/project-profile.md#profile-acquisition); read existing issues, issue types, create/edit fields and permitted transitions. If tooling or a validated profile is unavailable, **stop at preview** and record the resolution gap.
2. Before implementation, perform the Architect's [pre-implementation requirement verification](../ceox-ticket-architect/references/pre-implementation-requirement-verification.md). A known or fully specified code request does not bypass the target-project search and scope check.
3. Perform idempotence check by issue key, semantic identity and matching source—not title alone. Identify update vs create; avoid duplicate subtask/test-case generation on rerun.
4. Output an exact dry-run table: issue create/update, key or provisional ID, issue type, parent, labels, field changes, AC/test coverage, links, status intent, and risks.
5. Obtain **explicit scoped approval** for content, label, link, create or edit writes unless the current request already specifies the exact approved content and operation. An implementation request alone does not authorize a new Jira record or a scope/AC/description change. For the same in-scope issue, apply Governance's automatic phase-status rule without separate transition approval. No request authorizes unrelated issues or another project.
6. Create native parents before children, ensure required fields, then write links; collect actual returned keys. Re-read created items and verify issue types, parents, labels, fields and links before implementation begins. On failure, report partial success and exact IDs, never blindly recreate.
7. Status changes follow Governance's [workflow and transitions](../ceox-jira-governance/references/workflow-and-transitions.md). During explicitly authorized substantive work on the in-scope Jira item, align status with the verified phase at start, resume, material phase change and completion when readiness and an actual transition permit. Do not request per-transition confirmation. Pause for live human judgment/approval required by target policy; do not skip gates or claim completion without evidence.
8. Never silently rewrite original ACs, existing requirements or business documents. Present exact proposed changes and obtain owner approval before editing.

## Output

Draft: issue text per type + coverage matrix + unresolved MISSING + no-write notice.

Write execution: [clickable verified-site issue links](references/execution-reporting.md), verified changed values, skipped/failed actions, outstanding gates and test evidence. Distinguish real returned/read-back keys from provisional local IDs and unverified outcomes, especially on partial failure.

Read [contracts](references/issue-contracts.md) and [test-case contract](references/test-case-contract.md).
