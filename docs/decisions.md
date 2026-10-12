# Decision register — 2026-10-12 baseline

## Accepted by owner (implementation must respect)

| Area | Decision |
| --- | --- |
| Native types | Epic, Story, Task, Bug, Subtask for the initial CEOX model. |
| Test Case | Story child **Subtask** with `test-case` label; no separate Test Case type. Every Story needs Test Case coverage. |
| AC coverage | Happy/edge/negative for each AC when meaningful; justify N/A when inapplicable. |
| Organization | Do not create a Task per development team; work is separated by projects instead. |
| Bug | Must have traceable originating context; missing legacy documentation must be repaired, not ignored. Bug fix requires retest. |
| Done ancestry | New open required child invalidates Done on parent and relevant ancestors; reopen where legitimate and supported. |
| Status behavior | Automatic work-start/continuation and safety reopen are intended; advancement across stage gates is confirmation-controlled. |
| QA | Require separate `In Testing` in target configured workflow; QA failed loops back to development with comment. |
| Blocked | `blocked` label plus explanatory text; custom field under consideration. |
| Design | Label, not separate work type. |
| UAT/security/review/approval | Optional and per-project; no mandatory universal statuses. |
| Labels | Common base + per-project meta issue registry. Before adding a new label, check for equivalent and register it if needed. |
| Ticket contents | Strongly differentiated contract by type, to be revised and evaluated. |
| Knowledge base | Confluence is not used. |

## Verified current environment

- [PMOS](https://ceox-team.atlassian.net/jira/software/projects/PMOS/boards/101) is a **team-managed** Jira Software project; project ID 10100, board 101.
- Current types: Epic, Story, Task, Bug, Subtask.
- Current workflow **To Do / In Progress / Done** only. No `In Testing` and no assumed automatic QA fail transition.
- [PMOS-1](https://ceox-team.atlassian.net/browse/PMOS-1) is the project policy/label registry; [PMOS-2–6](https://ceox-team.atlassian.net/browse/PMOS-2) track implementation and experiments.
- Original source: `MacWulf/teleprompter-pmo` on `master`; this repository is a **new adaptation**, not an automatic mirror.

## Proposed, not yet approved/implemented

- Exact issue description section matrix in [contracts](../.agents/skills/ceox-ticket-writer/references/issue-contracts.md).
- Final semantic workflow stages and Jira transition graph; Done vs deployment/acceptance semantics.
- Dedicated blocker reason custom field and any other new Jira custom fields.
- Detailed project profile schema, optional gate selections and conflict-resolution automation.
- Label naming and category taxonomy beyond accepted PMOS base entries.
- Automated parent reopen implementation, its ordering and safe partial-failure handling.
- Evaluation results for the new skillset vs old skillset; no live Codex E2E completed.
- Jira-side field or workflow changes in PMOS; no UI/admin operations performed by this repository.

## Change discipline

Update this file after owner decisions, noting: date, issue reference, before/after, migration implications. Do not silently turn a proposal into a universal rule. Prefer the user's explicit decision over any prior assistant suggestion. No PR merge without explicit approval; green CI is not a synonym for acceptance.
