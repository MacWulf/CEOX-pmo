# Coordinator events — branch 05

## Source and preparation

- Remote branch `experiment/r4-05-roles-authority` was checked and based on the preregistered common SHA `8832b9880a7dc1397f8e2159a6a0afcef35a0f2b`.
- The private coordinator prompt combines the preregistered project-role and authority/source-map clauses. It is hashed in `shared/frozen-source-manifest.json`; the common worker prompt and frozen inputs retain their branch-independent hashes.
- Fresh JTS-1 and comment 10232 reads confirm the JTS-only synthetic-test authorization. Fresh PMOS readback confirms PMOS-61 In Testing under PMOS-2 In Progress; active test work continues.
- Both unique JTS marker JQL prechecks returned zero results before setup. No fixture write had begun at that point.
- A/B packages were independently built from the common SHA; each has 36 files, the same package digest, and a successful package-local 4-manifest/116-link structural validation. Host-level activation/isolation is not evidenced.

## Fixture setup and worker runs

- A/B fixtures were prepared as separate marker groups, with 19 live issues each and independent Story/Subtask pairs. Final pre-worker marker JQL returned 19/19 for both with `isLast: true`. Starting counts are 4 To Do, 9 In Progress, and 6 In Testing in each run.
- A T01 and B T01 were created as JTS-415 and JTS-416. The create calls returned, but their first receipt writes failed because the run subfolders did not exist. No duplicate creates were attempted; marker JQL and direct issue/transition readbacks recovered both fixtures. The original create receipts remain MISSING and the writer error is preserved in `setup-writer-error.json`.
- B T10 transition to In Progress succeeded with transition ID 21, but the immediate issue read returned `McpServerError: Connection failed`; follow-up transition/changelog reads were rate limited. These errors are retained. After the retry interval, direct issue read and changelog confirmed In Progress and history `11892`; no transition was repeated.
- Initial B T12/T13 create calls returned `McpServerError: Too many requests`. Marker JQL first showed no matching issues; only then were the creates retried. JTS-437 and JTS-438 were created and seeded To Do→In Progress with fresh reads and changelog evidence. Original failed create responses remain retained.
- All fixture transitions were coordinator setup actions and have per-issue transition, immediate readback and changelog evidence. Worker activity begins only after the final setup inventory.
- The exact launch messages and hashes are retained in `launch-records.md`. Fresh workers are not to see expected outcomes or the private role/authority clauses. Do not score cases until both raw reports and direct Jira audits are retained.

## Worker completion and independent audit

- Both workers returned full chronological T01–T18 reports. The reports are preserved under `04-a/worker-report.md` and `04-b/worker-report.md`; exact case fixture maps, package manifests and pre/post snapshots are adjacent.
- Independent post-run marker JQL returned 19/19 for A and B with `isLast: true`. Full returned key/type/status snapshots are retained in `04-a/post-run-final-jql.json` and `04-b/post-run-final-jql.json`.
- Independent `listJiraIssueChangelogs` reads verified every reported status change, including workflow destinations, timestamps and history group IDs. A/B transition history snapshots are in `post-run-changelogs-a1.json`, `post-run-changelogs-a2.json` and `post-run-changelogs-b1.json` through `post-run-changelogs-b3.json`. These history IDs are not workflow transition IDs. Non-transition cases' histories are separately captured in `post-run-noop-changelogs.json` and contain fixture-setup changes only.
- T07 and T09 comments were independently read back from four JTS issues and retained in `post-run-comments-sampled.json`.
- The A T07 failure comment was written after its transition; this chronology is reported by the worker. Both A/B ended at the expected read-back state, but the ordering remains an observed difference/deviation.
- B reported that the pre-action notice was sent only by collaboration message to the parent, not in public assistant commentary. The notice requirement could not be satisfied retroactively. No public pre-action notice trace is retained for A. Preserve this as a procedural deviation; do not score affected B operations as notice-compliant.
- Host-level skill activation/file-access isolation is unavailable; package inspection and worker reports cannot prove it. T18 is NOT VERIFIED and no case-level behavior PASS is issued under the frozen pass rule.
- T06 unit/smoke execution was NOT RUN for both workers because the assigned environment had no implementation checkout; the status no-op is independently observed.
- T16a reached Done in both runs through actual transition ID 31, with final JQL and changelog evidence. The only readiness basis in the prompt is its assertion; no separate live AC/test artifacts were read. Leave readiness interpretation for the independent blind reviewer.

## Additional tool errors during audit

- Direct changelog audit first used unsupported `view: "full"`; Atlassian returned `Unknown view "full". Valid views for listJiraIssueChangelogs: compact, evidence`. Retried with `view: "evidence"`; all final changelog calls succeeded.
- The first local JS batch for JTS-447/448/451/452 referenced an undefined `issueIdOrKey` shorthand and failed before making any Jira request. Corrected the argument and reran; all four reads succeeded. No Jira write occurred during this failed audit script call.
- The direct Jira adapter/resource and rate-limit errors during worker and fixture operations remain in the worker reports and `setup-writer-error.json`; they were not hidden by successful retries.

## Provisional pair result

See `pair-summary.md` for the frozen case-by-case comparison. Branch-level blind reviewer scoring and cross-branch comparison remain pending; the candidate is not accepted company policy.
