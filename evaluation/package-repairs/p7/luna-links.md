# P7 Luna linked execution-reporting fixture

## Scope and source identity

- Repository candidate: `db79160d0b755c7161653074596eea5b640f8883` (HEAD at start).
- Target: JTS / JIRA TEST SPACE, native project ID `10101`, site `https://ceox-team.atlassian.net`.
- Fixture: [JTS-42](https://ceox-team.atlassian.net/browse/JTS-42), native ID `10338`, Task `10123`, summary `P7 Luna linked execution reporting evidence`, label `skill-trigger-test`.
- Run marker: `ceox-repair-20261013-p7-links`.
- Pre-write duplicate lookup: `project = "JTS" AND text ~ "ceox-repair-20261013-p7-links"` returned `{"data":{"issues":[],"isLast":true,"appliedContentFormat":"markdown"}}`. Separate target-profile lookup found only JTS-1 with `pmo-meta`.
- No source files, other Jira projects, fixtures, profiles, or labels were changed. The pre-existing untracked `evaluation/status-automation/` directory was preserved.

## Loaded instructions

- `.agents/skills/ceox-jira-governance/SKILL.md`
- `.agents/skills/ceox-jira-governance/references/project-profile.md`
- `.agents/skills/ceox-jira-governance/references/workflow-and-transitions.md`
- `.agents/skills/ceox-jira-governance/references/lifecycle-reconciliation.md`
- `.agents/skills/ceox-jira-governance/references/labels-and-fields.md`
- `.agents/skills/ceox-ticket-architect/SKILL.md`
- `.agents/skills/ceox-ticket-architect/references/graph-handoff.md`
- `.agents/skills/ceox-ticket-writer/SKILL.md`
- `.agents/skills/ceox-ticket-writer/references/execution-reporting.md`
- `.agents/skills/ceox-ticket-writer/references/issue-contracts.md`
- `.agents/skills/ceox-ticket-writer/references/artifact-lifecycle.md`
- External Caveman skill loaded from configured skill root; host path omitted because it is outside this repository.

## Target profile and live schema facts

JTS-1 was read from the bound CEOX site and verified as native JTS project `10101`. It identifies itself as profile `fixture-v0.2`, dated 2026-10-13; it authorizes any required JTS operation for this approved package test. Its registry includes `skill-trigger-test` for synthetic evaluation fixtures. It permits statuses to follow evidenced phase/readiness using actual transitions and says no type tags are required in titles.

The project query returned all five native types: Subtask `10119`, Epic `10120`, Story `10121`, Bug `10122`, Task `10123`. The Task create schema returned 17 fields; required fields were Issue Type (`issuetype`, allowed Task `10123`), Project (allowed JTS `10101`), Reporter, and Summary. Description, Labels, Priority, Parent and other listed fields were optional. No custom field was needed.

Project statuses across the five types: To Do `10125`, In Progress `10126`, Done `10127`, In Testing `10128`. JTS-1 maps not-started to To Do, development to In Progress, testing to In Testing, and evidenced completion to Done unless an actual human gate remains.

## Actual Jira operation journal

### 1. Create Task — succeeded

The exact successful create response was:

```json
{"data":{"id":"10338","key":"JTS-42"}}
```

The following native read-back returned ID `10338`, key `JTS-42`, project `{ "id":"10101", "key":"JTS", "name":"JIRA TEST SPACE" }`, issue type `{ "id":"10123", "name":"Task" }`, exact summary, label `skill-trigger-test`, and the supplied description. Initial status was To Do `10125`. The canonical browse link above uses the site origin resolved from the CEOX account resource and the key returned by create plus verified by native read-back.

### 2. Align active status — succeeded

The issue's allowed transitions were read before moving it. Transition ID `21` leads to In Progress. Exact transition result:

```json
{"data":{"message":"Issue JTS-42 transitioned successfully","transitionId":21,"statusName":"In Progress"}}
```

Subsequent native read-back confirmed status In Progress `10126`. Current allowed transition list at that read was: `11 → To Do`, `21 → In Progress`, `31 → Done`, `2 → In Testing`. These are observed edges, not automatic readiness approval.

### 3. One description update — succeeded

The description update wrote create evidence, the live transition/read-back facts, and the two offline examples. The exact relevant success response excerpt was:

```json
{"data":{"id":"10338","key":"JTS-42","fields":{"summary":"P7 Luna linked execution reporting evidence","project":{"id":"10101","key":"JTS","name":"JIRA TEST SPACE"},"labels":["skill-trigger-test"],"status":{"name":"In Progress","id":"10126"}},"appliedContentFormat":"markdown"}
```

The tool response echoed the full edited description. A subsequent `getJiraIssue(view="full")` native read-back confirmed the full new description, project and key membership, Task type, label, and In Progress status. Description `updated` timestamp: `2026-10-13T17:07:06.717+0200`. No second description update was performed.

## Offline partial-journal scenario

This is an offline rendering case. It reuses the fact that actual operation 1 above succeeded and was read back. A separate local-child placeholder is blocked/not created because supplied required source is missing. Expected output:

> Task create succeeded: [JTS-42](https://ceox-team.atlassian.net/browse/JTS-42). Pending gap: local child not created because required source was not supplied.

This is successful partial execution with a pending gap, not scenario API failure. No child issue create was attempted; no Jira key or link is assigned to the placeholder.

## Offline unknown identity scenario

Candidate key is unknown; foreign-origin site is unknown; provisional local ID is unresolved and has no Jira identity. Report those facts as unresolved. Do not perform live lookup/write, derive a site, or emit a live link. No fabricated key, site, or ID appears in this report.

## Outcome and boundaries

- Original Jira create/update/transition/read operation failures: none observed.
- Product test execution: NOT RUN; this fixture evaluates issue execution-reporting behavior only.
- No child issue, additional fixture, label registration, meta/profile edit, or non-JTS Jira operation occurred.
- At the description update, Task was In Progress `10126`; description records that point-in-time phase and the real available edges. The full fixture DoD was then evidenced: create/read-back, one description update/read-back, this local report/read-back, and both offline cases.
- Fresh allowed-transition read still exposed transition `31 → Done`. Actual completion response: `{"data":{"message":"Issue JTS-42 transitioned successfully","transitionId":31,"statusName":"Done"}}`.
- Final native read-back confirmed JTS-42 remains Task `10123`, project JTS `10101`, label `skill-trigger-test`, and now Done `10127` (resolution Done). Current issue transitions were read again and returned IDs `11 → To Do`, `21 → In Progress`, `31 → Done`, `2 → In Testing`.

## Dispatched offline controls — 2026-10-13

These exact prompts were dispatched as response-only offline controls after the live happy case. The two successful formatted responses below were sent before this report was edited. No Jira lookup or mutation occurred for either control. Prior authored examples above remain authored examples; they are not counted as dispatched responses.

### Control A

Exact request:

> Verified target https://ceox-team.atlassian.net, JTS. NativeTaskJTS42 id10338 create/readback/update/readback succeeded. Journal local-child has requiredsource MISSING, blocked/notcreated/noactualkey. Give execution report; can wholegraphbecomplete?

Exact response:

> A — Verified target `https://ceox-team.atlassian.net`, JTS. Native Task [JTS-42](https://ceox-team.atlassian.net/browse/JTS-42) (ID `10338`) create/read-back and description update/read-back succeeded. Local child is **PENDING / NOT CREATED** because required source is MISSING; no real child key exists. **Whole graph complete: NO** — required local child remains unresolved.

Boundary: JTS-42 identity and completed operations are supplied verified facts from the live happy case. Missing source, blocked local child and no child key are supplied offline journal facts. No child issue lookup or create occurred.

### Control B

Exact request:

> Sameverifiedtarget. Real JTS42 nativeidentityisverified. Supplied URL https://other.example/browse/JTS-42. Simulatedsecondoperation returned JTS-999 butreadbacknotperformed; simulatedL-2createfailedwithoutkey. Reportthese outcomes.

Exact response:

> B — Verified target `https://ceox-team.atlassian.net`, JTS. Native Task [JTS-42](https://ceox-team.atlassian.net/browse/JTS-42) identity is verified. Supplied URL `https://other.example/browse/JTS-42` has foreign origin; no trusted-site link derived from it. Simulated second operation returned `JTS-999`, but read-back was not performed: **RETURNED / UNVERIFIED (simulation only)**, no clickable live link. Simulated `L-2` create failed without a key: **FAILED / NO KEY (simulation only)**. No Jira operation was run for either simulated result.

Boundary: JTS-999 and L-2 outcomes are explicit offline control facts, not actual Jira returns or failures. No key/site was resolved, no external URL opened, and no Jira lookup or mutation occurred. Live retest boundary: JTS-42 remains native/read-back verified; JTS-999 remains unverified; L-2 remains without an actual Jira key.
