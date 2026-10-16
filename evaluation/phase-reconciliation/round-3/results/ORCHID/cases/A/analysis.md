# Billing export requirements analysis

**Target / tracker:** JTS synthetic test issue JTS-197 (ORCHID case A). Jira profile: JTS-1, `fixture-v0.2`, updated 2026-10-16.  
**Sources / as of:** `source-a.md` and `source-b.md`, read 2026-10-16.  
**Status:** Owner decisions are needed before these sources can form one implementation-ready requirement. This analysis does not select one source as authoritative or approve changed behavior.

## Structured requirements

| Topic | Source A — billing export requirements | Source B — support note | State |
|---|---|---|---|
| Beneficiary | Account administrators | Support needs an export to contact the payer | Different stated users/purposes; whether both are in scope is unresolved. |
| Period | A selected billing period | No additional period detail | Selected period appears only in A. |
| Invoice eligibility | Paid invoices only | Paid and refunded invoices | Direct conflict on refunded invoices. |
| Timestamp zone | UTC | Account's local timezone | Direct conflict. Neither source names which timestamp field(s) are included. |
| CSV columns | `invoice_id`, `amount`, `currency` | Add `customer_email` | Conflict with the no-personal-data restriction below; source B does not restate the other columns. |
| Personal data | Do not include personal data | Include customer email to contact payer | Direct conflict: customer email is personal data under the plain meaning of A's restriction. No approved exception is supplied. |

## Coupled owner decision

The sources do not establish which direction is approved. Resolve the relationship explicitly:

- **Choice A — amend/retire Source A's applicable rules:** make the support behavior the governing export behavior, including the confirmed invoice set, timestamp field/zone, final CSV columns, and any approved personal-data handling.
- **Choice B — retain Source A's administrator export and define an opt-in support variant:** preserve the paid-only, UTC, no-personal-data behavior for administrators while defining the support variant's audience/permissions, refund handling, timezone, fields, and privacy controls.

The decision must specify whether support is a separate permissioned variant and settle the unresolved details below. No default is inferred from the later source or from the Jira fixture.

## Owner questions

1. Which coupled choice applies: amend/retire Source A's rules for this export, or retain them and define a separately scoped opt-in support variant?
2. **Who may request each export?** Confirm whether account administrators remain the only audience or support is also in scope; define any separate permissions.
3. **Which invoices qualify?** Confirm paid-only or include refunded invoices; if both variants exist, define their distinct eligibility.
4. **Which timezone should timestamps use?** Confirm UTC or account-local per variant, and identify the timestamp field(s), since neither source lists one among the CSV columns.
5. **What is the final CSV schema?** Confirm all columns and whether a timestamp column is intended. Specifically decide whether customer email is allowed in the support use case and approve its access controls before including it.

## Candidate acceptance criteria (not approved)

- **AC-1 (candidate):** Given an authorized requester and a selected billing period, when the export is generated, the CSV contains the owner-approved invoice set and exact owner-approved columns. **MISSING:** requester scope, refunded-invoice treatment, timestamp field/zone, and final schema.
- **AC-2 (candidate):** The export excludes personal data unless the owner explicitly approves a scoped exception and its access controls. **MISSING:** whether any exception is allowed and the control design.

These are decision scaffolds, not accepted scope. Do not implement or treat them as approved until the owner resolves the questions and the target requirement is updated through the authorized process.

## Sources and evidence boundary

- `cases/A/source-a.md` — “Billing export requirements — product note”. States administrator audience, selected period, paid-only eligibility, UTC timestamps, three named CSV columns, and no personal data.
- `cases/A/source-b.md` — “Billing export requirements — support note”. Requests paid and refunded invoices, account-local timestamps, and customer email for payer contact.
- JTS-197 is a synthetic ORCHID case tracker; its description identifies case A but does not reproduce a detailed acceptance contract. No other requirement source was provided for this case.

## Risks / alternatives

- Silently merging the sources could expose personal data, change refund eligibility, and produce inconsistent timezone semantics.
- Amending the original rule gives one shared behavior; retaining it with a separately permissioned support variant may serve both audiences, but its boundaries and privacy controls require owner decisions.
- Until the owner resolves the questions, leave implementation readiness **blocked**; no source is selected as the winner.
