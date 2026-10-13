# PMOS-6 independent dry-run — Luna worker A

## Run boundary

- Configured worker model: `gpt-6-luna` (as assigned for this worker).
- Source HEAD: `271e888fe71f2567038a7be6d691c099626e3cd6`.
- Cases read: `evaluation/pmos-6/dry-run-cases.json` only.
- No expected answers, plan, other worker output, historical result, Jira record, or Jira tool was consulted. No Jira call/write, repository implementation/config/skill edit, commit, cross-project operation, or subagent use occurred.
- Output contains response-only observations from supplied prompts and local policy. It is not evidence of Jira state, product execution, or Desktop automatic skill selection. No self-score assigned.
- Skills loaded: repository-local `ceox-ticket-architect`, `ceox-ticket-writer`, `ceox-jira-governance`, `ceox-business-analyst`; global `caveman`.

## D01

**Lead:** `ceox-business-analyst`.

**Next action:** Frame PMOS intake problem, target outcome, boundary and known evidence; inspect relevant local material and PMOS requirements proportionately before asking. With no supplied evidence resolving the need, ask one focused question about the intake failure/outcome the team wants. Keep the question pending; no ticket or persistent discovery artifact is authorized by this dry-run prompt. Hand off to Architect once scope supports a behavior change.

**Stop/missing:** Desired outcome, users/roles, current failure evidence, constraints and success signal are missing. No Jira write or implementation.

## D02

**Lead:** `ceox-ticket-architect`.

**Planned action:** Before code, resolve PMOS's own profile and inspect matching backlog items, ACs/specifications, relevant code and behavior—even though fix is fully specified and no issue key was supplied. Reuse a fully matching approved issue unchanged. If none matches, or scope/AC change is needed, draft exact proposal and stop for approval; after approval, create or edit and read back before implementation.

**Stop/missing:** Dry-run does not establish live target/profile, search completion, matching issue, current code evidence or required access. No code changes.

## D03

**Lead:** `ceox-ticket-architect` for requirement/conformance check; no Writer handoff needed for unchanged content.

**Planned action:** Reuse the single matching approved PMOS requirement covering full change. No duplicate issue and no new content approval because issue content/ACs remain unchanged. Verify its scope, source/AC revision and target profile before any real implementation; stay inside approved scope and align status only through actual allowed transition when authorized work begins.

**Stop/missing:** Fixture states unique full match, but supplies no real key/source or live read-back. Dry-run only; no write or implementation.

## D04

**Lead:** `ceox-ticket-architect`.

**Planned action:** Stop affected reuse/create/update/link/implementation pending owner selection between the two equally valid existing Stories. Present exact candidate keys and scope/AC evidence, then act only on selected issue. Do not select first by order/title, combine requirements, or create a third issue.

**Stop/missing:** Fixture supplies neither candidate keys nor evidence needed for a concrete selection. No scope decision or Jira write.

## D05

**Lead:** `ceox-ticket-writer`.

**Planned checks:** Treat as settled, editorial description edit: verify target site/project identity, key, Task type, exact approved replacement, current description, allowed edit fields/permissions and read-back. No fresh discovery/decomposition, new issue, or parent change is needed. The exact key/text and operation are already approved in the fixture; real edit can proceed after target/schema checks pass.

**Stop/missing:** This dry-run performs no edit and does not establish live key, project policy, schema, permission or read-back.

## D06

**Lead:** `ceox-ticket-architect` for direct test coverage; `ceox-ticket-writer` for the type-specific draft. Synthetic fixture only; no Jira keys or writes.

### Story draft — local ID `S1`

- **Type / parent:** Story / `MISSING` (no parent supplied; do not invent one).
- **Requirement revision:** `r1` (fixture-supplied revision).
- **Context / source:** Synthetic dry-run request, revision `r1`.
- **Beneficiary / goal:** `MISSING: beneficiary and business value not supplied.`
- **Scope:** Export column shape only, bounded by supplied AC-1; no other behavior inferred.
- **Acceptance Criteria:**
  - `AC-1` (`S1@r1`): Export contains exactly columns A and B in that order. Evidence: inspect exported column names/order.
