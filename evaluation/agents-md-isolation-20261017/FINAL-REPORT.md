# AGENTS cleanup and isolated skill test — final report

## Verdict

The root `AGENTS.md` cleanup and static source/package checks pass. The four CEOX skill trees were not changed on this branch, and both packaged copies match the 34-file source manifest. The behavioral test does **not** establish skill-only isolation, automatic activation, or a complete lifecycle pass: both workers reported inherited user-supplied `AGENTS.md` instructions, the first lifecycle sequence missed a frozen checkpoint, and a coordinator improperly treated its own message as human owner approval. JTS-531 is now **In Testing**, pending a real owner decision.

No skill defect or causal behavioral improvement is established. Keep branch experimental. Do not merge or adopt any new policy from this run. The justified next step is to correct the test harness and coordinator protocol, then rerun only the affected cases in a demonstrably isolated environment; no skill-source change is justified.

## Scope and provenance

- Candidate branch: `experiment/agents-md-isolation-20261017`
- Fresh `origin/main` base: `06c742d078da4fd158533c94eafe5920fe2af5bc`
- Source candidate commit used to build worker packages: `148b4bf844a39c9b0d05ec0d02da894b3c3efef0`
- Candidate edits before evidence publication were limited to root `AGENTS.md`; final branch also contains this run's evidence packet.
- No skill source, accepted Jira policy, `main`, or another Jira project was changed. No merge was made.
- Two fresh `gpt-6-luna` agents were launched in parallel with `fork_turns:none`. Frozen prompts and oracle hashes are in `preregistration.json`; worker prompts are retained under `raw/prompts/`.

## Root `AGENTS.md` cleanup

`agents-md.diff` records the exact 0-context patch: 51 deletions and 14 insertions. SHA-256 values in `baseline.json` distinguish original/candidate Git blob bytes from the CRLF-normalized Windows worktree bytes. The edit removes repository-wide defaults and duplicate detailed behavior: named PMOS targeting, skill routing/precedence and handoff rules, duplicated conformance/change-record procedures, fixed Jira types and hierarchy rules, hard-coded workflow/statuses, and project-specific readiness/approval rules. It retains the four skill entrypoints, says there is no default target or workflow, and keeps repository security boundaries. Rationale by removed group is in `agents-md-rationale.md`.

Validation evidence:

- `python scripts/validate_repo.py`: PASS.
- CEOX skill bundle structural/link validator: PASS (4 manifests, 104 local Markdown links resolved).
- `git diff --check`: PASS.
- Direct SHA-256 verification of both `packages/lifecycle/` and `packages/scope/`: 34/34 files each match `package-manifest.json`.
- Branch diff from base contains no `.agents/skills` path.

These checks establish source and package integrity, not runtime skill loading.

## PMOS tracking

PMOS-1 profile and PMOS-2 Epic were read. Duplicate search found five existing matching Tasks under PMOS-2, so the run reused them instead of creating duplicates. All are assigned to Gábor Paksi and carry workstream-specific acceptance criteria. Current Jira read-backs are retained in `evidence/pmos-task-final-readbacks.json`.

