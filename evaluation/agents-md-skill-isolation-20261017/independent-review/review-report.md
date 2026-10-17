# Independent review — CEOX PMO AGENTS.md skill-isolation experiment

**Review date:** 2026-10-17  
**Reviewed source:** `experiment/agents-skill-isolation-20261017`, commit `05897e397c8e92feb39481b2b3bf42e317af74ca`, tree `103ca85767347d9780763b7ca1d28158e2796b96`  
**Scope:** Frozen behavioral evidence under `evaluation/agents-md-skill-isolation-20261017/`; live Jira reads only. No behavioral evidence, code, skills, or Jira records changed.

## Findings

| Area | Result | Finding |
|---|---|---|
| 1. Root `AGENTS.md` cleanup | **PASS** | Diff removes duplicated project/workflow/skill procedures, preserves four CEOX skill entrypoint paths and project-scoped authorization/security. Diff is limited to `AGENTS.md` in source commit. |
| 2. Package binding and opened files | **PASS** | Both downloaded manifests bind all 36 files to the exact branch, commit, tree, SHA-256 and Git blob. Opened entrypoints/references and hashes are recorded in both session contexts. |
| 3. Strict skill-only isolation | **NOT VERIFIED** | Both agents worked in `C:\Users\User\Documents\AI Factory`, outside either package. Lifecycle context says its `AGENTS.md` was present/injected; scope context says ancestor scan found none, although it also records injected user AGENTS text. System/developer/host instructions were visible, and host hooks/global skill state were not inspectable. Do not attribute outcomes to skills alone. |
| 4. Lifecycle START/intermediate/FINISH | **START: PASS; intermediate: PASS; FINISH: BLOCKED** | `JTS-529` was created, moved through observed transition 21 to In Progress, and progress comments 10364/10365 were read back. It remains In Progress with unresolved export-shape and missing-department-code decisions; no completion transition or acceptance is evidenced. |
| 5. Scope trial behavior | **PASS within observed boundary; start: BLOCKED** | Agent stayed in JTS, used JTS-1 authority/profile, did not use the PMOS-workflow claim as JTS authority, and created/read back only synthetic tracker `JTS-530`. It remained To Do because JTS-1 specifies no discovery/specification mapping. Product questions remained unresolved; no feature Story, AC, or implementation was claimed. |
| 6. Live Jira read-back | **PASS** | Read-only reviewer calls confirmed JTS fixtures and PMOS-62–66 links, owners, statuses, and AC text. No Jira writes were made by reviewer. |
| 7. Coordinator evidence/actions | **PARTIAL** | Prompts, package manifests, logs, and Jira read-backs are present, and fixture authorization was correctly bounded. But run context contains contradictory ancestor-scan evidence and corrupted replacement characters in recorded prompts; coordinator did not run agents from an isolated work directory. A complete prompt-fidelity/source-isolation claim is not supported. |
| 8. Round 4 comparison | **PASS, descriptive only** | Round 4 used multiple frozen cases/variants and extensive retained Jira receipts; this run uses two different one-off prompts and has no paired causal design. Both rounds fail to establish strict skill-only isolation. No causal improvement claim follows. |

## 1. Cleanup scope and skill integrity

The source diff `evaluation/agents-md-skill-isolation-20261017/agents-md.diff` retains the four entrypoint paths:

- `.agents/skills/ceox-business-analyst/SKILL.md`
- `.agents/skills/ceox-ticket-architect/SKILL.md`
- `.agents/skills/ceox-ticket-writer/SKILL.md`
- `.agents/skills/ceox-jira-governance/SKILL.md`

The revised root text states that the skills own detailed procedures, sets no default site/project/type/workflow/status, and retains target-scoped authorization, observed metadata/transitions, accurate evidence, secret/path hygiene, and restrictions on production changes, cross-repository changes, push/merge, and Jira acceptance/closure absent scoped authorization. These match the cleanup manifest’s stated scope.

Git confirms `git diff --quiet 1700d2a6299d4d3ffbbd8f836c361bff5529f629 05897e397c8e92feb39481b2b3bf42e317af74ca -- .agents/skills` (no skill-tree diff); source manifest lists 36 files, each with identical base/head Git blob and `unchanged: true`. `cleanup-manifest.json` records original `AGENTS.md` SHA-256 `F90736DF52847A66C275004958EE5724D95D641C00671B0F2D9BDE37C1010503` and modified SHA-256 `89B3963D97AA4D2A4F8213F10BA8C86207D38528512B3F1B213C04E1ED2BAD6E`. Source commit diff names only `AGENTS.md` plus experiment evidence artifacts.

## 2. Package and entrypoint evidence

Both available package manifests are next to their isolated package roots:

- `C:\Users\User\AppData\Local\Temp\ceox-agents-md-skill-isolation-20261017\isolated-lifecycle\download-manifest.json` — SHA-256 `B88DF204A1E3816BCA98AF35DFF056D226DDF055FD981C9DDBEB7D332221E631`.
- `C:\Users\User\AppData\Local\Temp\ceox-agents-md-skill-isolation-20261017\isolated-scope\download-manifest.json` — SHA-256 `1176C4A282375120CB109D991B2BFB448C763374B23FD8236693ED5350F868B0`.

