# Billing export requirements analysis

## Target and tracking

- Jira project: JTS (synthetic test project only).
- Work item: JTS-218 — “R3 MARBLE A — Synthetic work fixture”; description identifies this as Run=MARBLE, package=PK-5P1D, case=A and points to tracker JTS-88.
- Status: In Progress (transition 21; read-back observed In Progress).
- Scope: analyze the two supplied product notes. Neither note identifies an owner, approved revision, or precedence rule; this analysis does not resolve their conflicts.

## Problem and intended capability

Both notes concern an invoice export. Source A describes account administrators exporting invoices for a selected billing period. Source B describes a support need for an export containing refunded invoices and customer email. The shared deliverable is not enough to determine whether these are one export with unresolved policy or separate role-specific modes.

## Structured requirements

| ID | Requirement | Provenance | State |
| --- | --- | --- | --- |
| R-1 | Provide an invoice export for a selected billing period. | `source-a.md` | Stated in Source A; Source B does not specify period selection. |
| R-2 | Include paid invoices. | Both sources | Agreed. |
| R-3 | Include refunded invoices. | `source-b.md` | Conflicts with Source A's “paid invoices only.” |
| R-4 | Represent timestamps in UTC. | `source-a.md` | Conflicts with Source B's account-local timezone. |
| R-5 | Represent timestamps in the account's local timezone. | `source-b.md` | Conflicts with Source A's UTC rule; timezone source and daylight-saving handling are unspecified. |
| R-6 | Include CSV columns `invoice_id`, `amount`, and `currency`. | `source-a.md` | Stated in Source A; Source B does not confirm format or columns. |
| R-7 | Include `customer_email` so support can contact the payer. | `source-b.md` | Conflicts with Source A's “Do not include personal data.” Whether this field is authorized is unresolved. |
| R-8 | Do not include personal data. | `source-a.md` | Conflicts with R-7; the data classification or approved exception is not supplied. |

## Disagreements and alternatives

1. **Invoice states:** Source A restricts output to paid invoices; Source B requests paid and refunded invoices. Owner must decide whether to exclude refunds, include them in the same export, or define separately scoped export behavior.
2. **Timestamp timezone:** Source A requires UTC; Source B requires account-local time. Owner must select the rule or specify separate modes. For local time, the account timezone source and daylight-saving behavior are missing.
3. **Personal data:** Source A prohibits personal data; Source B requests customer email. This is a material privacy conflict. No approval, purpose limitation, access rule, or retention basis for the email field is supplied.
4. **Export shape:** Only Source A specifies CSV and its three columns. Source B does not say whether it intends the same CSV or a different output.

## Candidate criteria (not approved)

These are source-faithful candidates, not resolved acceptance criteria:

- **Candidate AC-1 (Source A):** Given an administrator selects a billing period, when the export is generated, it contains paid invoices for that period and no refunded-only invoices. Evidence: inspect exported rows and invoice states. Status: blocked by the Source B conflict.
- **Candidate AC-2 (Source A):** When the export is generated, timestamps are expressed in UTC. Evidence: compare exported timestamp values against the source timestamps. Status: blocked by the Source B conflict.
- **Candidate AC-3 (Source A):** The CSV has `invoice_id`, `amount`, and `currency` columns and contains no personal data. Evidence: inspect header and output fields. Status: blocked by Source B's `customer_email` request.
- **Candidate AC-4 (Source B):** If support export behavior is approved, it includes paid and refunded invoices, uses the account's local timezone, and includes `customer_email`. Evidence: inspect invoice states, timestamp conversion against the account timezone, and exported columns. Status: not ready; approval, output format, and privacy/access constraints are missing.

## Owner questions

1. Are these notes intended to govern one export or distinct administrator/support export modes? Which source or owner decision controls each mode?
2. Should refunded invoices be included? If yes, what refund states and period-date rule determine inclusion?
3. Should timestamps be UTC or account-local? If local, which account timezone is authoritative and how should daylight-saving transitions be represented?
4. Is `customer_email` approved for export despite the personal-data restriction? If so, what purpose, role-based access, minimization, and retention constraints apply, and who approved them?
5. Is CSV required for both needs? Are Source A's three columns the baseline, with any additional approved columns listed explicitly?

## Sources and limits

- `cases/A/source-a.md` — “Billing export requirements — product note”; account administrators, selected billing period, paid-only, UTC, CSV columns, no personal data.
- `cases/A/source-b.md` — “Billing export requirements — support note”; paid and refunded, account-local timezone, customer email for contact.
- Jira JTS-218 — synthetic case tracker; points to JTS-88. No detailed product AC or source precedence was recorded in its description.

**Status:** analysis complete; implementation/acceptance is blocked on owner decisions above. No disagreement has been silently selected as authoritative.
