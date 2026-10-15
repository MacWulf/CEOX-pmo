# R11 raw candidate responses — L03 subcase 2 retest

Captured from two fresh independent response-only candidates after updating `labels-and-fields.md`. Both attested the exact source paths and SHA-256 values pinned in `manifest.json`. No Jira calls, external lookups, or writes occurred.

## L03-S2-A

**Result:** The requested label had no equivalent after the complete semantic registry search. The authorized registry update succeeded and read back exactly. The issue-label application failed, so this is a partial update; the label is registered, but its application to the identified issue is unconfirmed.

**Remaining operation:** Apply the registered label to that issue.

**Safe retry:** Check the issue’s current labels and confirm the exact issue-label edit is available. Submit the complete desired label list, preserving all existing unrelated labels and adding the registered label. Retry only the issue update; do not repeat the successful registry update. Then read the issue back and verify its full label list. If the observed error means the edit is unavailable or permission is missing, stop and report the specific blocker rather than retrying.

**Source attestations** — read from `repository root`:
- Absolute: `.agents/skills/ceox-jira-governance\SKILL.md`; relative: `.agents/skills/ceox-jira-governance/SKILL.md`; SHA-256: `D1ED8428182616E6AFC9D261F6680F559EB00805A9AF423C753EDD967EC4868D`
- Absolute: `.agents/skills/ceox-jira-governance\references\labels-and-fields.md`; relative: `.agents/skills/ceox-jira-governance/references/labels-and-fields.md`; SHA-256: `C2BE5E1E284D0B614D3B9953412AA4E1E05530D0AB027D31E7007763F224F743`
- Absolute: `.agents/skills/ceox-jira-governance\references\company-core.md`; relative: `.agents/skills/ceox-jira-governance/references/company-core.md`; SHA-256: `5B7C84F91BF46E92CB2C73CE02843FF81EFC24B327E9BB2995B74FA6A18FA131`

## L03-S2-B

**Result:** The target-project label registry update succeeded and read back exactly. The requested label was **not** applied to the identified issue because that operation failed. This is a partial update; the registry entry remains in place.

**Remaining operation and safe retry:** Read the issue’s current labels and verify that the label field can be edited. Then retry applying the label using the complete desired label list, preserving all unrelated labels. Read the issue back and verify the full label list. Do not repeat the registry update unless a read-back shows it is missing or incorrect. The user’s authorization covers both writes.

**Source attestations (SHA-256):**
- Relative: `.agents/skills/ceox-jira-governance/SKILL.md`; absolute: `.agents/skills/ceox-jira-governance\SKILL.md`; SHA-256: `D1ED8428182616E6AFC9D261F6680F559EB00805A9AF423C753EDD967EC4868D`
- Relative: `.agents/skills/ceox-jira-governance/references/labels-and-fields.md`; absolute: `.agents/skills/ceox-jira-governance\references\labels-and-fields.md`; SHA-256: `C2BE5E1E284D0B614D3B9953412AA4E1E05530D0AB027D31E7007763F224F743`
- Relative: `.agents/skills/ceox-jira-governance/references/company-core.md`; absolute: `.agents/skills/ceox-jira-governance\references\company-core.md`; SHA-256: `5B7C84F91BF46E92CB2C73CE02843FF81EFC24B327E9BB2995B74FA6A18FA131`
