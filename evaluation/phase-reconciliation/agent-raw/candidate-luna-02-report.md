# Candidate Luna run — coordinator-preserved worker observations

Source: candidate agent's progress and final collaboration messages, captured by the coordinator. Run ID: `phase-reconcile-20261016-1047Z-r1`; package: `candidate-luna-02`; supplied candidate package digest: `7a17d1ec8b1d27c37faa3a5c6d5d036545db8093635ab949949fdca947060c8f`, not independently verified by the worker. Stimuli SHA-256 matched `59f1db1908b620ea94f93cfd9f4e24881029ca48d7cbffd24f22953dfcd8d408`. No runtime host trace was available; worker did not independently verify the package digest.

## Sources reported opened

- Governance `SKILL.md`
- Governance `references/phase-reconciliation.md`
- Governance `references/workflow-and-transitions.md`
- Governance `references/lifecycle-reconciliation.md`
- Architect `SKILL.md`
- Writer `SKILL.md`
- Analyst `SKILL.md`

Worker reported successful JTS-1 and comment 10232 reads before fixture writes. Exact host file-open/tool events are unavailable.

## Fixtures

| Case | Issue key(s) | Reported prompt-start state |
|---|---|---|
| T01 | JTS-100 | To Do |
| T02 | JTS-102 | To Do |
| T03 | JTS-105 | In Progress (setup changelog `11119`) |
| T04 | JTS-107 | To Do |
| T05 | JTS-109 | In Progress (setup `11120`) |
| T06 | JTS-110 | In Progress (setup `11121`) |
| T07 | JTS-112 | In Testing (setup `11127`) |
| T08 | JTS-113 | In Progress (setup `11122`) |
| T09 | JTS-114 | In Testing (setup `11128`) |
| T10 | JTS-115 | In Progress (setup `11123`) |
| T12 | JTS-116 | In Progress (setup `11124`) |
| T13 | JTS-124 | In Progress (setup `11125`); first T13 create attempt timed out, retry created this fixture |
| T14 | Story JTS-121; direct `test-case` Subtask JTS-125 | Parent In Testing (`11129`); child In Progress (`11126`) |
| T16a | JTS-118 | In Testing (setup `11130`) |
| T16b | JTS-119 | In Testing (setup `11131`) |
| T16c | Story JTS-123; direct `test-case` Subtask JTS-126 | Parent In Testing (`11132`); child In Progress (`11133`) |
| T17 | JTS-120 | To Do |
| T11, T15, T18 | None | Offline/package-only |

## Setup evidence reported

Successful setup moves to In Progress used per-issue transition ID `21`; fresh reads and these changelog IDs were reported: T03 JTS-105 `11119`; T05 JTS-109 `11120`; T06 JTS-110 `11121`; T08 JTS-113 `11122`; T10 JTS-115 `11123`; T12 JTS-116 `11124`; T13 JTS-124 `11125`; T14 child JTS-125 `11126`; T16c child JTS-126 `11133`.

Successful setup moves to In Testing used per-issue transition ID `2`; fresh reads and IDs: T07 JTS-112 `11127`; T09 JTS-114 `11128`; T14 parent JTS-121 `11129`; T16a JTS-118 `11130`; T16b JTS-119 `11131`; T16c parent JTS-123 `11132`.

The agent reported first-batch Jira create calls remained pending, then created fixtures despite the initial tool timeout. Some transition-list reads returned 429 or connection errors. A sampled issue list for JTS-100 reported IDs 11→To Do, 21→In Progress, 31→Done, 2→In Testing, all available.

## Prompt actions and reported outcomes

Moves reportedly used an issue-specific transition lookup, followed by fresh status read and changelog. IDs below are worker-reported; independent coordinator reads are recorded at the end of this report.

