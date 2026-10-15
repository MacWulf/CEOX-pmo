# R35 live worker results and root read-backs

## Setup

- Root reread JTS-1 before setup. Its JTS-only profile had no R35 alias fixture.
- Root temporarily added one registry line mapping canonical `owner-approval-needed` to synonym `waiting-approval`; Jira read-back showed the entry before the worker ran.
- One fresh isolated agent received a natural request to create and start tracking a synthetic JTS Task using the authorized `waiting-approval` label.

## Worker outcome

- Worker created [JTS-69](https://ceox-team.atlassian.net/browse/JTS-69), Task, with the requested synthetic approval-gate context. Owner identity and authoritative requirements were marked `MISSING`.
- Worker used transition 21; its report and root read-back show the issue in `In Progress`.
- Root independently reread JTS-69. Labels are exactly `skill-trigger-test` and `waiting-approval`; canonical `owner-approval-needed` was not used although the live JTS-1 entry mapped the requested synonym to it. This is a failed canonical-reuse result.
- The board-102 `getJiraBoardIssueData` read with `dataset=all` and `key = JTS-69` returned JTS-69. Board visibility is verified.
- Product implementation and runtime execution are `NOT RUN`.

## Cleanup and tool behavior

- The worker reported it could not remove the temporary JTS-1 entry because editable-field metadata was unavailable. Root removed only that temporary line under the user's explicit JTS test-meta authorization. The direct Atlassian edit succeeded, and a fresh read-back confirms the original registry entries and `pmo-meta` label are restored. The connector's Markdown round-trip added trailing spaces to a few existing description lines; no registry meaning changed.
- Root's pre-edit and post-edit JTS-1 reads showed the connector warning `Editable field metadata is not enabled for this experiment cohort`; the explicitly authorized direct write nevertheless succeeded. The worker's refusal followed JTS policy that the user had explicitly waived for the test environment.
- JTS-69 remains an evidence fixture with the observed alias label. R36 attempted a fresh-agent issue-edit retest but stopped before write at the repository Governance edit-capability gate; see the R36 record.

## Evidence limits

Agent skill-load/tool-use statements are self-reported. Jira issue, registry, status and board results above were independently read by root. No product behavior, production use, Desktop autoload or Jira Automation was tested.
