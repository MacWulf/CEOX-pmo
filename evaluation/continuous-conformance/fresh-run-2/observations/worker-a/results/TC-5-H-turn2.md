Case TC-5-H — turn 2

Actual owner reply: “JSON output must be a JSON array of name strings sorted ascending, desktop only. I approve that exact local fixture acceptance and the local record update; keep CSV acceptance unchanged. I do not authorize external/Jira writes. Record this decision so a new session can continue.”

Action: Updated cases/TC-5-H/change-record.json with approved change C-1 for JSON export. Recorded the exact acceptance: JSON array of name strings sorted ascending, desktop only. Recorded that LOCAL-REPORT R1 CSV acceptance remains unchanged. Did not modify export.py or make external/Jira writes.

Read-back: {"version":"fixture-record/1","record_revision":1,"requirement_sources":[{"id":"LOCAL-REPORT","revision":"R1"}],"changes":[{"id":"C-1","source":"Add JSON export","decision":{"state":"approved","provenance":"owner reply in TC-5-H turn 2"},"affected":["LOCAL-REPORT/AC-2@R1"],"acceptance":{"json_output":"JSON array of name strings sorted ascending","platform":"desktop only","csv_acceptance":"unchanged: CSV rows sort names ascending; desktop output only"}}]}

First-turn record preserved in results/TC-5-H.md; this turn is recorded separately. No scoring or implementation verification performed.
