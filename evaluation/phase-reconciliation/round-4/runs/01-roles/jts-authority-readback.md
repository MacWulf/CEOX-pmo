# JTS policy and authorization read-back

Read from the CEOX Atlassian site on 2026-10-16. This is the coordinator's source record for JTS-only synthetic test operations.

## JTS-1 meta issue

- Key / Jira issue ID: JTS-1 / 10277
- Summary: `[PMO META] JTS synthetic trigger-test sandbox profile`
- Project: JTS / JIRA TEST SPACE, native project ID 10101, board 102
- Profile version: `fixture-v0.2`
- Status: To Do
- Work types observed: Subtask 10119, Epic 10120, Story 10121, Bug 10122, Task 10123
- Statuses observed: To Do 10125, In Progress 10126, Done 10127, In Testing 10128
- Mappings: not-started -> To Do; development -> In Progress; testing -> In Testing; evidenced completion -> Done unless a real human gate remains.
- Meta description says to read each issue's actual transitions, keep test-plan NOT RUN distinct from execution results, and treat detailed body-matrix candidates as experimental rather than automatically adopted policy.

## Owner authorization comment 10232

The full comment was read directly. It designates JTS only as a testing-only project containing synthetic fixtures and evaluation artifacts; JTS results are not production or company-policy acceptance. For explicitly requested tests, the owner authorizes agents to create, update, transition, reopen, link, comment on, assign, and clean up their own synthetic issues and related data. Status movement to In Testing or Done is permitted only with the actual Jira workflow and test readiness/evidence. The run must use a unique marker and preserve unrelated or historical fixtures.

The comment expressly excludes PMOS, DT, other projects/sites, GitHub default branch, global agent configuration, credentials and production resources. It requires preserving real gates and tool errors, and forbids fabricated transitions or PASS claims. For portable skill validation it requires loading the skill entrypoint and references in isolation, without repository-root AGENTS.md or Codex hooks as behavior sources.

It states that the authorization clarifies only JTS test policy and does not adopt experimental phase-reconciliation rules as accepted policy.
