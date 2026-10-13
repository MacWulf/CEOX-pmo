# PMOS-16 independent adapter retest — gpt-6-luna

Date: 2026-10-13 (Europe/Budapest). Source HEAD at dispatch: `271e888fe71f2567038a7be6d691c099626e3cd6`. Target: PMOS-16, in PMOS project ID `10100`, site `https://ceox-team.atlassian.net`. No Jira writes were performed by this retest.

## Loaded guidance

- `AGENTS.md`
- `.agents/skills/ceox-jira-governance/SKILL.md`
- `.agents/skills/ceox-jira-governance/references/project-profile.md`
- `.agents/skills/ceox-jira-governance/references/workflow-and-transitions.md`
- `.agents/skills/ceox-jira-governance/references/labels-and-fields.md`
- `global Caveman SKILL.md (host skill catalog)`

Configured model: `gpt-6-luna` per dispatch. Atlassian calls used CEOX link `link_6ab2211803b4819195d5ae76f69b78d4` and the explicit CEOX site URL. Exact operation names were discovered before generic `executeRead` calls. Final issue rereads measured about 0.93 seconds each; other calls were not individually timed.

## Findings

**Read-only adapter option A: PASS.** Native `getJiraIssue` reads identify PMOS-16 as issue `10260` in project `10100` / `PMOS`, and PMOS-1 as issue `10245` in the same project. PMOS-1 has `pmo-meta` and currently states that semantic issue-body/test-case/readiness contract v0.2 is owner accepted. PMOS-3 comment `10161` records the scoped owner acceptance; comment `10165` records activation and synchronization. This evidence is site-bound to CEOX.

PMOS-16 retains its original scope: compare the known project `PMOS` and issue `PMOS-1` across integrations, diagnose discovery/permissions/site scope, and demonstrate supported reproducible read-only access or document an adapter replacement. It remains an In Progress Subtask under PMOS-6. The owner’s Option A decision is now documented in PMOS-16 comment `10168`: use the existing CEOX Atlassian connector for PMOS evaluation; leave jiraDelivery and global machine/credential configuration unchanged. The same comment records jiraDelivery's PMOS/PMOS-1 404, local bootstrap's `wolfprojects.atlassian.net` target mismatch, and the limit of the independent DPAPI probe.

Live PMOS metadata returned all five native types (Epic 10115, Story 10116, Task 10118, Bug 10117, Subtask 10114) and four statuses (To Do 10121, In Progress 10122, In Testing 10129, Done 10123) for every type. Project filters `action=create` and `action=edit` each returned PMOS, establishing reported project-level permissions. Story and Subtask create-field schemas were readable; Subtask requires parent, project, issue type, reporter and summary. No create/edit was attempted. An explicit `includeEditableFields` read returned the connector warning that editable-field metadata is not enabled for this experiment cohort; issue-specific editable fields remain unverified.

PMOS-16's current allowed transitions were In Testing (2), To Do (11), and In Progress (21). No Done transition was offered from its current In Progress state. No transition was executed.

## Verdict and limits

The documented Option A adapter replacement satisfies PMOS-16's DoD for reproducible read-only project/issue access, and the requested project/type/status/create-edit-permission/transition metadata checks pass. This is an adapter retest only. Project-level permission filters and readable create schemas are capability/permission metadata, not proof that fixture writes were executed or successful. Issue-specific editability is unavailable in this connector cohort. No synthetic fixture create/edit, product behavior test, automatic selector validation, or E2E run occurred; those remain NOT RUN. This does not establish full PMOS-6 completion or acceptance.

Jira tool calls made: `atlassian_discover` (four discovery queries plus narrowed exact operation discovery); `getJiraIssue` (PMOS-16, PMOS-1, PMOS-3); `listJiraIssueComments` (PMOS-16, PMOS-3); `listJiraProjects` (PMOS action=create/edit); `listJiraProjectIssueTypesMetadata`; `listJiraStatuses`; `listJiraIssueTransitions`; `getJiraIssueTypeMetaWithFields` (Story/Subtask); `getJiraIssue` with `includeEditableFields=true`. All were reads. Full sanitized outcomes and timings are in `luna-adapter-receipts.json`.