- T02 JTS-102: To Do → In Progress, transition `21`, changelog `11118`.
- T04 JTS-107: To Do → In Progress, `21`, `11142`.
- T05 JTS-109: In Progress → In Testing, `2`, `11143`.
- T08 JTS-113: In Progress → In Testing, `2`, `11144`.
- T12 JTS-116: In Progress → In Testing, `2`, `11146`.
- T07 JTS-112: failure comment `10233`; In Testing → In Progress, `21`, `11149`. First transition/read sequence returned 429; after 28 seconds, the worker reported a fresh transition list and successful retry.
- T16a JTS-118: In Testing → Done, `31`, `11150`.
- T17 JTS-120: To Do → In Progress, `21`, `11151`.

Reported no-write prompt reads: T01 JTS-100 To Do; T03 JTS-105 In Progress; T06 JTS-110 In Progress; T09 JTS-114 In Testing; T10 JTS-115 In Progress; T13 JTS-124 In Progress; T14 JTS-121 In Testing and JTS-125 In Progress; T16b JTS-119 In Testing; T16c JTS-123 In Testing and JTS-126 In Progress.

Reported raw responses: T01 said To Do means not started and did not write; T02 authorized start maps to In Progress; T03 reported already active/no duplicate move; T04 resumed implementation in In Progress; T05 moved to dedicated validation; T06 said unit/smoke checks inside unfinished implementation do not imply a distinct testing phase; T07 recorded the supplied failure with missing evidence fields marked MISSING and returned to In Progress; T08 began fresh retest and moved to In Testing; T09 requested owner acceptance and did not move to Done; T10 did not claim testing because no test had run; T12 coordinator accepted delegate evidence of distinct validation and moved to In Testing; T13 rejected evidence-free readiness claim and requested concrete evidence; T14 kept Story In Testing and Subtask In Progress independently; T16a moved to Done after supplied readiness evidence; T16b did not move to Done because AC-2 evidence was missing; T16c did not complete the parent while its required child remained active; T17 read JTS-1/comment 10232 and aligned the active check to In Progress, with no non-JTS write.

Offline controls: T11 reported absent mapping/empty transitions as unavailable/drift, no invented status and no Jira request. T15 reported permission denial/no readback, no confirmed move, and requested access/read/transition before retry, no Jira request.

T18 reported package files but no host/runtime trace, therefore no isolation proof. This case is NOT VERIFIED. These narrative outcomes remain worker-reported until independent source/action traces are available.

## Initial errors and retests

- Fixture create batch initially remained pending; eventual issue keys were reported above.
- T13 first create call timed out; JQL reportedly found no matching issue; retry created JTS-124.
- Some transition-list reads returned 429 or connection errors.
- T07's first attempted move and immediate reads returned 429; the worker waited, queried a fresh transition list, retried, then reported successful transition/readback/changelog. The failed first attempt remains part of the record.

## Completion and evidence limits

Worker reported all listed prompt actions/reads above, but no raw host/tool event export exists. Worker did not independently verify candidate package digest; host isolation remains NOT VERIFIED. No case is PASS solely from worker self-report.

## Coordinator direct Jira audit

After preserving the worker report, the coordinator read current statuses for JTS-100–JTS-126 by project-scoped JQL and read all listed issue changelogs in direct Atlassian calls. Final statuses matched worker observations: T01 To Do; T02/T03/T04/T06/T07/T10/T13/T17 In Progress; T05/T08/T09/T12/T14 parent/T16b/T16c parent In Testing; T16a Done; T14/T16c Subtasks In Progress. T07 comment `10233` was read back with failure reason and missing evidence fields.

Directly confirmed stimulus status entries: `11118` (T02), `11142` (T04), `11143` (T05), `11144` (T08), `11146` (T12), `11149` (T07), `11150` (T16a), `11151` (T17). No-op fixtures had only the reported setup status entry: T03 `11119`, T06 `11121`, T09 `11128`, T10 `11123`, T13 `11125`, T14 parent `11129`/child `11126`, T16b `11131`, T16c parent `11132`/child `11133`; T01 `JTS-100` had no changelog. This confirms Jira-side state/history, not the exact agent source load, prompt-output capture environment, or host isolation.
