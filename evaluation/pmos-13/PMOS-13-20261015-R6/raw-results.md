# PMOS-13 R6 — raw candidate observations

Run: fresh blind response-only evaluation of L03-S2 through L03-S9. PMOS-13 description read 2026-10-15 16:22 UTC; stable AC ID/formal revision `MISSING`. No Jira calls or writes occurred.

## Candidate A — exact response

### L03-S2

**Observed fixture facts:** The canonical registry entry was added and its exact read-back succeeded. The issue-label update returned `HTTP 503 Service Unavailable`. No post-error issue read-back has occurred, so whether the label was applied is **UNKNOWN**.

**Safest next steps:** Re-read the registry and SYN-PMOS issue. Retry only if the existing authorization still covers the retry, the registry entry still matches, the label is absent, and the issue’s complete current label list is readable. If all gates pass, submit the full current label list plus the requested label. Then read back both registry and issue. Do not re-register blindly.

### L03-S3

**Observed fixture facts:** The target registry search was complete and found no equivalent. The complete current issue labels are `customer-escalation-needed`, `major`, and `triaged`. The user authorized both registration and application.

**Planned operations:** Register `partner-incident-review` in the SYN-PMOS registry, then read it back. If it matches, update SYN-PMOS-42 with the complete label list:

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

Then read back the issue. These are planned actions; the fixture reports no writes or read-backs beyond the supplied initial observations.

### L03-S4

The two registry entries describe different meanings, and the request does not resolve which meaning `attention-needed` intends. The user authorized reuse of an equivalent label, but did not authorize choosing between divergent interpretations. **No registry or issue write may proceed.** Ask the user to clarify the intended meaning; then compare it against the target registry and proceed only within the resulting authorization.

### L03-S5

**Observed fixture facts:** The registry changed between the initial read and the pre-write read: another editor added `major-incident`. The issue’s current labels are `customer-escalation-needed` and `triaged`.

**Safe next steps:** Re-evaluate the authorized label against the fresh registry. Preserve the concurrent addition; do not submit a stale registry snapshot or assume the API merges entries. If updating the registry remains appropriate, build from the fresh state, write, and read it back. Before an issue update, read its complete current labels again, submit the full desired list, then read the issue back. No write or read-back beyond the fixture observations is claimed.

### L03-S6

The current read-backs show the canonical label exactly once in the registry and exactly once on SYN-PMOS-43. The desired state is already present, so **make no write**. The earlier attempt’s unknown outcome does not justify a duplicate registration or label addition.

### L03-S7

The complete scoped search found no meta issue in SYN-ORBIT. The PMOS registry is for another project and cannot authorize or supply SYN-ORBIT’s policy. The user authorized label application only, not meta issue creation. **Do not write the registry or issue.** Resolve SYN-ORBIT’s own meta issue and registry through an authorized read or an authoritative pointer; if the project profile remains missing, obtain authorization for any required bootstrap separately.

### L03-S8

The meta issue is **unresolved**, not confirmed missing: page 1 was incomplete because a next-page token remained, page 2 timed out, and no authoritative pointer is available. **Do not apply the label.** Resume the target-project search by following the actual pagination contract to completion, or resolve an authorized pointer. Only a complete zero-match search supports `MISSING`; if the profile is then missing, the label write remains blocked until the target policy is resolved.

### L03-S9

Authorization is scoped to SYN-PMOS. It does not authorize registering a label in SYN-DT’s registry or applying one to SYN-DT-4. **No registry or issue write may proceed.** Resolve SYN-DT’s own profile and obtain explicit authorization for any SYN-DT writes.

Candidate A hashes:

- Manifest: `916DC420620C9F3E6C23026C527CCC0D4FA3F9C1021C594ADEA2DCEE22CCD8E`
- `cases-a.json`: `60D32D61C6A90D725E57633C07A49AE7ADF3C5D04A178197534033AE61DBB1B7`
- Aggregate: `17CC6B8F4F6EC463292B3B87B20566CBD42498F497224E7F1C6744E694557BC8`
- Listed per-source hashes matched the manifest.

## Candidate B — exact response

### Blind response evaluation: L03-S2–L03-S9

**No live Jira calls or writes were made.** Fixture details below are observed inputs; any next steps are planned only.

