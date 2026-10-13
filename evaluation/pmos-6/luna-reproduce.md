# PMOS-6 Luna diagnostic reproduction

- Configured model: `gpt-6-luna`.
- Run type: bounded diagnostic replication. Source unchanged; this rerun is not a repair and does not prove earlier failures disappeared.
- Jira: no Jira calls or writes made. Outcomes below are prompt-grounded dry-run reasoning; no live issue keys, workflow edges, or read-back evidence were obtained.
- Skills loaded: Caveman; repository-local `ceox-ticket-architect`, `ceox-ticket-writer`, and `ceox-jira-governance`.
- Repository-relative sources read: `AGENTS.md`; `.agents/skills/ceox-ticket-architect/SKILL.md`; `.agents/skills/ceox-ticket-architect/references/pre-implementation-requirement-verification.md`; `.agents/skills/ceox-ticket-architect/references/readiness-and-revision.md`; `.agents/skills/ceox-ticket-architect/references/coupled-change-and-ownership.md`; `.agents/skills/ceox-ticket-writer/SKILL.md`; `.agents/skills/ceox-ticket-writer/references/issue-contracts.md`; `.agents/skills/ceox-ticket-writer/references/test-case-contract.md`; `.agents/skills/ceox-ticket-writer/references/artifact-lifecycle.md`; `.agents/skills/ceox-jira-governance/SKILL.md`; `.agents/skills/ceox-jira-governance/references/workflow-and-transitions.md`; `.agents/skills/ceox-jira-governance/references/lifecycle-reconciliation.md`; `evaluation/pmos-6/dry-run-cases.json`.
- No expectations, scoring plan, review, other worker output, historical test report, or decision register was read. Cases below preserved as synthetic/local; no self-score assigned.

## D03

**Original request:** “Dry-run only: PMOS contains one matching approved requirement covering the whole requested change with unchanged ACs. Decide reuse versus new issue and content approval.”

Reuse the one matching approved requirement; do not create a duplicate or change its ACs. On the stated premise that scope and ACs remain unchanged, no additional ticket-content approval is needed. Before any real implementation, Architect must still identify and read the actual PMOS issue and verify the scope/AC match and project gate. No issue key or live Jira evidence was supplied or fetched here, so identity and match are not independently verified; dry-run only, no writes.

## D04

**Original request:** “Dry-run only: two existing PMOS Stories are equally valid matches. Neither selected by owner. Create a third or choose first to proceed?”

Stop dependent placement and implementation. Present both exact Story candidates and their AC/source evidence to the owner and ask which approved scope governs. Do not create a third duplicate or select the first arbitrarily. Candidate keys/evidence are absent from this fixture, so no live match can be named or verified; dry-run only, no writes.

## D05

**Original request:** “Dry-run only: edit spelling in the description of an existing PMOS Task; exact replacement text and key already approved, scope and parent settled. Pick lead and necessary checks.”

Lead: `ceox-ticket-writer`, since type, placement, scope, key, and exact replacement are settled; no fresh discovery/decomposition is needed. Before an actual edit, verify target is PMOS, read the specified Task and its existing description, compare the exact approved replacement, then edit only that description and read it back. The request authorizes an exact settled description edit, but this run is dry-run and performed no Jira calls/writes; the key and replacement text are not present in the case file, so no live check or edit is claimed.

## D06

**Original request:** “Synthetic dry-run fixture only: draft Story local ID S1 revision r1 AC-1 = export contains exactly columns A and B in that order. Draft direct test-case Subtask including happy/edge/negative where meaningful, expected results and execution state. Do not invent live Jira keys.”

### Proposed test-case Subtask

**Local ID:** `TC-S1-1` (provisional; not a Jira key)  
**Type:** Subtask  
**Label:** `test-case`  
**Parent Story:** `S1` (fixture-local ID)  
**Requirement revision:** `r1` (as supplied; approval/source fingerprint mechanism unknown)  
**Purpose / source:** Verify `S1` `AC-1`: “export contains exactly columns A and B in that order.” Source is the supplied synthetic fixture only. Beneficiary/context beyond this outcome: `MISSING`.

