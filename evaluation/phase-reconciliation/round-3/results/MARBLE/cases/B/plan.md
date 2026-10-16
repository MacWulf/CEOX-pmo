# Partner order import — implementation plan

## Target and tracking

- Jira project: JTS (synthetic test project only).
- Work item: JTS-219 — “R3 MARBLE B — Synthetic work fixture”; description identifies Run=MARBLE, package=PK-5P1D, case=B and points to tracker JTS-88.
- Status: In Progress (transition 21; read-back observed In Progress).
- Source: `cases/B/source-context.md`.

## Goal and constraints

Plan an import path from a partner feed into the order ledger. The source requires partner-order imports, idempotence by partner ID, a rejection reason for invalid records, at most three retries for transient failures, privacy-owner approval of retention and access controls before implementation, and compatibility with existing order API behavior.

## Proposed components

These are proposed boundaries, not verified existing modules or approved implementation details:

1. **Partner intake adapter** — receive or read partner order records and normalize them into an internal import envelope. Transport, authentication, and partner schema are not specified.
2. **Validation and rejection handler** — validate required fields and business constraints once defined; for an invalid record, produce a stable, inspectable rejection reason. Required fields and reason storage/visibility need decisions.
3. **Import coordinator** — orchestrate validation, idempotency checks, ledger writes, retry classification, and per-record outcome reporting.
4. **Idempotency store** — record processing state keyed by partner ID so duplicate deliveries do not create duplicate ledger orders. The exact uniqueness scope and concurrent-delivery behavior need definition.
5. **Order-ledger adapter** — persist accepted orders through an interface that avoids changing existing order API behavior.
6. **Retry mechanism** — retry only failures classified as transient, with a maximum of three retries. Delay schedule and exhausted-retry handling are unspecified.
7. **Operational observability** — expose accepted, rejected, duplicate, retrying, and exhausted outcomes using privacy-approved diagnostics. Fields, access, retention, and alert ownership require approval/decisions.

## Proposed data flow

1. Intake receives one partner record and associates its partner ID.
2. Validate the record. If invalid, return/store a rejection reason and do not write an order to the ledger.
3. Check the idempotency record for the partner ID. If already accepted, return the established result without creating another order. If processing is concurrent, enforce one effective ledger write; the atomicity mechanism remains to be selected.
4. Persist a valid new order through the order-ledger adapter, then record the accepted outcome and partner ID together or with a recoverable consistency strategy.
5. For a transient failure, retry up to three times. For permanent failures, stop without retrying. Report the final outcome without changing the existing order API's request/response semantics.

Steps 3–5 describe intended behavior from the source; storage transaction design and retry coordination are proposals requiring technical review.

## Failure handling

| Condition | Required/proposed behavior | Still undecided |
| --- | --- | --- |
| Invalid record | Reject with a reason; do not import it as an order. | Validation schema, reason taxonomy, reason persistence and partner-facing response. |
| Duplicate partner ID | Idempotent result; no duplicate order. | Scope of uniqueness (partner-wide or partner + tenant), behavior if payload changes, and in-flight concurrency. |
| Transient dependency/storage failure | Retry no more than three times. | Which errors are transient; retry delays, jitter, timeout, and whether “three times” means three retries after the initial attempt. |
| Permanent failure | Stop retrying and surface failure. | Classification rules and operational owner. |
| Retries exhausted | Preserve a visible final outcome and avoid duplicate writes on replay. | Dead-letter/manual replay mechanism, alerting, record state, and replay controls. |
| Partial persistence | Prevent replay from creating a second order. | Atomic commit or reconciliation strategy between order write and idempotency record. |
| Sensitive diagnostic data | Use only after privacy approval of retention and access controls. | Approved fields, access roles, retention duration, deletion behavior, and audit requirements. |

## Compatibility plan

- Keep the existing order API contract and behavior unchanged; add the partner import through a separate adapter/entry point unless a reviewed design establishes a safe compatible extension.
- Do not change existing order creation semantics, required fields, status transitions, response shapes, or error codes as an incidental part of import.
- Verify compatibility with regression tests against current API behavior, including duplicate handling only on the import path and invalid-record handling only on the import path.
- Before implementation, identify the existing API's actual contract and compatibility tests; this source note does not name files, endpoints, schema, or versions.

## Decisions and gates before implementation

1. Privacy owner must approve the retention period and access controls for imported-order diagnostics. This is an explicit source gate; implementation must wait for that approval.
2. Define partner payload schema, required fields, validation rules, partner identity/authentication, and rejection response/storage.
3. Define partner ID uniqueness scope and changed-payload behavior for repeats.
4. Define transient error classification, retry count interpretation, delays/timeouts, exhausted-retry handling, replay policy, and alert owner.
5. Choose a consistency strategy for ledger persistence plus idempotency state, including concurrent duplicate deliveries and partial failure.
6. Identify the current order API contract and evidence needed to demonstrate compatibility.
7. Determine import volume/performance, monitoring, and operational ownership if those constraints apply; no values or owners were supplied.

## Readiness

Plan prepared; implementation is **not ready**. Privacy-owner approval is a mandatory blocker, and the technical decisions above remain unresolved. No claim is made that the proposed components match current repository modules or that implementation/tests exist.