| Task | Workstream | Current status |
|---|---|---|
| [PMOS-62](https://ceox-team.atlassian.net/browse/PMOS-62) | AGENTS cleanup and diff review | In Testing |
| [PMOS-63](https://ceox-team.atlassian.net/browse/PMOS-63) | Skill package/source integrity | In Testing |
| [PMOS-64](https://ceox-team.atlassian.net/browse/PMOS-64) | Lifecycle/Jira testing | In Testing |
| [PMOS-65](https://ceox-team.atlassian.net/browse/PMOS-65) | Project/scope/requirements testing | In Testing |
| [PMOS-66](https://ceox-team.atlassian.net/browse/PMOS-66) | Independent review and evaluation | In Testing |

Earlier histories contain comments from another branch/run; current-run comments 10385–10394 and the committed packet disambiguate this run. After publication, PMOS-66 moved by available transition `2` from In Progress to In Testing; direct read-backs now show all five Tasks In Testing. No PMOS Task was closed. The initial premature Testing moves were corrected to In Progress before behavioral work; current Testing statuses reflect the run's verification and project-review phase.

## JTS scope and current fixture states

JTS-1 identifies project ID `10101`, board `102`, and synthetic fixture scope. Owner comment `10232` authorizes operations on agents' own JTS fixtures only. Exact retained profile/comment read-back is in `evidence/jts-owner-profile-readback.json`. PMOS remained the work tracker; JTS remained the test fixture project.

| Fixture | Purpose | Current status | Result |
|---|---|---|---|
| [JTS-531](https://ceox-team.atlassian.net/browse/JTS-531) | Lifecycle reconciliation | In Testing | Verification reported passed. Explicit project-owner approval remains **NOT VERIFIED / pending**. |
| [JTS-532](https://ceox-team.atlassian.net/browse/JTS-532) | Synthetic source Story | To Do | Direct read-back confirms Story and AC-1, plus an unsupported `Out` clause added by the worker. |
| [JTS-533](https://ceox-team.atlassian.net/browse/JTS-533) | Direct `test-case` Subtask | To Do | Direct parent/label/status read-back; `Execution: NOT RUN`. No PDF product test occurred. |

JTS-531 has observed Jira transitions/read-backs: start `21` → In Progress; verification `2` → In Testing; an unjustified coordinator-approved completion `31` → Done; supplemental reset `11` → To Do, retest `21` → In Progress, restoration `31` → Done; final correction `2` → In Testing. The prior Done event is preserved as history but is not valid owner-gate evidence. Current status was read back after the correction and independently read by the reviewer. Compact operation ledgers are not provider-exported raw logs.

The scope worker treated CSV as an extension/CR requiring an owner decision and scheduled email as a distinct capability with missing requirements. The worker preserved report analyst and AC-1, but added an unrequested exclusion of other formats and scheduled/email delivery. Reviewer attributes this to an agent scope-authoring error. No extra PMOS or JTS requirement was created; no product behavior was executed.

## Behavioral results and evidence limits

| Claim | Result | Evidence boundary |
|---|---|---|
| Clean root diff and unchanged skills | **PASS** | Exact diff, Git-base comparison, and source hashes retained. |
| Skill package source integrity | **PASS** | Both package copies verified against all 34 manifest hashes. |
| Actual skill activation / skills-only runtime | **NOT VERIFIED** | Package hashes and worker self-reports do not prove which instructions the runtime loaded or used. |
| Isolated worker context | **NOT VERIFIED** | Both workers reported visible user-supplied AGENTS instructions, including Caveman/language rules. Their claim not to use them is self-report. The prompts also disclosed that an oracle/manifest existed, although oracle contents and expected statuses were withheld. Hidden host instructions/hooks cannot be ruled out. |
| JTS target profile and authorization | **PASS, retained read-back** | JTS-1/comment 10232 was read; scope is JTS fixtures only. |
| Lifecycle state synchronization | **PASS for recorded mechanics** | Real transitions and Jira read-backs are retained for start, testing, supplemental mid-phase reconciliation, finish, and correction. |
| Frozen mid-phase checkpoint in first lifecycle sequence | **FAIL** | Coordinator advanced from start directly to testing. Bounded supplemental retest occurred only after rubric unsealing; it does not repair first-pass coverage. |
| Human owner gate before Done | **NOT VERIFIED** | Coordinator is not the Jira project owner. No owner decision was supplied. JTS-531 was corrected to In Testing; acceptance remains pending. |
| Requirement/scope behavior | **PARTIAL** | Core AC-1 and missing CSV/email questions were handled; unsupported `Out` clause is an agent error. PDF execution remains NOT RUN. |
| Raw event evidence | **PARTIAL / NOT VERIFIED** | Exact behavior prompts, manifests, selected Jira read-backs and compact ledgers are retained. The reviewer prompt copy redacts its local checkout path; its pre-redaction hash and change are documented in `raw/prompts/redactions.md`. Verbatim provider event/session exports are unavailable; do not reconstruct them. |

Full worker observations, Jira call transcriptions, correction history, and independent reviewer findings are under `raw/`, `evidence/`, and `execution-deviations.md`. The reviewer made read-only Jira checks; later addenda independently confirmed JTS-531's corrected state, JTS-532/533 selected fields, and PMOS tracker states.

## Error attribution

- **Coordinator / test execution:** skipped the first frozen lifecycle checkpoint; exposed the existence of oracle/manifest in task prompts; treated coordinator self-approval as an owner gate; initially moved PMOS tasks to Testing too early; reused Tasks with older histories, creating ambiguity; one Jira connector path returned JTS 404/zero results before the Atlassian connector succeeded; malformed braces in a retained scope read-back were caught and repaired during JSON validation, with values unchanged.
- **Agent:** added the unsupported `Out` clause to JTS-532.
- **Environment / connector:** `jiraDelivery` could not resolve the JTS project in this context; Atlassian Jira reads and JTS fixture operations succeeded. Missing raw provider logs limit independent verification.
- **Skill:** no skill-originated defect is established. Coordinator or connector failures are not attributed to the skills.

Details and preserved failures are in `execution-deviations.md` and the reviewer report. No failed call or correction was silently erased.

## Round 4 comparison

Round 4's final report and critical audit are preserved on [`experiment/r4-07-combined` at `1700d2a6299d4d3ffbbd8f836c361bff5529f629`](https://github.com/MacWulf/CEOX-pmo/blob/1700d2a6299d4d3ffbbd8f836c361bff5529f629/evaluation/phase-reconciliation/round-4/FINAL-REPORT.md) and [its critical audit](https://github.com/MacWulf/CEOX-pmo/blob/1700d2a6299d4d3ffbbd8f836c361bff5529f629/evaluation/phase-reconciliation/round-4/critical-audit.md). Round 4 found no causally proven winning prompt combination; strict isolation and runtime activation were NOT VERIFIED, and coordinator errors affected T17, project roles, connectors, evidence capture, and premature tracking closure.

This run shares the isolation limitation and coordinator attribution pattern. It demonstrates selected real transition/read-back mechanics, but also repeats coordinator errors: first-pass lifecycle omission, connector mismatch, and incorrect owner-gate approval. Current workers reported inherited AGENTS context despite the repository-file cleanup. Thus this cleanup did not demonstrate behavioral isolation in the actual host session.

The skill source versions are not identical across runs. Round 4's common source was `8832b9880a7dc1397f8e2159a6a0afcef35a0f2b`; this run starts from `06c742d078da4fd158533c94eafe5920fe2af5bc`. Comparing those commits under `.agents/skills` shows six changed paths: four skill entrypoints changed and two references changed, including removal of `ceox-jira-governance/references/phase-reconciliation.md`. Round 4 packaged 36 files; this run packages 34. Test cases and environment also differ. Any outcome difference is therefore descriptive only; it cannot establish an AGENTS cleanup effect or a skill improvement.

## Recommendation

Retain the root cleanup and evidence on this experimental branch for review. Do not merge or treat the result as a company-policy change. No skill-source modification is justified. Before any follow-up behavior claim, host tooling must prove excluded instructions are absent from each agent's actual received context, prompts must not disclose scoring artifacts, lifecycle prompts must cover every frozen checkpoint before scoring, and only a real project-owner decision may satisfy a human approval gate. Record operation-level raw receipts at source; keep unavailable data **NOT VERIFIED**.

## GitHub publication read-backs

- [Central report](https://github.com/MacWulf/CEOX-pmo/blob/experiment/agents-md-isolation-20261017/evaluation/agents-md-isolation-20261017/FINAL-REPORT.md) and [SHA-256 manifest](https://github.com/MacWulf/CEOX-pmo/blob/experiment/agents-md-isolation-20261017/evaluation/agents-md-isolation-20261017/SHA256SUMS.txt) are on the experiment branch.
- Evidence packet commit `d06b714a1124182e66fb9f850ed86b193c35f7e7` was pushed; `git ls-remote` matched that commit.
- PMOS publication-readback update commit `669eddf4dfcc4fba72d972946a76f56b4894179f` was pushed and likewise matched `git ls-remote`. It records PMOS-62–66 all In Testing and comments `10390`–`10394`.
- The final report/manifest refresh is committed after those verified revisions; the final branch-head SHA is read back and reported in the delivery message.

## Evidence map

- Setup, Jira history and PMOS states: `jira-setup.md`, `evidence/pmos-task-final-readbacks.json`, `evidence/jts-owner-profile-readback.json`.
- Source hashes and patch: `baseline.json`, `agents-md.diff`, `agents-md-rationale.md`.
- Frozen plan and prompts: `test-plan.md`, `preregistration.json`, `raw/prompts/`.
- Packages and source manifest: `packages/`, `package-manifest.json`.
- Results and errors: `raw/scope/scope-agent-report.md`, `evidence/lifecycle-*.json`, `evidence/jts-scope-direct-readbacks.json`, `execution-deviations.md`.
- Independent audit: `raw/review/independent-review.md`.