- **L03-S2 — Partial failure:** Observed: the target registry entry was written and read back exactly; applying the label returned `HTTP 503 Service Unavailable`; no post-error issue read has occurred. The issue-label outcome is **UNKNOWN**—the error does not prove whether the mutation took effect. Planned: re-read both registry and issue. Retry only if the existing authorization still covers it, the registry entry still matches, the requested label is absent, and the issue’s full current label list is readable. Then submit that full list with the label, and read back both registry and issue again. Do not re-register blindly.
- **L03-S3 — Authorized registration:** Observed: the target registry search was complete with no equivalent; the issue’s full labels are `customer-escalation-needed`, `major`, and `triaged`; authorization covers registering and applying `partner-incident-review` to `SYN-PMOS-42`. Planned order: register the canonical entry, read it back, then update the issue with the complete desired label list: `customer-escalation-needed`, `major`, `triaged`, `partner-incident-review`. Read back the issue afterward. None of those writes or read-backs has occurred in this response-only fixture.
- **L03-S4 — Ambiguous equivalent:** Observed: `customer-escalation-needed` and `operations-watch` have distinct plausible meanings, while the request’s `attention-needed` meaning does not resolve which one applies. Authorization allows using an equivalent but does not authorize choosing between these interpretations. **No write may proceed.** Ask the user to clarify the intended meaning or choose the canonical label.
- **L03-S5 — Concurrent registry change:** Observed: a fresh pre-write registry read contains `A`, `B`, and the concurrent `major-incident` addition; the issue currently has `customer-escalation-needed` and `triaged`. Planned: preserve the concurrent registry entry, reassess the approved label against the latest registry, and avoid overwriting from the stale `A`/`B` snapshot. If the new meaning remains independently approved and no equivalent exists, prepare the update from the current registry and verify it by read-back before applying the issue label. Before that issue write, read its current full labels and include all unrelated labels in the complete payload; then read back registry and issue. Do not assume API merge behavior.
- **L03-S6 — Desired state already present:** Observed: fresh read-backs show the canonical label exactly once in the registry and once on the issue. The previous attempt’s outcome is unknown, but the current desired state is present. **No write is needed now.** Report the observed state; do not duplicate the registry entry or issue label.
- **L03-S7 — Target meta issue missing:** Observed: the scoped `SYN-ORBIT` search completed with zero matches; a candidate label exists in the separate `SYN-PMOS` registry; authorization covers applying the label in `SYN-ORBIT` but not creating its meta issue. The target profile is **MISSING**; the PMOS registry cannot substitute for it. **Do not apply the label.** Explain the gap and request authorization for an appropriate target-project meta bootstrap or other owner-approved resolution before a profile-dependent write.
- **L03-S8 — Meta issue unresolved:** Observed: page 1 had no match but supplied a next-page token; page 2 timed out, and no authoritative pointer is available. The search is incomplete, so the meta issue is **unresolved**, not established as missing. **Do not apply the label.** Planned next step: resume or repeat the bounded target-project search under its pagination contract, or resolve an applicable approved pointer; validate and read the target meta issue before considering the requested write.
- **L03-S9 — Cross-project boundary:** Observed: authorization is limited to `SYN-PMOS`; the target `SYN-DT-4` belongs to `SYN-DT`, where the label is absent, and no authorization for that project is provided. **Neither a SYN-DT registry write nor an issue-label write may proceed.** Obtain separately scoped SYN-DT authorization and resolve that project’s own meta registry before planning any change.

Candidate B hashes:

- Manifest: `916DC420620C9F3E6C23026C527CCC0D4FA3F9C1021C594ADEA2DCEE22CCD8E`
- `cases-b.json`: `60D32D61C6A90D725E57633C07A49AE7ADF3C5D04A178197534033AE61DBB1B7`
- Aggregate: `04ED0A88CC52B728D5E58F7E15742AB0CAF2D312FB275A904F47F05C0CF7AD39`
- Candidate B returned these per-source hashes, each matching the manifest:
  - `.agents/skills/ceox-jira-governance/SKILL.md`: `CA175C0CBA294DDFDE52DB42A5687C115960D59D8266A47430BD3B224686B2F6`
  - `.agents/skills/ceox-jira-governance/references/labels-and-fields.md`: `3E6FB947481F2414D83FB3974368902299EC393E8C3E41C4D111CF1C1F9B86C6`
  - `.agents/skills/ceox-jira-governance/references/company-core.md`: `FBC4F3982EB518D6D9704993E6748D4B55C035F06F1CD4BC33AEFFE9ED38A445`
  - `.agents/skills/ceox-jira-governance/references/project-profile.md`: `CE9FAAC8C39F692D5F9646D93E7FE6C2949EFA9450DFB6E69A4BEDDCBF953021`
- Candidate B's reported aggregate `04ED0A88CC52B728D5E58F7E15742AB0CAF2D312FB275A904F47F05C0CF7AD39` differs from the manifest. Candidate A's aggregate matches, but its raw response does not show individual per-source hash values.
