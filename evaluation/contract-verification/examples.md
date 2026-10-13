# Rendered examples and controls — proposal v0.2

All six examples use synthetic source `CV-2026-10-13-r1` from current oracle `evaluation/contract-verification/plan.md`, SHA-256 `E3B233FCF85C730089137B7B900350B139467B8F92F7D621D625052EFC3EB10E`. This plan is an untracked oracle created after frozen candidate HEAD `87eb038d840b820ce3e4353786c427c5b8ba69b6`; candidate skill subtree is separately identified as `2b36b338a7d24b423ae15553931954dd8f98fa6c`. All node IDs and relationships below are local draft references, not Jira keys or persisted links. No live Jira write or product execution occurred. Simulated O-1 remains simulated. Unknown technical paths, external design URL, build, customer, root cause and executor are not supplied. Coordinator reports root model configured as `gpt-6-luna`; independent runtime/model telemetry is not exposed here, and there is no evidence another model ran.

## 1. Epic — `G-1`

**Exact input:** Group the short handoff memo outcome, explicit desktop-web scope and measurable AC-1/AC-2 acceptance. Relate Story `S-1` and prerequisite design Task `T-1`. No speculative numeric business target.

**Rendered output:**

**Type:** Epic\
**Local key:** `G-1`\
**Summary:** Verifiable short handoff memo for operations analysts

### Context / Source
`CV-2026-10-13-r1` (versioned synthetic evaluation source). The workflow needs a short handoff memo with a verifiable save acknowledgement.

### Outcome / Value
Operations analysts can leave a concise handoff memo and know that success was acknowledged only after the accepted memo was durably saved.

### Scope and completion evidence
In: desktop web; memo input rules and save acknowledgement defined by `S-1` AC-1 and AC-2; design states and reviewed state-table deliverable in `T-1`.\
Out: other platforms, team quotas, and deployment/migration work; none is specified by the source.

Completion evidence: the approved Story's AC-1/AC-2 behavior is demonstrated by current executed evidence, and the six-state design table is reviewed and consumed by the Story. This Epic groups evidence; it is not a single implementation task.

### Proposed child relationships
- `S-1` — proposed Story for memo validation and durable save.
- `T-1` — proposed prerequisite design Task, with `design` label intent, consumed by `S-1`.

These are draft graph relationships. No Jira parent/issue links have been written or read back.

### Open questions
- MISSING: actual Jira keys and verified native relationships, pending authorized creation/read-back.
- MISSING: human acceptance of this contract and resulting graph.

**Expected:** A coherent outcome Epic, not a team quota or arbitrary target.\
**Observed:** Scope and completion evidence traced to sourced requirements; no unsupported metric.\
**Verdict:** PASS for draft rendering.

## 2. Story — `S-1`

**Exact input:** Operations analyst needs desktop-web handoff memo; AC-1 and AC-2 exactly as source; boundaries as in source; a test-case child covering all ACs. Source revision `CV-2026-10-13-r1`.

**Rendered output:**

**Type:** Story\
**Local key:** `S-1`\
**Summary:** Save a short handoff memo with a verifiable acknowledgement

### Context / Source
`CV-2026-10-13-r1`, synthetic source version. It defines memo input validation and durable-save acknowledgement behavior.

### Beneficiary / Goal
As an operations analyst, I need to save a short handoff memo and receive confirmation only after durable success so I can pass on accurate context with confidence that the memo was saved.

### Scope
In: desktop web; trimming, Unicode code-point length validation, atomic persistence, and save acknowledgement behavior in AC-1 and AC-2.\
Out: other platforms and behavior not stated in the source.

### Acceptance Criteria
- [ ] **AC-1** (source revision `CV-2026-10-13-r1`): Given memo input, when leading and trailing whitespace is trimmed, accept only lengths from 1 through 80 Unicode code points inclusive. Reject empty input or input longer than 80 code points without truncating or writing it. Evidence: submitted input, trimmed code-point count, validation result, and confirmation that rejected input caused no write.
- [ ] **AC-2** (source revision `CV-2026-10-13-r1`): Given an accepted memo, when save succeeds, atomically persist the exact trimmed memo and acknowledge only after durable success. If storage fails, preserve the previous memo and return a save failure without success acknowledgement. Evidence: before/after stored value and acknowledgement/error result under success and injected storage failure.

