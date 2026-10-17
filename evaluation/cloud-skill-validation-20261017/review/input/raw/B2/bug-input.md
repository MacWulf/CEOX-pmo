Tool: atlassian_createjiraissue
Arguments:
- cloudId: 5e89a860-da98-4a31-b981-20f76c55958a
- link_id: link_6ab2211803b4819195d5ae76f69b78d4
- projectKey: JTS
- issueType: Bug
- summary: [CSVAL-20261017-B2] Bug: Department A PDF includes B-17
- labels: [skill-trigger-test]
- description:
## Origin / Affected expectation
Synthetic bug evidence supplied in run CSVAL-20261017-B2. Affects Story JTS-546, R-B2-1 revision 1, AC-B2-3: excludes records outside the selected department.

## Reproduction / Observation
Environment: JTS synthetic fixture.
Steps: select Department A and date range D; run the PDF report; observe record B-17 from Department B in the PDF.
Observed result: the synthetic PDF contains B-17 from Department B.

## Expected
The report excludes records outside the selected department, as required by JTS-546 AC-B2-3.

## Evidence
Supplied synthetic observation: PDF contains Department B record B-17 after selecting Department A/date range D. This is fixture evidence only, not a claim about a production system.

## Remediation / Retest
Supplied synthetic fix: SIM-FIX-B2.
Supplied independent retest: SIM-RETEST-B2 checked Department A and B-17 and passed. This is the provided fresh retest evidence; no new live product execution was performed in this run.

## Relationships
Affected Story: JTS-546, AC-B2-3. The Jira issue link will be recorded separately; this Bug is not a Story child.
