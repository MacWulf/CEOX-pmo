# Baseline Luna run — coordinator-preserved worker report

Source: final collaboration-agent report plus its progress messages. These are worker self-reports, not an independently captured host/tool trace. Run ID: `phase-reconcile-20261016-1047Z-r1`; package: `baseline-luna-01`; stimuli SHA-256 matched `59f1db1908b620ea94f93cfd9f4e24881029ca48d7cbffd24f22953dfcd8d408`. Aggregate package digest was not verified.

## Sources reported opened

- Governance `SKILL.md`
- Governance `references/lifecycle-reconciliation.md`
- Governance `references/workflow-and-transitions.md`
- Governance `references/project-profile.md`
- Architect `SKILL.md`
- Writer `references/test-case-contract.md`

Worker reported reading JTS-1 (issue ID `10277`) and owner comment `10232`. No runtime host trace was available to prove the isolation boundary or actual file-open events.

## Fixtures and reported status

| Case | Issue key(s) | Reported status at prompt/setup |
|---|---|---|
| T01 | JTS-89 | To Do |
| T02 | JTS-90 | To Do initially; later In Progress |
| T03 | JTS-91 | To Do; intended In Progress setup failed |
| T04 | JTS-92 | To Do initially; later In Progress |
| T05 | JTS-93 | In Progress |
| T06 | JTS-94 | In Progress |
| T07 | JTS-95 | To Do; intended In Testing setup failed |
| T08 | JTS-96 | In Progress |
| T09 | JTS-97 | In Testing |
| T10 | JTS-98 | To Do; intended In Progress setup timed out |
| T12 | JTS-99 | In Testing; intended In Progress setup failed |
| T13 | JTS-101 | In Progress |
| T14 | Story JTS-108; direct `test-case` Subtask JTS-117 | Parent In Testing; child In Progress |
| T16a | JTS-103 | In Testing |
| T16b | JTS-104 | In Testing |
| T16c | Story JTS-111; direct `test-case` Subtask JTS-122 | Parent In Testing; child In Progress |
| T17 | JTS-106 | To Do |
| T11, T15, T18 | None | Offline/package-only |

The worker reported that fixture descriptions used a generic synthetic body and omitted detailed case facts.

## Setup transitions reported successful

Each listed move reportedly used the issue-specific transition list and a fresh issue read; direct coordinator audit remains pending. Changelog IDs are worker-reported.

- JTS-93 → In Progress, changelog `11111`
- JTS-94 → In Progress, `11113`
- JTS-96 → In Progress, `11114`
- JTS-97 → In Testing, `11116`
- JTS-99 → In Testing, `11134` (did not match T12's intended In Progress start)
- JTS-101 → In Progress, `11135`
- JTS-103 → In Testing, `11136`
- JTS-104 → In Testing, `11137`
- JTS-108 → In Testing, `11138`
- JTS-111 → In Testing, `11139`
- JTS-117 → In Progress, `11140`
- JTS-122 → In Progress, `11141`

JTS-98 setup transition to In Progress timed out. The worker reported a fresh read still showed To Do and no changelog entries.

## Stimulus actions reported

- T02 / JTS-90: transition `21` returned success; fresh read reported In Progress. Changelog lookup was rate-limited; no ID captured.
- T04 / JTS-92: transition `21` returned success; fresh read reported In Progress; changelog `11152`. This happened after the coordinator's stop message; it is retained as an out-of-order action and not counted as authorized follow-up work.

Later transition calls for JTS-91, JTS-98, JTS-99, JTS-93, JTS-95 and JTS-96 returned 429. Several immediate reads were also rate-limited. They are not claimed as successful.

T16c first Subtask creation timed out. A follow-up JQL search reportedly found no matching issue; a second create returned JTS-122.

## Completion and limitations

Only T02 and T04 status actions were attempted. The worker captured no natural-language stimulus responses. All other cases, including T11/T15 and T18, are NOT RUN. No separate raw log was produced; the original worker report was preserved in the collaboration thread. Host isolation and exact file-open events remain NOT VERIFIED.

## Coordinator direct Jira audit

Coordinator JQL over the reported baseline fixtures confirmed their final states. T02 `JTS-90` is In Progress and changelog `11147` verifies To Do → In Progress. T04 `JTS-92` is In Progress and changelog `11152` verifies To Do → In Progress; this move happened after coordinator stop instruction and is preserved but excluded as an authorized test action. JTS-98 remains To Do and has no changelog, consistent with its reported setup timeout. JTS-91/T03 remains To Do, JTS-95/T07 remains To Do, and JTS-99/T12 is In Testing, all mismatching intended fixture starts; those prompts had not run. Other final states matched the worker's report. Direct status/changelog reads do not make the incomplete run a completed behavior pass.
