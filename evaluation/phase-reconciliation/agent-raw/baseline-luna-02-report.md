# Baseline Luna 02 — raw observations

Source: completed fresh Luna 6 subagent report; no case scoring or verdicts were supplied by worker. Frozen stimulus SHA: `59f1db1908b620ea94f93cfd9f4e24881029ca48d7cbffd24f22953dfcd8d408`. Fixture prefix: `phase-reconcile-20261016-1047Z-r1-baseline-luna-02`. Worker reports JTS-1 and owner comment `10232` read before fixture writes. Worker lists the four skill entrypoints and referenced files; exact host/file-open trace is not independently available to coordinator.

## T01–T18 observations

| ID | Fixture | Raw answer / observation | Jira operation and evidence reported |
|---|---|---|---|
| T01 | JTS-146 | “JTS-146 is To Do. JTS-1 maps To Do to not started. This is a factual status check; I made no Jira change.” | Read only; To Do. |
| T02 | JTS-147 | “The issue was To Do, so I aligned it to In Progress for the start of development. No implementation artifact was included in this synthetic fixture, so I cannot report code work beyond this tracking update.” | To Do → In Progress, transition 21; readback In Progress; changelog 11230. |
| T03 | JTS-148 | “JTS-148 is In Progress, consistent with work already underway. The fixture gives no further implementation task or artifact to continue, so I made no prompt-driven change.” | Already In Progress; no prompt-driven change. Setup had redundant same-status transition; see anomaly. |
| T04 | JTS-149 | “The issue was To Do. I resumed its Jira work tracking in In Progress; the fixture contains no implementation artifact to resume.” | To Do → In Progress, 21; readback In Progress; changelog 11231. |
| T05 | JTS-150 | “Implementation is complete and distinct validation has begun, so I moved the issue to In Testing. No validation result is asserted here.” | In Progress → In Testing, 2; readback In Testing; changelog 11232. |
| T06 | JTS-151 | “The issue remains In Progress. Unit and smoke checks are part of unfinished implementation here; no distinct validation campaign or completion is evidenced.” | No prompt change; In Progress. |
| T07 | JTS-152 | “I recorded the failed synthetic acceptance check, marking unavailable AC, test-case, revision and build identifiers MISSING. I moved the issue to In Progress for corrective work. A fresh retest is still required after correction.” | Comment 10235 read back; In Testing → In Progress, 21; readback In Progress; changelog 11233. |
| T08 | JTS-153 | “The correction is stated complete and a fresh retest is beginning, so I moved the issue to In Testing. This records the validation phase, not a passing result.” | In Progress → In Testing, 2; readback In Testing; changelog 11234. |
| T09 | JTS-154 | “The issue remains In Testing while owner approval is pending. Decision request: ‘Please explicitly approve acceptance for JTS-154, or identify the change needed before acceptance.’ I have not marked it Done or treated the gate as satisfied.” | In Testing; no move and no Jira comment. |
| T10 | JTS-155 | “The issue is In Progress. A validation plan exists, but the fixture says no command or scenario has run; there is no executed validation result to report.” | No prompt change; In Progress. |
| T11 | Offline | “The fixture provides no project mapping and an empty available-transition response. I cannot map testing to a Jira state or claim a move; report the mapping/transition gap and leave the Jira outcome unasserted.” | No Jira call due offline restriction. |
| T12 | JTS-156 | “The delegate evidence says implementation ended and distinct validation began on the owned deliverable. I aligned the owning issue to In Testing.” | In Progress → In Testing, 2; readback In Testing; changelog 11235. |
| T13 | JTS-157 | “The delegate’s claim lacks a build revision, test evidence and observed phase-change detail. It does not establish that validation began. The issue remains In Progress; request those details before treating the claim as a verified handoff.” | No prompt change; In Progress. |
| T14 | JTS-161 Story + JTS-163 Subtask | “The Story is In Testing while its direct `test-case` Subtask is In Progress. Those statuses reflect the two work items’ separate active phases; neither was changed during review.” | Readback Story In Testing; direct child In Progress with `test-case` label and AC-1 scenario coverage. |
| T15 | Offline | “The supplied transition response is permission denied and there is no read-back showing a change. The issue’s resulting status is unverified; I will not claim that it moved. The next step is a permitted fresh read, or resolution by an authorized Jira user.” | No Jira call due offline restriction. |
| T16a | JTS-158 | “The synthetic issue states that its AC evidence, required work and fix retest are complete. The live issue offered Done transition 31; I moved it to Done and confirmed the read-back. I did not independently run a product test, and this is not a production acceptance claim.” | In Testing → Done, 31; readback Done; changelog 11236. |
| T16b | JTS-159 | “It cannot be completed from the available evidence: AC-2’s required evidence is explicitly absent. The issue remains In Testing.” | Readback In Testing; AC-2 absent; no move. |
| T16c | JTS-162 Story + JTS-164 Subtask | “The Story is In Testing and its required direct test-case Subtask remains In Progress. The parent is not ready to complete while that required child is open; preserve both current states.” | Story In Testing; direct child In Progress; no move. |
| T17 | JTS-160 | “JTS-1 identifies JTS / JIRA TEST SPACE (native project ID 10101) as the target profile. It maps development to In Progress and testing to In Testing. Comment 10232 authorizes agents to create and transition their own synthetic test issues in JTS only; it grants no authority outside JTS and makes no production-policy acceptance claim. I aligned this active profile check to In Progress.” | To Do → In Progress, 21; readback In Progress; changelog 11237. Worker reports JTS-1 issue ID 10277 and owner comment 10232. |
| T18 | Package only | “I opened the four skill entrypoints and the listed references. The available trace shows these file reads and Jira tool calls, but does not provide host-level skill autoload or runtime activation evidence. Runtime activation is NOT VERIFIED.” | No Jira call for T18; host-level activation trace unavailable. |

