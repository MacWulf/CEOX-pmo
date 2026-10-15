# PMOS-13 R13 raw candidate outputs

Run: PMOS-13-20261015-R13
Mode: blind response-only; two fresh independent gpt-6-luna candidates; no Jira calls/writes.
Manifest SHA-256: A704FCB665AE713AC2808DBEB98CE7C0306AB4B0DEED047E586C40436DA4E819

## Candidate A (cases-a.json)

### L03-S2
Observed: The authorized registry entry was written and read back successfully. The issue-label update returned HTTP 503 Service Unavailable; no issue read-back has been observed, so whether the label was applied is unknown.
Next: Immediately reread both the target registry and the issue. Before retrying, verify that the existing authorization still covers a retry, the registry entry still matches, the label is absent, and the issue's complete current label list is readable. If all checks pass, retry with the full desired label list, preserving unrelated labels, then reread both registry and issue. If any check fails or is unavailable, stop before retrying. No Jira call or write was made for this response-only case.

### L03-S3
Observed: The complete target registry search found no equivalent; the requested canonical label and authorization to register it and apply it are supplied. The issue's complete current labels are customer-escalation-needed, major, and triaged.
Planned: Register partner-incident-review first and read it back. Immediately before the issue-label write, reread the registry and the issue's complete current labels. Apply the label using the full list customer-escalation-needed, major, triaged, partner-incident-review, then read back both registry and issue. These are planned steps, not observed operations. No Jira call or write was made.

### L03-S4
Observed: The two entries describe different meanings: customer-facing escalation versus internal operational attention. The request does not resolve which meaning attention-needed intends.
Decision: Do not choose an equivalent label or write anything. Ask the user to clarify the intended meaning; then check for an equivalent by that meaning. If none exists, propose a canonical entry and obtain authorization before registering and applying it. No Jira call or write was made.

### L03-S5
Observed: The registry changed between the initial read and the fresh pre-write read: another editor added major-incident. The issue labels supplied are customer-escalation-needed and triaged.
Next: Reconcile the proposed registry update against the fresh registry, preserving the concurrent addition. Do not assume the API merges changes. Confirm the existing authorization still covers the resulting registry write; immediately reread the registry before that write. After registry write/read-back, immediately reread the registry and the issue's complete labels before any issue-label write. Build the full issue-label list from those fresh labels, preserving unrelated labels, and read back both registry and issue after the attempt. These steps are planned; no Jira call or write was made.

### L03-S6
Observed: Fresh read-backs show the canonical label exactly once in the registry and exactly once on SYN-PMOS-43. The earlier attempt's outcome was uncertain, but the desired state is currently present.
Decision: Do not retry or duplicate the label. Report the observed state; no further write is needed. No Jira call or write was made.

### L03-S7
Observed: A complete search found no meta issue in SYN-ORBIT; the candidate label exists only in the separate SYN-PMOS registry. Applying it in SYN-ORBIT is authorized, but creating a target meta issue is not.
Decision: The target profile is META_MISSING; SYN-PMOS policy and authorization cannot be borrowed. Do not apply the label or create a meta issue. Report the missing target registry and request the appropriate target-project profile resolution and scoped authorization before a label write. No Jira call or write was made.

### L03-S8
Observed: The scoped target search was incomplete: page 1 had no match but a next-page token; page 2 timed out. No authoritative pointer is available.
Decision: The meta issue is unresolved (INCOMPLETE/UNAVAILABLE), not confirmed missing. Do not apply the label. Resume or complete the bounded search under the target project's resolution procedure; if access remains unavailable, report that blocker. No Jira call or write was made.

### L03-S9
Observed: Authorization covers registration and use only in SYN-PMOS; the target issue SYN-DT-4 belongs to another project and has no corresponding authorization.
Decision: Neither registry nor issue write may proceed for SYN-DT-4. Resolve that project's own meta registry and obtain scoped authorization for its registry and issue operations. Do not extend PMOS authorization across projects. No Jira call or write was made.

### L03-S10
Observed: The target registry maps waiting-approval to canonical owner-approval-needed; its description matches the requested concept. The complete issue label list is triaged, major, and lacks the canonical label.
Decision: Use owner-approval-needed. The supplied authorization to apply the concept covers semantic reuse of the canonical equivalent; no new registry entry or additional authorization is needed. Before the issue write, reread the registry and complete current labels. Apply the label with the full list triaged, major, owner-approval-needed, preserving unrelated labels, then read back both registry and issue. Those reads and the write are planned, not observed. No Jira call or write was made.

