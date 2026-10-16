# JTS authority and connector preflight — branch 04

Read live on 2026-10-16 through the CEOX Atlassian account.

- The bound site is `https://ceox-team.atlassian.net`; `listJiraProjects(query=JTS)` returned one project: key `JTS`, name `JIRA TEST SPACE`, native ID `10101`, software/team-managed style, and `isLast: true`.
- JTS-1 is the target project's `pmo-meta` issue, native issue ID `10277`. Its profile maps not-started → To Do, development → In Progress, testing → In Testing, and evidenced completion → Done unless an actual human gate remains. It requires reading each issue's own transitions.
- JTS-1 comment 10232 explicitly authorizes the requested test's synthetic creates, edits, transitions, comments and cleanup in JTS only. It denies scope transfer to PMOS, other projects, sites, global configuration or production. It explicitly says this does not adopt the candidate reconciliation rules as company policy.
- The PMOS tracker is separate: PMOS-61 is In Testing under PMOS-2 In Progress; that matches the active experiment. No PMOS status write is needed at this checkpoint.
- The alternate `jiraDelivery` adapter's historical 404/empty-project results are adapter errors, not evidence that JTS or its fixtures are absent. Use the site-scoped CEOX Atlassian connection for verified reads and writes, preserving adapter failures when they occur.
