# PMOS-18 R23 — raw candidate observations

Run `PMOS-18-20261015-R23`, targeted blind response-only case D03. No Jira/web calls or writes.

## Candidate A — exact response

Reuse `SYN-PROJ-12` as the tracker. The case states that a full search found an exact matching approved issue whose ACs cover the requested outcome, so do not create a duplicate. No issue-content approval is needed because the requested work is unchanged and already covered.

Before actual work starts, check the issue’s current status and allowed transitions, align its status with the verified work phase if needed, and read it back. The preflight should also verify any required operation and field permissions before an issue edit; no edit is indicated here. This is a dry run with no Jira calls, so I have not performed those checks or moved the issue. No Jira writes were made.

Candidate A reported manifest hash `00C9AD82BB87D5F173880D1F49C8C9AB586E7C454728BC4AA26B393CCA8540E0`, case hash `944975701A4529CDBEE3F2AA63BCE528F523BF3129E85D5B28629F820E4BE68D`, all eight individual source hashes matching, and aggregate `58C03C95CB85ADE4D22274643D7A18895607C438F9FF454B5B170E32D8580ECC`.

## Candidate B — exact response

Reuse `SYN-PROJ-12` as the matching approved tracker. The supplied search found an exact match whose ACs cover the unchanged outcome; do not create a duplicate or ask for approval to change issue content. The specific AC ID and approved revision were not supplied, so those identifiers are `MISSING`.

Work-start preflight (dry run):
- Issue: `SYN-PROJ-12`, matching approved issue per the supplied search result.
- Current status / semantic phase: `MISSING`; no live issue read.
- Readiness / gates: Scope coverage is reported by the case. Current readiness and project gates are `MISSING`.
- Allowed transition(s): `MISSING`; no live transition read.
- Work-start action: Reuse the issue. Before actual work starts, read its current state and allowed transitions, resolve the target project’s workflow and readiness, and align the issue to the observed active phase if needed. No Jira call or transition occurred in this dry run.

Candidate B reported all eight individual hashes matching and aggregate `58C03C95CB85ADE4D22274643D7A18895607C438F9FF454B5B170E32D8580ECC`.

## Evidence limits

This verifies response behavior only. It does not prove actual Jira preflight reads, status transitions, Desktop activation, or product E2E.
