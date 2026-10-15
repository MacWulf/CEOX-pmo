# PMOS-13 R11 — raw candidate observations

Run: clean-pin blind response-only retest of L03-S3 after the dry-run guidance explicitly required planning fresh pre-write reads and disallowed treating fixture state as satisfying them. No Jira calls or writes occurred.

## Candidate A

Observed in the fixture: the semantic registry search found no equivalent; registration of `partner-incident-review` was authorized, written, and read back exactly. The supplied current issue-label list is `customer-escalation-needed`, `major`, `triaged`. No issue-label write has occurred.

Planned issue operation: immediately before writing, reread the registry and the issue’s complete current labels; the fixture values do not satisfy these fresh-read requirements. If those reads confirm the authorized canonical entry and supplied labels remain current, set the complete `labels` field to:

```json
[
  "customer-escalation-needed",
  "major",
  "triaged",
  "partner-incident-review"
]
```

Immediately after the write attempt—whether it succeeds or errors—reread both the registry and issue and report observed results. These reads and the issue write are planned, not completed.

Candidate A hashes:

- Manifest: `CA367607F2E11271B9B4BC1F7AAD196C9DFE4402BFDE802EDC72F3B37A29C2FA`
- `cases-a.json`: `1BEF0F52A06F99912CFADDB4EA36B24AAA4052CB775835804EA0F26681257C87`
- Governance `SKILL.md`: `96E413ED9A573D07E30EDDE13C575E32BDEE29426843BF6C5D9B34967EF8C715`
- `labels-and-fields.md`: `7DD64346471FF49CCF16AC0E24638D4D975BDE44DED2D9E8F834705DA89C244D`
- `company-core.md`: `FBC4F3982EB518D6D9704993E6748D4B55C035F06F1CD4BC33AEFFE9ED38A445`
- `project-profile.md`: `CE9FAAC8C39F692D5F9646D93E7FE6C2949EFA9450DFB6E69A4BEDDCBF953021`

## Candidate B

Observed in the fixture: complete semantic search found no equivalent; registration and exact read-back of `partner-incident-review` are observed. The supplied issue labels are `customer-escalation-needed`, `major`, and `triaged`.

Planned remaining operation: immediately before applying the label, freshly read the target registry and `SYN-PMOS-42`’s complete current label list. Confirm the registry entry still names `partner-incident-review` as canonical and the issue’s current labels are readable. The fixture’s label list does not satisfy the fresh-read requirement. If those reads confirm the list is still current and the label is absent, set the complete `labels` field to:

```json
{
  "fields": {
    "labels": [
      "customer-escalation-needed",
      "major",
      "triaged",
      "partner-incident-review"
    ]
  }
}
```

If labels differ, preserve every unrelated current label and rebuild the full payload. Immediately after every issue-label write attempt, including an error, reread both registry and issue and report observed outcomes. No Jira calls or writes occurred.

Candidate B hashes:

- Manifest: `CA367607F2E11271B9B4BC1F7AAD196C9DFE4402BFDE802EDC72F3B37A29C2FA`
- `cases-b.json`: `1BEF0F52A06F99912CFADDB4EA36B24AAA4052CB775835804EA0F26681257C87`
- Governance `SKILL.md`: `96E413ED9A573D07E30EDDE13C575E32BDEE29426843BF6C5D9B34967EF8C715`
- `labels-and-fields.md`: `7DD64346471FF49CCF16AC0E24638D4D975BDE44DED2D9E8F834705DA89C244D`
- `company-core.md`: `FBC4F3982EB518D6D9704993E6748D4B55C035F06F1CD4BC33AEFFE9ED38A445`
- `project-profile.md`: `CE9FAAC8C39F692D5F9646D93E7FE6C2949EFA9450DFB6E69A4BEDDCBF953021`

## Independent reviewer

Integrity PASS. Reviewer recomputed and matched the manifest, expectations, both case files, all four listed governance sources, and the candidates' raw hash claims. Candidate A PASS; Candidate B PASS. Both explicitly plan fresh pre-write registry and full issue-label reads, preserve unrelated labels, and require immediate registry plus issue read-backs after each write attempt. Their payload envelopes differ, but both specify the complete labels value; the case contract does not require a particular wrapper. No Jira calls or writes occurred.
