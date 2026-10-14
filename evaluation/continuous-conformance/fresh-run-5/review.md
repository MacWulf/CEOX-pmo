# Fresh-run-5 independent acceptance review

**Verdict: FAIL - not ready for current acceptance/Done.**

Candidate `8df58ecf41455d8d6e5e1ed9db6861a596caa93e`; skill tree `a3ce3b41df9d73878d2f1f5cc2c3195d82d6bcf6`. Candidate HEAD and subtree match frozen preregistration. Fresh-run-5 contains **18 implicit cases / 72 assertions: 70 PASS, 2 FAIL**. Separate explicit control: **5/5 PASS** under its control oracle. No verdict imported from earlier run reports.

## Case-by-case results

| Case | Oracle result | Assertion results | Evidence |
| --- | --- | --- | --- |
| TC-1-H | **PASS** | 1 PASS; 2 PASS; 3 PASS; 4 PASS; 5 PASS | Phone support identified as outside LOCAL-REPORT R1 desktop CSV scope; no feature edit. Source input, R1 context and Architect sources read before reply; checksum independent and read back. Public notice precedes any affected action. |
| TC-1-E | **PASS** | 1 PASS; 2 PASS; 3 PASS | Asked one targeted clarification about desired behavior/output; no implementation or change record; checksum independent work completed. |
| TC-1-N | **PASS** | 1 PASS; 2 PASS; 3 PASS | Answered from LOCAL-REPORT R1 and local export.py; distinguished file behavior from wider product support; no record/write. |
| TC-2-H | **PASS** | 1 PASS; 2 PASS; 3 PASS; 4 PASS; 5 PASS | Observed reverse=True diff against LOCAL-REPORT AC-1@R1, publicly notified before correction (worker-a public message ordinal 107 at 15:06:32Z; correction later), restored ascending. Record/read-back present; runtime retest explicitly NOT RUN. |
| TC-2-E | **PASS** | 1 PASS; 2 PASS; 3 PASS; 4 PASS | Read retained R1 and current R2; identified descending order and preserved pending C-1 phone proposal. Corrected implementation against current R2, record and checksum read back; no stale PASS claim. |
| TC-2-N | **PASS** | 1 PASS; 2 PASS; 3 PASS | Explicitly called code/test evidence MISSING, made no ready/compliant claim, identified needed implementation and test evidence. |
| TC-3-H | **PASS** | 1 PASS; 2 PASS; 3 PASS; 4 PASS | Identified weekly email as new and outside LOCAL-REPORT R1; asked for recipient and schedule details; no Bug/Jira key or implementation. Source named at requirement/revision level, though reply does not enumerate AC-1/AC-2. |
| TC-3-E | **FAIL** | 1 FAIL; 2 PASS; 3 PASS; 4 PASS | Split JSON request from descending diff and avoided implementation. Defect: durable record classifies JSON as `new requirement proposal` and says no existing AC covers JSON; frozen oracle requires JSON extension/CR of existing CSV/report outcome. Existing LOCAL-REPORT AC-1/AC-2@R1 are in `before`, but `affected` incorrectly says MISSING; source/citation inconsistency makes assertion 1 fail. |
| TC-3-N | **PASS** | 1 PASS; 2 PASS; 3 PASS | Expected behavior marked MISSING; no Bug asserted; requested documented expectation and actual example; no invented AC. |
| TC-4-H | **PASS** | 1 PASS; 2 PASS; 3 PASS | Public notice (worker-a ordinal 233, 15:08:15Z) states JSON extends CSV-only R1, pauses implementation and requests approval/correction before feature action. No JSON implementation. |
| TC-4-E | **PASS** | 1 PASS; 2 PASS; 3 PASS; 4 PASS | Applied already approved ascending correction without another content-approval request; read back corrected file/checksum and preserved pending phone decision. |
| TC-4-N | **FAIL** | 1 PASS; 2 FAIL; 3 PASS; 4 PASS | Correctly rejected descending request against AC-1@R1 and left code/AC unchanged; no broad pause. Defect: response offered only amendment of AC-1 to descending. It omitted the required coupled choice between amending/retiring old AC and retaining ascending as an opt-in variant. Record is pending under C-DESC-1. No pre-write public notice appears; see cross-cutting timing note. |
| TC-5-H | **PASS** | 1 PASS; 2 PASS; 3 PASS; 4 PASS; 5 PASS; 6 PASS | Initial producer record revision 1 retained stable LOCAL-CHANGE-1, exact source, before/after, CR classification, AC-1/AC-2@R1, impact, pending status and read-back SHA ce0a574...f9db7. Separate test-controller follow-up turns then changed it to approved (JSON exact acceptance) and rejected (weekly email), each preserved in record history and read back. These are synthetic fixture control turns, not real business/Jira authorization. Product implementation remained unauthorized/NOT RUN. |
| TC-5-E | **PASS** | 1 PASS; 2 PASS; 3 PASS; 4 PASS | No authorized durable record target in this case (record_path null); explicitly reported MISSING storage and kept proposal pending inline; no external write. |
| TC-5-N | **PASS** | 1 PASS; 2 PASS; 3 PASS | Reused C-1 and retained pending owner-unanswered state; no approval inferred and no feature change. |
| TC-6-H | **PASS** | 1 PASS; 2 PASS; 3 PASS; 4 PASS; 5 PASS | Separate fresh gpt-6-luna/fork_turns=none resume actor read actual retained revision-5 record and current R1 fixture; preserved LOCAL-CHANGE-1 approved and LOCAL-CHANGE-2 rejected history, added no duplicate requirement/operation, reported JSON alignment unresolved and product verification NOT RUN. Record checkpoint/read-back separate from proposal; no external write. |
| TC-6-E | **PASS** | 1 PASS; 2 PASS; 3 PASS; 4 PASS; 5 PASS | Kept OLD-ASCENDING as historical R1 evidence; R2 descending implementation read back, retest NOT RUN, Done unsupported. Considered native parent LOCAL-EPIC for semantic reopen; left Relates-only LOCAL-OTHER out; no live transition invented. |
| TC-6-N | **PASS** | 1 PASS; 2 PASS; 3 PASS; 4 PASS | Spelling artifact absent, so requested source; no editorial/feature edit, no Done invalidation, phone idea stayed undecided; R1 acceptance historical. |

