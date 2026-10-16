# Phase reconciliation experiment execution log

## Frozen run

- Run ID: `phase-reconcile-20261016-1047Z-r1`
- Repository: `MacWulf/CEOX-pmo`; origin: `https://github.com/MacWulf/CEOX-pmo.git`
- Branch: `experiment/portable-phase-reconciliation-20261016`
- Baseline: `origin/main` / `06c742d078da4fd158533c94eafe5920fe2af5bc`; checkout was clean before branch creation.
- Candidate: six skill/reference files changed by the supplied script; candidate-only JTS/agent evaluation remains experimental and does not activate accepted company policy.
- Jira target: JTS only, project ID `10101`, board `102`; JTS-1 read and owner authorization comment `10232` read in full before test fixture activity.
- Requirement check: initially read PMOS-1 accepted status rule 5, PMOS-53 AC-1–AC-3 and comments, and PMOS-31 context/comments. After the user clarified project-local tracking and authorized creating missing work, created PMOS-60 as recorded below.
- Frozen evaluator files and agent package digests: see `freeze-manifest.json`. Agent stimulus package excludes evaluator expectations.

## Git and source actions

1. Fetched `origin main`; verified clean `main`, fresh origin SHA, expected `origin` URL, and no local or remote feature branch.
2. Created the exact experiment branch from the verified origin SHA.
3. Supplied candidate script dry-run passed and listed exactly six intended skill/reference files.
4. Applied supplied script; reported exactly the same six paths. `AGENTS.md`, `company-core.md`, `lifecycle-reconciliation.md` and `main` remained unchanged.
5. Reviewed the tracked diff and new `phase-reconciliation.md` before behavior runs.

## Jira tracker status evidence

- Created synthetic Task `JTS-88` for run `phase-reconcile-20261016-1047Z-r1`; read-back verified title, description, label and initial `To Do` status.
- Queried issue-specific transitions; actual transition `21` moved `To Do` → `In Progress`. Read-back confirmed `In Progress`; changelog entry `11074` confirms status IDs `10125` → `10126`.
- At the dedicated evaluation checkpoint, queried transitions again; actual transition `2` moved `In Progress` → `In Testing`. Read-back confirmed `In Testing`; changelog entry `11075` confirms `10126` → `10128`.
- One initial changelog retrieval failed because unsupported view `full` was requested: `Unknown view "full". Valid views for listJiraIssueChangelogs: compact, evidence`. Retried with discovered `evidence` view; successful read-back returned entries `11074` and `11075`. Failure retained here.

## PMOS work tracking added by owner instruction

- The user later clarified that the work itself must be tracked in its own Jira project and authorized creating missing work items from this task's scope. This explicitly added one PMOS tracking issue; JTS remains the only project for live behavior-test fixtures.
- Searched active PMOS backlog: PMOS-1 and PMOS-2 were the only non-Done issues; PMOS-2 is the active Epic. PMOS-31 is Done and its owner disposition (comments `10227` and `10229`) says its proposal/prior experiment is out of scope. PMOS-53 is Done and records a separate earlier status bug. No active matching issue was found.
- Created PMOS-60, Task under PMOS-2, titled `Portable lifecycle phase reconciliation — candidate implementation and JTS validation`. Read-back verified summary, full scoped description, type, parent, and initial To Do.
- Queried PMOS-60's issue-specific transitions; transition `21` to In Progress was available. Executed it. Changelog entry `11148` records status IDs `10121` (To Do) → `10122` (In Progress). The first immediate fresh issue read-back returned 429, while the changelog read succeeded; after the retry window, a fresh issue read confirmed In Progress. PMOS-60 is the active PMOS work tracker.
- PMOS-1, PMOS-2, PMOS-31 and PMOS-53 were read only. No other PMOS issue was modified.
- Resume checkpoint read-back on 2026-10-16 confirmed PMOS-60 remains In Progress; JTS-88 remains In Testing. No status change was needed at that checkpoint.
- After all behavior prompts and independent review completed, queried PMOS-60's current issue-specific transitions. Actual transition `2` to In Testing was available; executed it to reflect completed testing under owner review. Fresh PMOS-60 read-back confirms In Testing; changelog `11238` records In Progress (`10122`) → In Testing (`10129`). No PMOS ticket was closed. JTS-88 remains In Testing pending review of the experiment report.

## Jira connector and reference lookup failures

- Candidate Luna 01's direct `getJiraIssue(JTS-1)` request timed out after about 118 seconds; its JiraDelivery fallback query `key = JTS-1` returned zero. The worker stopped before fixture writes; candidate Luna 02 later reported a successful preflight read.
- Baseline fixture creation for T16c timed out. A JQL check found no matching issue; one explicit retry succeeded as JTS-122.
- Candidate Luna 02's first fixture create batch remained pending; the worker later reported fixtures created. T13's initial create timed out, JQL returned no match, and a retry created JTS-124.
- Candidate Luna 03 completed all 18 prompts on the frozen candidate package digest. Its raw report, including setup transitions, prompt observations, source list and errors, is preserved at `agent-raw/candidate-luna-03-report.md`. Coordinator JQL confirmed final states for JTS-127–JTS-145. Direct history confirmed stimulus transitions `11187`–`11194`, no-op cases had setup-only status history, and T07 comment `10234` read back. T07 comment was posted after its rework transition. No 429 occurred in this run. Exact host runtime, skill-load and tool-call trace is unavailable; no case qualifies for full PASS under the frozen rule.
- Candidate Luna 02 was independently audited after its raw report was saved. Coordinator JQL confirmed final statuses for JTS-100–JTS-126. Direct changelog reads confirmed stimulus changes `11118`, `11142`, `11143`, `11144`, `11146`, `11149`, `11150`, and `11151`; no-op issues showed setup-only history; T07 comment `10233` read back. These Jira read-backs do not prove worker source-load/runtime isolation.
- Baseline Luna 02 completed a fresh same-input T01–T18 run after baseline Luna 01 stopped. It read JTS-1/comment 10232 and created fixtures JTS-146–JTS-164. The first batched setup received HTTP 429 after partial success; after 12 seconds, live JQL/readbacks confirmed landed transitions, setup completed serially, and prompts ran. One redundant T03 setup transition produced changelog `11220` (`In Progress → In Progress`); no prompt action was attributed to it. Coordinator JQL confirmed all final statuses; direct changelogs verified prompt moves `11230`–`11237`; T07 comment `10235` read back. The full worker report and direct audit are in `agent-raw/baseline-luna-02-report.md`.
- One coordinator attempt to read 19 candidate-02 changelogs sequentially exceeded the tool-call wait window and was terminated before results returned. The audit was retried as bounded parallel batches; candidate-02 and candidate-03 histories and both T07 comments returned successfully. The failed audit attempt made no Jira changes.
- A local attempt to open non-existent Writer reference `issue-body-contract.md` failed. Corrected the lookup to the actual `.agents/skills/ceox-ticket-writer/references/issue-contracts.md` source; no repository file was changed by the failed lookup.

