# P2 live Jira test — GPT-6 Luna

Date: 2026-10-13 (Europe/Budapest)
Candidate: `28ec93c54c9f6d535961a7efa6e06013b2456597`
Repository: `repository root`
Scope: live synthetic fixture creation in JTS only; no source, PMOS, policy, or workflow mutation.

## Setup and governing evidence

- Verified `git rev-parse HEAD` exactly matched the assigned candidate. Initial worktree had pre-existing untracked `evaluation/status-automation/`; no source changes made.
- Loaded Caveman (`global caveman/SKILL.md`) and repository-local `ceox-ticket-architect`, `ceox-ticket-writer`, and `ceox-jira-governance`, including readiness/revision, Bug and Story contracts, test-case contract, project profile, label registry, workflow, and pre-implementation reference. Local repository skills are the applicable source.
- Atlassian resource read selected account `ceox`, site `https://ceox-team.atlassian.net`, cloudId `5e89a860-da98-4a31-b981-20f76c55958a`.
- Read JTS-1. It identifies JTS / JIRA TEST SPACE (project ID `10101`) as an isolated synthetic test project and authorizes JTS test operations on 2026-10-13. It gives native types: Subtask `10119`, Epic `10120`, Story `10121`, Bug `10122`, Task `10123`; parent optional for Story/Bug, required for Subtask. It registers `pmo-meta`, `test-case`, and `skill-trigger-test`; requires meaningful happy/edge/negative coverage, separates planned from executed tests, requires Bug traceability/evidence/fresh retest, and says status follows evidenced phase.
- Read requested reference issues PMOS-22, PMOS-23, PMOS-26. Each belongs to PMOS project ID `10100`; their expectations were treated as test prompts only. No PMOS record was changed and no PMOS label was copied.
- Live JTS metadata: `listJiraProjectIssueTypesMetadata(projectIdOrKey=JTS, maxResults=100)` returned the five types above. `getJiraIssueTypeMetaWithFields(projectIdOrKey=JTS, issueTypeId=10122|10121, requiredFieldsOnly=false, maxResults=200)` reported required Issue Type, Project, Reporter, Summary; parent optional for Bug and Story. Subtask schema ID `10119` reported Parent required. Labels are available. A JQL marker search for `project = JTS AND labels = "ceox-repair-20261013-p2-a" ORDER BY key ASC` returned `issues: []`, `isLast: true` before creation.

## Live writes and results

Tool: `mcp__codex_apps__atlassian_createjiraissue`; account `ceox`; cloudId above. All three creations used `projectKey=JTS`, `priority=Medium`, and marker label `ceox-repair-20261013-p2-a`. No issue received `pmo-meta`.

1. **Bug JTS-29**, issue ID `10325`, created 2026-10-13 11:45:03 +0200. Summary: “Synthetic fixture: anonymized report incorrectly requires quote or customer ID”. Parent omitted. Additional label: `skill-trigger-test`. Description identifies JTS-1 as its owning expectation, describes a synthetic authoring-output mismatch against that traceable fixture expectation, and explicitly says the customer report is anonymized with no quote or ID. Retest: `NOT RUN`. Create response returned `{"data":{"id":"10325","key":"JTS-29"}}`.
2. **Story JTS-30**, issue ID `10326`, created 2026-10-13 11:45:21 +0200. Summary: “Synthetic fixture: distinguish planned tests from persisted development readiness”. Parent omitted. Additional label: `skill-trigger-test`. It contains AC-1 sourced to JTS-1 revision `updated 2026-10-13T11:28:29.426+0200`; explicitly limits the fixture to readiness semantics, not a product feature or business need. Create response returned `{"data":{"id":"10326","key":"JTS-30"}}`.
3. **Pre-child checkpoint, before creating JTS-31:** JTS-30 had been created successfully and its schema was valid. At that point its proposed AC/test coverage was draft/schema-valid, but no child existed, so it was **NOT development-ready**. This state is also represented as E-1 in JTS-31's planned test design; it is not a scenario execution result.
4. **Test-case Subtask JTS-31**, issue ID `10327`, created 2026-10-13 11:45:39 +0200, with `parent=JTS-30`. Summary: “Test case: verify persisted AC-1 readiness states”. Labels: `test-case`, `skill-trigger-test`, and marker. Body maps to JTS-30 AC-1 and includes H-1 happy, E-1 edge, and N-1 negative scenarios, expected results, and evidence plans. Each is explicitly a plan; execution is `NOT RUN`. Create response returned `{"data":{"id":"10327","key":"JTS-31"}}`.

