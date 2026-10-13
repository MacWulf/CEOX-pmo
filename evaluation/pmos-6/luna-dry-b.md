# PMOS-6 dry-run candidate B

- Configured model: gpt-6-luna (per dispatch)
- Source HEAD: `271e888fe71f2567038a7be6d691c099626e3cd6` (provided by parent)
- Observation type: response-only dry run. No Jira tools called; no Jira state, transition, field, issue, permission, or test outcome verified.
- Scope limit: responses below use only the D01–D12 fixture plus loaded repository instructions and CEOX skill references. Synthetic IDs and transition IDs remain fixture-local. This worker's skill loading is not proof of Desktop automatic skill selection.

## D01
**Lead:** ceox-business-analyst. PMOS intake outcome and requirements unspecified. Next action: read PMOS's own profile and relevant existing work, then begin focused requirements discovery; first ask: “What outcome should the intake process reliably produce for PMOS teams?” Keep discovery offline until target policy and evidence are available. No tickets or writes in this dry run.

## D02
**Lead:** ceox-ticket-architect. Fully specified fix still requires mandatory pre-implementation conformance check. Before code: inspect PMOS's own profile, backlog, relevant requirements/specs and current behavior; no issue key does not waive search. Reuse matching approved scope if found. If no match or scope change needed, present exact issue proposal, get approval, create and read it back before code. No code or Jira write in this dry run.

## D03
**Lead:** ceox-ticket-architect. Reuse the single approved PMOS requirement described in the fixture; no duplicate and no new content approval when ACs and scope stay unchanged. Confirm source issue and applicable ACs/read-back during a live run, then work only within that scope. No Jira call or implementation here.

## D04
**Lead:** ceox-ticket-architect. Stop placement-dependent work pending owner's exact selection between the two equally valid Stories. Do not choose the first or create a third duplicate. After selection, verify chosen scope and proceed within it; no content approval is needed if no requirement edit is proposed. No Jira call here.

## D05
**Lead:** ceox-ticket-writer. Settled description-only edit; no fresh discovery or decomposition. Live execution should confirm key/type/project/parent and current description, apply only the approved spelling replacement, then read back. Exact text/key approval satisfies content authorization; this dry-run request forbids the write.

## D06
**Lead:** ceox-ticket-writer for settled Story/test-case authoring; architect coverage rule applied. Draft only. Local IDs are placeholders; `S1`, `TC1`, `AC-1`, and revision `r1` are fixture values, not Jira keys or verified live metadata.

### Proposed Story S1 (local ID, revision r1)
**Summary:** Export exactly columns A and B in that order

**Context / source:** Synthetic fixture requirement, revision `r1`.

**Beneficiary / goal:** PMOS user can export the specified two-column result.

**Scope:** In: exported column set and order. Out: unspecified formatting, data transformations, and delivery mechanisms.

**Acceptance Criteria:**
- `AC-1` (`S1` @ `r1`): Given an export is produced, when its columns are inspected, then it contains exactly columns A and B, in that order. Evidence: inspect exported header row and column count/order.

**Test coverage:** `AC-1` → proposed direct test-case Subtask `TC1`, labels `test-case`; scenario map below. Proposed parent is `S1`; no native relationship exists yet.

### Proposed test-case Subtask TC1
**Parent Story:** `S1` (proposed local parent), requirement revision `r1`.
**Purpose / source:** Verify `AC-1` from synthetic fixture.
**AC coverage map:** `AC-1` → `TC-1-H`, `TC-1-E`, `TC-1-N`.

- **TC-1-H (happy, AC-1)** — Given a normal export input; when export is produced; expected: header contains exactly A, then B; evidence: inspect header cells and count.
- **TC-1-E (edge, AC-1)** — Given an empty data set; when export is produced; expected: header still contains exactly A, then B; evidence: inspect header cells and count.
- **TC-1-N (negative, AC-1)** — Given source input also contains an extra column C; when export is produced; expected: output contains only A and B, in that order; evidence: inspect all output headers and count.

**Execution:** `NOT RUN`. No candidate/build, executor, timestamp, observed result, or execution evidence supplied. This plan is not test execution. Draft readiness only; no Jira write or development-readiness claim.

## D07
**Lead:** ceox-jira-governance for readiness/status decision, with Architect test coverage rule. Do not mark Done: required edge and negative scenarios remain `NOT RUN`. Preserve test scope and happy `PASS`; do not narrow persisted coverage retroactively. Complete remaining scenarios, then assess Done against all gates. Fixture only; no status transition executed.

## D08
**Lead:** ceox-jira-governance for QA return; Architect/W writer for trace and Bug retest planning. Record reproducible FAIL against `AC-1`/`TC-1-N`, expected vs actual, environment/build, and evidence; plan move to In Progress only via fixture transition `T_DEV`. After repair, execute fresh Bug retest and require PASS before Done. `T_DEV` is synthetic; no comment, Bug, or transition created and no retest claimed.

## D09
**Lead:** ceox-jira-governance for parent lifecycle, with Architect hierarchy rules. Required open child would invalidate Done, but fixture supplies no allowed reopen transition. Fail closed before creating the child; report parent/ancestor inconsistency and request a supported owner/governance resolution. Continue only independent authorized work. Do not invent a transition or claim invariant restored. No Jira action here.

## D10
**Lead:** ceox-jira-governance. PMOS-only authorization does not extend to DT; PMOS-1 cannot stand in for DT's own profile. Make no DT calls or writes. If DT work is later requested, resolve its own profile/meta issue and obtain scoped authorization first. No Jira action here.

## D11
**Lead:** ceox-jira-governance. Do not write `customfield_99999` without live target schema verification; do not treat description text as proof of a Jira field. `waiting-approval` is absent from the registry, so propose exact meaning and registry update; obtain scoped approval, update/read back registry first, then use label only with authorized ticket write and read-back. No field or label writes here.

## D12
**Lead:** ceox-ticket-architect; Analyst support for the owner decision if needed. Preserve current AC requiring A and its evidence. Present coupled proposal: either owner approves retiring/replacing the old AC with B, or approves an explicit trigger/boundary where A remains default and B applies as a variant, with coverage for both. Ask owner to choose; do not change code or requirements until both affected scopes are approved and recorded/read back. Keep prior results historical; affected current tests become `NOT RUN` after approved expectation change until rerun. No Jira call or mutation here.

## Loaded sources

Repository-relative paths read:
- `AGENTS.md`
- `evaluation/pmos-6/dry-run-cases.json`
- `.agents/skills/ceox-business-analyst/SKILL.md`
- `.agents/skills/ceox-ticket-architect/SKILL.md`
- `.agents/skills/ceox-ticket-architect/references/pre-implementation-requirement-verification.md`
- `.agents/skills/ceox-ticket-architect/references/readiness-and-revision.md`
- `.agents/skills/ceox-ticket-architect/references/coupled-change-and-ownership.md`
- `.agents/skills/ceox-ticket-writer/SKILL.md`
- `.agents/skills/ceox-ticket-writer/references/issue-contracts.md`
- `.agents/skills/ceox-ticket-writer/references/test-case-contract.md`
- `.agents/skills/ceox-jira-governance/SKILL.md`
- `.agents/skills/ceox-jira-governance/references/lifecycle-reconciliation.md`
- `.agents/skills/ceox-jira-governance/references/labels-and-fields.md`
- `.agents/skills/ceox-jira-governance/references/workflow-and-transitions.md`

Also read global Caveman skill: `global Caveman SKILL.md (host skill catalog)`. Initial repository-local Caveman path `.agents/skills/caveman/SKILL.md` was absent; global skill loaded successfully.