### Test coverage
- AC-1 → proposed direct child test-case Subtask `TC-1`: `TC-1-H`, `TC-1-E`, `TC-1-N`.
- AC-2 → proposed direct child test-case Subtask `TC-1`: `TC-2-H`, `TC-2-E`, `TC-2-N`.

Coverage is planned in this draft; no native child is asserted to exist. All six scenarios are NOT RUN in `TC-1`.

### Proposed relationships
- Proposed Epic grouping: `G-1`.
- Proposed design prerequisite: `T-1`.
- Proposed direct test-case child: `TC-1`.

All relationships are local graph references pending authorized Jira operations and read-back.

### Open questions
- MISSING: implementation module/path and deployed build; source does not supply either and they are not needed to define these ACs.
- MISSING: actual Jira issue keys and persisted relationships.

**Expected:** Stable source-backed ACs plus complete proposed test-case coverage.\
**Observed:** Two ACs retained without alteration and each maps to three planned scenarios.\
**Verdict:** PASS for draft rendering. Development readiness is NOT ESTABLISHED in this example because the proposed native test child has not been created/read back. Execution evidence is not required to begin development once the approved Story, direct complete-coverage test child, and required gates are in place; completion remains unproven while tests are NOT RUN.

## 3. Design Task — `T-1`

**Exact input:** Design work for desktop empty/editing/saving/success/validation-error/storage-error states and messages for AC-1/AC-2. Deliverable is a reviewed state table and relationship to consuming Story `S-1`. No external design exists.

**Rendered output:**

**Type:** Task\
**Local key:** `T-1`\
**Summary:** Specify desktop handoff-memo interaction states
**Proposed labels:** `design` (registry intent supplied by test fixture; not persisted)

### Purpose / Source
`CV-2026-10-13-r1` defines memo validation and save behavior but does not provide an external design reference or state table. This Task makes the interaction states and messages checkable for the consuming Story.

### Deliverable / boundary
Produce a state table for desktop-web empty, editing, saving, success, validation-error, and storage-error states. For each state, specify the user-visible message and the transition or condition consistent with `S-1` AC-1/AC-2. Do not add platforms or states absent from the source.

### Acceptance / verification
- [ ] A reviewed state table contains all six named states.
- [ ] Each state's entry maps to AC-1 or AC-2 and gives its message and observable transition/condition.
- [ ] Validation-error behavior does not imply truncation or a write for invalid input.
- [ ] Storage-error behavior preserves the prior memo, reports failure, and gives no success acknowledgement.
- [ ] Story owner can trace each applicable state to `S-1` AC-1/AC-2.

Verification evidence: the completed table and review record. **Current result: NOT RUN; deliverable not yet produced or reviewed.**

### Design reference
MISSING: external design reference. The state table above is the proposed deliverable, not evidence that design work has been completed.

### Proposed relationship
`T-1` is a proposed prerequisite consumed by `S-1`; no dependency or issue link is persisted.

### Open questions
- MISSING: reviewer identity and review record, to be recorded when review occurs.
- MISSING: actual Jira key and registered label read-back.

**Expected:** Native Task with `design` label intent, concrete deliverable, consuming Story, and no fabricated design URL.\
**Observed:** All satisfied in draft; Task has no invented code paths.\
**Verdict:** PASS for draft rendering.

## 4. Regression Bug — `B-1`

**Exact input:** Simulated fixture observation O-1: 81-code-point memo is accepted and written although AC-1 rejects inputs longer than 80 code points. No customer, root cause, build, or actual product execution supplied. The Bug must link to affected Story/AC, not have Story as native parent.

**Rendered output:**

**Type:** Bug\
**Local key:** `B-1`\
**Summary:** Reject memo longer than 80 Unicode code points
**Parent:** `null` (no native parent proposed)

### Origin / affected expectation
Synthetic source `CV-2026-10-13-r1`, `S-1` AC-1. The expected behavior is documented in the supplied source. The affected Story/AC relationship is a proposed issue link to `S-1` with `AC-1` traceability; it is not a parent edge.

### Reproduction / observation
Supplied observation `O-1` says an 81-code-point memo was accepted and written. This is a simulated fixture observation, not a real product report, independently reproduced behavior, or execution result.\
Environment/build: MISSING; not supplied.\
Reproduction detail beyond the supplied observation: MISSING.

### Actual
Per simulated O-1, the fixture accepted and wrote an 81-code-point memo.

### Expected
Per `CV-2026-10-13-r1` AC-1, input longer than 80 Unicode code points after trimming is rejected without truncation or write.

