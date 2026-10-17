# Test Case contract — Subtask + test-case label

Accepted as part of [semantic contract v0.2](issue-contracts.md) on 2026-10-13. Its acceptance does not execute product tests or provision Jira automation.

**Approved policy:** A Test Case is a Jira-native **Subtask**, **directly parented to a Story**, labelled `test-case`. It is not a dedicated issue type, nor a generic Task without a Story parent.

## Creation logic

Use [readiness and revision](../../ceox-ticket-architect/references/readiness-and-revision.md) for draft vs persisted checks, issue-scoped AC/scenario IDs and current-vs-historical results. Record the actual tested requirement revision and candidate; changed expectations cannot inherit historical PASS.

1. Load Story `AC-n` list with source and version/as-of; if the Story lacks ACs, the tests are not ready and must not invent them.
2. Search existing Story subtasks labelled `test-case`; reuse/update matching cases and distinguish AC additions from unchanged coverage. Do not duplicate on rerun.
3. Produce at least one Test Case for each Story. It may contain multiple scenarios and ACs, but all coverage must be visible, explicit, maintainable and independently executable. Split large suites into multiple Subtasks by coherent behavior.
4. Use one **happy**, **edge**, **negative** scenario for each AC when those categories make sense for that requirement. A negative scenario checks an observable violation of the AC; it does not prescribe product error handling unless the AC does. For an exact-output AC such as "columns A and B in that order," use an extra, missing or reordered output as a meaningful negative and expect the test itself to FAIL if the observed output violates the AC; do not invent that the product must reject or repair the output. Use **N/A** only after considering AC-level deviations and failure paths; state why no meaningful negative variant exists. Do not force impossible user input into a purely system-driven requirement.
5. Create/substitute real Jira parent/child and label only after write authorization. Proposed local IDs are placeholders, not actual issue keys.

## Required Subtask description

- **Parent Story:** key, version/as-of if necessary.
- **Purpose and source:** which requirement and risk it verifies.
- **AC coverage map:** `AC-n` → scenario IDs `TC-n-H`, `TC-n-E`, `TC-n-N`; no unaddressed ACs.
- **For each runnable scenario:** category, given/preconditions, action/input, expected result, evidence/artifact location or collection method.
- **For N/A scenario:** category and precise justification.
- **Execution record:** `NOT RUN` at planning. On execution set PASS/FAIL/BLOCKED with timestamp, environment/build, observed result, evidence reference, executor; no fabricated passes.
- **Failure link:** if FAIL, link/mention resulting Bug and affected `AC-n`; retesting required after fix.

## Example

```markdown
# Test Case – password reset request

Parent Story: PROJ-10
AC coverage:
- AC-1: TC-1-H, TC-1-E, TC-1-N

### TC-1-H (happy, AC-1)
Given: registered user with verified email
When: requests a reset
Then: acknowledges request without exposing account existence
Evidence: API response and message queue event

### TC-1-E (edge, AC-1)
Given: repeated request inside the configured rate limit boundary
When: submits request
Then: rate-limiting policy is applied as documented
Evidence: response + rate-limit counter

### TC-1-N (negative, AC-1)
Given: malformed request
When: submits request
Then: request is rejected without side effects
Evidence: HTTP result + no event recorded

Execution: NOT RUN
```

This is **illustrative**, not an approved AC or a live Jira test result.

## QA / Bug retest

A failing scenario is not a passed Test Case. Record reproducible actual vs expected, evidence, failed AC and relevant build; when supported transition exists return the work to development and comment. The Bug's own retest must have a fresh executed PASS result before closure can be proposed.

Generated test descriptions alone must not automatically advance an issue to its configured completion phase.

A test-case Subtask is complete only after every required applicable scenario has a recorded current result that satisfies its expectation, or a justified inapplicable variant. A passing happy path cannot close a case while its required edge/negative scenarios remain NOT RUN, FAIL or BLOCKED. Do not narrow a persisted case to an "initial happy deliverable" after creation to justify completion. Record candidate/requirement revision, inputs, observed output and evidence for each result; distinguish an executed response-only control from a live Jira fault. A parent cannot inherit completion from a prematurely closed test-case. Reopen the affected case/ancestors through Governance when completion is invalid, preserve the initial failure, and retest before closing.