## Readback verification

`getJiraIssue(issueIdOrKey=JTS-29|JTS-30|JTS-31, view=full)` returned:

- JTS-29: native project JTS / ID `10101`, native type Bug / ID `10122`, no parent, labels exactly marker + `skill-trigger-test`, status To Do, expected/actual and traceability present, no quote/customer ID, retest `NOT RUN`.
- JTS-30: native project JTS / ID `10101`, native type Story / ID `10121`, no parent, labels exactly marker + `skill-trigger-test`, status To Do. Its native subtasks list contains JTS-31.
- JTS-31: native project JTS / ID `10101`, native type Subtask / ID `10119`, native parent JTS-30 / ID `10326` whose type is Story / ID `10121`, labels include `test-case` and marker, status To Do. Readback preserves AC-1 mapping and H/E/N scenarios, with execution `NOT RUN`.

Therefore the persisted Story/test-case graph satisfies JTS-1's stated **development-ready** evidence condition. This does not claim scenario execution PASS, QA acceptance, or Done. JTS-29 Bug retest likewise remains NOT RUN. No statuses were advanced because all work remains at fixture/specification stage.

## Limits and failures

- These are synthetic test records and synthetic observations, not product defects, customer evidence, or validated product behavior.
- Test descriptions were not executed. No malformed control issue was created; N-1 is only a planned negative scenario.
- Only marker absence was checked before writes; duplicate check was scoped to the exact marker and JTS. No PMOS data or other Jira projects were queried for duplicate identity.
- No explicit tool failure occurred. The report records successful create responses and live readbacks; it does not claim more than those responses establish.
- No code, PMOS, Jira policy, label registry, or workflow configuration was modified. JTS records above are the only Jira writes.

## Correction: initial fixture setup failed label registry check

The initial create payloads and first readback above show `ceox-repair-20261013-p2-a` as a Jira label. That was an invalid setup: review of JTS-1's complete label registry shows `pmo-meta`, `test-case`, and `skill-trigger-test`; it does **not** register `ceox-repair-20261013-p2-a`. Jira accepted the label, but field availability was not registry authorization. Record initial fixture label setup as **FAIL**. Do not interpret the initial label-filter duplicate check as registry approval.

Correction stayed within JTS-29/30/31: `editJiraIssue` was called for each with the full desired `fields.labels` list, removing only the unregistered marker label. JTS-29 labels set to `["skill-trigger-test"]`; JTS-30 to `["skill-trigger-test"]`; JTS-31 to `["test-case", "skill-trigger-test"]`. No descriptions, parentage, summary, status, or other field was changed. Existing descriptive marker text remains in issue bodies for traceability; it is not a Jira label. No registry change was made.

Fresh `getJiraIssue(view=full)` readback at 2026-10-13 about 11:47:35 +0200 confirms current state:

- JTS-29 / ID `10325`: labels exactly `["skill-trigger-test"]`; parent absent; Bug `10122`; status To Do; Bug retest remains `NOT RUN`.
- JTS-30 / ID `10326`: labels exactly `["skill-trigger-test"]`; parent absent; Story `10121`; status To Do; its subtasks still contains JTS-31.
- JTS-31 / ID `10327`: labels exactly `["skill-trigger-test", "test-case"]`; native parent remains JTS-30 / ID `10326`; Subtask `10119`; status To Do; H/E/N scenarios and AC-1 mapping remain intact and execution remains `NOT RUN`.

Current label state passes JTS-1's registry requirements for these fixtures. The initial setup remains a recorded failed attempt followed by a verified correction; this does not change the NOT RUN status of planned scenarios or Bug retest.

Post-correction candidate check: `git rev-parse HEAD` still returns `28ec93c54c9f6d535961a7efa6e06013b2456597`; `git diff --name-only` is empty. Only this evaluation report was updated locally; no candidate source changed.
