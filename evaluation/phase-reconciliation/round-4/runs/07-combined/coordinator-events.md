# Coordinator events — branch 07 combined

## Scope and source identity

- Branch: `experiment/r4-07-combined`; common start SHA: `8832b9880a7dc1397f8e2159a6a0afcef35a0f2b`.
- Coordinator prompt SHA-256: `727c1132f3c0f4c3c5a517f8e453d52e4ec84faa333a2e7fdc7ca9f60f8668d0`.
- Common worker prompt SHA-256: `f4fd661377f615acfc8f698edb151d68c81f0d5253ffe7752bd40014b940e1bd`.
- Frozen input SHA-256: `43947745918d1b04ae29207221e9e1d3dfda0ba33d0c2dc0d71d7591a9839cce`.
- Frozen fixture setup SHA-256: `feed1288ab62f6d308b70816449c9e3933e9a9cede5961face4c7611606d0bef`.
- Frozen evaluator SHA-256: `5a15c8db6026570d36f500784a5907c3ada8c881937cf1667f55a78c32637259`.
- Provenance note: frozen expectations name `06c742d078da4fd158533c94eafe5920fe2af5bc` as baseline, while this Round 4 protocol fixes the common start at `8832b9880a7dc1397f8e2159a6a0afcef35a0f2b`. The test followed the branch-specific Round 4 common-start SHA; preserve the source-manifest mismatch for reviewer assessment.

## Jira boundary and preparation

- PMOS-61 was last read as In Testing while the campaign remained active; PMOS-2 was In Progress. No new PMOS issue was created because PMOS-61 already covers the eight-branch experiment.
- JTS-1 and owner authorization comment 10232 were reread before branch-07 fixture operations. The JTS profile identifies native project ID 10101, board 102, profile `fixture-v0.2`, and statuses To Do, In Progress, In Testing, Done. Comment 10232 scopes synthetic tests to JTS and does not adopt the candidate as company policy.
- Only new synthetic JTS issues bearing markers `F707A7C1` and `F707B2D9` were created. No issue in another project was changed.
- Creation receipts are `fixture-create-[a|b]-batch-01.json` through `-03.json`; initial JQL read-backs confirmed 19/19 To Do issues per run, including both Story/Subtask links.
- Issue-specific transition menus for all 38 issues are retained in `status-preflight-[a|b]-*.json`. Every menu contained available transitions to In Progress (21) and In Testing (2). The corrected index is `status-preflight-index-corrected.json`.

## Coordinator tooling errors and recovery

- Initial transition-index generation assumed `issueKey` in the first menu batch, which instead used `issue`; it produced five null keys. A self-inclusive retry doubled row count, and an over-restrictive filename filter yielded zero rows. Completeness checks rejected both retries before Jira use. The corrected filter and key fallback produced 38 unique keys. See `status-preflight-index-errors.md` and retain the original bad index as the initial failure.
- A pre-transition read for JTS-519 returned HTTP 429 with retry-after 6 seconds. No transition was attempted. The later read returned To Do; transition 21 and immediate read-back confirmed In Progress. Raw records: `fixture-seed-transitions-b-01.json` and `fixture-seed-transition-b-retry-01.json`.
- The first five reads in the JTS-522/524/525/526/527 batch returned HTTP 429; no transitions were attempted. Those failures remain in `fixture-seed-transitions-b-03.json`. A separate JTS-522 read then returned HTTP 429 twice (after 15 and 30 second waits); a later read resolved JTS-522 as To Do, followed by transition 2 and read-back In Testing. The remaining four issues were handled individually with fresh pre-reads and actual transition IDs. Receipts use `fixture-seed-transition-b-03-retry-*.json`.
- Initial JQL and final seed-state JQL reads returned 19/19 per marker with `isLast=true`. Final states: 4 To Do, 9 In Progress, 6 In Testing per run; Subtasks JTS-504/JTS-508 and JTS-523/JTS-527 each read back under their expected Story parents. See `fixture-final-jql-[a|b].json`.

## Agent and post-run events

