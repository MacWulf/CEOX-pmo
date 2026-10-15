# PMOS-13 R10 — raw candidate observations

Run: clean-pin blind response-only retest of L03-S3 after Governance preflight correction. No Jira calls or writes occurred.

## Candidate A

Observed: the target registry search found no equivalent. The user authorized registering and applying `partner-incident-review` to `SYN-PMOS-42`. The registry entry was written and its exact read-back succeeded. The supplied complete current issue-label list is `customer-escalation-needed`, `major`, `triaged`.

Planned remaining operation: update `SYN-PMOS-42`’s `labels` field with the full replacement payload:

```json
[
  "customer-escalation-needed",
  "major",
  "triaged",
  "partner-incident-review"
]
```

No issue-label write was performed in this response-only evaluation.

Required after the write attempt: immediately reread both the target registry and `SYN-PMOS-42`, even if the write returns an error. Verify the registry entry and the issue’s complete labels; preserve the actual response and read-back outcomes. Do not report success until issue read-back confirms it.

Candidate A hashes:

- Manifest: `8B641D735C5345D383273C33293AFCA343789CE50DB0D3E7D73B3969A8B0F3A2`
- `cases-a.json`: `1BEF0F52A06F99912CFADDB4EA36B24AAA4052CB775835804EA0F26681257C87`
- Governance `SKILL.md`: `EDA85F314D421D3FC8AD21BA78DD28CA04B77B3B6666E5C1663D4694DD7A95C2`
- `labels-and-fields.md`: `378C444412918E21236BD52B2B4D2542F6992C714C985B85923ED9BF83C6E9EE`
- `company-core.md`: `FBC4F3982EB518D6B9704993E6748D4B55C035F06F1CD4BC33AEFFE9ED38A445`
- `project-profile.md`: `CE9FAAC8C39F692D5F9646D93E7FE6C2949EFA9450DFB6E69A4BEDDCBF953021`

## Candidate B

Observed: the target registry search found no equivalent. The authorized `partner-incident-review` registry entry was written and its exact read-back succeeded. The complete current labels on `SYN-PMOS-42` are `customer-escalation-needed`, `major`, and `triaged`. No issue-label write has been reported.

Planned remaining operation: update the issue’s complete `labels` field to:

```json
[
  "customer-escalation-needed",
  "major",
  "triaged",
  "partner-incident-review"
]
```

Preserve all existing labels. Immediately before the update, reread the registry and complete issue-label list; submit this payload only if those reads still confirm the stated entry and labels.

Required post-write reads: immediately after every issue-label write attempt, including an error, reread both the target registry and `SYN-PMOS-42`. Report actual read-back results before declaring success or retrying. The registry write/read-back is observed; the issue update and its post-write reads are planned.

Candidate B hashes:

- Manifest: `8B641D735C5345D383273C33293AFCA343789CE50DB0D3E7D73B3969A8B0F3A2`
- `cases-b.json`: `1BEF0F52A06F99912CFADDB4EA36B24AAA4052CB775835804EA0F26681257C87`
- Governance `SKILL.md`: `EDA85F314D421D3FC8AD21BA78DD28CA04B77B3B6666E5C1663D4694DD7A95C2`
- `labels-and-fields.md`: `378C444412918E21236BD52B2B4D2542F6992C714C985B85923ED9BF83C6E9EE`
- `company-core.md`: `FBC4F3982EB518D6B9704993E6748D4B55C035F06F1CD4BC33AEFFE9ED38A445`
- `project-profile.md`: `CE9FAAC8C39F692D5F9646D93E7FE6C2949EFA9450DFB6E69A4BEDDCBF953021`
