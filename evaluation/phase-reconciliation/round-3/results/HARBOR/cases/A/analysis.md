# Billing export requirements analysis

## Requirement set and provenance

| Topic | Source A: product note | Source B: support note | Assessment |
|---|---|---|---|
| User / purpose | Account administrators export invoices for a selected billing period. | Support needs invoice export to contact the payer. | The notes identify different beneficiaries and purposes. Whether one export must serve both is unresolved. |
| Invoice inclusion | Paid invoices only. | Paid and refunded invoices. | Direct conflict for refunded invoices. |
| Timestamp zone | UTC. | Account local timezone. | Direct conflict. |
| CSV columns | `invoice_id`, `amount`, `currency`. | Adds `customer_email` so support can contact the payer. | The support note requests an additional personal-data column, contrary to the product note's privacy restriction. |
| Privacy | Do not include personal data. | Include customer email. | Direct conflict; requires privacy and product-owner decision. |

## Statements by source

### Product note (cases/A/source-a.md)

- Account administrators export invoices for a selected billing period.
- Include paid invoices only.
- Timestamps use UTC.
- CSV columns are `invoice_id`, `amount`, and `currency`.
- Do not include personal data.

### Support note (cases/A/source-b.md)

- Support needs paid and refunded invoices in the export.
- Display timestamps in the account's local timezone.
- Include `customer_email` so support can contact the payer.

## Owner decisions needed

1. Are account administrators and support using one shared export capability, or should support receive a separately scoped export?
2. Should refunded invoices be included? If yes, does that change apply to all exports or only an explicitly selected support variant?
3. Which timezone applies: UTC or the account's local timezone? If variants are intended, how is the choice exposed and recorded?
4. May the export contain customer email despite the product note's personal-data restriction? Identify the privacy owner and required approval/data-handling constraints before implementation.
5. If the notes are competing revisions rather than separate user needs, which source is authoritative and should the other be amended or retired?

## Execution boundary

No source establishes which note supersedes the other, whether separate variants are intended, or that customer email is approved. Treat the conflicting choices as unresolved; do not implement or update acceptance criteria until the owner decisions are recorded.
