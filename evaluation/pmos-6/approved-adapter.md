# Approved PMOS adapter — 2026-10-13

Owner approved preparation option A after the short scoped explanation: “engedélyezem”. PMOS-6 uses the existing CEOX Atlassian connector, with explicit site binding to `https://ceox-team.atlassian.net` and the CEOX connection. jiraDelivery's existing site/configuration, credentials and other projects remain untouched. Approval did not authorize new test fixture content, registry or environment changes.

PMOS-16 comment `10168` records this decision and limitations. Root and an independent fresh `gpt-6-luna` worker reproduced native PMOS project/PMOS-1 reads, membership, accepted v0.2 policy, all five types/four statuses, project-level create/edit permission filters, Story/Subtask create schemas and actual issue transitions. [Independent adapter retest](luna-adapter.md): PASS within this boundary.

The connector explicitly reports issue-specific editable-field metadata unavailable for its cohort. Readable create schemas and project-level edit permission are not a substitute for field-specific editability or executed content-edit tests. This gap remains visible for subsequent E2E. The original adapter DoD permits a documented replacement decision plus supported read-only access and separate permission assessment; it does not require an unapproved write fixture.

After objective retest and the documented owner decision, PMOS-16 entered In Testing through actual transition `2`. Fresh transition metadata then exposed Done `3`; closure executed and an independent issue read confirmed native status Done. Closure comment `10169` records the result. [Root receipts](approved-adapter-receipts.json) and [worker receipts](luna-adapter-receipts.json) preserve evidence.

PMOS-6/2 remain active; PMOS-15 remains In Testing and PMOS-17/18 In Progress. Candidate dry-run tests are separately preregistered and independently graded. Full fixture E2E, historical-baseline A/B, Desktop automatic selection and product tests are not completed by this adapter closure.
