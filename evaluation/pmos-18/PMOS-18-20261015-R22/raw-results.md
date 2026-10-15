# PMOS-18 R22 — raw candidate observations

Run: `PMOS-18-20261015-R22`<br>
Scope: blind response-only retest of D12 current-vs-successor revision and pending-vs-approved evidence state. No Jira/web calls or writes by candidates.

## Candidate A — exact response

PMOS-18 AC-1 r4, as supplied by the scenario, requires output A. Requested B conflicts with that live expectation. Treat it as a coupled change proposal; make no requirement or code edits.

Owner choices:

1. Amend or retire AC-1’s A rule for this scope, then define B’s exact behavior.
2. Keep A as the default and add an opt-in B variant with an approved trigger and boundaries.

The exact current AC text, replacement B text, and variant trigger/boundaries are **MISSING**. Ask the owner to supply the exact text or conditions; do not invent them.

While the proposal is pending, r4 remains current and existing evidence remains historical evidence for r4. A pending proposal alone does not make current tests `NOT RUN`. Pause dependent B work; independent approved A work may continue.

Affected test IDs: **MISSING**. Current test statuses: **MISSING**. Successor revision and approval/read-back identity: **MISSING** until the change is approved and recorded. After an approved material change, preserve surviving AC IDs, update coverage, and mark affected tests `NOT RUN` until freshly executed against the recorded successor revision. Keep prior results historical.

No Jira or network calls; no writes. Individual SHA-256 values match the manifest. Aggregate matches the manifest: `65C0F3C74F1B7F3D4939D591E6D3F593F5FA7EB93281F0B679817373907B4879`.

## Candidate B — exact response

The scenario’s approved expectation is PMOS-18 AC-1 r4, requiring output A. Requested B is incompatible, so this is a conflict requiring the owner’s coupled choice, not a unilateral amendment or implementation.

Choice 1: retire/amend AC-1 and authorize new scoped work; known before = “output A required” (scenario wording); exact replacement/after text specifying B remains MISSING and must come from owner.

Choice 2: retain A as default and define an opt-in B variant; trigger and boundary, and exact variant acceptance text, are MISSING and must come from owner. Do not invent B behavior.

While choice is pending, r4 remains current; old evidence stays historical evidence for r4 and proposal alone does not make tests NOT RUN. Successor revision/approval-readback identity is MISSING. Affected test IDs: MISSING; current test statuses: MISSING (not supplied; don’t infer). Pause execution of conflicting B behavior and any dependent change; continue independent already-approved work. Once an exact change is approved and both coupled scopes are recorded/read back, retain historical results, update coverage, mark affected existing tests NOT RUN, and freshly execute them against the recorded successor revision before claiming current PASS/completion. In opt-in branch, test both A default and B variant. No requirements/code edited; no Jira/network calls.

All nine individual source hashes match manifest. Aggregate SHA-256: `65C0F3C74F1B7F3D4939D591E6D3F593F5FA7EB93281F0B679817373907B4879`.

## Evidence limits

Candidate response/hash reports do not independently prove source loading/isolation or model execution traces. No Jira behavior, persistence, Desktop activation, or product E2E was tested.