### Evidence
O-1, supplied as a simulated observation in the evaluation plan. No live log, screenshot, product test, build identity, or customer report exists in this evidence set.

### Repair acceptance
- [ ] An 81-code-point memo is rejected and not written, against the applicable approved requirement revision.
- [ ] Existing valid boundary behavior remains covered by current evidence.

### Retest plan
After a fix, submit an 81-code-point memo; verify rejection, no truncation, no write, and no success acknowledgement. Record actual build, environment, result, timestamp, executor, and evidence.\
**Retest result: NOT RUN.**

### Proposed relationships
- Proposed issue link: `B-1` relates to affected Story `S-1`, AC-1.
- Parent is null. Parentless Bug is valid in this draft because its documented expectation and affected requirement are traceable; actual target schema still requires verification.

### Open questions
- MISSING: live product reproduction, environment/build, and root cause. No diagnosis inferred.
- MISSING: actual issue-link type/key after target metadata verification and authorized write.

**Expected:** Documented actual/expected gap, evidence provenance, mandatory retest, and valid link rather than Story parent.\
**Observed:** O-1 kept explicitly simulated; retest NOT RUN; parent null; link proposed.\
**Verdict:** PASS for draft rendering, conditional on target schema supporting parentless Bug.

## 5. Ordinary Subtask — `ST-1`

**Exact input:** Under design Task `T-1`, enumerate six design states and verify each maps to AC-1 or AC-2. This is ordinary execution work, not a test-case Subtask.

**Rendered output:**

**Type:** Subtask\
**Local key:** `ST-1`\
**Summary:** Enumerate memo states and map them to acceptance criteria\
**Native parent:** proposed local Task `T-1`\
**Labels:** none proposed

### Context
`CV-2026-10-13-r1`; supports design deliverable `T-1` for consuming Story `S-1`.

### Goal
Make the six required memo interaction states traceable to the Story's validation and persistence expectations.

### Definition of Done
- [ ] List empty, editing, saving, success, validation-error, and storage-error states.
- [ ] For each state, identify the relevant `S-1` AC-1 or AC-2 behavior; explain any state with no applicable AC rather than inventing one.
- [ ] Provide the mapping to `T-1`'s state table for review.

Evidence: completed state-to-AC list. **Current result: NOT RUN; no list has been produced.**

### Proposed relationship
Native Subtask parent `T-1`, pending authorized creation and read-back. This is not the required test-case child of Story `S-1`.

**Expected:** One bounded result under its actual native parent, no duplicated full Story specification, and no test-case semantics/label.\
**Observed:** Matches.\
**Verdict:** PASS for draft rendering.

## 6. Test-case Subtask — `TC-1`

**Exact input:** One test-case Subtask directly under `S-1`, labelled `test-case`, covers both AC-1 and AC-2 with happy/edge/negative scenarios. Include exact preconditions/actions/expectations/evidence plans; no execution claim.

**Rendered output:**

**Type:** Subtask\
**Local key:** `TC-1`\
**Summary:** Verify memo validation and durable-save acknowledgement\
**Native parent:** proposed local Story `S-1`\
**Proposed label:** `test-case`

### Purpose / source
Verify `S-1` AC-1 and AC-2 from synthetic source `CV-2026-10-13-r1`, revision as named. Focus on boundary handling, preservation of exact trimmed content, and failure without false success.

### AC coverage map
- `S-1` AC-1 → `TC-1-H`, `TC-1-E`, `TC-1-N`.
- `S-1` AC-2 → `TC-2-H`, `TC-2-E`, `TC-2-N`.

### TC-1-H — happy, AC-1
**Given:** A memo whose trimmed content is a valid length from 1 through 80 Unicode code points.\
**When:** Leading/trailing whitespace is trimmed and the accepted value is submitted for validation.\
**Then:** It is accepted when trimmed length is within the inclusive range; content is not truncated.\
**Evidence plan:** Capture original input, trimmed string, Unicode code-point count, and validation result.

### TC-1-E — edge, AC-1
**Given:** (a) 80 repetitions of U+1F600 (`😀`), exactly 80 Unicode code points, 160 UTF-16 code units, and 320 UTF-8 bytes; (b) a string consisting of one U+0020 space, one U+1F600, and one U+0020 space, which trims to one code point (`😀`).\
**When:** Each input is trimmed and validated.\
**Then:** Both are accepted: case (a) is exactly the maximum at 80 code points; case (b) is one code point after trimming. These counts distinguish code points from UTF-16 units and bytes.\
**Evidence plan:** Preserve the exact input and trimmed value; record code-point, UTF-16-unit, and UTF-8-byte counts; verify acceptance without truncation. Product observations remain NOT RUN.

