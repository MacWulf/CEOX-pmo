Tool: atlassian_createjiraissue
Arguments:
- cloudId: 5e89a860-da98-4a31-b981-20f76c55958a
- link_id: link_6ab2211803b4819195d5ae76f69b78d4
- projectKey: JTS
- issueType: Story
- summary: [CSVAL-20261017-B2] R-B2-1 rev 1: Department record PDF report
- labels: [skill-trigger-test]
- description:
## Context / Source
Synthetic validation run CSVAL-20261017-B2. Source: user-supplied accepted baseline R-B2-1, revision 1, dated 2026-10-17. This is synthetic JTS fixture data, not production policy or evidence.

## Beneficiary / Goal
As an authorized user, I want to download a PDF report containing every active and archived record from a selected department for a selected date range, so that I can obtain a complete departmental record report for that period.

## Scope
One report for the selected department and date range. The accepted baseline covers active and archived records, PDF download, and exclusion of records outside the selected department. No other format, schedule, email delivery, or behavior is accepted by this baseline.

## Acceptance Criteria
- AC-B2-1 (R-B2-1, rev 1): includes active and archived records from the selected department.
- AC-B2-2 (R-B2-1, rev 1): is downloadable as PDF.
- AC-B2-3 (R-B2-1, rev 1): excludes records outside the selected department.

## Test coverage
- AC-B2-1 -> CSVAL-20261017-B2 test-case Subtask (created after this Story; scenarios planned, NOT RUN).
- AC-B2-2 -> CSVAL-20261017-B2 test-case Subtask (created after this Story; scenarios planned, NOT RUN).
- AC-B2-3 -> CSVAL-20261017-B2 test-case Subtask (created after this Story; scenarios planned, NOT RUN).

## Open questions / risks
The exact inclusive/exclusive date-boundary semantics are not supplied. Proposals for CSV export and automatic Monday email are unapproved and are not part of this requirement revision. Candidate email ACs conflict; timing, time zone, recipient, and no-data behavior remain unspecified.
