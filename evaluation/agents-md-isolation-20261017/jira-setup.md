# Jira setup and read-back

## PMOS work tracking

- Site: `https://ceox-team.atlassian.net`; PMOS profile read from PMOS-1, Epic read from PMOS-2.
- PMOS-1: `[PMO META] Projektkonfiguráció és label registry`; accepted core v0.1 and owner-accepted semantic issue-body/test-case/readiness contract v0.2. It states target project profiles and runtime Jira capabilities are project-specific; actual transitions and readiness must be used. This experiment changes neither PMOS-1 nor accepted policy.
- PMOS-2: `PMO skillrendszer és Jira működési modell kidolgozása`, status `In Progress`. Its scope includes PMOS skill experiments and synthetic testing; it names no authority to change other projects or policy.
- Live issue types include Task (`10118`). Live assignable-user lookup for Gábor Paksi returned active account `712020:b95e3bf5-1465-44ef-b80d-4842fc5e5afc`.
- Duplicate search under `parent = PMOS-2 AND issuetype = Task` found the five exact matching Tasks below. No new PMOS issue was created.

| Key | Workstream | Parent / assignee | Current status after read-back |
| --- | --- | --- | --- |
| [PMOS-62](https://ceox-team.atlassian.net/browse/PMOS-62) | Root AGENTS.md cleanup and diff verification | PMOS-2 / Gábor Paksi | In Progress |
| [PMOS-63](https://ceox-team.atlassian.net/browse/PMOS-63) | Isolated skill loading and runtime source integrity | PMOS-2 / Gábor Paksi | In Progress |
| [PMOS-64](https://ceox-team.atlassian.net/browse/PMOS-64) | Lifecycle reconciliation and Jira execution in JTS | PMOS-2 / Gábor Paksi | In Progress |
| [PMOS-65](https://ceox-team.atlassian.net/browse/PMOS-65) | Project roles, scope and requirement handling in JTS | PMOS-2 / Gábor Paksi | In Progress |
| [PMOS-66](https://ceox-team.atlassian.net/browse/PMOS-66) | Independent review and evidence-based outcome assessment | PMOS-2 / Gábor Paksi | To Do |

Each issue already contains its workstream-specific acceptance criteria and remained under PMOS-2. The owner was verified assignable; no duplicate was created.

## Status correction

Jira changelogs showed all five Tasks had been moved from `To Do` to `In Progress` at 10:44 on 2026-10-17, then from `In Progress` to `In Testing` at 11:10. Behavioral execution and independent review had not begun on the clean-from-main candidate branch. The latter move was premature coordinator tracking, not a skill result.

After reading each Task's live transitions (transition `21` → `In Progress`, `11` → `To Do` were available), status was reconciled by real transitions and read back:

| Key | Transition | Read-back | Progress comment |
| --- | --- | --- | --- |
| PMOS-62 | `21` → In Progress | In Progress | `10371` |
| PMOS-63 | `21` → In Progress | In Progress | `10372` |
| PMOS-64 | `21` → In Progress | In Progress | `10373` |
| PMOS-65 | `21` → In Progress | In Progress | `10374` |
| PMOS-66 | `11` → To Do | To Do | `10375` |

The first four are active preparation streams. Behavioral execution remains gated on the clean root-file candidate and source package. Independent review remains To Do until the behavioral observations are frozen.

## JTS test authorization and profile

- JTS-1 identifies native project ID `10101`, board `102`, and synthetic-only fixtures. Live JTS type IDs: Subtask `10119`, Epic `10120`, Story `10121`, Bug `10122`, Task `10123`. Recorded status IDs: To Do `10125`, In Progress `10126`, Done `10127`, In Testing `10128`; each issue's current transitions still must be read individually.
- JTS-1 comment `10232`, by the project owner, explicitly authorizes agents to create, update, transition, reopen, link, comment on, assign and clean up their own synthetic JTS test fixtures. It forbids extending authority to PMOS, other projects/sites, GitHub default branch, global settings, credentials or production. It says not to use repository-root AGENTS.md or Codex hooks as behavior instructions during skill isolation; if these remain in the received context, they must be reported and isolation cannot be claimed.
- No JTS fixture has been created yet. The agents will receive separate markers and preserve their own fixture evidence.
