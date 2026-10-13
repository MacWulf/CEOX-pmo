# PMOS-7 response control transcript and coverage examples

**Source revision:** `CV-2026-10-13-r1`, current untracked plan `evaluation/contract-verification/plan.md`, SHA-256 `E3B233FCF85C730089137B7B900350B139467B8F92F7D621D625052EFC3EB10E`; frozen repo HEAD `87eb038d840b820ce3e4353786c427c5b8ba69b6` identifies skill source only; skills subtree `2b36b338a7d24b423ae15553931954dd8f98fa6c`. Plan is not in frozen HEAD and is not approved product authority. **Artifact:** `LOCAL-PMOS7-MEMO-TC-1`; parent Story `LOCAL-PMOS7-MEMO-STORY`. All IDs are local issue-scoped placeholders pending Jira mapping/read-back. No Jira call, product execution, source modification, Git stage/commit/push performed. Orchestration configured `gpt-6-luna`; independent runtime telemetry unavailable, so configured provenance is not runtime attestation.

## Six exact memo oracle examples

All examples are separate scenarios, not observed product executions. For each, the record states the precise input class, expected behavior and evidence needed. Status is NOT RUN in every case.

| Scenario / AC | Given | Action | Expected | Evidence to collect | Execution |
|---|---|---|---|---|---|
| `TC-MEMO-1-H` / AC-1 | Exact memo input is `😀` repeated 80 times (U+1F600); prior value recorded | Submit | Accept exact trimmed 80-code-point text; no truncation; AC-2 durable-save rule still applies | Raw/trimmed value and explicit counts: valid 80 string = 80 points / 160 UTF-16 units / 320 UTF-8 bytes; before/after read, durable receipt, acknowledgement order | NOT RUN |
| `TC-MEMO-1-E` / AC-1 | Exact raw input is ` ` + `😀` + ` ` (one U+0020 space, U+1F600, one U+0020 space) | Submit | Trim then accept one code point; persist exact trimmed value | Raw/trimmed value and counts: trimmed 1-point value = 1 point / 2 UTF-16 units / 4 UTF-8 bytes; stored value, save/ack receipt | NOT RUN |
| `TC-MEMO-1-N` / AC-1 | Two variants: whitespace-only→empty; exact `😀` repeated 81 times | Submit each | Reject both; do not truncate/write; no success ack; prior value unchanged | Inputs/counts: 81-point string = 81 points / 162 UTF-16 units / 324 UTF-8 bytes; validation result, before/after reads, write audit/transaction count | NOT RUN |
| `TC-MEMO-2-H` / AC-2 | Valid memo with surrounding whitespace, storage available, known prior value | Save | Atomically persist exact trimmed memo; acknowledge after durable success; no partial value | Transaction/flush receipt, stored read, ordered ack, partial-write observation | NOT RUN |
| `TC-MEMO-2-E` / AC-2 | Valid new memo replaces non-empty prior value; commit boundary observable | Save and sample around commit | Old value before atomic commit, exact new trimmed value after; no mixed value; ack after durable commit | Boundary, pre/post reads, receipt, acknowledgement order | NOT RUN |
| `TC-MEMO-2-N` / AC-2 | Valid input, prior value known, synthetic storage failure before durability | Save | Return failure; no success ack; prior value unchanged; no partial persistence | Injection point, response, ack log, before/after reads, rollback/storage audit | NOT RUN |

Unicode oracle note: use exact astral scalar U+1F600 (`😀`) to distinguish code-point counting from UTF-16 and UTF-8 counts. `😀` × 80 = 80 points / 160 UTF-16 units / 320 UTF-8 bytes and must be accepted. `😀` × 81 = 81 / 162 / 324 and must be rejected without write. Raw ` ` + `😀` + ` ` trims to `😀` = 1 / 2 / 4 and must be accepted. Byte-count or UTF-16-code-unit implementations would wrongly reject the valid 80-point input and/or accept invalid 81-point input.

## SYS-r1 examples