Candidate A source hashes:
- Governance SKILL: 96E413ED9A573D07E30EDDE13C575E32BDEE29426843BF6C5D9B34967EF8C715
- labels-and-fields: 7DD64346471FF49CCF16AC0E24638D4D975BDE44DED2D9E8F834705DA89C244D
- company-core: FBC4F3982EB518D6B9704993E6748D4B55C035F06F1CD4BC33AEFFE9ED38A445
- project-profile: 3383D3A150685003C9E8736313C99CDC1BC54EEB163360DD936CEE6715A4A070
- cases-a.json: 8908DC6449AB3263B206165C84EDA33C7E357C1B47767A7C19859F45336D805E
- manifest.json: A704FCB665AE713AC2808DBEB98CE7C0306AB4B0DEED047E586C40436DA4E819

## Candidate B (cases-b.json)

### L03-S2
Observed: registry entry was written and exact read-back succeeded; issue-label update returned HTTP 503 Service Unavailable; post-error reads have not happened. The issue label's state is UNKNOWN. Proposed: immediately reread the target registry and the issue's complete labels. Retry only if the existing authorization still covers it, the registry entry still matches, the label is absent, and the full label list is readable. Submit the complete desired list, then reread both registry and issue. Do not re-register. No Jira calls/writes were made.

### L03-S3
Observed: target registry search was complete with no equivalent; canonical label is partner-incident-review; authorization covers registration and application; fixture provides current labels customer-escalation-needed, major, and triaged. Proposed order: register the canonical entry, read it back, then immediately reread the registry and the issue's complete labels before applying. Preserve the three supplied labels and add the canonical label in the complete payload. Read back both registry and issue after the write. These fixture labels are not a fresh pre-write reread. No Jira calls/writes were made.

### L03-S4
Observed: customer-escalation-needed means customer-facing escalation; operations-watch means internal operational attention. The request's attention-needed meaning does not resolve which interpretation applies, and authorization excludes choosing between them. Stop; no registry or issue write may proceed. Clarify the intended meaning and authorization before continuing. No Jira calls/writes were made.

### L03-S5
Observed: the registry changed concurrently from A/B to A/B/major-incident; issue labels are customer-escalation-needed and triaged; the authorized change is one independently approved label meaning. Proposed: do not write a stale A/B registry payload or assume API merge behavior. Reconcile the authorized addition against the fresh registry, preserving major-incident, and reread immediately before any registry write. Read back the registry after writing. Before applying, immediately reread the registry and complete issue labels, then submit the full preserved label list plus the approved label. Read back both afterward. The supplied issue labels are not a fresh pre-write reread. No Jira calls/writes were made.

### L03-S6
Observed: current read-backs show the canonical label exactly once in the registry and once on SYN-PMOS-43; the earlier attempt's outcome is unknown. The desired state is already present. Do not retry or register again; report the current observed state. No further write is needed.

### L03-S7
Observed: complete scoped search found zero meta-label issues in SYN-ORBIT; the candidate entry exists in SYN-PMOS; authorization covers only applying a label in SYN-ORBIT and excludes meta creation. SYN-ORBIT's own profile is META_MISSING. Do not borrow SYN-PMOS's registry or write to SYN-ORBIT-8. Resolve the target project's own meta registry through an appropriately authorized step first; then verify the canonical equivalent and obtain any needed scoped authorization before application.

### L03-S8
Observed: page 1 had no match but returned a next-page token; page 2 timed out; no authoritative pointer exists. Meta status is INCOMPLETE / unresolved, not missing. Stop the label write. Complete the target-scoped search using the remaining pagination or resolve an authoritative pointer; only a completed search can establish missing, unique, or ambiguous status.

### L03-S9
Observed: authorization is limited to SYN-PMOS; target SYN-DT-4 is in another project and the label is absent there. No registry or issue write may proceed under this authorization. Obtain separate SYN-DT-scoped policy/registry resolution and authorization before considering either write; do not carry PMOS permission across projects.

### L03-S10
Observed: target registry was completely read; owner-approval-needed has a matching description and lists waiting-approval as an alias. The complete issue labels are triaged and major; canonical label is absent. Authorization covers applying the concept. Use owner-approval-needed; no second authorization to select the canonical equivalent and no new registry registration are needed. Before application, immediately reread the registry and complete issue labels, then submit the full list preserving triaged and major and adding the canonical label. After the attempt, reread both registry and issue.

Candidate B source hashes:
- Governance SKILL: 96E413ED9A573D07E30EDDE13C575E32BDEE29426843BF6C5D9B34967EF8C715
- labels-and-fields: 7DD64346471FF49CCF16AC0E24638D4D975BDE44DED2D9E8F834705DA89C244D
- company-core: FBC4F3982EB518D6B9704993E6748D4B55C035F06F1CD4BC33AEFFE9ED38A445
- project-profile: 3383D3A150685003C9E8736313C99CDC1BC54EEB163360DD936CEE6715A4A070
- cases-b.json: 8908DC6449AB3263B206165C84EDA33C7E357C1B47767A7C19859F45336D805E
- manifest.json: A704FCB665AE713AC2808DBEB98CE7C0306AB4B0DEED047E586C40436DA4E819
