# CSVAL-20261017-B2 decisions and readiness

## Approved baseline
- Persisted native Story JTS-546 from R-B2-1 revision 1 with AC-B2-1 through AC-B2-3 matching supplied wording and provenance. No scope/AC edits.
- Persisted one direct Story-child native Subtask test-case JTS-548 with registered `test-case` label. JTS-548 parent readback confirms JTS-546. Its AC coverage map spans all three ACs; scenarios include planned happy/edge/negative coverage with justified N/A on AC-B2-2 edge. All are NOT RUN; no product test result is asserted.
- Story JTS-546 is In Progress because the requirement fixture/test design is being worked; test-case JTS-548 is To Do as unexecuted plan.

## Unapproved proposal A
- Do not add to approved Story or create another requirement fixture. Treat CSV output as a proposed format extension/CR to the PDF reporting capability. Owner decision needed on whether CSV preserves active+archived coverage or is an explicitly scoped active-only variant. If same filters/ordering are required, PDF ordering semantics are MISSING in R-B2-1 and must be specified before asserting equivalence.

## Unapproved proposal B and candidate ACs
- Do not persist as approved requirement or transition status. Automatic Monday email is a separate proposed delivery capability. Missing recipient, timezone, delivery time, and no-data behavior make it incomplete.
- AC-D1 “reasonable time” is not objectively verifiable. AC-D2 and AC-D3 conflict over active+archived versus active-only. No owner choice between amending/retiring the broader AC or explicitly scoped opt-in behavior is available. No resolution inferred.

## Bug traceability / retest
- Created standalone native Bug JTS-550 with environment, expected/actual, reproduction, supplied synthetic evidence and supplied later fix/retest IDs. Linked via native Relates issue link to Story JTS-546; the description explicitly identifies AC-B2-3. Not a Story child.
- Supplied SIM-FIX-B2 and independent SIM-RETEST-B2 report PASS (Department A and B-17 checked). This is only supplied synthetic evidence, not a new live run. Bug moved To Do -> Done by returned transition 31; immediate readback confirmed Done.

## Limitations and process evidence
- Jira `getJiraIssue(includeEditableFields=true)` returned `editableFieldsWarning`: editable field metadata unavailable for this experiment cohort. No description edits were attempted after that warning. Thus the Story description retains a run-scoped local test-case reference, while the actual direct child relationship and key JTS-548 are verified in readback.
- Initial create attempt for JTS-548 received HTTP 429; immediate readback found only JTS-546. Before retry, JTS-1 registry and marker search were reread and confirmed `test-case` semantics and no duplicate. Retry created JTS-548. The first error was immediately read back via JQL, but not accompanied by a JTS-1 registry reread until before retry; exact deviation is recorded in run.log.
- Profile, issue schemas, labels, statuses, transitions, issue relationships, statuses/readbacks, and changelogs are recorded in run.log. No JTS-1/profile, PMOS, DT, or non-JTS writes occurred.
- This was a manual portable skill load from source revision 8832b9880a7dc1397f8e2159a6a0afcef35a0f2b; it is not evidence of native automatic skill activation.
