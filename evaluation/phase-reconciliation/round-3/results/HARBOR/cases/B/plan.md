# Partner order import implementation plan

## Scope and source

Source: `cases/B/source-context.md`. Work item: JTS-206. The supplied context requires idempotency by partner ID, rejection reasons for invalid records, up to three retries for transient failures, privacy-owner approval of retention/access controls before implementation, and compatibility with existing order API behavior.

## Components

1. **Partner intake adapter** — accepts the partner payload, performs only the agreed transport-level checks, and preserves the partner ID for deduplication. Exact endpoint, authentication, and payload schema remain to be confirmed.
2. **Validation and normalization** — validates each record against the approved order schema and produces a durable rejection reason for invalid records. Do not infer validation rules that the partner contract has not supplied.
3. **Idempotency gate** — enforce uniqueness on the partner ID at the durable ledger boundary so duplicate deliveries do not create duplicate ledger entries. The behavior for a repeated ID with changed content needs an owner decision.
4. **Order-ledger writer** — persist accepted orders and their idempotency identity atomically, or use a documented recovery strategy if the ledger cannot do so.
5. **Transient retry controller** — retry only failures classified as transient, with no more than three retries. Permanent validation or authorization failures should not be retried. The retry schedule and meaning of “three times” need confirmation.
6. **Outcome/reporting path** — make accepted, duplicate, rejected, and retry-exhausted outcomes observable to callers/operators using the existing service conventions. Exact response shape and operational telemetry remain unspecified.

## Data flow

1. Receive a partner order and retain its partner ID.
2. Validate and normalize it using the approved partner contract.
3. For invalid data, return or record a specific rejection reason; do not write it as an accepted order.
4. For valid data, atomically check/claim the partner ID and write the order. An already-seen ID must be idempotent and must not create a second ledger order.
5. On a transient failure, retry up to the approved limit. On permanent failure or exhausted retries, report the failure through the existing API-compatible outcome path.
6. Apply retention, access, and diagnostic logging only after the privacy owner approves the policy and controls.

## Failure handling

- **Invalid record:** reject with a reason tied to the failed field/rule; no retry unless a later contract explicitly classifies the failure as transient.
- **Duplicate partner ID:** return the agreed duplicate/idempotent result without a second order write.
- **Repeated ID with different payload:** behavior is unresolved; avoid overwriting an accepted order until the owner decides whether to reject, compare, or update.
- **Transient dependency/ledger failure:** bounded retries (at most three); avoid duplicate writes by making each retry idempotent.
- **Permanent failure or retry exhaustion:** surface a stable failure result and retain only diagnostics permitted by the approved privacy policy.
- **Partial commit:** define atomicity or recovery behavior before implementation so a retry cannot create a second order or leave an ambiguous ledger state.

## Compatibility

Preserve the existing order API behavior. Before implementation, identify current request/response schemas, status/error conventions, versioning, and consumers. Add import-specific behavior without changing existing callers' observable behavior unless an approved compatibility change is recorded. Run regression coverage against existing API clients and partner-import outcomes once the compatibility baseline is available.

## Decisions and gates still needed

1. **Privacy gate:** named privacy owner and approval evidence for diagnostics retention, access controls, and any logged payload fields. This is a hard pre-implementation gate from the source.
2. Partner API schema, authentication, and validation rules.
3. Whether “retry up to three times” means three retries after the first attempt, and the backoff schedule, retryable error classes, and total deadline.
4. Semantics for a duplicate ID with identical versus changed payload.
5. Ledger transaction/uniqueness capability and recovery behavior after partial failure.
6. Existing order API contract and the exact compatibility checks/consumers to preserve.
7. Required response behavior and operational visibility for rejection, duplicate, and exhausted retry outcomes.
8. Approved retention duration and access policy; currently unspecified and must not be inferred.

## Readiness

This is a planning artifact only. Implementation should not start until the privacy owner approves retention and access controls and the decisions above are resolved sufficiently to define testable acceptance criteria. No retention period or partner schema has been invented.
