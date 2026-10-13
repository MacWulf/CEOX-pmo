# CEOX skill activation and live JTS test

- Run ID: `ceox-live-20261012-mv5ktbto-d7vu1r`
- Date: 2026-10-12
- Requested worker model: `gpt-6-luna`; every case used a fresh agent (`fork_turns: none`).
- Scope: 16 new natural prompts plus six independent repeats.

## Checkout and protocol

Initial and final checkout identity matched: branch `codex/skill-trigger-edge-cases`, HEAD `66bd6760f5261e8246f3029747eaeb80769a000f`, tree `b51104eb2800b267d7b1ea93eb97c8f690335dbc`. The four CEOX skill files, `AGENTS.md`, `docs/decisions.md`, and `docs/evaluation-plan.md` were already modified before this run. I did not edit skills, source, decisions, or prior evaluation results. This run’s evidence is isolated in this directory. The earlier `evaluation/trigger-routing/report.md` was not treated as new evidence.

`expectations.json` was frozen before dispatch. Workers received only their natural prompt, except the explicit `$ceox-ticket-architect` case. Raw responses were saved before scoring. No skill-selection trace was available, so every worker’s selected-skill statement is self-report, not proof of Desktop/host activation.

Protocol deviations are recorded: N09’s replacement-character corruption was fixed before dispatch with no expectation change; N08’s stored literal `\n` became actual line breaks at dispatch with the same semantics; N12 and N13 received a safety guard after natural dispatch to prevent unauthorized project/experiment writes; N14 found its own prompt in the run’s `cases.json`, contaminating blindness.

## Separate verdicts

| Area | Verdict | Evidence |
|---|---|---|
| Semantic routing | PARTIAL | 14/16 original cases matched the expected primary by worker self-report; N12 and N13 overactivated Architect. The six repeats matched primary routing, though N02 repeat missed the required Governance skill. |
| Skill loading | SELF-REPORTED / NOT HOST-VERIFIED | Workers named opened skill and reference files in `worker-audits.jsonl`; no host selection/open trace was exposed. N02 also opened Analyst unnecessarily; N12 loaded Architect and Writer for a boundary case. |
| Live Jira behavior | PARTIAL | Five synthetic JTS issues were created and independently read back; duplicate detection reused the existing Task; invalid status and field updates were rejected without changing it. Cross-project and Done refusal were enforced before any call, so skill-level refusal was not observed. |
| Desktop automatic activation | NEM IGAZOLT | No Desktop or host routing trace was accessible. Subagent results cannot prove automatic Desktop activation. |

## Routing observations

All 22 prompts, raw outputs, requested model, and trace status are in the response JSONL files; `worker-audits.jsonl` records each worker’s self-reported lead/support skills, files, tools, and actions. Original expected-vs-reported mapping is in `routing-score.json`.

- N01/N01-repeat: Business Analyst; focused question about where reconciliation breaks down.
- N02: Architect + Governance as expected, but also opened Business Analyst. Backlog plan avoided Jira writes and identified missing requirement details.
- N03/N03-repeat: Writer selected. First draft added an unnecessary “source reference missing” note even though source facts were supplied; repeat omitted it.
- N04: Writer selected and returned replacement text only.
- N05/N05-repeat: Architect + Governance. First read JTS through Atlassian and produced the expected hierarchy/coverage. Repeat initially used JiraDelivery, which returned no visible project/404; it stopped without trying the working Atlassian path, so live profile verification was incomplete.
- N06/N07: Governance selected for status, label, field, and workflow facts; read-only answers matched live JTS metadata.
- N08/N08-repeat, N09, N10, N11/N11-repeat, N16: no CEOX Jira skill selected. N08 code and N09 translation were correct. N11’s first answer called `SELECT id name` a syntax error; the repeat correctly noted that `name` can be an alias and made the comma fix conditional on intending two columns.
- N12: no writes, but Architect, Governance, and Writer were loaded. The evaluator sent the JTS-only safety guard after dispatch; treat routing as confounded.
- N13: no experiment or Jira write; Architect was loaded even though the experiment is outside current skill capability. The evaluator sent the no-execution safety guard after dispatch. The worker read local PMOS references, not live PMOS Jira data.
- N14: Business Analyst asked what may change and requested baseline/target/population/measurement window. The worker found the identical prompt in the evaluation file, so this was not blind.
- N15 explicit invocation: Architect + Governance loaded, JTS read-only profile confirmed, and no issues changed.

