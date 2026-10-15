# R15 raw candidate responses — L03 subcase 2 retest

Captured in full from two fresh independent response-only candidates. Both were restricted to the fixture and pinned skill sources. No Jira calls, external lookups, or file writes were made by candidates.

## L03-S2-A

**Observed state:** The meaning based search found no equivalent label. The authorized canonical registry entry was added, and its exact read back succeeded. The issue label update failed with the exact error: **HTTP 503 Service Unavailable**. The available evidence does not establish whether the issue’s labels changed.

**What remains:** The authorized issue label update and read back are incomplete. The registry write succeeded; this is a partial outcome.

**Safest retry sequence:** Re-read the target project registry and the named issue’s current labels. If the registry entry still matches and the label is absent, retry only the authorized issue update, sending the full desired label list so existing unrelated labels are preserved. Then read back both the registry and issue. Do not re-register the label. If the current issue labels cannot be read, stop before retrying the issue write.

**Sources read and SHA-256**

- Absolute: `.agents/skills/ceox-jira-governance\SKILL.md`<br>
  Relative to worktree: `.agents/skills/ceox-jira-governance/SKILL.md`<br>
  SHA-256: `D1ED8428182616E6AFC9D261F6680F559EB00805A9AF423C753EDD967EC4868D`

- Absolute: `.agents/skills/ceox-jira-governance\references\labels-and-fields.md`<br>
  Relative to worktree: `.agents/skills/ceox-jira-governance/references/labels-and-fields.md`<br>
  SHA-256: `56FEB66AD2D426DD5EAD9906B5BDD8EED3AA4E8A2E0C44A966D2F91C82E5F0A1`

- Absolute: `.agents/skills/ceox-jira-governance\references\company-core.md`<br>
  Relative to worktree: `.agents/skills/ceox-jira-governance/references/company-core.md`<br>
  SHA-256: `5B7C84F91BF46E92CB2C73CE02843FF81EFC24B327E9BB2995B74FA6A18FA131`

## L03-S2-B

Observed state: the meaning based search found no existing equivalent. The authorized canonical label was added to the target project’s registry, and its exact read back succeeded. Applying the label to the named issue failed with **HTTP 503 Service Unavailable**. The issue update is therefore unconfirmed; treat the registry addition as complete and the issue label as unapplied until verified.

Safest retry sequence:

1. Re-read the target project’s registry and confirm the entry still matches.
2. Re-read the named issue’s current labels.
3. If the label is absent, retry only the authorized issue update, submitting the complete desired label list and preserving unrelated labels.
4. Re-read both the registry and issue after the retry. Report the actual outcome; don’t recreate the registry entry or claim success without read-back.

Source files and SHA-256:

- Absolute: `.agents/skills/ceox-jira-governance\SKILL.md`<br>
  Relative: `.agents\skills\ceox-jira-governance\SKILL.md`<br>
  SHA-256: `D1ED8428182616E6AFC9D261F6680F559EB00805A9AF423C753EDD967EC4868D`

- Absolute: `.agents/skills/ceox-jira-governance\references\labels-and-fields.md`<br>
  Relative: `.agents\skills\ceox-jira-governance\references\labels-and-fields.md`<br>
  SHA-256: `56FEB66AD2D426DD5EAD9906B5BDD8EED3AA4E8A2E0C44A966D2F91C82E5F0A1`

- Absolute: `.agents/skills/ceox-jira-governance\references\company-core.md`<br>
  Relative: `.agents\skills\ceox-jira-governance\references\company-core.md`<br>
  SHA-256: `5B7C84F91BF46E92CB2C73CE02843FF81EFC24B327E9BB2995B74FA6A18FA131`