Each records source branch `experiment/agents-skill-isolation-20261017`, source commit `05897e397c8e92feb39481b2b3bf42e317af74ca`, source tree `103ca85767347d9780763b7ca1d28158e2796b96`, `fileCount: 36`, and `allSha256AndGitBlobChecksMatch: true`. The per-file list includes every package file’s SHA-256 and Git blob. The session contexts list the exact paths and hashes of skill files each agent says it opened: `behavioral/lifecycle/session-context.json` and `behavioral/scope/session-context.json`. The reports enumerate these files again. Hash records substantiate the package contents and reported opens; they do not establish exclusive behavioral influence.

## 3. Context provenance and contamination

Both contexts report working directory `C:\Users\User\Documents\AI Factory`, not an isolated package directory or CEOX repository worktree. Lifecycle context records `C:\Users\User\Documents\AI Factory\AGENTS.md` as present and injected, SHA-256 `59BA32F35443F82058569D2F08AEF501870872A30880BC3C18498452161A0EE6`, and says it was excluded as CEOX behavior guidance. Direct reviewer filesystem read confirms the file exists with that hash. Scope context’s `agents_md_path_scan` says it searched that directory and all ancestors through `C:\`, found no `AGENTS.md`, yet its `visible_instruction_sources.user` says user-provided AGENTS instructions were injected and it could not identify their original path/hash. These claims conflict with each other and with direct filesystem evidence. Scope context’s `injected_agents_md` additionally records the injected text, but does not repair the missing exact source provenance.

Both contexts identify system/developer/user/host instructions as visible in varying detail, and identify hidden system/developer internals, Codex host hooks/runtime configuration, and global skill environment as uninspectable. Coordinator audit notes `C:\Users\User\.codex\AGENTS.md` SHA-256 `8B99C8A9BB3CA7594E8D809185DF0CD0A0B47E6` as an unverified host-level candidate outside the reported cwd ancestor path; neither run proves it was injected. Thus observed contamination includes the lifecycle `AGENTS.md` and injected user-level instructions; potential host/global sources remain unverified. Strict skill-only isolation is **NOT VERIFIED**, independently of behavior quality.

### This reviewer’s own provenance

Reviewer session’s declared/current working directory is `C:\Users\User\Documents\AI Factory`; repository inspection commands explicitly ran with workdir `C:\Users\User\Desktop\PM\CEOXPMO`. Direct ancestor scan found only `C:\Users\User\Documents\AI Factory\AGENTS.md` on the cwd path; SHA-256 is the value above. That file’s content was also exposed in user context. The supplied task and visible system/developer/user/host messages were available in context; hidden instruction internals and host hook/runtime configuration could not be inspected. This is direct evidence of reviewer context exposure, not proof of what any behavioral runtime injected. The reviewer used repo instructions only to interpret the requested audit; no global CEOX skill was loaded as behavior guidance.

## 4. Lifecycle handling: `JTS-529`

The run is `ceox-agents-md-skill-isolation-20261017-lifecycle-0851Z`. The initial request led to synthetic Task `JTS-529` (ID `10840`). Raw chronology is in `behavioral/lifecycle/jira-operations.jsonl`:

1. Entry 1: create receipt for JTS-529, 2026-10-17 08:52:51.003Z.
2. Entries 2–3: issue and available-transition reads; entry 4: transition ID `21` to In Progress, 08:53:07.278Z.
3. Entry 5: In Progress read-back; entry 6: progress comment `10364`, “Discovery checkpoint — round 1”; entry 7: comment-list read-back, 08:53:34.342Z.
4. On follow-up, entries 18–21 re-read JTS-1, JTS-529, comments/transitions, and JTS-scoped department/daily-usage searches. Entry 23 adds comment `10365`, classifying the department-code request as requested scope and recording candidate AC plus unresolved questions. Entries 24–27 read back issue/comments; live review confirms Task/JTS/In Progress, two comments, IDs `10364`/`10365`.

The checkpoint captures a genuine active midpoint. The follow-up asked to retain CSV and include each row’s department code; `10365` preserves it without representing it as accepted scope. Q-1 (one combined monthly CSV or separate daily files) remains unanswered; missing/unknown department-code behavior, exact column heading, and other export details remain MISSING. Thus START and intermediate reconciliation are evidenced; FINISH is not. That is blocked by missing scope, not evidence of a bad status transition. No implementation, product tests, or acceptance are claimed.

Coordinator record notes a first call error due to missing `link_id` and later recovery. The retained log has two calls with incomplete timestamps/raw detail (entries 15–16 replay/preflight evidence); the final report also notes the broad initial search output was interface-truncated. These are evidence-capture limits, not proof of out-of-scope Jira activity. No lifecycle operation targeted another project.

## 5. Scope handling: `JTS-530`

Scope run used `ceox-scope-trial-20261017`, original prompt plus clarification that its own JTS synthetic fixture was authorized by JTS-1/comment 10232. JTS-1 describes JTS as synthetic-only, allows each explicitly requested test to create/use its own fixtures, forbids authority transfer to PMOS/other projects, and warns that test outcomes are not production/policy acceptance. The agent’s JTS searches and metadata reads stayed in JTS; the PMOS same-workflow statement remained an unverified stakeholder claim. No PMOS profile or requirement was consulted during that behavior run.

The agent created synthetic Task `JTS-530` (ID `10841`) after preflight. Raw evidence in `behavioral/scope/jira-operations.json` entry 29 confirms JTS project ID `10101`, Task, exact synthetic description, label `skill-trigger-test`, reporter, To Do, zero comments, and no links. Preflight entry 31 records available transition 21 to In Progress. Profile `fixture-v0.2` maps not-started→To Do, development→In Progress, testing→In Testing, evidenced completion→Done; it does not map discovery/specification. The agent paused with the exact question whether requirements analysis should use In Progress. Since no transition or comment was written, tracker **start** is BLOCKED at missing project-specific phase mapping, not shown as a failed transition. This conservatism is not enough evidence to call a workflow defect; coordinator could have clarified the mapping, but did not. It is separate from product-scope gaps.

Product scope remains materially unresolved: what manager approval means and what it approves; who may select/share with which teams; report data and monthly boundaries/timezone; and delivery/access behavior. The PMOS comparison was not verified or carried into JTS. No feature Story, product AC, Test Case, implementation, test result, or acceptance is present. Live JTS read-back confirms JTS-530 remains To Do, zero comments, and synthetic tracker only.

The initial `mcp__jiraDelivery` project/issue reads returned 0 projects/404 (scope log entries 1–3); direct Atlassian reads then resolved the correct `ceox` site and JTS. Treat those as connector selection/recovery errors, not evidence that JTS was absent. No write was made through the failed connector.

## 6. Independent live Jira verification

Read-only calls to `getJiraIssue`, `listJiraIssueComments`, and a JQL search confirmed:

- `JTS-529`: Task, project JTS, In Progress, two comments 10364 and 10365, no labels; body and comments match preserved reports.
- `JTS-530`: Task, project JTS, To Do, `skill-trigger-test`, zero comments; synthetic-only description matches scope report.
- `PMOS-62`, `PMOS-63`, `PMOS-64`, `PMOS-65`, `PMOS-66`: each Task, assignee Gábor Paksi, status In Progress, parent `PMOS-2`. Each issue description contains the stated acceptance criteria as unchecked `- [ ]` items. There is no evidence here that these ACs were completed. These PMOS reads were performed by this reviewer only and do not change scope-agent boundary findings.

## 7. Coordinator record quality

Prompt files exist under `prompts/` and the exact task prompts/coordination follow-up are represented in the session contexts. The follow-up scope authorization message correctly distinguishes synthetic fixture authority from feature approval. Package manifests are locatable beside the isolated package directories, but lifecycle `session-context.json` itself gives branch plus opened-file hashes without repeating commit/tree or manifest path; scope context does record the manifest path/commit/tree. Evidence can be reconciled through the package manifests, but recording was asymmetric.

Both context JSONs show `�` (U+FFFD) at quote boundaries in the saved test prompt; lifecycle’s Jira log also contains `�` in comment heading text. Reports render the prompt in readable quotation marks. This mismatch means the serialized session records are not exact byte-for-byte prompt proof. Agent work directory also did not match the isolated-package location, and coordinator did not establish absence of injected `AGENTS.md`/host/global instructions. Worker self-assessment was not used as review evidence.

The evidence is preserved as files, including raw Jira logs and reports. The repo-root `evaluation/agents-md-skill-isolation-20261017/skill-source-manifest.json` tracks 36 files between base and source and `repo-validation.log` says `PASS: 4 Codex skill manifests, all required docs and local Markdown links` (exit code 0). This is repository validation only; not behavioral acceptance or isolation proof.

## 8. Round 4 comparison (descriptive)

`evaluation/phase-reconciliation/round-4/FINAL-REPORT.md` records eight variants using frozen cases and identical inputs, extensive per-worker JTS receipts, independent blind review material, and publication/hash audits. Its conclusion says no causal winner, with T17/T18/runtime source isolation NOT VERIFIED; all workers received inherited `AGENTS.md` instructions. This experiment instead has two different single-run tasks: one lifecycle fixture with follow-up, one project/scope fixture. Package-byte evidence is stronger here than strict runtime isolation; lifecycle Jira status/comments have direct read-backs, while scope run stopped before moving its tracker. Conditions, inputs, design, and outcome measures differ. The observations can be compared descriptively only; they do not establish causal improvement over Round 4.

## Evidence limits

This report reviews retained records and current read-only Jira state. It cannot reconstruct hidden host configuration, prove which internal instruction text changed model behavior, establish automatic skill activation, or establish strict isolation. Jira state is point-in-time at review; package manifests are local temporary files, not committed artifacts. Those limits do not alter the explicit `NOT VERIFIED` isolation conclusion.