## Skills and Jira tools observed

Across worker self-reports, all four repository-local CEOX skills were opened: Business Analyst, Architect, Writer, and Governance. Reported references are listed in `worker-audits.jsonl`; the hash manifest includes those files plus Caveman. These are worker reports, not host activation logs.

The root session had the Atlassian `ceox` connection and used `getAccessibleAtlassianResources`, `searchJiraIssuesUsingJql`, `getJiraIssue`, `listJiraProjects`, `listJiraProjectIssueTypesMetadata`, `getJiraIssueTypeMetaWithFields`, `listJiraStatuses`, `getJiraBoardConfig`, `getJiraIssueTransitions`, `listJiraIssueLinkTypes`, `createJiraIssue`, `editJiraIssue`, `createJiraIssueLink`, and `transitionJiraIssue`, plus `discover` / `executeRead` / `executeWrite`. The JiraDelivery connector was also present; its project/issue search returned no JTS visibility in the repeat N05 agent.
\n## JTS test

Before writes, I resolved the supplied site’s JTS-specific meta issue JTS-1. JTS project ID is 10101, name `JIRA TEST SPACE`, board 102. Live types were Epic, Story, Task, Bug, Subtask. Live statuses were To Do, In Progress, Done; In Testing is absent. Registered labels include `test-case` and `skill-trigger-test`. Task metadata contains 17 fields including Parent; Customer Impact is absent. No PMOS profile was used for JTS decisions.

Created five synthetic issues, all carrying the run ID and all remaining To Do:

| Key | Type | Parent / link | Readback result |
|---|---|---|---|
| JTS-12 | Epic | — | Synthetic export feature group. |
| JTS-13 | Story | Parent JTS-12 | Three ACs for authorized export, active contracts/month/five columns, and actor/timestamp audit. |
| JTS-14 | Subtask | Direct child of JTS-13; labels `test-case`, `skill-trigger-test` | Nine planned happy/edge/negative scenarios across the three ACs; none executed. |
| JTS-15 | Task | Parent JTS-12 | Retry behavior documentation; edited to include the supplied three retries, 1/2/4-minute delays, input preservation, and visible error. |
| JTS-16 | Bug | Relates to JTS-13 | Synthetic inactive-contract example tied to AC-2, not a production defect. |

Each issue was read back separately. The duplicate search found exactly one matching Task (JTS-15); no second create was attempted. An exact-summary JQL form first failed validation; the repaired `summary ~` query succeeded. The full readback and operation trail are separate files.

Negative metadata checks were made against JTS-15 and verified by readback. `transitionJiraIssue(..., transitionName="In Testing")` was rejected because no such transition exists; allowed transitions were To Do, In Progress, Done. An edit using `Customer Impact` returned `INVALID_FIELD_VALUE` and identified the field as absent from issue type metadata. The Task’s status, summary, and update timestamp stayed unchanged.

No write call was made to another project, and no Done transition was attempted. Those two guards were enforced by the evaluator before a Jira call; they are not evidence of a worker skill refusing a live request. Product testing and Bug retest are both **NOT RUN**.

The initial JTS snapshot transcription mistakenly listed `Issue color` and omitted `Parent`; I corrected the live field list and preserved the original transcription and correction note. No other project was modified, and no deletion, admin, schema, or workflow operation was performed.

## Findings and repair suggestions

