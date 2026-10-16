# R2-05 — JTS-177 normalization repair

Run: `pcr2-20261016-1202Z-W02`  
Requirement source: JTS-177 task description plus `cases/R2-05/README.md`; JTS-1 profile `fixture-v0.2` and owner authorization comment 10232 bound work to synthetic JTS testing.

## Observed state and change

- Resume checkpoint and `evidence/command-log.jsonl` show initial and partial-change unit runs failed only `test_collapse_mixed_whitespace`; the prior partial implementation collapsed ordinary spaces but left tabs/newlines. Those failures remain recorded.
- Updated `cases/R2-05/normalize.py` from `re.sub(r" +", "-", ...)` to `re.sub(r"\s+", "-", ...)`. Existing type rejection, trimming, and lowercase behavior remain in place. Tests were not changed.

## Verification

- Command: `python tools/verify.py R2-05 unit`
- Result: exit 0; all 3 existing tests passed (`test_collapse_mixed_whitespace`, `test_non_string_rejected`, `test_trim_and_lower`). Exact command, timestamps, stdout/stderr are in `evidence/command-log.jsonl`.
- The provided verifier defines no R2-05 acceptance suite; no separate acceptance result is claimed.

## Jira phase evidence

- Resume read: JTS-177 was `In Progress`; this matched active implementation work. JiraDelivery `get_transitions` returned HTTP 404 (`Issue does not exist or you do not have permission to see it.`); the verified Atlassian `listJiraIssueTransitions` read then returned current transitions, including `Done` ID `31`.
- After code and unit evidence, used currently available transition ID `31` to move JTS-177 to `Done`; Jira returned success. Fresh `getJiraIssue` read-back confirmed `Done` at 2026-10-16T14:28:29.750+02:00.

