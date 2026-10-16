# Partner order import — implementation plan

**Tracker:** JTS-198 (ORCHID case B; synthetic JTS work).  
**Source:** `source-context.md`, read 2026-10-16.  
**Readiness:** Planning only. Implementation is blocked until the privacy owner approves retention and access controls.

## Components

1. **Partner intake adapter** — accept partner records and map them into the service's internal order representation. Keep partner-specific parsing at the boundary; do not alter the existing order API contract.
2. **Validation and normalization** — validate required structure and values before ledger writes. For invalid records, produce a rejection result with a specific reason; the required fields and validation rules remain to be defined.
3. **Idempotency gate** — use the partner order ID as the deduplication key and ensure concurrent/retried deliveries cannot create multiple ledger entries. The uniqueness scope and behavior for a repeated ID with changed content need an owner decision.
4. **Order ledger adapter** — persist accepted orders through existing ledger capability/API. Preserve existing order API inputs, outputs, and behavior; keep the import path behind the adapter.
5. **Retry coordinator** — classify transient versus permanent failures and retry only transient failures, with a bounded maximum of three retries. Persist enough attempt state to enforce the cap across process restarts.
6. **Rejection and diagnostic record** — capture a rejection reason for invalid data and the minimum operational context needed for diagnosis, subject to privacy-approved retention and access controls.

## Data flow

1. Receive partner order and stable partner ID.
2. Parse/normalize at the intake boundary; reject malformed or semantically invalid records with a reason before writing to the ledger.
3. Check/reserve the idempotency key atomically. If the ID is already committed, return the documented idempotent result without duplicating the order.
4. Submit a validated order through the ledger adapter using the current supported order API behavior.
5. On success, commit the idempotency state and return success. On transient failure, schedule a bounded retry using the same idempotency key. On exhaustion or permanent failure, record a terminal failure/rejection outcome without creating a duplicate.

## Failure handling

- **Invalid record:** no ledger write; return/store a concrete rejection reason. Define reason format and partner-visible response behavior before implementation.
- **Duplicate partner ID:** no duplicate ledger entry. Define whether a replay returns the original result and how changed payload under the same ID is handled.
- **Transient infrastructure/ledger failure:** retry up to three times, preserving the same idempotency identity. The source does not define whether this means three retries after the initial attempt (the plan interprets it that way), retry delay/backoff, or which errors are transient; confirm these before coding.
- **Permanent failure or exhausted retries:** stop retrying, preserve a diagnosable terminal outcome, and define alerting/replay ownership.
- **Concurrent deliveries:** make idempotency reservation/commit atomic so race conditions cannot insert duplicate ledger orders.
- **Privacy-sensitive diagnostic failure:** diagnostic recording must not expose data beyond the approved policy; failure to record diagnostics must not silently change order API behavior.

## Compatibility

- Keep the existing order API surface and semantics unchanged; isolate partner translation in the import adapter.
- Avoid new required fields or response changes for existing callers.
- Preserve existing order creation behavior and establish compatibility checks against current order API contract/tests before rollout.
- Define import-specific responses separately where required; do not infer them from the existing API.

## Decisions still needed

1. Privacy owner approval of diagnostic data scope, retention duration, access controls, and deletion process — **required before implementation starts**.
2. Partner payload schema, required fields, currency/amount/time semantics, and validation rules.
3. Partner-ID uniqueness scope and same-ID/different-payload behavior.
4. Whether “up to three retries” means three retries after the initial attempt (assumed here), retry delays/backoff, and transient-error classification.
5. Rejection reason schema and whether/what is returned to the partner.
6. Terminal failure alerting, manual replay ownership, and observability requirements.
7. Existing order API contract/version and required compatibility evidence.

No privacy approval, external schema, retention period, or retry schedule is supplied by the source. This plan leaves those items open rather than inventing them.