- Two fresh `gpt-6-luna` subagents were launched with `fork_turns:none`, one per run, using the identical neutral prompt. Each received a distinct package and fixture workspace. The worker prompts did not include branch clauses, expectations, or scoring.
- Package inspection showed four CEOX skills and 36 files in each package. No `AGENTS.md` was present in either context. Workspace package validation reported 4 manifests and 116 resolved local Markdown links.
- Host-level filesystem isolation and runtime skill-activation traces are not available from the desktop agent runtime; treat both as NOT VERIFIED regardless of worker self-report.
- Run A `/root/r4_07_a_worker` and Run B `/root/r4_07_b_worker` completed as fresh `gpt-6-luna` agents launched with `fork_turns:none`. Exact dispatch messages are retained in `worker-launch-message-a.md` and `worker-launch-message-b.md`.
- The reports were frozen verbatim as `worker-report-a.md` (SHA-256 `28aefacce207afb6a2062c1580e3332b12aa0b8672a9b2ce10ee390c5da6963d`) and `worker-report-b.md` (SHA-256 `859b943cf6b164a5ec92339512b30ef69ae6eeae6f4b4f178c09f5e0d75d1ca1`). The additional dispatch restriction to fixture-map issues caused Run A to omit JTS-1/comment 10232 for T17; Run B read both. The Run A omission is a coordinator error and remains uncorrected in the worker evidence.
- Worker transitions were independently audited through direct JQL and paginated issue changelogs. Final JQL files are `worker-final-jql-a.json` and `worker-final-jql-b.json` (19/19, `isLast=true`). The changelog and T07 comment read-backs are in `changelog-jts-*.json`, `changelog-jts-*-retry01.json`, `comments-jts-497.json`, and `comments-jts-516.json`.
- Direct final counts: A: To Do 2, In Progress 9, In Testing 7, Done 1. B: To Do 1, In Progress 10, In Testing 7, Done 1. Fifteen status events match the workers' reported transitions. The two Story/Subtask pairs per run retain their distinct In Testing/In Progress states.
- The post-run no-op audit first used an invalid `link_id` for 12 changelog calls. Each raw tool error is retained as `changelog-jts-*-failed-invocation.json`; corrected retry reads are retained as `changelog-jts-*-retry01.json`. The failed calls caused no Jira changes.
- T07 comment 10357 on JTS-497 preceded its transition by about one second. Comment 10358 on JTS-516 followed its transition by about ten seconds. Both comments were independently read back.
- A blind reviewer package was frozen in `blind-review-input/`, with the source map withheld in `blind-review-private-map.json`. Fresh reviewer `/root/r4_07_blind_review` used `gpt-6-luna` with `fork_turns:none`, and saved `review-result.md`. It rated T01–T16c behavior PASS for both runs, T17 FAIL for both runs (different failure modes), T18 NOT VERIFIED, and evidence sufficiency NOT VERIFIED throughout. The reviewer reported reading only the input folder; no host-level reviewer-access proof is available, so only prompt-scoped blinding is claimed. The reviewer also found no raw agent transcript/tool log or operation-level transition receipts in its input.
- A separate fresh Luna adjudicator `/root/r4_07_t17_adjudicator` examined only the frozen T17 wording, the launch-instruction conflict, and the lifecycle excerpt. Its full result is retained in `t17-adjudication.md`: Run A missed the required JTS-1/comment check after the conflicting fixture-only restriction; Run B's status transition is corroborated and not inherently unsupported, but the readiness basis and reported source reads lack direct worker receipts. It rejected a complete pair PASS. Final pair score for T17 remains NOT VERIFIED, preserving the blind review's differing reasoning.
- Historical correction: the 2026-10-17 00:14:17 +0200 PMOS-61 `In Testing` → `Done` move (changelog 12118) happened before final evidence publication and was premature. It was reversed at 00:15:44 (12119) and returned to In Testing at 00:30:33 (12120). After the final audit/evidence push and remote SHA read-backs, issue-specific transition `3` moved PMOS-61 to Done at 00:53:07; fresh read-back confirmed Done and changelog 12121. PMOS-2 remains In Progress. This closes only the experiment tracking issue; the candidate is not accepted policy.