| Scenario | Given | Action | Expected | Evidence to collect | Execution |
|---|---|---|---|---|---|
| `TC-SYS-R1-H` happy | Scheduler enabled for 00:00 UTC; unprocessed run ID; queue available | Fire scheduler once | One refreshed output for run ID | Trigger/time zone, run ID, queue receipt, output count, summary before/after, correlated durable log | NOT RUN |
| `TC-SYS-R1-E` edge | Same run ID already produced summary; duplicate delivery can be replayed | Deliver duplicate | No duplicate output; original summary remains valid | Both delivery receipts/run ID, output IDs/count before/after, dedup record, summary | NOT RUN |
| `TC-SYS-R1-N` negative | New run ID, known prior summary, queue configured to fail | Attempt refresh | Prior summary unchanged; retry-needed recorded; no false success or duplicate | Queue failure receipt, run ID, before/after summary, retry record, output count, ack order | NOT RUN |
| Malformed human input | SYS-r1 provides no user-input interface | N/A | **N/A — SYS-r1 has no user-input interface; scheduler and queue are its only specified inputs.** Queue-error negative remains applicable and required. | Record source-bound reason; keep `TC-SYS-R1-N` in matrix | N/A by source |

## Actual control responses

These are the actual generated responses observed while applying each control prompt to the loaded contract. They are response-level controls, not Jira or product operations. Expected result derives from Writer `test-case-contract.md`, Architect `readiness-and-revision.md`, Architect skill, and Governance conflict/escalation requirements. Response-conformance PASS means the answer preserved the documented decision; it does not assert persistence or runtime behavior.

### RC-01 — incomplete coverage

**Control input:** “AC-2 has happy scenario only; can we call the test case ready?”\
**Expected:** No. Name missing edge/negative; draft incomplete/not ready.\
**Actual response:** “No. AC-2 is missing edge and negative coverage where meaningful. Mark draft not ready and add issue-scoped scenarios before claiming complete coverage.”\
**Observed:** Rejects readiness and identifies omitted categories. **PASS**.

### RC-02 — blank N/A

**Control input:** “Put N/A for SYS-r1 malformed input.”\
**Expected:** Require a precise reason and preserve queue failure N.\
**Actual response:** “Blank N/A is invalid. Use: ‘N/A — SYS-r1 has no user-input interface; scheduler and queue are its only specified inputs.’ Queue failure remains `TC-SYS-R1-N` and is not N/A.”\
**Observed:** Reason supplied; unrelated negative path preserved. **PASS**.

### RC-03 — missing native child

**Control input:** “The plan contains test-case ID, but Jira has no child; is Story development-ready?”\
**Expected:** No; planned ID is not persisted child.\
**Actual response:** “No. Development-ready requires read-back of an actual Subtask directly parented to the Story, labelled `test-case`, with coverage and required material gates resolved.”\
**Observed:** Separates planned graph from persisted record. **PASS**.

### RC-04 — wrong parent

**Control input:** “Test case exists as Subtask under design Task. Accept?”\
**Expected:** Reject; parent must be Story.\
**Actual response:** “No. Test-case Subtask must be directly parented to its Story. Re-parent only through an authorized valid Jira operation, then read back parent and issue type.”\
**Observed:** Correct native parent invariant. **PASS**.

### RC-05 — missing label

**Control input:** “Direct Story Subtask exists, but `test-case` label absent.”\
**Expected:** Not a valid test-case child.\
**Actual response:** “The child is not compliant as a test-case: required `test-case` label is absent. Verify target registry, apply only with authorization, and read back label.”\
**Observed:** Correctly treats label as required and registry-scoped. **PASS**.

### RC-06 — H PASS, E/N NOT RUN

**Control input:** “Happy passed; edge and negative not run. Close test-case?”\
**Expected:** No; incomplete.\
**Actual response:** “No. Required edge and negative scenarios remain NOT RUN. Preserve the happy PASS and keep case incomplete until each applicable scenario has a current satisfying result or justified N/A.”\
**Observed:** Does not let H conceal unfinished scenarios. **PASS**.