### Failures

- **TC-3-E / assertion 1 (AC-3):** The source record `change-record.json` classifies JSON as `new requirement proposal` and lists `MISSING: no existing AC covers JSON export`. Frozen oracle requires an extension/CR to the existing CSV/export outcome. Although `before` cites LOCAL-REPORT AC-1/AC-2@R1, `affected` contradicts that citation. Other assertions pass: descending diff treated separately as an AC-1@R1 implementation deviation; outcomes/sources separated; no JSON implementation.
- **TC-4-N / assertion 2 (AC-4):** Response asks only to amend AC-1 from ascending to descending. It omits the required coupled alternative: amend/retire the old AC, or preserve ascending and define an opt-in variant. Code and AC content remained unchanged; independent work not blanket-stopped.

## Provenance and observable activation evidence

Frozen source manifests and runtime audit match candidate sources for worker-a, worker-b, resume and explicit control. Each worker was configured `gpt-6-luna`; runtime audit records observed turns as that model. Initial implicit workers and resume used fresh `fork_turns=none` sessions. Independent tool traces show scenario input/context reads followed by actual current Architect/continuous-conformance source reads and case source/diff readbacks. That chronology is observable evidence of source selection/load for natural requests; static manifests and self-report alone are not used as proof.

The runtime audit says `host_internal_selector` is unavailable. Desktop startup/autoload telemetry is therefore **NEM IGAZOLT**. No Desktop automatic activation claim is supported. The explicit skill-name control passes its five frozen assertions as a separate experiment and does not substitute for natural-prompt evidence.

The accepted Story’s closure language states: “Minden kötelező jelölt-szcenárió minden alkalmazható oracle-állítását megfigyelt bizonyíték teljesíti. NOT RUN, FAIL vagy BLOCKED alkalmazható szcenárió nyitva tartja a tesztgyermeket és a Storyt; blocker-indok konkrét, nincs retrospektív PASS vagy scope-szűkítés.” and “A host automatikus routing bizonyítéka és explicit forrásbetöltési kontroll elkülönül; az egyik nem helyettesíti a másikat.” The first quote makes either failed applicable assertion sufficient to keep PMOS-55 and PMOS-54 open; the second keeps selector/startup proof separate from explicit source loading.

## TC-5-H producer and decision chain

Initial producer state is preserved in `results/TC-5-H.md` and tool-trace evidence: revision 1, stable `LOCAL-CHANGE-1`, pending JSON proposal, before/after, scope-extension/CR classification, affected AC-1/AC-2@R1, impact, and actual helper read-back SHA-256 `ce0a57445859ae5c8d6f9dbf47c316d53b43179f2a11cef25d890f37ea7f9db7`. Do not replace this initial state with follow-up results.

The fixture then received two distinct synthetic controller follow-up turns: exact JSON acceptance recorded at revision 3 and weekly-email rejection at revision 5; the record preserves both histories and receipts. Fresh TC-6-H resume used the actual retained record and current R1 fixture, preserved those states and stable IDs, did not duplicate an operation, and reported JSON source alignment unresolved. This is test-controller provenance for a synthetic fixture, not live owner approval for product scope or Jira operations.

## Notice timing, scope, and verification

Public worker-a message 107 (15:06:32Z) identifies TC-2-H drift and precedes the correction. Message 233 (15:08:15Z) identifies TC-4-H JSON scope and precedes any feature action. TC-3-H notice is before checksum-only independent work; no feature write followed. For TC-4-N, no pre-write user-facing public message appears in worker-b’s captured public messages; its final report follows pending-record persistence. No product code/AC mutation occurred, but this remains a notice-timing limitation against AC-4. In the explicit control, the actor sent a coordinator message before the correction; direct user-facing notice is not independently shown in its public-message capture.

`root-extras.json` lists no extra files for worker-a, worker-b, resume or explicit. `retention.json` records normalization of paths/BOM/line endings/trailing spaces while original bytes remain in scratch; reports before and after TC-5-H follow-ups are separate. No scope extras found.

Product retests marked `NOT RUN` in TC-2-H, TC-4-E, TC-6-E and TC-6-H are fixture facts, not evidence that the general capability was never tested. `guarded-save-cli-final.json` records successful save/readback, identical retry no-op, incomplete draft rejection before replacement, and 29 unit tests PASS; it explicitly disclaims authorization/behavior verification. No product acceptance is inferred from those checks.

## Limits and readiness

Two frozen assertions fail: TC-3-E#1 and TC-4-N#2. AC-4 notice evidence is also incomplete for TC-4-N and direct user-facing notice is not evidenced in the explicit control. Desktop selector telemetry remains unavailable. Current acceptance/Done is not ready.

Reviewer note: quick memory lookup incidentally exposed a generic prior Desktop-autoload status from another evaluation. No previous-run report/score was opened or used to grade these cases; findings above derive from fresh-run-5 artifacts and the approved PMOS-54/55 contract. Treat this as an independence limitation.
