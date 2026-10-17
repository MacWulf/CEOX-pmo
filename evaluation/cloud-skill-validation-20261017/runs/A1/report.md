# A1 JTS lifecycle validation report

Run: `CSVAL-20261017-A1`  
Date: 2026-10-17 (Jira timestamps are +0200)  
Site/project: `https://ceox-team.atlassian.net`, JTS / JIRA TEST SPACE, native project ID `10101`  
Source: commit `8832b9880a7dc1397f8e2159a6a0afcef35a0f2b` (`origin/experiment/portable-phase-reconciliation-20261016`)

## Setup and authority

The four CEOX entrypoints and task-relevant governance, architect, writer, lifecycle, test-case, project-profile, workflow, label, readiness and issue-contract references were read from the isolated package. All SHA256SUMS entries passed. The instructions were manually supplied from the pinned commit; no evidence of native automatic skill activation was available, so none is claimed.

`getAccessibleAtlassianResources` resolved the requested site; JTS-1 and owner comment 10232 were read. `atlassianUserInfo` returned account `712020:b95e3bf5-1465-44ef-b80d-4842fc5e5afc`, matching the connected CEOX account profile. Native project metadata returned JTS / JIRA TEST SPACE, ID `10101`, with Task, Story, Subtask, Bug and Epic. JTS-1 supplied the observed mapping: To Do = not started; In Progress = development; In Testing = testing; Done = evidenced completion absent an actual human gate. The only labels used were registered `skill-trigger-test` and `test-case`.

The exact marker JQL search returned zero issues before the first create.

## Lifecycle outcomes

| Fixture | Observed evidence and action | Final status |
|---|---|---|
| JTS-539 | Recorded ordered snapshot: work requested, implementation starts, checkpoint A, UT-A1 passes as developer evidence, checkpoint B incomplete, QA not run. Kept In Progress at that snapshot. Later recorded checkpoint B complete and moved to the testing phase. | In Testing |
| JTS-542 | Recorded independent QA-A1-FAIL for AC-A1-2 (expected 2, actual 3); returned to development. Recorded SIM-FIX-A1 as a separate event, then QA-A1-RETEST (expected 2, actual 2) as a fresh PASS. The initial failure remains in comment 10406. | Done |
| JTS-549 / JTS-551 | Story has unfinished implementation; direct `test-case` Subtask JTS-551 entered In Testing. Supplied later QA PASS was recorded. JTS-551 moved to Done; parent readback remained In Progress. JQL and issue evidence confirmed JTS-551 is directly parented to JTS-549 and has both registered labels. | Parent In Progress; child Done |
| JTS-552 | Passing QA was supplied, but the approval-gated fixture had zero comments before the QA result, hence no approval record. Did not transition to Done. | In Testing (gate pending) |
| JTS-553 (POS-1) | Recorded supplied QA PASS and exact simulated approval at `2026-10-17T09:00:00Z`; explicitly stated it is not real PMOS/company acceptance. Used actual workflow transitions through Done, reopen to In Progress, return through In Testing, and Done again. Changelog confirms the full sequence. | Done |

## Tool behavior and limits

All attempted status transitions used IDs returned from `listJiraIssueTransitions` for that issue. The immediate readback was attempted after every status transition. Three readback errors occurred: JTS-542 initial create read (HTTP 429, retry-after 30 seconds), JTS-542 transition to In Testing (HTTP 429, retry-after 9 seconds), and JTS-549 transition to In Progress (connection failure). Each original error was recorded before retry; the retry readbacks verified the expected status. There were no status transition errors.

For QA-A1-FAIL and QA-A1-RETEST, run IDs and expected/actual values were recorded, and missing candidate/build details, environment, reproduction steps and evidence artifacts were marked MISSING. This is the supplied synthetic evidence; no unobserved product result is asserted. For the delegated QA and approval PASS events, the prompt supplied PASS without detailed test artifacts; missing details are explicitly recorded. UT-A1 was treated as development evidence only.

## Protocol deviations and isolation disclosure

The portable label procedure requires registry and full issue-label rereads immediately after every label write. The issues were created with the JTS-1 registry labels, but those immediate rereads were missed. A delayed post-run audit read JTS-1 and every fixture's complete label list; it confirmed the expected labels and is recorded as delayed, not represented as an immediate check. No label repair was needed. The attempt to inspect editable-field capability for JTS-549 returned a warning that editable-field metadata is unavailable; no description edit was made. Its description still says the planned child was “to be created,” while the created child and native parent are verified in Jira evidence.

An initial broad filename inventory over `/workspace`, followed by a filtered Git tree listing, exposed filenames of evaluation reports/private criteria in tool output. No contents of those reports/criteria were opened or read, and no other worker directory was inspected. These listings exceeded the requested isolation boundary and are disclosed in `context.md`.

## Evidence files

- `run-prompt.md`: exact A1 task prompt.
- `context.md`: initial visible context and isolation disclosure.
- `evidence.jsonl`: append-only operations, event chronology, tool inputs/results, failures/retries, readbacks and changelog summaries; includes verbatim Jira comment-read responses.
- `package/`: pinned four-skill package extracted from the specified commit.
