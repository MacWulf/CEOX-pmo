# PMOS-6 preparation and adapter decision — 2026-10-13

Owner selected [PMOS-6](https://ceox-team.atlassian.net/browse/PMOS-6) as next work. This report records preparation, not completed E2E or acceptance. Source main HEAD: `564f7dcccde44988866a962b6b0d8c885df06658`; complete tree: `a33303b8b44b0122e081207facdb3cb08999d0c8`. Local working branch: `codex/pmos-6-readiness`.

## Verified scope and policy

Atlassian reads verified CEOX site, native PMOS project ID `10100`, PMOS-1 policy updated `2026-10-13T22:09:10.549+0200`, accepted semantic contract v0.2, five native work types and their four current statuses. PMOS-3/4 are Done; PMOS-6 and Epic PMOS-2 remain In Progress. Older dated proposal/configuration snapshots are historical, as the explicit owner acceptance/publication entries state.

PMOS-15–18 are direct subtasks of PMOS-6. PMOS-28 remains a related open Bug; its original packaging observation is not a newly approved implementation specification. PMOS-31 is a separate reusable experiment capability, not a prerequisite automatically added to this concrete evaluation suite. No new requirements, issue descriptions or test fixtures were written.

## Preparation results

| Work | Fresh evidence | Result / remaining gate |
| --- | --- | --- |
| PMOS-15 | Archive manifest `jira-legacy-20261012-140652`; all 9 skill directories absent from active source; all 60 archived files match stored SHA-256 values | Archive integrity PASS. Current supplied skill catalog contains all four CEOX skills and none of the nine legacy Jira skills. Local config contains four CEOX enable entries and no legacy disable entries. Retained original operator completion output was not located; full close review remains open. |
| PMOS-16 | Same known project PMOS and issue PMOS-1: Atlassian PASS; jiraDelivery HTTP 404 for both | Local adapter bootstrap loads `wolfprojects.atlassian.net`, while target is `ceox-team.atlassian.net`. Wrong configured site explains target lookup failures. Running server's inherited environment was not inspected; direct bootstrap reproduction confirms local configuration mismatch. Adapter decision pending. |
| PMOS-17 | All four repository-local entrypoints read from current branch; no legacy Jira skill loaded; repository validator PASS | Explicit source loading verified. Current host automatic skill-selection behavior, fresh-session controls and config/trust precedence remain unverified. Reading a manifest is not semantic routing PASS. |
| PMOS-18 | Existing evaluation plans, package repair evidence and accepted contract reviewed; live target policy/types/statuses checked | Preparation started. Fresh preregistered comparable runs, independent review, measured costs and approved write fixtures remain pending. Prior JTS runs are historical controls, not fresh PMOS E2E evidence. |

Archive names: `jira-architect`, `jira-business-analysis`, `jira-core`, `jira-documentation-publishing`, `jira-execution-loop`, `jira-intake-refinement`, `jira-project-bootstrap`, `jira-quality-control`, `jira-workflow-admin`. No new archive/move was performed.

### Adapter diagnostic limitation

The configured STDIO entrypoint imports its relative root `.env` using dotenv, then reads `JIRA_BASE_URL`. An independent bootstrap-only probe printed host `wolfprojects.atlassian.net`, execution mode `live`, confirmation `true`. A separate full-config probe failed while resolving the DPAPI secret: `DPAPI secret file resolved to an empty secret`. That shell failure does not establish a missing/invalid credential in the already running MCP, which returned Jira HTTP responses. Both observations remain retained; no credentials were printed or changed.

Atlassian project-list filters `action=create` and `action=edit` each returned PMOS. Per-issue transitions were available. This establishes reported permissions and callable capabilities; fixture creation/edit execution remains NOT RUN in this preparation pass.

## Adapter options and owner decision

**Option A — recommended:** adopt the existing site-bound Atlassian CEOX connector as the adapter for PMOS-6 evaluation. Bind every operation to `https://ceox-team.atlassian.net` and the existing CEOX connection. Retain jiraDelivery unchanged for its existing site. Record the owner decision in this report, docs/decisions.md and a scoped PMOS-16 progress comment; retest project/PMOS-1 reads and relevant create/edit/transition metadata before evaluation. No global configuration, credentials, other repository, workflow or field changes.

**Option B:** require a separate CEOX-bound jiraDelivery connection. Configuration/credential selection and independent startup verification need a separately scoped owner authorization. Existing wolfprojects connection must remain intact. No repair or second connection is implied by selecting PMOS-6.

Option A was owner-approved in this chat on 2026-10-13 after the explanation of its exact scope; response: “engedélyezem”. PMOS-16 comment `10168` records the approved replacement. Option B remains unapproved. The original preparation results above are historical observations; fresh retest and closure receipts belong to the approval checkpoint. PMOS-16 DoD requires supported reads through necessary adapters or a documented adapter replacement decision, with write permissions assessed separately.

## Next bounded evaluation steps

1. Resolve adapter decision and re-read current target policy. Do not change semantic requirements.
2. Freeze current source hashes and preregister identical baseline/candidate inputs, expected outcomes, failure controls and cost/readability measures. Historical repair runs are supporting evidence only.
3. Execute read-only/dry-run cases first: discovery, existing requirement reuse, conditional coverage/N/A, legacy gaps, wrong-project authority, invented-field rejection and connector failure handling. Record actual loaded source paths and distinguish explicit invocation from host automatic selection.
4. Present exact PMOS-only fixture graph and bodies for scoped approval before live create/edit/link/label-registry tests. Story fixtures need direct `test-case` Subtasks with revision-scoped AC/scenario maps. QA return, Bug retest and Done-ancestor reopen use each fixture's actual transitions. No JTS authorization or old fixture keys carried into this run.
5. Obtain independent review, preserve initial failures and fresh retests, then assess issue-specific DoD. Field/blocker A/B scope remains coordinated with open PMOS-5; do not silently provision a custom field.

## Executed phase alignment and artifacts

Actual per-issue transition reads preceded these moves: PMOS-15 → In Testing (`2`); PMOS-16/17/18 → In Progress (`21`). All four calls returned the expected status. PMOS-6/2 were already correctly active. No Done transition, approval bypass, registry change or issue-content edit occurred. Local report serves as the progress trace.

Sanitized [receipts](receipts.json) retain connector errors, target identity, archive totals, permission reads and phase results. Existing untracked status-automation artifacts were preserved. No push or merge.

Skills actually loaded: Caveman and Caveman-commit; repository-local Architect and Governance for requirements/profile/phase checks; repository-local Analyst and Writer entrypoints for PMOS-17 source-loading verification; OpenAI Docs for Codex MCP setup. Analyst/Writer loading does not mean discovery or ticket authoring ran. Tools available: site-bound Atlassian issue/JQL/project/type/status/transition/comment/create/edit capabilities; jiraDelivery read/write capability catalog, with target reads failing as recorded. No subagents or independent reviewer ran.

Official setup reference: [Codex MCP configuration](https://developers.openai.com/codex/mcp), fetched this session. Configuration alone does not establish live site identity or permissions.