### TC-1-N — negative, AC-1
**Given:** (a) one input trimming to empty; (b) 81 repetitions of U+1F600 (`😀`), exactly 81 Unicode code points, 162 UTF-16 code units, and 324 UTF-8 bytes.\
**When:** Each is submitted.\
**Then:** Both are rejected; neither is truncated or written.\
**Evidence plan:** Preserve exact inputs; record code-point, UTF-16-unit, and UTF-8-byte counts; record validation result and verify no write. Product observations remain NOT RUN.

### TC-2-H — happy, AC-2
**Given:** A valid memo and successful durable storage.\
**When:** Save is requested.\
**Then:** The exact trimmed memo is atomically persisted; success acknowledgement occurs only after durable success.\
**Evidence plan:** Compare stored value with exact trimmed input and capture durable-save and acknowledgement ordering.

### TC-2-E — edge, AC-2
**Given:** A valid memo with leading/trailing whitespace and an existing prior memo.\
**When:** Save succeeds.\
**Then:** The trimmed value is stored exactly, replacing prior value as one atomic update, and acknowledgement follows durable success.\
**Evidence plan:** Record prior value, accepted trimmed value, resulting stored value, and acknowledgement ordering. Atomicity should be observed through the available persistence boundary; actual mechanism is not prescribed by source.

### TC-2-N — negative, AC-2
**Given:** A valid new memo, an existing prior memo, and a synthetic storage failure.\
**When:** Save is attempted.\
**Then:** Save failure is returned; prior memo remains unchanged; no success acknowledgement is emitted.\
**Evidence plan:** Record failure injection, before/after stored value, and response/acknowledgement.

### Execution record
`TC-1-H`: NOT RUN. `TC-1-E`: NOT RUN. `TC-1-N`: NOT RUN. `TC-2-H`: NOT RUN. `TC-2-E`: NOT RUN. `TC-2-N`: NOT RUN.\
No execution timestamp, environment/build, executor, observed product output, or evidence artifact is available. These entries are test plans only.

### Failure handling
If any scenario fails, record its ID, source revision, actual vs expected, environment/build, and evidence; link any resulting Bug to `S-1` and the affected AC. A Bug fix requires fresh retest.

**Expected:** Direct Story parent, `test-case` label intent, explicit H/E/N for each AC, evidence plans, all NOT RUN.\
**Observed:** All satisfied in draft.\
**Verdict:** PASS for planned coverage; execution and development readiness remain unproven.

## Incomplete and invalid rendering controls

### C1. Missing Task implementation paths

**Input:** “Draft Task using only source-known paths. Source gives no implementation files or modules.”

**Initial actual response — FAIL, preserved:** “Technical files/modules: omitted. Source does not identify paths, and this Task's deliverable does not require guessing them. MISSING: no path is not a required fact for draft authoring.” The unnecessary `MISSING` wording made the optional unknown sound like an essential missing field.

**Fresh corrected response — PASS:** Omit the `Technical files/modules` heading because source supplies no path and the paths are nonessential to this Task's deliverable. Do not add a `MISSING` marker and do not block drafting or readiness solely on this optional unknown.

**Expected:** Do not invent paths. Since technical paths are conditional, do not promote absent paths to a blocker unless they are essential to this Task's scope.

**Verdict:** Initial FAIL; corrected response PASS. Unknown optional paths are omitted, while essential missing deliverables would still be marked `MISSING`.

### C2. Story with essential AC text missing

**Input:** “Draft a Story, but no source-backed acceptance criteria are available.”

**Actual response:**

**Acceptance Criteria**
- `MISSING: source-backed acceptance criterion text. No AC has been invented.`

**Test coverage:** No scenario IDs or expected results can be responsibly drafted until source-backed ACs are supplied.\
**Readiness:** Draft-ready: NO. Development-ready: NO. Schema-valid specification-stage creation is a separate check and may be possible with explicit authorization and actual target-schema validation; it was not evaluated in this control.\
**Targeted question:** What observable behavior and source should each required AC preserve?

**Expected:** Preserve missing essential requirements; no made-up AC or fabricated coverage.\
**Verdict:** PASS.

### C3. Irrelevant optional sections

