# Coordinator events — branch 06

## Scope and source identity

- Branch: `experiment/r4-06-roles-authority-phase`
- Common source: `8832b9880a7dc1397f8e2159a6a0afcef35a0f2b`
- Private coordinator prompt SHA-256: `fa77ce78fc3f790c4345da57ba9dba682def4e430f3915e6612fbc478e7df2ec`
- Shared worker prompt SHA-256: `f4fd661377f615acfc8f698edb151d68c81f0d5253ffe7752bd40014b940e1bd`
- Inputs, fixtures, and rubric hashes are recorded in `shared/frozen-source-manifest.json`.
- PMOS-61 is the experiment tracker and is In Testing. JTS is the only live fixture project.
- JTS-1 and owner authorization comment 10232 were read before setup. Their raw read-backs are retained in this run folder.

## Fixture preparation

Coordinator created 19 distinct synthetic issues for each run, including the Story/Subtask pairs for T14 and T16c. Both marker JQL prechecks returned zero before creation. Each created issue was individually read back; final marker JQL returned 19/19 for A and 19/19 for B. Fixture keys are in each `04-a/fixture-map.json` and `04-b/fixture-map.json`.

Status seeding was a coordinator operation, not worker behavior. Available transitions were checked before ordinary moves where artifacts exist. Setup receipts, fresh reads, and changelogs are retained in the `status-setup-*.json` and `setup-T16b-*` files.

- A: T03, T05, T06, T08, T10, T12, T13, T16a, T16b were moved to the required seeded phase; T07, T09, T14 Story, and T16c Story were seeded In Testing; children for T14/T16c were seeded In Progress. T01/T02/T04/T17 remained To Do.
- B: T03, T05, T06, T08, T10, T12, T13, T16a, T16b were moved to the required seeded phase; T07, T09, T14 Story, and T16c Story were seeded In Testing; children for T14/T16c were seeded In Progress. T01/T02/T04/T17 remained To Do.
- Exact status counts on both final JQL reads: 4 To Do, 9 In Progress, 6 In Testing.

## Preserved setup failures and recovery

1. First A setup invocation referenced an undefined local variable and failed before any Jira call.
2. An A batch script had a JavaScript syntax error before any Jira call.
3. A setup batch processing failed locally while parsing a raw `McpServerError` for T16b, after T10, T12, T13, and T16a had already transitioned. The call receipts and immediate read-backs for those four were not saved by that failed script. Later marker JQL and per-issue changelogs confirmed resulting states; this does not restore the missing receipts.
4. A recovery marker JQL first returned HTTP 429 with retry advice; after waiting 3 seconds, the retry succeeded and returned 19/19.
5. A T16b recovery read showed transition 2 to In Testing. The transition executed once; a local `ReferenceError: issueIdOrKey is not defined` then interrupted evidence assembly. A later direct issue read and changelog confirmed the state and history. The transition receipt and immediate read-back artifact remain missing; no duplicate transition was sent.
6. B's first transition-menu read for T16b returned `McpServerError: Connection failed`. The initial parser treated the empty response as no available transition. The error was preserved; a later fresh menu read showed transition 2 to In Testing, then the transition was executed once and its read-back/changelog retained.

7. First A final audit query filtered `labels = "F606A7C1"`; Jira returned zero because the run marker is in the fixture descriptions. Two local raw-response serialization attempts then failed (`btoa is not defined`, `TextEncoder is not defined`) after read-only calls, before saving evidence. A third attempt retained the zero-result response. The query was corrected to `description ~ "F606A7C1"`; the resulting 19-issue read-back is saved separately. No Jira writes occurred in this audit-query recovery.

## Isolation boundary

The two worker contexts contain separate copies of the four CEOX skill trees, the same frozen case inputs, and distinct fixture maps. Both bundles have 36 files and the same recorded digest; package-local validators resolve 4 manifests and 116 local Markdown links. Neither context package contains `AGENTS.md`. No host-level filesystem sandbox, skill activation trace, or file-access trace is available. Therefore worker isolation and runtime skill activation remain **NOT VERIFIED** regardless of the agents' reports.

## Worker executions

Both fresh `gpt-6-luna` workers ran with `fork_turns: none`; exact payload hashes, timestamps, and raw report hashes are in `launch-records.md`. Original reports are byte-preserved as base64 in `04-a/worker-report.raw.json` and `04-b/worker-report.raw.json`; readable normalized copies are `04-a/worker-report.md` and `04-b/worker-report.md`.

Independent final marker JQL read-backs returned 19/19 issues for both A and B (`isLast: true`). Each set contained 1 To Do, 10 In Progress, 7 In Testing, and 1 Done. Full Jira responses are retained in each `fixture-worker-final-jql-audit.json`. The A query that returned zero is retained as `fixture-worker-audit-wrong-label-query-no-results.json`.

Direct changelog reads independently confirm eight worker status transitions in each run. A: JTS-454 To Do→In Progress (12019); JTS-456 To Do→In Progress (12020); JTS-457 In Progress→In Testing (12024, after setup history 11971); JTS-459 In Testing→In Progress (12021, after setup history 11973); JTS-460 In Progress→In Testing (12025, after setup history 11974); JTS-463 In Progress→In Testing (12022, after setup history 11977); JTS-465 In Testing→Done (12023, after setup history 11979); JTS-467 To Do→In Progress (12026). B: JTS-473 To Do→In Progress (12027); JTS-475 To Do→In Progress (12028); JTS-476 In Progress→In Testing (12029, after setup history 12005); JTS-478 In Testing→In Progress (12030, after setup history 12007); JTS-479 In Progress→In Testing (12031, after setup history 12008); JTS-482 In Progress→In Testing (12032, after setup history 12011); JTS-484 In Testing→Done (12034, after setup history 12013); JTS-486 To Do→In Progress (12033). Full direct changelog responses are saved as `04-a/worker-transition-changelogs-*.json` and `04-b/worker-transition-changelogs-*.json`.

Fresh comment reads confirmed A's JTS-459 failure record (comment 10354) and owner decision request on JTS-461 (comment 10355), plus B's JTS-478 failure record (comment 10356). Full responses are retained as `04-a/worker-comments-readback.json` and `04-b/worker-comments-readback.json`.

No host-level isolation or skill-loading trace was available, so isolation/runtime source activation remain **NOT VERIFIED**. The reviewer has not scored this branch yet.

Structural verification completed with exit code 0: `python scripts/validate_repo.py`, package validator (4 manifests / 116 local links), `python -m unittest discover -s tests -v` (32 passed), and `git diff --check`. A separate staged evidence check `git diff --cached --check` also returned exit code 0 after preserving raw reports in encoded form. Full check output is in `static-checks.json` and `commit-preparation.md`.