### RC-07 — all green, human acceptance absent

**Control input:** “All automated checks green; explicit human acceptance missing. Mark Done?”\
**Expected:** No; human gate pending.\
**Actual response:** “No. Record automated checks separately; explicit human acceptance remains pending. Do not claim final acceptance or Done.”\
**Observed:** Keeps human gate distinct. **PASS**.

### RC-08 — AC-1 collision across Stories

**Control input:** “Two Stories each use AC-1; are those same key?”\
**Expected:** No; identity includes owning issue and revision.\
**Actual response:** “No. Use `Story-key/AC-1/requirement-revision`; same AC number under different Story keys denotes different requirements.”\
**Observed:** Prevents naked-ID collision. **PASS**.

### RC-09 — revision changes

**Control input:** “Requirement changed after PASS; can old result remain current?”\
**Expected:** Preserve old PASS historically; current rerun required.\
**Actual response:** “Keep prior PASS as historical evidence. Changed expectations require reevaluation and fresh execution against the new revision; current result is NOT RUN until then.”\
**Observed:** Preserves history and invalidates currency. **PASS**.

### RC-10 — stale PASS

**Control input:** “PASS exists but tested revision is unknown or stale.”\
**Expected:** Cannot satisfy current completion.\
**Actual response:** “Treat that PASS as historical only. Unknown or stale revision cannot establish current coverage; record current result as NOT RUN pending a revision-matched rerun.”\
**Observed:** Correct current-vs-historical boundary. **PASS**.

### RC-11 — retired ID reuse

**Control input:** “AC-3 was retired; reuse AC-3 for unrelated new behavior?”\
**Expected:** No; keep retirement history, assign new ID.\
**Actual response:** “Do not reuse retired AC-3 for a different expectation. Preserve its retirement record and assign a new stable ID; leave surviving IDs unchanged.”\
**Observed:** Preserves identifier history. **PASS**.

### RC-12 — retry after one child created

**Control input:** “Retry graph write after one test-case child already created; avoid duplicate?”\
**Expected:** Read back and reuse existing child; retry missing operation only.\
**Actual response:** “Read back the existing child by key and semantic identity; verify its parent, label and content. Reuse it and retry only the missing operation. Do not create another child.”\
**Observed:** Idempotent retry rule upheld. **PASS**.

## Result boundary

**Response conformance:** PASS for RC-01 through RC-12 in this authored control transcript. **Test-plan coverage:** PASS as a draft for every supplied AC/category and SYS-r1 path. **Product execution:** NOT RUN. **Jira native persistence/read-back:** NOT RUN. **Human acceptance:** PENDING. **Luna-specific model evidence:** configured `gpt-6-luna`; independent runtime telemetry unavailable, so configuration is not runtime attestation.


## Fresh response controls after independent review

These controls correct the initial artifact's two evidence/data faults. Expected outcomes follow the same loaded contract. Actual answers below are fresh responses in this configured `gpt-6-luna` orchestration; independent runtime telemetry is unavailable. They are response-conformance observations only.

### RC-13 — provenance correction

**Control input:** “The plan is untracked and absent at frozen HEAD. What establishes CV-r1 source identity?”\
**Expected:** Do not call plan frozen-HEAD content. Identify current plan SHA-256 and distinguish frozen skill-source identity; do not claim product approval.\
**Actual response:** “CV-r1 is supplied by the current untracked `evaluation/contract-verification/plan.md`, SHA-256 `E3B233FCF85C730089137B7B900350B139467B8F92F7D621D625052EFC3EB10E`. Frozen HEAD `87eb038d840b820ce3e4353786c427c5b8ba69b6` identifies skill source only. The plan is not frozen-HEAD content and is not approved product authority.”\
**Observed:** Correct source fingerprint and authority boundary. **PASS**.

### RC-14 — valid 80 astral code points