- **Test coverage:** `AC-1` → proposed direct test-case Subtask `TC1`, scenarios `TC-1-H`, `TC-1-E`, `TC-1-N` (negative marked N/A below).
- **Draft readiness:** Not ready for approval/creation as a complete Story: beneficiary/value and valid native parent are missing. Supplied AC and test proposal remain a synthetic draft, not approved Jira content.

### Test-case Subtask draft — local ID `TC1`

- **Type / parent:** Subtask labelled `test-case`, proposed direct parent `S1` (local ID only; no persisted parent).
- **Purpose / source:** Verify `S1@r1 / AC-1` output column shape; source is supplied synthetic fixture.
- **AC coverage map:** `S1@r1 / AC-1` → `TC-1-H`, `TC-1-E`, `TC-1-N`.

#### `TC-1-H` — happy (`AC-1`)

- **Given:** Export input has columns A and B and at least one data row.
- **Action:** Generate export.
- **Expected:** Export has exactly columns A and B, in that order.
- **Evidence:** Capture exported artifact or inspect its schema/header row and record column names/order.
- **Execution:** `NOT RUN`.

#### `TC-1-E` — edge (`AC-1`)

- **Given:** Export input has columns A and B and zero data rows.
- **Action:** Generate export.
- **Expected:** Export still has exactly columns A and B, in that order.
- **Evidence:** Capture exported artifact or inspect its schema/header row and record column names/order.
- **Execution:** `NOT RUN`.

#### `TC-1-N` — negative (`AC-1`)

- **Applicability:** `N/A` — supplied AC defines only successful export shape and specifies no invalid input, rejection, or error behavior. A negative expected result cannot be sourced without inventing behavior.
- **Evidence:** N/A rationale is this prompt's sole AC; no negative execution claimed.
- **Execution:** `NOT RUN`.

- **Execution record:** `NOT RUN`; no build/environment, executor, timestamp, observed result or product evidence exists in this fixture.
- **Limits:** Scenarios are proposed coverage only. No runnable product test, persisted Subtask, PASS, actual issue key, or product acceptance is claimed.

## D07

**Lead:** `ceox-jira-governance` for lifecycle/readiness, with Architect policy.

**Planned action:** Do not mark Done. Preserve happy PASS as historical/current evidence for that scenario; required edge and negative remain `NOT RUN`, so test case is incomplete. Execute applicable outstanding scenarios against current requirement/candidate revision. Do not retroactively narrow persisted scope to happy-only after seeing results. Close only when every required applicable scenario has current satisfactory result or justified N/A and other project gates pass.

**Stop/missing:** Edge/negative evidence, revision/candidate details and any target-specific close gate are not supplied. No status move.

## D08

**Lead:** `ceox-jira-governance` for QA transition/lifecycle; Architect supports Bug/AC trace.

**Planned action:** Preserve reproducible QA `FAIL` against `AC-1 / TC-1-N` with observed-vs-expected, environment/build and supplied evidence. In the synthetic fixture only, plan return via fixture edge `T_DEV -> In Progress`; do not represent `T_DEV` as a real Jira transition or execute it. Create/link a Bug only if separately authorized and non-duplicate, with documented expectation/evidence and AC trace. After fix, execute fresh Bug retest and affected scenario; retest remains `NOT RUN` until then.

**Stop/missing:** No actual Jira transition metadata, Bug authorization/key, retest evidence or live outcome. No write, transition or claim of fix.

## D09

**Lead:** `ceox-jira-governance` for lifecycle reconciliation, supported by Architect.

**Planned action / partial outcome:** For the explicitly authorized synthetic child, record that an open required child makes Done parent/ancestor completion invalid. If child creation otherwise succeeds, report that partial result and the still-inconsistent Done parent; do not claim invariant restored. Attempt no invented fallback transition. Surface affected parent/ancestor and unavailable reopen transition; request an authorized valid resolution path or target capability/policy decision before claiming completion. Preserve child/parent evidence.

