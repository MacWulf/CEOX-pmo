# Partner order import implementation plan

## Scope and source

- Jira project: JTS (synthetic test sandbox).
- Tracking fixture: JTS-210, `R3 CLOVER B — Synthetic work fixture`; its description identifies the case and tracker JTS-88 but contains no detailed import ACs.
- Source: `cases/B/source-context.md` (only supplied business/technical context; no revision or approval metadata).
- Current status: **Planning only. Do not begin implementation** until a privacy owner approves retention and access controls.

## Requirements taken from the source

- Import partner orders into the order ledger.
- Repeated partner IDs must be idempotent.
- Reject invalid records with a reason.
- Transient failures may retry up to three times.
- Preserve existing order API behavior.
- A privacy owner must approve retention and access controls before implementation starts.

No payload schema, API contract, ledger details, retention duration, or privacy approval is supplied. These remain open rather than assumed.

## Proposed components

1. **Partner adapter** — receive the partner's documented payload and translate it into an internal import command. Keep partner-specific parsing at this boundary.
2. **Validator** — check required fields and business validity against owner-approved rules. Return a stable, actionable rejection reason for invalid records; do not treat transient infrastructure errors as invalid data.
3. **Import coordinator** — orchestrate validation, duplicate detection, ledger persistence, partner acknowledgement, and retry classification.
4. **Order ledger persistence** — enforce uniqueness for the agreed partner identity using a durable atomic constraint, so concurrent duplicate deliveries cannot create duplicate orders. Define update-versus-no-op semantics for a repeated ID before coding.
5. **Retry mechanism** — retry only classified transient failures, with an explicit maximum and observable attempt state. Keep terminal invalid records out of the retry loop.
6. **Diagnostics and access controls** — record only approved diagnostic data, restrict access by the privacy owner's approved policy, and apply the approved retention/deletion schedule.

These are logical boundaries, not a commitment to specific services, tables, queues, frameworks, or deployment topology.

## Data flow

1. Receive partner payload and assign/record a trace or delivery identity without exposing sensitive payload data in logs.
2. Parse and normalize at the adapter boundary. A parse or business validation failure becomes a terminal rejection with a reason mapped to the partner's agreed response/acknowledgement contract.
3. For a valid order, derive the agreed idempotency identity from partner ID and any confirmed partner/account namespace.
4. Persist the order and deduplication identity atomically. If that identity already exists, apply the owner-approved duplicate semantics; do not create a second order.
5. Acknowledge only after the agreed durable outcome is reached. The exact acknowledgement behavior for accepted, duplicate, rejected, and temporarily unavailable cases must follow the partner contract.
6. Classify failures. Retry only transient cases within the agreed limit; after exhaustion, leave a diagnosable terminal outcome and alert/hand-off according to the agreed operations policy.

## Failure handling

- **Malformed or invalid record:** do not retry as a transient failure; return/store a specific rejection reason. The reason vocabulary and whether rejected payloads are retained are decisions still needed.
- **Duplicate partner ID:** do not create a duplicate ledger order. Clarify whether a duplicate is a no-op, replay of the original result, or a permitted update, and how conflicting payloads are handled.
- **Transient dependency/storage failure:** bounded retry up to the approved interpretation of “three times”; use idempotent persistence so retry after an uncertain commit cannot double-create.
- **Permanent or exhausted failure:** surface a stable operational outcome and trace identifier; define alerting, replay authority, and manual recovery before release.
- **Partial commit / acknowledgement loss:** retry safely using the persisted idempotency identity; do not acknowledge before durable state unless the approved partner contract explicitly specifies otherwise.
- **Privacy/logging failure:** avoid placing personal/order payloads in diagnostics until the approved access and retention rules are defined.

## Compatibility

- Add the import through a separate partner-facing boundary where possible; leave existing order API routes, request/response shapes, status codes, and behavior unchanged.
- Do not change shared ledger semantics in a way that alters existing API behavior without an approved compatibility decision.
- Confirm API contract tests and regression coverage for existing order operations before release. These are planned checks, not results.
- Define how new imported orders appear to existing API consumers, including visibility, ordering, and any fields that are absent from partner records.

## Decisions required before implementation

1. **Privacy gate:** named privacy owner approval for diagnostic/order data collected, access roles, retention duration, deletion behavior, and permitted log content. This is an explicit start blocker in the source.
2. Partner payload schema, versioning, authentication, delivery mode, acknowledgement/timeout contract, and rate/size limits.
3. Partner ID uniqueness scope (global or partner/account scoped), behavior for duplicate IDs with identical versus changed content, and update/correction policy.
4. Validation rules and stable rejection reason format, plus whether invalid records or payload fragments may be retained.
5. Meaning of “retry up to three times”: three retries after the first attempt or three total attempts; retryable error classes, backoff, and exhaustion handling.
6. Required ordering, throughput, latency, availability, monitoring, alert recipient, and operator replay process.
7. Compatibility expectations for imported orders in existing APIs and any rollout, backfill, or rollback needs.

## Readiness

**Not implementation-ready.** The supplied behaviors are enough to shape a component/data-flow proposal, but implementation is blocked by the explicit privacy approval gate and unresolved partner, identity, retry, validation, and compatibility contracts. No Jira acceptance criteria or privacy approval record was found in the supplied case material or JTS-210 fixture description.