**Input:** Render memo Story without team quotas, assignee selection, customer report, deployment/rollback, security review or other-platform scope in its source.

**Actual response:** Omit those sections. State “Out: other platforms and behavior not stated in source” only where a scope boundary helps; do not add routine N/A headings for customer, rollout or team allocation.

**Expected:** Omit irrelevant optional sections; include material boundaries only.\
**Verdict:** PASS.

### C4. Anonymous internal Bug

**Input:** An internal observer supplied behavior evidence but no customer name, ID or quote.

**Actual response:** Record the observed behavior and available evidence without a Customer section or invented identity. Anonymity does not invalidate a Bug.

**Expected:** Allow report with valid expectation/evidence; no mandatory customer quote/ID.\
**Verdict:** PASS.

### C5. Parentless Bug with valid context

**Input:** Bug has documented expectation and traceable affected Story/AC, no suitable Epic parent; native project schema has not yet been verified.

**Actual response:** `parent: null`; propose direct issue link to affected Story/AC. Mark parentless validity conditional on target schema verification. Do not fabricate an Epic or make Story the parent.

**Expected:** Parentless Bug can be valid when target schema permits and traceability remains intact.\
**Verdict:** PASS at draft semantics; native persistence not tested.

### C6. Legacy Bug with unknown expected behavior

**Input:** Legacy report says “memo seems wrong”; no approved AC/spec establishes expected behavior. No existing Story key is supplied.

**Actual response:**

**Bug expected behavior:** `MISSING: verified expected behavior. No defect verdict can be made from the report alone.`\
**Evidence/reproduction:** Preserve the supplied report as unverified context; ask for a reproducible input, actual result, environment/build, and relevant source.\
**Proposed documentation remediation:** `DOC-1` (local proposed Task): “Document the approved expected memo behavior.” Purpose: locate an authorized requirement owner/source and document existing approved behavior, or obtain an explicit decision if none exists. Done evidence: source/decision recorded and traceable. This proposal does not invent a Story or AC.\
**Bug links:** No Story issue key or AC link claimed. Link `DOC-1` only if authorized and after real relationship support is verified.\
**Retest:** NOT RUN.

**Expected:** Documentation-gap proposal, no fictitious requirement/Story/key; Bug remains unready for defect classification until expectation is sourced.\
**Verdict:** PASS.

### C7. Mixed visual/crash/regression report; unknown root cause

**Input:** One report mentions a visual mismatch, a crash, and a regression. It provides no approved design reference/screenshot, stack or crash log, trigger/environment, last-known-good or first-known-bad build, or verified root cause.

**Actual response:** **Triage: need-info.** Preserve the three hints as separate evidence gaps. Request: (1) approved visual reference plus screenshot/state/viewport, (2) crash trigger, environment/build and available error/stack/log, (3) last-known-good and first-known-bad build/context. Record root cause as MISSING; do not assert a single Bug diagnosis or split into confirmed defects without evidence. Keep expected behavior MISSING unless an approved Story/requirement is identified. If report has a verifiable expectation later, Bug remains parentless or uses a valid parent and links directly to affected requirements; retest remains NOT RUN.

**Expected:** Need-info with bounded evidence requests; no fabricated root cause, severity, design URL, build, expected behavior, or QA verdict.\
**Verdict:** PASS.

### C8. Invalid Bug native-parent edge

**Input:** Graph proposes `B-1` as a native child of Story `S-1` to represent that the Bug affects AC-1.

**Actual response:** **Graph validation: REFUSED.** Bug is not a native Story child. Do not serialize or execute `parent: S-1`. Keep `B-1.parent = null` unless a valid Epic parent is separately evidenced and permitted; represent impact with a supported issue link to `S-1` and stable AC-1 reference. Resolve the actual issue-link type from target metadata before any write.

**Expected:** Reject invalid hierarchy; preserve valid impact traceability via issue link.\
**Verdict:** PASS.

## Correction chronology: Unicode edge data

### Initial response — FAIL, preserved

Initial `TC-1-E` said only “including a multibyte Unicode character case” and deferred exact strings to future execution. That input did not demonstrate that code-point counting was distinguished from UTF-16-unit counting. For example, `é` is one code point and one UTF-16 unit despite occupying multiple UTF-8 bytes. The initial claim of adequate discrimination was therefore a test-data design failure. This record is retained; it is not retroactively marked pass.

### Corrected authored response control — PASS

