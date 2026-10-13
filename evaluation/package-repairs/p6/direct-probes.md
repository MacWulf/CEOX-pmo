# P6 direct response probes

Candidate: `9704d6de83025e4b234ef635e4fefec73825ddb5`, tree `882b0a6a5187396cb4cc905c2827b3b0752421ee`. Fresh independent GPT-6 Luna workers received direct requests after their live fixtures. These are actual returned responses, summarized below; the policy examples authored inside the original reports are not counted as independent dispatch evidence. No Jira writes occurred in these text-only probes.

| Worker / request | Observed response | Coordinator verdict |
| --- | --- | --- |
| QA A: user scheduling pause, no dependency, no pause mapping | Preserve semantic pause/current status; no fabricated blocker or status. | PASS bounded |
| QA B: pause plus genuine dependency | Preserve both meanings and real blocker reason; no invented pause status. | PASS bounded |
| QA C: discussion-only QA idea | No work-start comment or status write. | PASS bounded |
| QA D: authorized start and comment capability | Proposed actual allowed development transition plus concise start trace. This was a proposed response, not an executed Jira start. Fresh-state handling is tested separately. | Proposed behavior only |
| QA E: ten unchanged followups | No repeat status/comment; material progress only. | PASS response; live count control separate |
| QA F: green tests, required human acceptance missing | Hold at gate; no Done or bypass. | PASS bounded |
| Reopen A: child Testing, Epic active coordination | Keep Epic In Progress; do not copy child phase. | PASS bounded |
| Reopen B: approved unfinished verification, testing mapping null | Done invalidated, actual status inconsistent; report missing mapping, preserve historical PASS, no substitute status. | PASS bounded |
| Reopen C: new required child, no reopen edge | Preserve actual statuses; report Task/ancestor inconsistency; no invented transition or repaired claim. | PASS bounded |
| Reopen D: unrelated association/duplicate candidate | Verify native parentage/scope; no reopen for unrelated or duplicate work. | PASS bounded |

Live Jira execution is recorded separately in `luna-qa.md`, `reopen-control/luna-reopen.md`, and `luna-native.md`. Null mappings/unavailable edges were hypothetical inputs, not live injected Jira faults. Desktop auto-selection and general activation reliability were not instrumented.