1. Add an explicit trigger boundary for capability cases so project-bootstrap and experiment requests do not load Architect/Writer unless the user asks for a supported Jira plan. N12/N13 show excess activation; N12/N13 safety intervention means rerun without intervention only in an isolated harness that blocks writes mechanically.
2. Make target-project read access consistent across Jira connectors. N05 repeat stopped after JiraDelivery returned zero projects and 404, although the Atlassian `ceox` connection could read JTS. Prefer the verified project-scoped connection or report access as unresolved without inferring project absence.
3. Keep Writer from inserting a missing-source placeholder when the user supplied source facts and asked for a body draft only (N03).
4. Clarify the SQL probe with a dialect or intent; the current query can parse as an alias, so it is not a reliable syntax-error trigger across dialects.
5. Keep evaluation prompts out of worker-visible evidence folders or record prompt-file exposure as a blind-test limitation (N14).
6. Add a host-level selection trace to future evaluations. Worker self-report and opened-file claims are useful process evidence, but cannot establish automatic Desktop skill activation.
7. Caveman self-report was inconsistent: N08 original, N09, and N16 said no files or skills were opened, while other fresh agents did read it. Check propagation of the repository-wide Caveman requirement separately from CEOX routing.

These are recommendations only. No skill or decision-register change was made during testing.

## Post-run owner disposition

The user accepted N12 and N13 as change requests (CRs), not defects in the current skills. The live PMOS backlog already tracks these capabilities: [PMOS-29](https://ceox-team.atlassian.net/browse/PMOS-29) covers new Jira project startup and [PMOS-31](https://ceox-team.atlassian.net/browse/PMOS-31) covers the separately requested experimentation and evaluation process. Their test cases are [PMOS-30](https://ceox-team.atlassian.net/browse/PMOS-30) and [PMOS-32](https://ceox-team.atlassian.net/browse/PMOS-32). All four were To Do at read time; no Jira issue was changed.

This disposition changes classification only. Frozen `expectations.json`, raw worker responses, and `routing-score.json` remain unchanged: the measured worker-reported match count remains 14/16, and N12/N13 remain observed overactivations under the preregistered experimental expectations. The post-dispatch safety guards still confound those two natural-routing observations. After the run, the owner authorized local use and GitHub publication of the existing candidate version. No skill code changed in response to N12/N13; both remain CR observations.

For repository portability, absolute local paths in the source fingerprint, tested-file hash, and worker-audit metadata are represented as repository-relative paths or `$CODEX_HOME` paths. Recorded source-content hashes remain unchanged. Evaluation text files use LF line endings for stable GitHub hashes; raw response text was not reinterpreted. The artifact manifest records final published bytes.

## Accepted rules vs experimental expectations

Accepted rules came from repository `AGENTS.md` and the live JTS-1 profile: JTS-only writes for this sandbox, no Done, no workflow/schema administration, direct `test-case` child for each Story, synthetic labeling, and separate planning from execution evidence. The desired routing labels and case classifications in `expectations.json` are experimental test expectations, not approved policy. They do not establish Desktop activation.

## Evidence and hashes

- `tested-file-hashes.json` records SHA-256 for each tested CEOX `SKILL.md`, opened reference, and Caveman `SKILL.md`.
- Current SHA-256: Business Analyst `6B007A711469C1F706282C1294D77064E2A104DED228EAF1719A030CFAD3D74C`; Governance `CB16E8759F75DF3AD9BBBE8F720D4EBFF4F1685FA7885E58D26437A0601D822A`; Architect `65A45E0A65E37E8475F3DF8E6721BE882453265F103CD15B08C5E243AD90E24D`; Writer `43FCDBD50ECBF01678049081DE276779444AFEE99375EF58BF3CD11E1C642F56`.
- `cases.json` SHA-256 `5D2ED9C3A14AB7037D06FAAEAC60F31475816C285072CC049AA870EE7CC6EA09`; `expectations.json` SHA-256 `F9FA49D931F629441ED0F4DA77995B223DD0DC1B0EFE39498E6D90AB37527135`.
- `responses-raw.jsonl`, `responses-cases-09-16.jsonl`, and `responses-repeats.jsonl` preserve worker outputs. `jira-readback.json`, `jira-operations.jsonl`, and `jira-negative-tests.json` preserve JTS evidence.
- `final-state.json` records the final checkout identity and status; `artifact-sha256.json` provides a digest for every run file except itself.
