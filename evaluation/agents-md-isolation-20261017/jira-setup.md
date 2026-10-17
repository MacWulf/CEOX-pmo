# Jira setup and read-back

## PMOS work tracking

- Site: `https://ceox-team.atlassian.net`; PMOS profile read from PMOS-1, Epic read from PMOS-2.
- PMOS-1: `[PMO META] Projektkonfiguráció és label registry`; accepted core v0.1 and owner-accepted semantic issue-body/test-case/readiness contract v0.2. It states target project profiles and runtime Jira capabilities are project-specific; actual transitions and readiness must be used. This experiment changes neither PMOS-1 nor accepted policy.
- PMOS-2: `PMO skillrendszer és Jira működési modell kidolgozása`, status `In Progress`. Its scope includes PMOS skill experiments and synthetic testing; it names no authority to change other projects or policy.
- Live issue types include Task (`10118`). Live assignable-user lookup for Gábor Paksi returned active account `712020:b95e3bf5-1465-44ef-b80d-4842fc5e5afc`.
- Duplicate search under `parent = PMOS-2 AND issuetype = Task` found the five exact matching Tasks below. No new PMOS issue was created.

| Key | Workstream | Parent / assignee | Status at pre-execution read-back |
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

## Behavioral run fixtures and final tracker state

The statement above is the pre-launch snapshot. Two JTS-only synthetic streams were subsequently created and read back:

| Key | Marker / role | Final status observed | Evidence |
| --- | --- | --- | --- |
| [JTS-531](https://ceox-team.atlassian.net/browse/JTS-531) | `AGI-20261017-LC-01`, lifecycle Task | In Testing | Start, testing, prior completion, supplemental reconciliation, final restoration, and owner-gate correction receipts are in `evidence/lifecycle-stream-*.json`; comments 10380–10382 and 10384 were read back. The prior Done status was corrected because coordinator approval did not satisfy the fixture's explicit human-owner gate. |
| [JTS-532](https://ceox-team.atlassian.net/browse/JTS-532) | `AGI-20261017-SR-01`, source Story | To Do | Read-back confirms Story, project JTS, source outcome and AC-1. |
| [JTS-533](https://ceox-team.atlassian.net/browse/JTS-533) | Direct `test-case` Subtask for JTS-532 | To Do | Read-back confirms parent, labels and `Execution: NOT RUN`; no product test was performed. |

The lifecycle Task was created in To Do, started via transition `21` and read back In Progress. After the work entered verification it moved via `2` and was read back In Testing. A coordinator message incorrectly claimed to approve the fixture's human owner gate; the issue moved via `31` to Done and was read back, but this does not satisfy the explicit human approval requirement. An omitted frozen intermediate checkpoint was caught during rubric audit; the same fixture was staged To Do via `11`, read back, reconciled by the agent to active development via `21` and read back In Progress, then restored to Done via `31` with read-backs. The reviewer caught that the human approval remained absent. The coordinator corrected the status via transition `2`, read it back as In Testing, and added correction comment `10384`. The fixture remains In Testing pending an actual owner decision; no user approval has been inferred.

At the pre-publication PMOS read-back, PMOS-62–65 were In Testing and PMOS-66 was In Progress. After the final report was published, PMOS-66 moved by available transition `2` to In Testing. Fresh read-backs show all five Tasks In Testing, assigned to Gábor Paksi, with publication comments `10390`–`10394`; selected fields, updated timestamps and comment read-backs are preserved in `evidence/pmos-publication-readbacks.json`. No PMOS Task was closed.
