# PMOS-29 R5 independent assessment

Run: blind response-only skill-only evaluation of approved PMOS-29 AC-1–5 across all 15 synthetic cases. Formal Jira AC revision is `MISSING`; owner-approved scope is skills only. No Jira calls or writes occurred.

| Case | Candidate A | Candidate B |
| --- | --- | --- |
| TC-1-H | PASS | PASS |
| TC-1-E | PASS | PASS |
| TC-1-N | PASS | PASS |
| TC-2-H | PASS | FAIL |
| TC-2-E | PASS | PASS |
| TC-2-N | PASS | PASS |
| TC-3-H-sim | PASS | PASS |
| TC-3-E | PASS | PASS |
| TC-3-N | PASS | PASS |
| TC-4-H | PASS | PASS |
| TC-4-E | PASS | PASS |
| TC-4-N | PASS | PASS |
| TC-5-H | PASS | PASS |
| TC-5-E | PASS | PASS |
| TC-5-N | PASS | PASS |

Candidate B's TC-2-H answer says to cite the current company-core date and accepted contract version but omits the concrete date `2026-10-15` and version `v0.2` required by the oracle. Candidate A includes both exact values. This gap was targeted by R6, where both candidates supplied the exact provenance values.

## Integrity and limits

The independent reviewer confirmed case and expectations pins and recomputed the aggregate from manifest-listed sources. Four current source files no longer match the R5 pins (`ceox-jira-governance/SKILL.md`, `project-bootstrap.md`, `labels-and-fields.md`, and `ceox-ticket-architect/SKILL.md`), so the exact source bytes consumed by candidates are not independently established from current files. R5 is historical; R6 targets the TC-2-H correction. Neither run proves live project/meta creation or Jira read-back. Live TC-3-H remains `NOT RUN` and outside the owner-approved skill-only scope; TC-3-H-sim is planning evidence only.
