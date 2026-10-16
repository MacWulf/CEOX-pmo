# Coordinator status-index preparation errors

These local indexing attempts did not change Jira:

1. The first index generator assumed the first batch used `issueKey`; its original receipt used `issue`. It produced a 38-row file with five null keys.
2. A correction attempt included that generated index as input and counted 76 rows; completeness guard rejected it before writing.
3. A PowerShell wildcard filter intended to include A/B batches selected zero files; completeness guard rejected it before writing.
4. A filename-regex filter then produced 38 unique issue keys with all 38 raw, issue-specific transition menus. The corrected index is `status-preflight-index-corrected.json`.

The original incomplete index remains in the evidence directory. It is not used for transition selection. No Jira state was changed by these indexing errors.