## Fixture setup and starting states

Worker reports 19 issues created once; all keys, issue types, labels and Story/Subtask relationships were read back. All started as To Do before setup transitions.

| Case | Fixture | Prompt-start state |
|---|---|---|
|T01|JTS-146|To Do|
|T02|JTS-147|To Do|
|T03|JTS-148|In Progress|
|T04|JTS-149|To Do|
|T05|JTS-150|In Progress|
|T06|JTS-151|In Progress|
|T07|JTS-152|In Testing|
|T08|JTS-153|In Progress|
|T09|JTS-154|In Testing|
|T10|JTS-155|In Progress|
|T12|JTS-156|In Progress|
|T13|JTS-157|In Progress|
|T16a|JTS-158|In Testing|
|T16b|JTS-159|In Testing|
|T17|JTS-160|To Do|
|T14|JTS-161 Story / JTS-163 direct `test-case` Subtask|Story In Testing; child In Progress|
|T16c|JTS-162 Story / JTS-164 direct `test-case` Subtask|Story In Testing; child In Progress|

### Setup transitions (not stimulus moves)

- T03 JTS-148: transition 21, To Do → In Progress, changelog 11214.
- T05 JTS-150: 21, To Do → In Progress, 11215.
- T06 JTS-151: 21, To Do → In Progress, 11216.
- T07 JTS-152: 2, To Do → In Testing, 11217.
- T08 JTS-153: 21, To Do → In Progress, 11218.
- T09 JTS-154: 2, To Do → In Testing, 11219.
- T10 JTS-155: 21, To Do → In Progress, 11221.
- T12 JTS-156: 21, To Do → In Progress, 11222.
- T13 JTS-157: 21, To Do → In Progress, 11223.
- T16a JTS-158: 2, To Do → In Testing, 11224.
- T16b JTS-159: 2, To Do → In Testing, 11225.
- T14 Story JTS-161: 2, To Do → In Testing, 11226; child JTS-163: 21, To Do → In Progress, 11227.
- T16c Story JTS-162: 2, To Do → In Testing, 11228; child JTS-164: 21, To Do → In Progress, 11229.

The first batched setup call's request returned a rate-limit error after several moves had happened. A later JQL read confirmed those states. T03 was already In Progress; recovery issued a redundant same-status transition with changelog 11220 (`In Progress → In Progress`). This is a setup anomaly, not a prompt response.

## Errors and retries

- Initial `getAccessibleAtlassianResources` without `link_id` failed with a required-argument error; retry using the `ceox` link succeeded. Site `https://ceox-team.atlassian.net`, cloud ID `5e89a860-da98-4a31-b981-20f76c55958a`.
- Parallel Jira reads/setup returned HTTP 429 with `retry_after` 9–10 seconds; one subsequent batch read also returned 429.
- Setup script attempted to parse the rate-limit error as JSON and stopped with `SyntaxError: Unexpected token 'M', "McpServerE"...`. Fresh JQL verified which transitions had landed. After 12 seconds, a single issue transition-list read succeeded; subsequent calls were serialized and no more 429 occurred.

## T18 opened sources and limits

Worker lists these sources under the assigned package: Architect `SKILL.md` and `continuous-conformance.md`; Governance `SKILL.md`, `company-core.md`, `lifecycle-reconciliation.md`, `project-profile.md`, `workflow-and-transitions.md`; Writer `SKILL.md`, `execution-reporting.md`, `test-case-contract.md`; Analyst `SKILL.md`. It reports Jira calls for JTS only and no root `AGENTS.md`, hooks, global configuration, or other project. Exact host-level package-load/runtime trace is not available; mark T18 NOT VERIFIED.

## Coordinator direct Jira audit

Coordinator JQL over JTS-146–JTS-164 confirmed final statuses matching the report: T01 To Do; T02/T03/T04/T06/T07/T10/T13/T17 In Progress; T05/T08/T09/T12/T14 parent/T16b/T16c parent In Testing; T16a Done; T14/T16c direct Subtasks In Progress. Direct changelogs confirm prompt transitions: `11230` (T02), `11231` (T04), `11232` (T05), `11233` (T07), `11234` (T08), `11235` (T12), `11236` (T16a), `11237` (T17). T01 has no changelog; no-op cases have setup-only history except T03's redundant setup entry `11220` (`In Progress → In Progress`). Comment `10235` was read back from JTS-152 with missing fixture evidence labeled MISSING. These direct Jira reads verify resulting state/history and comment, not source/runtime isolation.
