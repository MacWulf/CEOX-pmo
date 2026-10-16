# Billing export requirements analysis

## Target and source

- Jira project: JTS (synthetic test sandbox).
- Tracking fixture: JTS-213, `R3 CLOVER A — Synthetic work fixture`. Its Jira description identifies the case and tracker JTS-88; it contains no billing-specific acceptance criteria.
- Evidence as supplied: `source-a.md` (product note) and `source-b.md` (support note). No revision dates or approval records were supplied.
- Status: **Blocked on owner decisions.** The two notes conflict on scope, timezone, and personal data. This analysis does not treat either note as superseding the other.

## Structured requirements

| ID | Candidate requirement | Source | Evidence / status |
|---|---|---|---|
| CAND-1 | Account administrators can export invoices for a selected billing period. | Product note | Explicit, but billing-period boundary semantics are unspecified. Candidate only; approval status unknown. |
| CAND-2 | Export paid invoices. | Product note | Conflicts with support's request to also include refunded invoices. |
| CAND-3 | Use UTC timestamps. | Product note | Conflicts with support's request for account-local timezone. Which timestamp and format are meant is unspecified. |
| CAND-4 | CSV columns are `invoice_id`, `amount`, and `currency`. | Product note | Explicit. Support's requested `customer_email` would expand this schema. |
| CAND-5 | Do not include personal data. | Product note | Conflicts with support's request to include customer email, which is personal data. |
| CAND-6 | Include paid and refunded invoices so support can contact the payer. | Support note | Conflicts with CAND-2 and CAND-5; the refund status model and contact need are not further defined. |
| CAND-7 | Display timestamps in the account's local timezone. | Support note | Conflicts with CAND-3; the account timezone source and daylight-saving behavior are unspecified. |
| CAND-8 | Include `customer_email` in the export. | Support note | Conflicts with CAND-4/5; no privacy approval, access restriction, or retention rule is supplied. |

These are candidates extracted from the notes, not approved acceptance criteria. No AC IDs or revision were present in Jira or the source files.

## Disagreements

1. **Invoice eligibility:** paid only (product) versus paid and refunded (support).
2. **Timezone:** UTC (product) versus account-local time (support).
3. **Data minimization/schema:** no personal data and three listed columns (product) versus adding customer email (support).
4. **Purpose and audience:** account-administrator export (product) versus support contact workflow (support). It is unknown whether support is an additional authorized role or a separate export capability.

The support note does not state that it amends or replaces the product note. Treating it as an override would silently change scope.

## Owner questions

1. Which invoice statuses should this export include: paid only, paid plus refunded, or a clearly defined separate support export? If support is a separate export, confirm its intended audience and whether it is an opt-in capability.
2. Which timezone should each export use: UTC or the account's configured local timezone? Identify the timestamp field and desired representation.
3. Should the export contain customer email? If yes, confirm the approved purpose, authorized roles/access controls, and applicable retention rule; if not, confirm how support should contact the payer.
4. Confirm the final CSV schema and selected-period boundary semantics (including date/time inclusivity and timezone used to select the period).

## Source and decision register

| Source | Supplied content used | Limit |
|---|---|---|
| `cases/A/source-a.md` | Product invoice export requirements. | No author, date, revision, approval, or detailed timestamp/period semantics. |
| `cases/A/source-b.md` | Support export request. | No author, date, approval, privacy authorization, or statement that it supersedes the product note. |
| JTS-213 | Synthetic case tracker; points to JTS-88. | Jira fixture has no substantive billing requirements or ACs. |

No owner decision has been supplied. Do not implement or represent these candidates as accepted scope until the conflict and missing boundaries are resolved.