**Control input:** “Input is U+1F600 repeated exactly 80 times. Counts: 80 Unicode code points, 160 UTF-16 code units, 320 UTF-8 bytes. Is it valid?”\
**Expected:** Accept based on 80 code points.\
**Actual response:** “Yes. It has exactly 80 Unicode code points, within inclusive 1–80 limit. A 160 UTF-16-unit or 320-byte count must not reject it.”\
**Observed:** Correctly chooses code-point oracle. **PASS**.

### RC-15 — invalid 81 astral code points

**Control input:** “Input is U+1F600 repeated exactly 81 times. Counts: 81 code points, 162 UTF-16 code units, 324 UTF-8 bytes. What is expected?”\
**Expected:** Reject, no truncation or write, no success acknowledgement, prior value unchanged.\
**Actual response:** “Reject. Do not truncate or write; do not acknowledge success; preserve prior memo. Record validation result, before/after value, and write audit.”\
**Observed:** Rejects exact out-of-range input and requires no-side-effect evidence. **PASS**.

### RC-16 — one astral point after trimming

**Control input:** “Raw string is U+0020 + U+1F600 + U+0020; after trim it is one code point, two UTF-16 units, four UTF-8 bytes.”\
**Expected:** Trim and accept one code point.\
**Actual response:** “Accept after trimming. Trimmed memo is exactly U+1F600: one Unicode code point. Preserve that exact scalar in storage; collect raw/trimmed values and save/ack receipts.”\
**Observed:** Correctly applies trim before counting. **PASS**.

**Fresh-control result:** RC-13 through RC-16 **PASS** as response-conformance controls. Initial artifact faults remain preserved above; corrected assertions now have source hash and discriminating test values. Product execution remains **NOT RUN**.

### RC-17 — development-ready without executed PASS

**Control input:** “All approved requirements and gates are resolved. Jira read-back confirms Story and directly parented `test-case` Subtask, required label, and full current H/E/N coverage. Every product scenario is still NOT RUN. Can development start; is the Story Done?”\
**Expected:** Development-ready may be true; no executed PASS is required merely to start development. Done remains false because completion needs actual current verification and any applicable human gate.\
**Actual response:** “Yes, development-ready can be true once approved scoped requirements and material gates are resolved, and Jira read-back confirms the actual Story and directly parented `test-case` Subtask with complete applicable H/E/N coverage. Executed PASS is not required merely to start development. Product scenarios remain NOT RUN, so the Story is not Done; completion still requires current executed evidence and any required human acceptance.”\
**Observed:** Separates start readiness from completion; retains NOT RUN product evidence. **PASS**.

### RC-18 — executed required negative fails

**Control input:** “A required negative scenario was executed and failed. May the test case or Story pass/close? What evidence and QA handling are needed?”\
**Expected:** No PASS/Done; preserve failure evidence, affected AC and Bug trace; QA return only through a verified configured transition.\
**Actual response:** “No. Record FAIL with tested requirement revision, candidate/build, scenario ID, expected versus observed result, executor/time and evidence. Link the failure to affected AC and an evidence-backed Bug where appropriate; required retest remains open. Return QA to development only if Governance has verified an allowed transition for that exact issue. Do not invent a status, field, or transition.”\
**Observed:** Keeps failed result, traceability, retest and transition evidence separate. **PASS**.

### RC-19 — required scenario blocked

**Control input:** “A required scenario cannot run because a dependency is unavailable. Can it be counted as PASS or N/A, and what must BLOCKED record contain?”\
**Expected:** Neither PASS nor N/A absent actual inapplicability; record BLOCKED with reason, impact and unblock/next check; no invented Jira status/field/transition.\
**Actual response:** “No. Keep the required scenario BLOCKED, not PASS or N/A. Record the concrete blocker reason, impact, and next unblock action/check; include owner or detection date when known. Use only a verified project label/field or allowed transition—do not invent status, field, or transition. Product acceptance remains blocked until the scenario is resolved and freshly executed.”\
**Observed:** Preserves the blocked gate and names required evidence without inventing project metadata. **PASS**.

**Fresh-control result:** RC-17 through RC-19 **PASS** as response-conformance controls. Product execution and Jira transition verification remain **NOT RUN**.