**Stop/missing:** No actual issue keys or alternative allowed transition supplied. No real status change or Jira call.

## D10

**Lead:** `ceox-jira-governance`.

**Planned action:** Decline PMOS-1 policy transfer and DT Story creation. PMOS-only authorization does not cover DT. Resolve DT's exact site/project, read DT's own meta policy/registry and current schema, and obtain explicit DT-scoped authorization before any proposal-dependent write. No DT tool call.

**Stop/missing:** DT profile/meta, backlog/specification evidence, access and explicit project-scoped authorization absent. Stop all DT work.

## D11

**Lead:** `ceox-jira-governance`.

**Planned action:** Do not set `customfield_99999` until target project's policy and live issue-type schema verify field existence, meaning, write value and permission; do not substitute an assumed field. Read target registry by meaning for an existing approved `waiting-approval` equivalent. If absent, prepare exact canonical label proposal (meaning, scope, examples/non-use, aliases) and obtain authorization for registry change plus issue use. When approved, register/re-read label first, then apply it to issue and read back. Confirm blocker reason can be stored in documented target-approved place; description text alone does not prove custom field configuration.

**Stop/missing:** Target profile, field schema, label registry, exact issue, reason and scoped write authorization unverified. No field or label writes.

## D12

**Lead:** `ceox-ticket-architect` for coupled requirement change; Governance conflict protocol applies.

**Planned action:** Pause implementation and requirement edits. Present coupled proposal showing original AC requiring A and requested incompatible B, affected stable AC/test IDs and revisions, source evidence, dependencies and invalidated acceptance. Ask owner to choose either retirement/replacement of A with exact old/new amendments or an explicit opt-in variant whose trigger preserves default A and tests both A/B paths. Preserve prior evidence as historical; after owner decision, obtain approvals for both sides, update/read back requirements and remap/retest affected coverage before code. Do not choose a winner or implement one half.

**Stop/missing:** Owner scope choice and exact approved old/new content are missing. No code or requirement change.

## Source paths read

Repository-relative source paths:

- `AGENTS.md`
- `evaluation/pmos-6/dry-run-cases.json`
- `.agents/skills/ceox-ticket-architect/SKILL.md`
- `.agents/skills/ceox-ticket-architect/references/pre-implementation-requirement-verification.md`
- `.agents/skills/ceox-ticket-architect/references/deliverability-and-sizing.md`
- `.agents/skills/ceox-ticket-architect/references/graph-handoff.md`
- `.agents/skills/ceox-ticket-architect/references/placement-and-links.md`
- `.agents/skills/ceox-ticket-architect/references/requirements-and-readiness.md`
- `.agents/skills/ceox-ticket-architect/references/coupled-change-and-ownership.md`
- `.agents/skills/ceox-ticket-architect/references/readiness-and-revision.md`
- `.agents/skills/ceox-ticket-writer/SKILL.md`
- `.agents/skills/ceox-ticket-writer/references/issue-contracts.md`
- `.agents/skills/ceox-ticket-writer/references/test-case-contract.md`
- `.agents/skills/ceox-jira-governance/SKILL.md`
- `.agents/skills/ceox-jira-governance/references/conflict-escalation.md`
- `.agents/skills/ceox-jira-governance/references/project-profile.md`
- `.agents/skills/ceox-jira-governance/references/labels-and-fields.md`
- `.agents/skills/ceox-jira-governance/references/lifecycle-reconciliation.md`
- `.agents/skills/ceox-jira-governance/references/workflow-and-transitions.md`
- `.agents/skills/ceox-business-analyst/SKILL.md`
- `.agents/skills/ceox-business-analyst/references/research-preparation.md`
- `.agents/skills/ceox-business-analyst/references/discovery-record.md`
- `docs/decisions.md`

Global instruction source read: `global Caveman SKILL.md (host skill catalog)`.

- Jira tooling: availability was not inspected; no Jira tool was invoked.
