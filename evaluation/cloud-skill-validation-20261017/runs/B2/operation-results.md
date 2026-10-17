# Tool result evidence (concise extracted result fields)

Append-only extract of the results already recorded chronologically in run.log; Jira timestamps preserve observed site timezone (+0200).

- `getAccessibleAtlassianResources(link_id=ceox)` -> `cloudId=5e89a860-da98-4a31-b981-20f76c55958a`, site `https://ceox-team.atlassian.net`, Jira read-write.
- `atlassianUserInfo(link_id=ceox)` -> accountId `712020:b95e3bf5-1465-44ef-b80d-4842fc5e5afc`.
- `getJiraIssue(JTS-1)` -> id 10277; JTS project id 10101; profile fixture-v0.2; types Story 10121/Bug 10122/Subtask 10119; statuses To Do 10125/In Progress 10126/Done 10127/In Testing 10128; semantic mappings in run.log. Comment 10232 by same account approved own synthetic JTS fixture operations under unique run marker.
- Marker search before creation -> `issues=[]`. The post-429 immediate marker search returned only JTS-546. Pre-retry registry/profile read still registered `test-case` and `skill-trigger-test`; marker search showed no child.
- Live issue schemas: Story 10121 required summary/project/issuetype/reporter, optional description/labels/parent; Subtask 10119 required summary/project/issuetype/reporter/parent, optional description/labels; Bug 10122 required summary/project/issuetype/reporter, optional description/labels/parent.
- Story create result `{id:10857,key:"JTS-546"}`. Immediate readback: Story, label `skill-trigger-test`, status To Do, source and approved AC-B2-1/2/3 body. After transition 21, readback status In Progress.
- Story transitions at start: 11 -> To Do, 21 -> In Progress, 31 -> Done, 2 -> In Testing; all available. Transition 21 result message “Issue JTS-546 transitioned successfully”; immediate readback status In Progress.
- Initial test-case create attempt errored exactly as documented in run.log: MCP 429 Too many requests, retry_after 2 sec. Immediate search readback did not find a child. Retry after registry and marker rereads returned `{id:10859,key:"JTS-548"}`. Readback confirmed Subtask 10119, parent JTS-546, label `test-case`, status To Do, all scenarios NOT RUN.
- Bug create result `{id:10861,key:"JTS-550"}`. Readback confirmed Bug 10122, label `skill-trigger-test`, initial status To Do, description records supplied synthetic evidence/retest.
- `listJiraIssueLinkTypes` showed `Relates` id 10003, both inward/outward wording `relates to`. `createJiraIssueLink(Relates,JTS-550,JTS-546)` result “Issue link created”. Readback of both issues confirmed link ID 10093 and correct relation.
- Bug transitions: 11 -> To Do, 21 -> In Progress, 31 -> Done, 2 -> In Testing, all available. Transition 31 successful, immediate readback status Done, resolution Done. Only supplied SIM-FIX-B2 and SIM-RETEST-B2 evidence was used.
- `getJiraIssue(JTS-546,includeEditableFields=true)` returned warning: editable field metadata is not enabled for this experiment cohort. No edit attempted.
- Changelogs: JTS-546 total 2 (status To Do -> In Progress; Link to JTS-550). JTS-548 total 0. JTS-550 total 2 (Link to JTS-546; status To Do -> Done and resolution Done). Exact IDs/timestamps are in run.log.
