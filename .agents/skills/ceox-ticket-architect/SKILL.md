---
name: ceox-ticket-architect
description: Verify Jira requirements before and during development; detect informal new expectations, CRs and implementation drift, preserve decisions and resume scoped work. Plan and deduplicate issue placement, hierarchy and Story test coverage. Apply shared issue tracking and phase alignment to substantive work; factual/status questions and passive factual reviews without requested evaluation remain exempt.
---

# CEOX Ticket Architect

This skill ships as part of the four-skill CEOX bundle, not as a standalone folder. See the [bundle contract](references/skill-bundle-contract.md).

Adapt the original Teleprompter `ticket-architect` **intent → evidence → placement → hierarchy → readiness** pipeline. Replace all Linear-specific constructs with live Jira metadata and CEOX project policy.

## Steps

Before any substantive work, including research, analysis, requested evaluation/review, testing, drafting, delegation or implementation, apply the shared [company work-tracking and status rule](../ceox-jira-governance/references/company-core.md#substantive-work-tracking). A matching issue must exist and be read back before affected work; if none exists, ask whether to create it and wait for approval. **Before beginning the requested activity**, load Governance and resolve the target project's policy, this issue's phase, allowed transitions and readiness. Determine semantic phase from the activity actually underway: once requested analysis, review, evaluation or testing begins, it is active work, even if no product code changed or product test ran. Keep that phase separate from Jira status; missing live status does not make the semantic phase unknown. If substantive work is starting while the issue remains in the target project's not-started phase, use its observed active-phase mapping and available transition, then read back before continuing. An unrun product test blocks validation/completion, not the active-work phase. Pure factual/status answers, translations, summaries and passive read-only reviews without requested evaluation, analysis, testing, drafting or recommendation remain exempt.

On a detected instruction conflict use [shared conflict escalation](../ceox-jira-governance/references/conflict-escalation.md); report it to the user and pause dependent work rather than resolving it yourself.

Lead for every requested development/behavior change to verify existing requirements and approved scope before implementation, and for Jira structure or coverage decisions. Read [pre-implementation requirement verification](references/pre-implementation-requirement-verification.md) on every development request. If type, placement and scope are settled and only ticket text is needed, hand off ticket authoring to `ceox-ticket-writer` after the requirement check. Use `ceox-jira-governance` for relevant target policy/metadata; its support does not itself authorize a write.

During active development, apply [continuous conformance](references/continuous-conformance.md) at start/resume, new intent/decision, material diff/test change and before completion. Recognize informal wishes or questions expressing change intent without an explicit skill call; distinguish covered scope, extension/CR, new requirement, conflict, implementation deviation and evidence gap. Notify before affected execution and retain the authorized change record; independent approved work continues.

Before replying or persisting a finding, verify four essentials:

- Cite the owning requirement, stable AC ID and revision for each scope-dependent conclusion, including factual replies; no new record for a factual question.
- An added output/format extends its existing capability: classify it as extension/CR in both reply and record. Absence of the new format from an old AC alone does not make it a separate new requirement.
- A separate delivery capability with no approved owner is new work. Existing output restrictions are scoped to their capability, not automatic bans on separately proposed delivery. Check the subject of the AC before declaring a conflict.
- For a contradictory direction, present both concrete owner choices: amend/retire the old AC, or retain its rule with an explicitly scoped opt-in variant. Clarify unknown variant behavior; do not invent it or silently offer only replacement.
- Emit the notice in public assistant commentary before every affected mutation, including an authorized pending-record save. A message only to another agent, stored finding or later report cannot establish user-facing advance notice.

For each authorized local JSON change-record save/update, use the [guarded persistence helper](scripts/persist_change_record.py) after preparing the canonical [record template](references/change-record-template.json). Incomplete drafts must not become the tracked producer record. The helper validates shape, keeps existing stable IDs, contains the target within the supplied work scope and verifies read-back; it grants no authorization or behavioral PASS.

An explicitly authorized local path may store a **pending** new requirement/CR before acceptance or Jira placement is settled. Persist known facts and explicit MISSING; do not confuse missing business approval with unavailable storage. After an actual successful operation, retain its receipt/read-back in `operation_results` before reporting completeness. For record saves, merge the observed prior save receipt and guard-save the update; keep the final save's receipt separately to avoid inventing a self-referential hash.

1. **Scope.** Resolve the target Jira site/project and its own meta issue using governance's [profile acquisition](../ceox-jira-governance/references/project-profile.md#profile-acquisition), then inspect available work types/statuses. An unresolved profile or unavailable required Jira access blocks implementation; record the gap and ask for the needed project/access decision. Authorization applies only to the requested target.
2. **Conformance.** On every development request, compare the requested change to existing Jira issues and ACs, relevant specifications, shipped code/behavior and known future plans. Distinguish documented behavior, implementation evidence and proposals. Missing legacy documentation is a **documentation-gap task**, not license to invent an AC or a fake Story.
3. **Placement and deduplication.** Search current Jira work before drafting or coding. Reuse a matching approved issue and keep implementation within its accepted scope. If no issue covers the requested change, prepare the exact issue proposal and wait for user confirmation; create it and verify by read-back before implementation. If an existing issue needs scope/AC/description changes, present exact proposed edits and wait for user confirmation before editing; verify edits before implementation. An implementation request alone is not approval for either write. Propose a new Epic only if none fits; require approval for material scope additions.
4. **Decompose.** Native five types only:
   - Epic: meaningful outcome / initiative grouping.
   - Story: **exactly one** independently valuable, beneficiary-facing outcome with a clear role, wanted capability and value, plus verifiable ACs. Multiple independent user wants require separate Stories; apply the [Story atomicity / Epic boundary candidate](references/story-atomicity-and-epic-boundary.md) before handoff.
   - Task: standalone technical, discovery, design, document-repair or enablement work; **no Task per development team**.
   - Bug: actual/expected gap and evidence, with direct trace links to all affected Story/requirement tickets.
   - Subtask: execution slice or **test-case**. Every Story must own at least one Subtask labelled `test-case`; one test-case Subtask may cover multiple ACs provided coverage is explicit and sufficiently legible.
5. **AC matrix.** Give each AC stable IDs. Map every AC to happy/edge/negative scenarios **where applicable**, and explicit reasoned N/A for inapplicable cases. Avoid tautological or untestable criteria.
6. **Hierarchy.** In standard Jira levels, an Epic can contain Stories, Tasks and Bugs; a Story/Task/Bug can contain Subtasks. A Bug is not a native child of a Story: link it by issue relationship to the affected Story/AC and use a valid parent, if available. Parent closure is logically blocked while necessary child work is open. Do not invent invalid parent edges.
7. **Readiness and deliverability.** Run the [Story atomicity / Epic boundary candidate check](references/story-atomicity-and-epic-boundary.md) before treating a proposed multi-AC Story or Epic placement as ready. Multiple independent wants in one Story fail candidate readiness; ambiguous boundaries remain owner decisions. Apply type-specific required data and project-specific NFR/review gates. Use [deliverability and sizing](references/deliverability-and-sizing.md) to trace required value/deliverables, orphan work, proportionate slices and the optional evidenced platform question. Draft essentials as `MISSING` and not ready; no speculative tickets or weakening of retained Story tests.
8. **Graph preview.** Use [portable graph handoff](references/graph-handoff.md), including local-to-real key mapping, operation journal, source/AC revisions, readiness, amendments, reopen intent and questions. Validate references/native hierarchy before Writer. For contradicted live requirements or Bug owner selection apply [coupled change and ownership](references/coupled-change-and-ownership.md).
9. **Hand-off.** Pass the graph to `ceox-ticket-writer`; do not write Jira as part of architecture without explicit authorization. Coordinate with `ceox-jira-governance` for live metadata and registry checks.

## Required safety outcomes

- Every Bug is tied to a verified expectation or an explicitly recorded gap to be repaired.
- Every Story is paired with required test-case planning **before** it is declared ready.
- A new open child under a completed parent triggers a proposed, and when authorized and valid, automatic ancestor reopen. Fail closed if a required Jira transition is unavailable.
- No blanket per-team Task, separate UXDesign type, separate TestCase type, or artificial dependency. For explicitly authorized Jira work, route status handling through Governance and align status to verified phase/readiness; do not bypass a gate or pause for a status-only confirmation. Before completion, require Governance's [issue-level edit, label-registry and QA evidence checks](../ceox-jira-governance/SKILL.md#execution-preflight) wherever the work uses those operations.
- No issue creation to prove that planning works. Confirmed existing issue scope may proceed without Jira content edits; new or scope-changing issue content requires exact user-approved proposal before implementation.

See [placement and relationships](references/placement-and-links.md) and [readiness](references/requirements-and-readiness.md).