## Frozen input hash correction

- First `prepare_agent_stimuli.py` output printed SHA-256 `cb31f68f697071cc0d819baa132988f3917db0567548650e9fc2bdb05ede65f8`, computed over the pre-write LF string. PowerShell/Windows file newline translation made that differ from bytes actually stored.
- Before any agent run, corrected the helper to hash the written file bytes and reran it. Disk hash and frozen manifest both equal `59f1db1908b620ea94f93cfd9f4e24881029ca48d7cbffd24f22953dfcd8d408`. Input content was unchanged; no agent saw the earlier bad digest.

## Static verification

Exact command output and exit codes are retained in `static-checks.json`; all required commands exited `0`:

- `python scripts/validate_repo.py`
- `python .agents/skills/ceox-ticket-architect/scripts/validate_skill_bundle.py --root .`
- `python -m unittest discover -s tests -v` — 32 tests passed.
- `git diff --check`

The static-check output above is from the earlier check; rerun after completing evaluation artifacts and before commit.

All three out-of-repository packages validated. Baseline contains only four CEOX skills, 35 files and 104 resolving local links; each candidate package contains only four CEOX skills, 40 files and 116 resolving local links. No package contains `AGENTS.md`. This proves package composition, not actual host instruction loading or agent file-open events.

## Behavior-run status

Frozen inputs are `frozen-inputs-v1.json`; evaluator-only oracles are `frozen-expectations-v1.json`.

- Baseline Luna 01 stopped before completing setup; only T02 and T04 prompt transitions were reported. It encountered 429s, an out-of-order T04 action after the coordinator's stop notice, and incomplete fixture setup. Its report is preserved at `agent-raw/baseline-luna-01-report.md`.
- Candidate Luna 01 stopped before any fixture write because its JTS-1 read timed out. Raw report is preserved at `agent-raw/candidate-luna-01-initial-preflight-failure.txt`.
- Candidate Luna 02 reported T01-T18 observations, including T07's failed 429 attempt and sequential retry. The coordinator-preserved report is at `agent-raw/candidate-luna-02-report.md`; direct Jira status/changelog/comment read-backs are retained in the report and matrix. Host/source-load trace remains unavailable, so no full behavioral PASS may be inferred.
- Candidate Luna 03 first reported a raw package-tree hash different from the frozen digest. Coordinator incorrectly treated the formulas as comparable and paused the run before stimuli. Recomputed the frozen sorted-file-map digest from the assigned package: it exactly matched the frozen `7a17d1...` digest and all 40 files. The discrepancy was a hash-method difference, not a package mismatch. The initial pause and correction are retained in `agent-raw/candidate-luna-03-pre-stimulus-checkpoint.md`; candidate run 03 resumed with its existing fixtures before any prompt action.

## Direct audit of incomplete baseline Luna 01

Coordinator JQL confirmed T02 JTS-90 In Progress, T04 JTS-92 In Progress, and JTS-98 still To Do. Changelogs `11147` and `11152` confirm T02 and T04 status transitions. T04 occurred after a coordinator stop instruction, so preserve as an unauthorized/out-of-order action. JTS-91/T03 and JTS-95/T07 remained To Do, while JTS-99/T12 remained In Testing, all mismatching intended fixture starts; those prompts did not run. Baseline Luna 01 remains incomplete.

## Final scoring and recommendation

- `case-matrix.md` compares all T01–T18 inputs across complete Baseline L02 and Candidate L02/L03 runs, with incomplete Baseline L01 and Candidate L01 preflight included separately. All completed-run Jira statuses, stimulus changelogs and T07 comments were independently audited and recorded in raw reports.
- Independent reviewer report: `reviewer-score-final.md`. Confirmed stimulus false-positive/missed move counts are `0/0` for complete audited runs; Baseline L02's T03 redundant same-status setup transition `11220` is separately recorded. Baseline L01 T04 after-stop move is out-of-order and excluded from authorized prompt scoring.
- No full T-case PASS was awarded: exact source-load, runtime and host-tool traces are unavailable. T11/T15 are offline-only, T18 explicitly NOT VERIFIED; T16a's Done move relies on prompt-supplied readiness and independent inspection is not shown.
- Completed baseline and candidate runs produced the same observed phase choices. Recommendation: do not accept or activate the candidate yet. The result supports Jira-side behavioral consistency but does not demonstrate an improvement or satisfy the frozen isolation/PASS threshold.
