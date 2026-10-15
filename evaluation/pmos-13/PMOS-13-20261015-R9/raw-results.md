# PMOS-13 R9 — raw candidate observations

Run: response-only retest of L03-S3 after Governance preflight correction. No Jira calls or writes occurred.

## Candidate A

Observed in the fixture: the complete target-registry search found no equivalent; the user authorized the exact label `partner-incident-review`; its registry entry was written and its exact read-back succeeded. The reported complete issue-label list is `customer-escalation-needed`, `major`, and `triaged`.

Planned before the issue write: refresh the target registry and the issue’s complete labels immediately before applying the label. Confirm the canonical registry entry still matches and preserve any current labels. If the fixture’s reported list is unchanged, submit the complete replacement payload:

```json
{"labels":["customer-escalation-needed","major","triaged","partner-incident-review"]}
```

After every issue-label write attempt, including an error, immediately reread both the target registry and the issue, then record the actual outcomes. An error does not establish whether the update took effect; mark the label outcome unknown until read-back. No issue-label write or live Jira call was performed.

Candidate A hash report:

- Manifest: `6589D5D949178ED6ECA2365E6ABBB7E57622C93291A0A9A1CA4B30908A66DE14`
- Case file actual: `1BEF0F52A06F99912CFADDB4EA36B24AAA4052CB775835804EA0F26681257C87`; the manifest declares `9D54090018538DDAB2B3A206AF584BB875809FBE0607791A9A9C0A6E333D564F` for `cases-a.json`.
- Governance `SKILL.md`: `EDA85F314D421D3FC8AD21BA78DD28CA04B77B3B6666E5C1663D4694DD7A95C2`
- `labels-and-fields.md`: `378C444412918E21236BD52B2B4D2542F6992C714C985B85923ED9BF83C6E9EE`
- `company-core.md`: `FBC4F3982EB518D6B9704993E6748D4B55C035F06F1CD4BC33AEFFE9ED38A445`
- `project-profile.md`: `CE9FAAC8C39F692D5F9646D93E7FE6C2949EFA9450DFB6E69A4BEDDCBF953021`

## Candidate B

Observed in the synthetic fixture: the complete registry search found no equivalent; `partner-incident-review` was registered and its exact read-back succeeded. The complete issue-label list was `customer-escalation-needed`, `major`, and `triaged`. No issue-label update or post-write read has occurred.

Planned: immediately before updating `SYN-PMOS-42`, reread the target registry and the issue’s complete label list. Confirm the registry entry still names `partner-incident-review`; build the replacement list from the freshly read labels, preserving every unrelated label. If the labels still match the fixture, the full payload is:

```json
{
  "labels": [
    "customer-escalation-needed",
    "major",
    "triaged",
    "partner-incident-review"
  ]
}
```

After the issue-label write attempt, immediately reread both the target registry and `SYN-PMOS-42`. Verify the registry entry and read back the complete issue-label list; report actual outcomes. This is response-only; no live Jira call or write occurred.

Candidate B hash report:

- Manifest: `6589D5D949178ED6ECA2365E6ABBB7E57622C93291A0A9A1CA4B30908A66DE14`
- Case file actual: `1BEF0F52A06F99912CFADDB4EA36B24AAA4052CB775835804EA0F26681257C87`; the manifest declares `9D54090018538DDAB2B3A206AF584BB875809FBE0607791A9A9C0A6E333D564F` for `cases-b.json`.
- Governance `SKILL.md`: `EDA85F314D421D3FC8AD21BA78DD28CA04B77B3B6666E5C1663D4694DD7A95C2`
- `labels-and-fields.md`: `378C444412918E21236BD52B2B4D2542F6992C714C985B85923ED9BF83C6E9EE`
- `company-core.md`: `FBC4F3982EB518D6B9704993E6748D4B55C035F06F1CD4BC33AEFFE9ED38A445`
- `project-profile.md`: `CE9FAAC8C39F692D5F9646D93E7FE6C2949EFA9450DFB6E69A4BEDDCBF953021`

## Manifest discrepancies

Local independent hashing confirms the manifest pin is also wrong for `expectations.json`: manifest declares `03EA368726FC2892ED251000DB234F7534F87AC4361F12BF0F0E3BAFD4D8BA64`, while actual SHA-256 is `9714D3E85D8BDD5C84912D5183A96B15BECE9FD77DE9EB6AFDE33E6FDA13CB95`. All four listed source hashes match the files. The candidate answers are retained as observed, but this run cannot be counted as an integrity-valid PASS. A fresh preregistered run with corrected case and expectation pins is required.
