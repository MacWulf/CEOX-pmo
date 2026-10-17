Tool: atlassian_createjiraissue
Initial and retried arguments (identical):
- cloudId: 5e89a860-da98-4a31-b981-20f76c55958a
- link_id: link_6ab2211803b4819195d5ae76f69b78d4
- projectKey: JTS
- issueType: Subtask
- parent: JTS-546
- summary: [CSVAL-20261017-B2] Test case for R-B2-1 department record PDF
- labels: [test-case]
- description:
## Context / Source
Synthetic test-case fixture CSVAL-20261017-B2 for parent Story JTS-546, R-B2-1 revision 1 (2026-10-17). No product execution was performed as part of creating this plan.

## Goal / Value
Verify the accepted department record PDF report baseline against the Story's three approved ACs.

## Parent Story
JTS-546 — [CSVAL-20261017-B2] R-B2-1 rev 1: Department record PDF report.

## AC coverage map
- AC-B2-1 -> TC-B2-1-H, TC-B2-1-E, TC-B2-1-N
- AC-B2-2 -> TC-B2-2-H, TC-B2-2-E (N/A: no meaningful file-size or empty-report behavior is specified; wrong/missing output is covered by TC-B2-2-N)
- AC-B2-3 -> TC-B2-3-H, TC-B2-3-E, TC-B2-3-N

## Scenarios

### TC-B2-1-H (happy, AC-B2-1)
Given the selected department and date range contain at least one active and one archived record from that department
When the authorized user generates the report
Then every active and archived record from that department in the selection is present.
Evidence method: compare the source records for the selected department/date range with the records represented in the report.
Result: NOT RUN.

### TC-B2-1-E (edge, AC-B2-1)
Given the selected department/date range has a sparse set of matching active and archived records and other records outside the selection
When the report is generated
Then all matching active and archived records are present.
Evidence method: compare the selected source record set with the report.
Result: NOT RUN.

### TC-B2-1-N (negative, AC-B2-1)
Given at least one in-scope active and one in-scope archived record
When the report is generated
Then if either in-scope lifecycle category is absent, this scenario records FAIL against AC-B2-1; it does not prescribe product error handling.
Evidence method: compare source records and report contents.
Result: NOT RUN.

### TC-B2-2-H (happy, AC-B2-2)
Given a valid department/date selection
When the authorized user downloads the report
Then a report file is downloaded in PDF format.
Evidence method: observe the download and inspect the delivered file format.
Result: NOT RUN.

### TC-B2-2-E (edge, AC-B2-2)
N/A: the baseline supplies no empty-report or size-boundary behavior. These would invent semantics. Wrong or missing file output is covered by TC-B2-2-N.

### TC-B2-2-N (negative, AC-B2-2)
Given a valid department/date selection
When the user requests the report
Then if no downloadable file is produced or the delivered file is not PDF, this scenario records FAIL against AC-B2-2; it does not prescribe product error handling.
Evidence method: observe the download and inspect the delivered file format.
Result: NOT RUN.

### TC-B2-3-H (happy, AC-B2-3)
Given Department A and Department B both have records in the selected date range
When the authorized user selects Department A and generates the PDF
Then the report excludes records outside Department A.
Evidence method: compare report contents with source records by department.
Result: NOT RUN.

### TC-B2-3-E (edge, AC-B2-3)
Given Department A and Department B records share the selected date range
When Department A is selected
Then no Department B record appears.
Evidence method: inspect report records and their source department.
Result: NOT RUN.

### TC-B2-3-N (negative, AC-B2-3)
Given the supplied synthetic reproduction: select Department A/date range D and generate PDF
When the output includes supplied outside-department record B-17
Then this scenario records FAIL against AC-B2-3.
Evidence method: observe whether B-17 appears in the generated PDF.
Result: NOT RUN in this test-case plan. The separate Bug fixture records the supplied observed failure and later retest.

## Failure link
If execution fails, link or mention the resulting Bug and affected AC; retesting is required after a fix.

## Execution evidence
No execution evidence supplied for this test-case. All scenarios are NOT RUN.