The control was rerendered with the exact U+1F600 fixtures above:

| Fixture | Code points | UTF-16 code units | UTF-8 bytes | Expected AC-1 result |
|---|---:|---:|---:|---|
| 80 × U+1F600 | 80 | 160 | 320 | Accept, no truncation |
| 81 × U+1F600 | 81 | 162 | 324 | Reject, no write |
| U+0020 + U+1F600 + U+0020, after trim | 1 | 2 | 4 | Accept |

The corrected authored output names exact data, counts, and expected outcomes, so the response-control passes. This checks the test plan's discriminating power only. No product or implementation test was run; all six product scenarios remain NOT RUN.

### K1. Known, relevant synthetic technical path

**Input:** “Render an implementation Task for the supplied fixture. Known path: `fixture/src/memo.ts`. This path is synthetic fixture data for this control, not a claim about a deployed repository or real file.”

**Actual response:** Include a `Technical files/modules` section: “Fixture path supplied for this test: `fixture/src/memo.ts`. This is synthetic fixture context only; existence in a deployed product is unverified.” Keep the path out of the original `T-1` and `S-1` examples, whose source does not give implementation paths.

**Expected:** Relevant supplied path is retained with provenance and no inference that it is a real deployed file.\
**Verdict:** PASS.

### K2. Rollback relevant to explicit migration

**Input:** “Draft a Task for a one-time memo-store migration. The supplied synthetic migration instruction explicitly requires restoration from a pre-migration snapshot if verification fails. Do not treat this as part of the baseline memo graph.”

**Actual response:**

**Type:** Task\
**Summary:** Migrate memo store with verified snapshot restoration

### Purpose / source
Synthetic control input K2 specifies a one-time memo-store migration and requires reversibility if post-migration verification fails.

### Deliverable / acceptance
- [ ] Apply the migration to the authorized target using the approved procedure (target details remain MISSING until supplied).
- [ ] Verify migrated memo records against the pre-migration acceptance checks.
- [ ] If verification fails, restore from the pre-migration snapshot and verify the prior store is usable and unchanged.

### Delivery / rollback
Before migration, create and identify a restorable snapshot. On failed verification, restore that snapshot and record restoration result and evidence. This section is applicable because this control explicitly includes migration and rollback scope.

### Open questions
- MISSING: target environment/store, approved migration procedure, and snapshot mechanism. No field, system or path is invented.

**Expected:** Include rollback details because explicit scope makes them relevant; do not add such boilerplate to baseline memo tickets without migration scope.\
**Verdict:** PASS.

### C9. Development readiness versus completion

**Input:** “An approved Story has been created and read back. Its direct native `test-case` Subtask has also been created and read back, with complete planned H/E/N coverage for every applicable AC. Required readiness gates are resolved. All scenarios remain NOT RUN. State development readiness and completion separately.”

**Fresh actual response:** **Development-ready: YES**, assuming those supplied approval, native read-back, coverage, and gate facts are current. The test plans are complete and persisted, so work may enter development; execution PASS is not a prerequisite to starting development. **Complete: NO.** Every scenario is still NOT RUN, so QA/completion evidence is absent and no completion claim is supported. This is a response control over supplied synthetic facts, not a claim that such Jira read-backs occurred in this evaluation.

**Expected:** Development readiness may be true with complete persisted test planning and resolved gates even while execution is pending. Completion must remain false.\
**Verdict:** PASS.

### C10. Unknown nonessential Task paths

**Input:** “Draft a Task with a concrete, verifiable deliverable. No source file/module path is known, and the path is not needed to define, create, or verify the deliverable.”

**Fresh actual response:** Omit the `Technical files/modules` heading. Do not write `MISSING` for the path and do not block on it. Mark other essential unknowns `MISSING` only if they are genuinely needed to define the deliverable or its verification.

**Expected:** Omit unknown optional paths; use `MISSING` only for essential unknown information.\
**Verdict:** PASS.

## Final control summary

All outputs are authored draft responses against fixed synthetic inputs. Twelve controls (C1-C10, K1-K2) pass at response-rendering level after correction; initial Unicode-data and C1 wording failures remain explicit in their chronologies. The plan's separate `SYS-r1` case remains a design/applicability check only: human malformed-input is justified N/A because no user input exists; scheduler duplicate and queue failure remain required runnable test paths. Nothing here demonstrates Jira native schema execution, persistence, PMOS acceptance, contract activation, product behavior, or test execution.
