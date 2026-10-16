# Readiness, acceptance and completeness

## First-pass readiness

Apply [draft, creation, development readiness and revision evidence](readiness-and-revision.md). Evaluate the named check, not an undifferentiated Ready flag.

Evaluate each type from the accepted [semantic issue-body contracts v0.2](../../ceox-ticket-writer/references/issue-contracts.md). These define body content; actual target Jira fields and schema still require runtime verification.

- **Epic:** outcome and scope with rationale, owner/source, measurable completion criteria or child evidence.
- **Story:** **one** beneficiary-facing wanted outcome expressed with explicit role/beneficiary, capability and value; verifiable ACs for that outcome, test plan with actual intended `test-case` Subtask(s), unresolved material assumptions recorded. Apply the [Story atomicity rule](story-atomicity-and-epic-boundary.md) and reject combined independent wants as development-ready Stories.
- **Task:** a deliverable with a verification or decision artifact; impacted files/modules only if **known**, never a made-up path.
- **Bug:** observed vs documented expected, evidence, affected Story/AC relation or documented legacy gap, reproduction as feasible, specific retest plan.
- **Subtask:** native parent, concrete work or test objective, clear done condition. If labelled `test-case`, obey the complete Test Case contract.

## Story atomicity readiness check

Check every draft Story against the [one-outcome decision procedure](story-atomicity-and-epic-boundary.md). Require an unambiguous beneficiary, one wanted capability and its value. Explain how each AC constrains or verifies this same outcome; two independently deliverable/acceptable wants require a split proposal preserving old→new AC/test ownership. Do not confuse multiple ACs or workflow steps with multiple wants. A single sentence is not proof of atomicity. Unknown source/beneficiary/split decisions remain `MISSING`/not ready. The owner accepted this as repository-local skill guidance on 2026-10-16; accepted contract v0.2 remains unchanged.

## Definition of acceptance criteria

Each AC must specify:
- A stable identifier: `AC-1`, `AC-2`, etc.
- Trigger/input/precondition and target actor where meaningful.
- Observable expectation (result/value/error/state).
- Test evidence or verification mechanism.
- Relevant failure mode and source.

Good: `AC-2: Given an unauthenticated API caller, when a protected resource is requested, the server rejects the request and does not disclose protected content; evidence: API response and authorization log.`

Bad: `AC-2: System should be secure.`

Do not invent an AC to satisfy a schema. If essential source material is missing, mark it `MISSING` and ask a targeted question or create a scoped doc-gap proposal.

## Test completeness

For **each Story**:
- Have at least one native **Subtask** with the `test-case` label, directly parented to the Story.
- Every `AC-n` appears explicitly in a test coverage table.
- For every AC: one **happy** (nominal valid input), one **edge** (boundary or variant), one **negative** (invalid input/error path) where semantically applicable.
- An irrelevant case gets `N/A: <reason grounded in behavior>`, not silent omission. Example: a pure immutable static display may have no meaningful invalid user input; check other meaningful negative states before claiming N/A.
- A scenario has steps/preconditions, expected result and evidence plan. Execution results are recorded **later** and never pre-populated as PASS.
- At draft planning, require complete proposed coverage and direct child plans. Actual persisted children are required for development readiness, not before schema-valid parent creation. Unaddressed coverage remains not ready for either check.

## Quality and NFR pass

Run [graph deliverability and sizing](deliverability-and-sizing.md) before handoff: every required sourced deliverable has owning work, and design/prerequisites are consumed or explicitly questioned. Optional platform scope prompts do not block existing approved scope.

Consider permission/tenant boundaries, PII/retention, error/timeout/retry, accessibility, performance, migration, observability, compatibility, rollback and audit. **Only include a concern where the feature touches it**; explain relevance. Neither over-test irrelevant cases nor omit error scenarios because an AI will implement them.

## Completion vs validation

Validation is an evidence phase, not a universal Jira status. Resolve the target project's required phases, mappings and allowed transitions at runtime. Don't imply a configured transition or mark a ticket as tested just because its Test Cases are written.

QA fail = capture AC(s), repro, expected/actual, evidence, owner and return to the target project's configured work phase with a comment if an actual return transition exists. A repaired Bug requires a recorded **retest** and verification evidence. Align advancement/completion automatically with evidenced readiness through actual allowed transitions; confirmation is required only at a genuine target-policy human approval gate. Follow the [workflow](../../ceox-jira-governance/references/workflow-and-transitions.md); generated tests and green structural checks are not executed acceptance evidence.

## Contract changes

If readiness criteria require a new custom field, project-specific transition or data migration, propose a change in the authorized target project's appropriate existing work item or a scoped new item. Verify placement and write authorization first; do not route it to a fixed development backlog or auto-install fields/workflow solely to satisfy a draft checklist.
