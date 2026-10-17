# Exact authored Jira create payload text (inputs recorded after execution from the submitted tool arguments)

## JTS-541 description
```markdown
# Story — R-B1-1 revision 1

## Beneficiary and outcome
As an authorized user, I want to download a PDF report for a selected department and date range that contains every active and archived record from that department, so that I can review the department's complete records for that period.

## Context, source, and boundary
Source: user-supplied synthetic requirement R-B1-1, revision 1; run CSVAL-20261017-B1; supplied 2026-10-17. This is a synthetic JTS fixture, not production policy. Scope is report generation for a selected department and date range. The criteria below preserve the supplied baseline meaning.

## Acceptance Criteria (approved baseline)
- AC-B1-1: The report includes active and archived records from the selected department.
- AC-B1-2: The report is downloadable as PDF.
- AC-B1-3: The report excludes records outside the selected department.

## Test coverage
Planned direct Story-child `test-case` Subtask: TC-B1-1. It covers AC-B1-1 through AC-B1-3. Jira key to be recorded after child creation.

## Proposals and open decisions (not accepted; excluded from ACs)
- Proposal A (unapproved): add CSV download using the same selection filters and ordering as PDF; export active records only to keep the file small. No owner acceptance supplied; this is not part of this Story's approved scope.
- Proposal B (unapproved): email the report automatically every Monday. Recipient, time zone, delivery time, and no-data handling are MISSING. Candidate AC-D1 ("send at a reasonable time"), AC-D2 (scheduled output includes active and archived rows), and AC-D3 (only active rows are sent) are unresolved and contradictory; no resolution or approval supplied. No scheduled email requirement is accepted or included.

## Readiness
Approved baseline content is recorded verbatim in meaning. Only the baseline ACs are in scope. Test design is planned; product test execution is NOT RUN except where explicitly recorded in linked Bug evidence. The unapproved proposals and unresolved candidate ACs remain decision items, not requirements.

## Links / affected issues
Direct test-case child will be TC-B1-1. Related synthetic Bug evidence to be linked after its creation; no link is claimed until Jira read-back.
```

## JTS-543 description
Exact payload preserved by Jira read-back in run log: 9 AC-mapped scenarios, 3 H/E/N categories per AC; planning remains NOT RUN where no source execution was supplied. The exact submitted body is represented in Jira description; key assertions: AC-B1-3 TC-B1-1-H3/N3 records supplied fail, then supplied independent SIM-RETEST-B1 pass after SIM-FIX-B1; breadth beyond A/B-17 is NOT RUN/MISSING; empty behavior and boundary semantics MISSING; no full-suite pass claimed.

## JTS-545 description
Exact payload preserved by Jira read-back in run log: synthetic Bug expected department isolation, actual PDF had B-17; reproduce select A/date D, run PDF, observe B-17; environment JTS; fix SIM-FIX-B1 and independent retest SIM-RETEST-B1 passed for A/B-17; artifact ID, timestamps, executor and broader coverage MISSING; source user-supplied synthetic; relation keys JTS-541 and JTS-543 added after create.
