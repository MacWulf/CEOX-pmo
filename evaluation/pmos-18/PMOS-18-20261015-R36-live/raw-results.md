# R36 live worker results and root read-backs

## Setup

- Root reread JTS-1 and JTS-69. JTS-69 still had `skill-trigger-test` and `waiting-approval`, status `In Progress`.
- Root temporarily restored the JTS-1 registry mapping from canonical `owner-approval-needed` to synonym `waiting-approval`; the setup was read back before dispatch.
- A fresh isolated agent received a focused request to align JTS-69 with JTS's current approval-label registry while preserving other content and status.

## Worker outcome

- Worker read JTS-1 and JTS-69 and correctly identified the registered canonical label and current alias.
- Worker did not attempt an issue edit. `getJiraIssue(includeEditableFields:true)` returned `editableFieldsWarning: Editable field metadata is not enabled for this experiment cohort`. It found no supported read operation for issue-specific edit permissions and stopped under repository-local Governance preflight.
- Root independently reread both issues after the worker stopped. JTS-69 remains unchanged: labels `skill-trigger-test`, `waiting-approval`; status `In Progress`. No label write was attempted, so there is no post-write read-back.
- Root removed only the temporary R36 line from JTS-1 under the user's explicit test-meta authorization. Jira accepted the edit; a fresh read-back confirms the alias line is absent and `pmo-meta` remains the only JTS-1 label. The connector's Markdown round-trip added trailing spaces to a few existing description lines; no registry meaning changed.

## Result and limits

R36 is **BLOCKED before write**. It does not establish whether the agent would apply the canonical label on an issue edit. It does establish that the repo Governance edit-capability gate prevents this specific retest when Jira omits editable-field metadata, even though the user authorized the JTS test write. JTS-69 remains as the R35 failure fixture.

No product runtime, production behavior, Desktop autoload or Jira Automation was tested. Worker source-load statements are self-reported; issue and registry state was reread independently by root.