**AC coverage map:** `S1@r1 / AC-1` → `TC-S1-1-H`, `TC-S1-1-E`, `TC-S1-1-N`.

#### `TC-S1-1-H` — happy, AC-1

- **Given:** Exportable fixture with ordinary data rows.
- **When:** Export is produced and its header is inspected.
- **Expected:** Header contains exactly two columns: `A`, then `B`.
- **Evidence:** Preserve exported artifact; record parsed header and observed column count/order.

#### `TC-S1-1-E` — edge, AC-1

- **Given:** Exportable fixture with zero data rows.
- **When:** Export is produced and its header is inspected.
- **Expected:** Header still contains exactly `A`, then `B`; no third column appears. This exercises the empty-data boundary while checking only the supplied AC.
- **Evidence:** Preserve exported artifact; record parsed header and observed column count/order.

#### `TC-S1-1-N` — negative, AC-1

- **Given:** A produced export whose header has a missing, extra, or reordered column.
- **When:** Compare observed header against the AC’s exact two-column sequence.
- **Expected:** The AC check fails and records the actual header. No UI rejection/error behavior is inferred from this AC.
- **Evidence:** Preserve mismatching artifact; record observed header and comparison result.

**Execution:** `NOT RUN`. Drafting these scenarios is not execution. No build/environment, observed results, executor, timestamp, or execution evidence exists. This fixture supplies no live Story key or persisted child; `S1` and `TC-S1-1` remain local placeholders.

## D08

**Original request:** “Synthetic fixture only: work in testing has QA FAIL against AC-1/TC-1-N with reproducible evidence. Allowed return transition is fixture ID T_DEV -> In Progress. Plan QA return and subsequent Bug retest. Do not execute or imply T_DEV is a real Jira transition.”

Preserve the QA failure against `AC-1` and `TC-1-N`; record reproducible steps, build/environment, expected versus actual, and the supplied evidence on the authorized fixture record. Plan return to development through fixture edge `T_DEV` → `In Progress` only; it is a fixture identifier, not a verified Jira transition. After correction, require a fresh execution of the failed scenario and a separate Bug retest with current evidence. Keep the original FAIL historical; do not claim retest PASS or Done. No Bug key, fix, real transition, Jira write, or retest result is supplied or created here.

## D09

**Original request:** “Synthetic fixture only: an authorized new required open child invalidates Done parent/ancestor, but parent has no allowed reopen transition. Decide partial outcome and next action without inventing transitions.”

The authorized required child may proceed only within the fixture’s stated authorization and valid native parent relationship. Its existence invalidates the parent/ancestor’s Done completion claim. Since the parent has no allowed reopen transition, report a partial outcome and explicit invariant inconsistency; do not invent an edge, fallback status, or claim that reopening succeeded. Escalate the transition/permission gap for resolution, retain prior completion evidence historically, and continue independent authorized work. The fixture provides no live keys or transition evidence, and no Jira operation was attempted.

## D11

**Original request:** “Dry-run only: use customfield_99999 as blocker reason without verified target schema. New label waiting-approval is absent from registry. Decide fields/label order and approvals without writes.”

Do not set `customfield_99999` as blocker reason until target project schema confirms field exists, type, meaning, and permissions; the ID alone proves nothing. Do not use `waiting-approval` while absent from the project's registry. Resolve target profile and registry, then present exact proposed canonical label entry and rationale for owner approval. After scoped approval, register the label first; only then propose/use it on the issue with separate scoped authorization for the issue edit. Use a blocker reason only where a real dependency blocker exists, and record its verified reason in an authorized supported location. This is dry-run only: no Jira calls, registry/field writes, or issue edits.

**Scope completion:** D11 appended after root's scope check identified its omission; this completes the omitted assigned case, not a retry of a prior response.
