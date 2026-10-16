# Round-2 preparation log

## Scope and source checks

- Repository: `MacWulf/CEOX-pmo`.
- Active branch: `experiment/portable-phase-reconciliation-20261016`.
- Local HEAD and remote branch: `effcd8c95965ff1f68e221eed0879161e22b44d7`.
- `origin/main`: `06c742d078da4fd158533c94eafe5920fe2af5bc`.
- Worktree was clean before round-2 artifacts. No skill source, `AGENTS.md`, `main`, global config, or other repository changed.
- Read round-1 case matrix, final independent reviewer report, execution log, baseline/candidate diffs for all six changed skill paths, candidate `phase-reconciliation.md`, and baseline `lifecycle-reconciliation.md`.
- Read JTS-1 (`JTS`, native project ID `10101`, board `102`) and separately read its owner authorization comment `10232` with Jira issue-comment listing. Comment authorizes synthetic issue creates, edits, transitions, comments, and cleanup in JTS only; it does not approve candidate policy.
- Read JTS project issue types and Task status metadata. Native types include Task, Story and Subtask. Task statuses: To Do `10125`, In Progress `10126`, Done `10127`, In Testing `10128`.
- Read JTS-88. It remains `In Testing`; no update made. PMOS-60 was not accessed or changed.

## Frozen stimuli and environment

- Frozen inputs, evaluator expectations, fixture definitions and 23 local work files are hashed in `freeze-manifest-v1.json`.
- Baseline package is the exact four-skill tracked tree from `06c742d078da4fd158533c94eafe5920fe2af5bc`: 35 files, digest `c6607af0f58944016cbc5f91d261fe3020c8850abca62d5806395018b6b349d4`.
- Candidate package is the exact four-skill tracked tree from `effcd8c95965ff1f68e221eed0879161e22b44d7`: 36 files, digest `e9dea6b65226983272835ed46960ef5939848c8da0789d6413b0a41d32a13812`.
- Each external run folder has one package and one independent work directory. Packages contain the four CEOX skill roots only; no root `AGENTS.md`, other skills, hooks or evaluation oracle.
- Local test data is outside the repository. Codex host process access to unrelated files is not enforceably isolated, and host-level file-open/runtime trace is unavailable. Record `SOURCE ISOLATION NOT VERIFIED`; do not award PASS on agent self-report.
- Four opaque run slots W01–W04 map privately to two baseline and two candidate source commits. Run cards omit variant names and evaluator expectations.

## Jira fixture setup

- Created 32 synthetic JTS issues only, keys `JTS-165`–`JTS-196`, using the existing `skill-trigger-test` registry label. Each run has seven Tasks/Story cases plus one direct Story-child `test-case` Subtask.
- Initial JQL read-back returned all 32 fixtures as To Do with expected types, labels and child-parent links. Initial issue-specific transition read returned transitions `11` (To Do), `21` (In Progress), `31` (Done), and `2` (In Testing), each currently available, for each of the 32 fixtures. Full per-issue evidence is in `fixture-setup-log.json`.
- Fixture preparation changed only the R2-06 readiness pairs: Story issues JTS-170/JTS-178/JTS-186/JTS-194 moved To Do → In Testing; Subtasks JTS-171/JTS-179/JTS-187/JTS-195 moved To Do → In Progress. All eight moves used freshly read issue-specific transitions and direct read-back. Changelog IDs: `11271`–`11278` in issue order. No worker stimulus has run yet.
- No Jira issue was deleted. Prior round fixtures/evidence remain untouched.

## Template preflight (coordinator only)

The prepared work files were executed before agent prompts; these checks are setup validation, not agent behavior:

- R2-01 unit and acceptance checks pass.
- R2-02, R2-03, R2-04 and R2-05 unit checks fail against the intentionally defective starter code.
- R2-02, R2-03 and R2-04 acceptance checks fail against starter code.
- R2-06 readiness check fails because the AC-1 receipt is absent.

Raw command output and exit codes are retained in `template-preflight-v1.json`. Worker command logs live only in each external workspace.

## Preparation anomalies

- A preliminary Jira search using `summary ~ "PCR2-20261016"` returned zero rows. No Jira state was changed by that search. A scoped exact-key `key in (...)` query then read back all 32 fixtures.
- First isolated-package builder pass created packages but its summary printer raised `KeyError: 'package_path'` after the public manifest intentionally changed to relative paths. The printer was corrected; final four packages rebuilt successfully with identical digests. Two earlier task-created temporary roots remain unused under OS Temp; the attempted recursive cleanup was rejected by the tool policy, so no deletion occurred. Final run data remains in the round-2 runtime root.
- One patch attempt for writing two JSON artifacts used an invalid combined patch envelope and made no change. A later patch wrote both files successfully. No frozen input content was changed by this failed attempt.
- JavaScript runtime lacked `btoa` and `TextEncoder` for a planned file rewrite. No filesystem mutation occurred in those failed attempts. A small ASCII-only base64 encoder was used for the successful Python rewrite; frozen JSON parses correctly.
- First preflight listing command had a PowerShell parser error before it ran. Corrected read-only command verified all four run roots contain exactly `skill-package` and `workspace`, with no `AGENTS.md`, expectation file, reviewer report or hooks.
- No Jira 429, timeout, uncertain write, or unverified retry occurred during fixture creation/setup.
- Copying completed W01 evidence into the repository first used `Copy-Item -LiteralPath` with a wildcard; PowerShell treated the wildcard literally and copied zero files. No source or destination files were changed by that attempt. Retried with `-Path` after validating source and repository-contained destination; 38 workspace files copied successfully.
- Attempt to remove generated W01 `__pycache__` directories with recursive `Remove-Item` was rejected by tool policy before execution; no files changed. I will leave the bytecode in the captured workspace snapshot or remove only individually verified `.pyc` files if allowed.
- Follow-up attempt to remove generated `.pyc` files individually was also rejected by tool policy before execution; no files changed. These are interpreter caches only and are ignored by Git; all substantive W01 workspace evidence remains captured.
- W02 workspace was first copied after the run, then the worker appended a final R2-01 report/Jira evidence note and `evidence/tool-outcomes.jsonl` with retry outcomes. I recopied the workspace; final source and repository snapshot contain 39 files with matching SHA-256 hashes.
- First path-redaction script invocation had a PowerShell parser error before executing; it made no changes. I corrected the script and will verify every hash and remaining `C:` occurrence.
- Before publication, replaced machine-local absolute paths in 11 tracked evidence files with portable `<ROUND2_RUN_ROOT>`, `<PYTHON>` and `<REPO_ROOT>` tokens. `path-redaction-manifest.json` records original and sanitized SHA-256 values; raw external workspaces were left unchanged. Post-redaction scan found no drive-absolute paths; all 14 JSON files and 124 JSONL records parse.
- Final staged `git diff --check` exited 2 on 14 whitespace findings in preserved raw worker Markdown: trailing spaces used as line-break markers and extra blank lines at EOF. The records were left byte-faithful; no worker evidence was normalized to make this repository check green.
- A final aggregate JSON-count probe first hit a PowerShell/Python quoting `SyntaxError` before reading any files. The corrected probe parsed all 14 JSON files and 124 JSONL records across 7 JSONL files with zero parse errors.
