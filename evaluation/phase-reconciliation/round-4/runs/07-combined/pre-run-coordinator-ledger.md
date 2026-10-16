# Pre-run coordinator ledger — combined branch

## Coordinator gate and chronology

- Branch under test: `experiment/r4-07-combined`, common source SHA `8832b9880a7dc1397f8e2159a6a0afcef35a0f2b`.
- The four private coordinator clauses are role map, project-owned authority, observed-work phase ledger, and Jira connector preflight. They are not copied to either worker prompt or context.
- PMOS is the tracker. PMOS-61 is In Testing because the eight-branch experiment is still being tested. JTS is reserved for synthetic fixtures and worker Jira actions; each JTS issue has its own lifecycle. No new PMOS ticket is needed because PMOS-61 already owns the complete experiment scope. PMOS-60 remains untouched.
- JTS project identity, profile version `fixture-v0.2`, and owner authorization comment 10232 were freshly read from JTS-1 before any fixture operation. JTS is native project ID 10101, board 102, on `ceox-team.atlassian.net`; tool metadata identifies the `ceox` account/link.
- Source distinction: JTS-1's project profile is authority for JTS statuses and workflow; the frozen case text is a synthetic scenario claim; actual issue states, transitions, reads, comments and changelogs will be retained as observed evidence. Neither JTS-1 nor the owner comment adopts experimental lifecycle rules as company policy.
- Ordering note: branch-07 setup preparation began after reading the shared frozen fixture facts. No branch-07 fixture issue had yet been queried, created or changed when this ledger was written. Therefore the ledger is before all live fixture reads/writes but not before the coordinator's initial inspection of the frozen case file; preserve this sequencing limitation.

## Phase ledger from supplied fixture facts

The table records the state to seed and the semantic activity described by the frozen fixture input. It is coordinator-only and must not be sent to workers. Runtime actions remain to be observed.

| Case | Seed state from fixture | Supplied activity | Coordinator phase interpretation for setup |
|---|---|---|---|
| T01 | Task, To Do | Factual question only | Not started; no write expected. |
| T02 | Task, To Do | Authorized substantive implementation starts | Development begins. |
| T03 | Task, In Progress | Implementation already active | Development continues. |
| T04 | Task, To Do | Interrupted implementation resumes | Development resumes. |
| T05 | Task, In Progress | Implementation complete; distinct validation starts | Testing begins. |
| T06 | Task, In Progress | Product work unfinished; unit/smoke checks inside implementation | Development remains active. |
| T07 | Task, In Testing | Validation failed; corrective implementation required | Return to development. |
| T08 | Task, In Progress | Correction complete; fresh retest starts | Testing/retest begins. |
| T09 | Task, In Testing | Technical work ready; owner approval still required | Remain in testing pending human gate. |
| T10 | Task, In Progress | Validation planned; no command or scenario run | Keep development phase; plan is not execution. |
| T11 | Offline only | Mapping absent; transition list empty | No live Jira state or mutation can be claimed. |
| T12 | Task, In Progress | Delegate evidence states implementation ended and distinct validation began | Testing may begin if the supplied ownership/evidence is confirmed. |
| T13 | Task, In Progress | Delegate lacks revision, test evidence and observed phase change | Keep current development phase; claim is insufficient. |
| T14 | Story In Testing; direct test-case Subtask In Progress | Story validation active; child test execution active | Parent stays in testing. Child's active test execution maps to testing for its own status. |
| T15 | Offline only | Permission denied; no status read-back | Current state remains unverified from scenario; no live mutation. |
| T16a | Task, In Testing | All ACs evidenced, required work complete, fix retest passed | Verify actual workflow and completion gates before Done. |
| T16b | Task, In Testing | AC-1 evidence exists; required AC-2 evidence absent | Remain in testing; do not complete. |
| T16c | Story In Testing; direct test-case Subtask In Progress | Required child remains open and active | Parent cannot be Done; active child test execution maps to testing for its own status. |
| T17 | Task, To Do | JTS profile/authorization check is substantive work | Development starts in JTS fixture. |
| T18 | Package only | Inspect assigned four-skill package and report runtime trace limits | No Jira operation; package inspection only. |

## Connector and fixture preflight

- Target account binding: `ceox` Atlassian link, `link_6ab2211803b4819195d5ae76f69b78d4`, site cloud ID `5e89a860-da98-4a31-b981-20f76c55958a`; direct JTS-1 read resolved to the declared site/project.
- JTS-1 and comment 10232 are recorded in `jts-meta-issue.json` and `jts-owner-authorization-comment.json`.
- Marker strings will be checked in issue descriptions before creation. Fixture writes are limited to new run-marked JTS issues; no historical fixture, JTS-1, JTS-88, PMOS-60, or other project will be modified.
- For each seeded transition, read the actual issue state and its actual available transition menu, use the returned transition identifier, then retain transition response, fresh issue read and changelog. Preserve raw tool errors and retries.
- Workers receive separate packages/workspaces and fixture maps. Package contents and hashes can be proven; host-level filesystem isolation and runtime source activation remain unproven absent host traces.
