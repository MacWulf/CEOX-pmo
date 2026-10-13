# Draft, creation and development readiness; evidence revisions

Accepted with [semantic contract v0.2](../../ceox-ticket-writer/references/issue-contracts.md) on 2026-10-13. Start readiness, completion evidence and native Jira capabilities remain separate checks.

These are separate checks, not additional Jira statuses. Read the target project's accepted rules and actual create schema.

1. **Draft-ready:** sourced scope and type-specific content, complete proposed Story AC coverage and at least one proposed direct `test-case` Subtask, stable local IDs, valid proposed relationships, all material unknowns identified. Proposed complete coverage can be ready for review without existing Jira children. An essential unresolved requirement remains not ready.
2. **Schema-valid creation:** exact content/operation authorized; actual type/required fields/labels valid; existing native parent where required. Create parent before child and read back keys. A Story can be created in specification stage with explicitly incomplete material, but that does not authorize development. Planned child IDs never prove persisted children or test execution.
3. **Development-ready:** approved scoped requirements exist in Jira and are read back; each Story has actual directly parented `test-case` Subtask(s), complete meaningful H/E/N coverage or justified N/A, and material requirements/gates resolved. Partial graph creation or a missing child is not development-ready. Retry only missing verified operations; do not duplicate successful records. No executed PASS is needed merely to start development, but completion needs actual current verification.

## Identifier and revision contract

AC IDs are stable within their owning requirement issue: `issue key + AC ID + requirement revision`. Before creation use a stable graph-local key, then resolve it to the returned Jira key. Two Stories may both have `AC-1`; they are different expectations. Scenario IDs are local to their test-case issue and map explicitly to the owning issue/AC/revision. Do not use a naked AC number as a globally unique identity.

Revision may be an approved document version, immutable commit/content fingerprint, or another verifiable source snapshot. Record the actual mechanism and approval reference; an arbitrary timestamp alone is not proof of approved content. Do not invent a Jira custom field or version. If unknown, record that gap and do not claim evidence matches the current expectation.

Approved AC changes preserve stable surviving IDs. Retire removed IDs with history; do not renumber unrelated ACs or reuse a retired ID for a different expectation. Reevaluate coverage for changed/added/removed expectations and update the exact proposed test mapping with authorization. Unchanged tests may be reused when revision equivalence is evidenced, not assumed.

Execution records include requirement source/revision, tested candidate/build, scenario/test-case identity, observed vs expected, executor/time and evidence. Keep earlier PASS/FAIL records historical. A changed expectation, stale/unknown revision or different unverified candidate invalidates a claim of current PASS; affected current tests are NOT RUN until freshly executed. It does not erase historical results. Creating test descriptions is never execution.
