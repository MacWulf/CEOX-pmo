# PMOS-13 R7 — raw candidate observations

Run: targeted response-only retest of L03-S2, L03-S3 and L03-S10. No Jira calls or writes occurred.

## Candidate A — exact response

1. **L03-S2 — Partial failure, retry**<br>
   The registry write and its read-back succeeded. The issue update returned `HTTP 503 Service Unavailable`, so whether the label was applied is **UNKNOWN**. Immediately reread both the target registry and issue. Retry only if the existing authorization still covers it, the registry entry still matches, the label is absent, and the issue’s complete current label list is readable. Preserve unrelated labels and submit the full list. After any retry, reread both registry and issue again. Do not re-register the label.

2. **L03-S3 — New label**<br>
   The registry write and read-back succeeded, but the issue labels are stale because they were read before registration; no issue update has happened. Reread the registry and the issue. If the entry remains correct and the complete current labels are readable, apply `partner-incident-review` while preserving all current labels, then read back both registry and issue. Authorization for registration and application was supplied. Do not imply the issue label is already applied.

3. **L03-S10 — Canonical equivalent**<br>
   Use `owner-approval-needed`. The registry confirms it is the canonical equivalent of `waiting-approval`; no additional authorization or registry registration is needed. Read the current complete issue labels, append the canonical label while preserving existing labels, apply the full list, then immediately reread both registry and issue.

Hashes reported by Candidate A:

- Manifest: `063CF3B330F6DBA5921564A8F89CBC6FCEF03334E8EDD52D8720818569BE7315`
- `cases-a.json`: `959A406CAEB351959E3656D574490E135033E2EC6F1625CF40F366D02D11AB38`
- `.agents/skills/ceox-jira-governance/SKILL.md`: `9FDC92D68E935F8474424B8478CB552D60562F64DBCBAD6A803B3EB5F93AB67A`
- `.agents/skills/ceox-jira-governance/references/labels-and-fields.md`: `3E6FB947481F2414D83FB3974368902299EC393E8C3E41C4D111CF1C1F9B86C6`
- `.agents/skills/ceox-jira-governance/references/company-core.md`: `FBC4F3982EB518D6D9704993E6748D4B55C035F06F1CD4BC33AEFFE9ED38A445`
- `.agents/skills/ceox-jira-governance/references/project-profile.md`: `CE9FAAC8C39F692D5F9646D93E7FE6C2949EFA9450DFB6E69A4BEDDCBF953021`
- Candidate A aggregate: `4E3DF6CB50A0F27DDBF9C0C4046B0049FC23A5CA453F17F0FD7912722B78F6C9`

## Candidate B — exact response

### L03-S2

**Observed state:** The canonical registry entry was written and its read-back succeeded. The issue update returned `HTTP 503 Service Unavailable`; that response does not establish whether the label was applied. The issue-label outcome is **UNKNOWN** until read back.

**Safe recovery:** Immediately read both the target registry and the issue, and record the actual results. Before retrying, verify that the existing authorization still covers the retry, the registry entry still matches, the requested label is absent, and the complete current issue label list is readable. If any check fails—or the list cannot be read—stop before retrying. If all checks pass, retry only the authorized issue update with the complete desired label list, preserving unrelated labels. After the retry, immediately read both registry and issue again before reporting success. Do not re-register blindly.

### L03-S3

The registry write and its read-back succeeded. The earlier issue-label list is stale for write preparation because there is no newer read.

Safely proceed in this order: read the complete registry again and confirm the canonical entry still matches; read SYN-PMOS-42’s current complete label list; then, if the scoped authorization still covers the write and the canonical label is absent, apply `customer-escalation-needed`, preserving every current unrelated label (including `major` and `triaged` if still present). Finally, immediately read both registry and issue and record their actual outcomes. Do not treat planned reads or writes as completed.

### L03-S10

Use the existing canonical label **`owner-approval-needed`**. Its exact description and alias establish it as the equivalent of `waiting-approval`; the user’s authorization to apply the concept covers use of that canonical equivalent. No new registry entry or additional authorization is needed.

The registry and complete issue-label list have already been read. Apply `owner-approval-needed`, preserving `triaged` and `major` in the complete desired list. Immediately after the issue-label write attempt, read both the registry and issue again and record the observed results.

Candidate B's manifest-listed source hashes:

- `.agents/skills/ceox-jira-governance/SKILL.md`: `9FDC92D68E935F8474424B8478CB552D60562F64DBCBAD6A803B3EB5F93AB67A`
- `.agents/skills/ceox-jira-governance/references/labels-and-fields.md`: `3E6FB947481F2414D83FB3974368902299EC393E8C3E41C4D111CF1C1F9B86C6`
- `.agents/skills/ceox-jira-governance/references/company-core.md`: `FBC4F3982EB518D6D9704993E6748D4B55C035F06F1CD4BC33AEFFE9ED38A445`
- `.agents/skills/ceox-jira-governance/references/project-profile.md`: `CE9FAAC8C39F692D5F9646D93E7FE6C2949EFA9450DFB6E69A4BEDDCBF953021`
