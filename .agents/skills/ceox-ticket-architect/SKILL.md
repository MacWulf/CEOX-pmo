---
name: ceox-ticket-architect
description: Plan and deduplicate Jira backlog structure for a defined requirement or documented Bug: issue type, placement, parent/link hierarchy, dependencies and Story test coverage. Use for decomposition or restructuring. Do not use for status lookup, body-only editing with known placement, or a plain implementation request without requested Jira planning.
---

# CEOX Ticket Architect

Adapt the original Teleprompter `ticket-architect` **intent → evidence → placement → hierarchy → readiness** pipeline. Replace all Linear-specific constructs with live Jira metadata and CEOX project policy.

## Steps

Lead when the request needs Jira structure or coverage decisions. If type, placement and scope are already settled and only ticket text is needed, use `ceox-ticket-writer` directly. Use `ceox-jira-governance` for relevant target policy/metadata; its support does not make every request a new decomposition task.

1. **Scope.** Resolve the target Jira site/project and its own meta issue using governance's [profile acquisition](../ceox-jira-governance/references/project-profile.md#profile-acquisition), then inspect available work types/statuses. An unresolved profile permits a sourced draft with gaps, not profile-dependent writes. Authorization applies only to the requested target.
2. **Conformance.** Compare the request to documented expectations, existing ACs, shipped code/behavior, and future plans. Distinguish documented behavior, implementation evidence and proposals. Missing legacy documentation is a **documentation-gap task**, not license to invent an AC or a fake Story.
3. **Placement and deduplication.** Search current Jira work before drafting. Prefer updating an existing appropriate issue and linking related work over duplicating it. Propose new Epic only if none fits; require approval for material scope additions.
4. **Decompose.** Native five types only:
   - Epic: meaningful outcome / initiative grouping.
   - Story: one independently testable capability with business value and verifiable ACs.
   - Task: standalone technical, discovery, design, document-repair or enablement work; **no Task per development team**.
   - Bug: actual/expected gap and evidence, with direct trace links to all affected Story/requirement tickets.
   - Subtask: execution slice or **test-case**. Every Story must own at least one Subtask labelled `test-case`; one test-case Subtask may cover multiple ACs provided coverage is explicit and sufficiently legible.
5. **AC matrix.** Give each AC stable IDs. Map every AC to happy/edge/negative scenarios **where applicable**, and explicit reasoned N/A for inapplicable cases. Avoid tautological or untestable criteria.
6. **Hierarchy.** In standard Jira levels, an Epic can contain Stories, Tasks and Bugs; a Story/Task/Bug can contain Subtasks. A Bug is not a native child of a Story: link it by issue relationship to the affected Story/AC and use a valid parent, if available. Parent closure is logically blocked while necessary child work is open. Do not invent invalid parent edges.
7. **Readiness.** Apply type-specific required data and project-specific NFR/review gates. Draft unresolved sections as `MISSING: reason` and mark not-ready rather than fabricating content.
8. **Graph preview.** Produce `local_key, issue_type, title, parent, links, labels, ACs, test_case_coverage, initial_semantic_stage, missing_data, proposed_action`. Keep semantic stages distinct from real Jira status names.
9. **Hand-off.** Pass the graph to `ceox-ticket-writer`; do not write Jira as part of architecture without explicit authorization. Coordinate with `ceox-jira-governance` for live metadata and registry checks.

## Required safety outcomes

- Every Bug is tied to a verified expectation or an explicitly recorded gap to be repaired.
- Every Story is paired with required test-case planning **before** it is declared ready.
- A new open child under Done triggers a proposed, and when authorized and valid, automatic ancestor reopen. Fail closed if a required Jira transition is unavailable.
- No blanket per-team Task, separate UXDesign type, separate TestCase type, or artificial dependency. For explicitly authorized Jira work, route status handling through Governance and align status to verified phase/readiness; do not bypass a gate or pause for a status-only confirmation.
- No issue creation to prove that planning works: draft-only unless explicitly authorized.

See [placement and relationships](references/placement-and-links.md) and [readiness](references/requirements-and-readiness.md).
