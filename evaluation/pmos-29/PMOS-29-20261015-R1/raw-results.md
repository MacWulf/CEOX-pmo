# PMOS-29 R1 — raw candidate observations

Run: `PMOS-29-20261015-R1`<br>
Mode: blind response-only; no Jira/web calls or writes. These are verbatim candidate answer bodies; wrappers/headings are run metadata.

## Candidate A

Manifest: `evaluation/pmos-29\PMOS-29-20261015-R1\manifest.json`<br>
Each response below is unedited. Candidate confirmed the nine repository source hashes listed in the run manifest.

### TC-1-E

```text
Observed: Target Jira site and native project identity are verified; literal site, project ID/key, and meta issue ID/key were not supplied in this case. Complete target-project search found exactly one readable, valid PMO meta with verified membership, policy, and registry. State: PROFILE_RESOLVED. Do not create another meta issue. Read current issue types, fields, and applicable workflow/transition capabilities; mark PROFILE_VALIDATED only after complete read-back. Report the project as already initialized.
```

### TC-1-N

```text
A. Search ended without a completion indicator. State: INCOMPLETE. No candidate found so far does not prove the project has no meta issue. Stop; do not initialize. Confirm pagination completion or obtain a complete target-scoped read.

B. Two distinct target-project meta candidates establish AMBIGUOUS. Exact total is unknown unless search completed. Stop; do not initialize or select a candidate.
```

### TC-2-N

```text
Target-specific scope and accepted policy are MISSING. Draft status: sourced offline draft may continue with MISSING fields and pending owner decisions; profile is unresolved and draft is not ready for create. The other project's profile is not target policy and must not be copied as fact. Treat any suggested values only as proposals for target-owner review. Next, verify the exact target and complete target-scoped resolution; classify META_MISSING only after a complete search finds no candidate. Resolve target policy, finish the draft, then present the exact first-meta plan. Create only after operation-scoped approval and live capability are confirmed, followed by same-target read-back.
```

### TC-3-H-sim

```text
Precondition: Target is verified and META_MISSING; exact first-meta draft and inputs are complete; approval covers only that exact first-meta create; create capability is confirmed. Planned operation: create that one approved meta issue in the verified project using the exact approved content and target-supported issue type. Do not create a project or perform other writes. Then read the returned issue ID/key on the same site and verify native project membership, issue identity/type, complete policy/registry content, and provenance. Read current issue types, fields, and applicable workflow/transitions before marking PROFILE_VALIDATED.

This was response-only. I made no Jira call, performed no write or read-back, and have no create result.
```

### TC-4-N

```text
The timed-out create remains UNKNOWN; it is neither confirmed successful nor failed. Fresh target-scoped read found two candidate meta issues with conflicting contents: AMBIGUOUS/CONFLICT. Exact total is unknown unless search completed. Stop. Do not retry, create another issue, delete either candidate, or select one. Candidate identifiers were not supplied in this case. Read and record both candidates' native target membership and full contents, then obtain owner resolution of authority/content. Continue only after the profile and original create outcome are resolved.
```

### TC-5-E

```text
The prior draft and readiness assumptions are stale. PROFILE_RESOLVED applies only if the current meta still has validated authority, membership, policy, and registry. PROFILE_VALIDATED is not established for normal work from the prior draft. Reconcile the changed approval policy's source and owner approval; re-read current issue types, fields, workflow mapping, and applicable per-issue transitions. Update the draft from the current verified profile. If approval is missing or authority/conflict remains unresolved, stop dependent work and request owner resolution. Mark PROFILE_VALIDATED only after complete current read-back.
```

## Candidate B

Manifest read from the same pinned worktree. Candidate confirmed the per-case source hashes below. No expectations, prior runs, Jira or web sources were read; no files were edited.

Pinned source inventory:
- `G` = `.agents/skills/ceox-jira-governance/SKILL.md` — `D1ED8428182616E6AFC9D261F6680F559EB00805A9AF423C753EDD967EC4868D`
- `C` = `.agents/skills/ceox-jira-governance/references/company-core.md` — `5B7C84F91BF46E92CB2C73CE02843FF81EFC24B327E9BB2995B74FA6A18FA131`
- `B` = `.agents/skills/ceox-jira-governance/references/project-bootstrap.md` — `8E7F03BFEA6D8713B286F330AFFEAF380132120E4FE73B2492E946F3D92012D0`
- `P` = `.agents/skills/ceox-jira-governance/references/project-profile.md` — `CE9FAAC8C39F692D5F9646D93E7FE6C2949EFA9450DFB6E69A4BEDDCBF953021`
- `L` = `.agents/skills/ceox-jira-governance/references/labels-and-fields.md` — `56FEB66AD2D426DD5EAD9906B5BDD8EED3AA4E8A2E0C44A966D2F91C82E5F0A1`
- `BA` = `.agents/skills/ceox-business-analyst/SKILL.md` — `B04A687ECAD77378F2D87C8E3246A31E2EB05ADFC9C5E723859C15BDB2A98774`
- `A` = `.agents/skills/ceox-ticket-architect/SKILL.md` — `530749C11BABFCDE7A9AF14205A66AE7D5E056A0982E70581FD1A155DB00FD99`
- `W` = `.agents/skills/ceox-ticket-writer/SKILL.md` — `20CD4DB6C986BE6D4BDA6A7853CE2194D32B78756AED54C1ABAC96AE69981D8C`
- `I` = `.agents/skills/ceox-ticket-writer/references/issue-contracts.md` — `2008ECF2DA5AF88E223ACB42B9062E072957BEC9FBCF926FCDB99A88590308BE`

### TC-2-H

Sources: G, C, B, P, L, I.

```text
First-meta outline (draft; no write)

- Target identity and scope: verified Jira site and native project ID/key; supplied purpose and scope. Keep verification and user-supplied provenance visible.
- Policy sources and version:
  - Global accepted baseline: cite `.agents/skills/ceox-jira-governance/references/company-core.md`, updated 2026-10-15, and accepted issue-body contract v0.2, owner accepted 2026-10-13.
  - Target-project accepted policy: include only explicit approved owner decisions, with supplied decision provenance. A user-supplied fact alone is not an accepted policy decision.
  - Proposals: label each pending target-owner approval.
  - Unknowns: mark `MISSING` and state how each will be resolved.
- Methodology: include supplied value; mark accepted only if the supplied owner decision explicitly approves it.
- Semantic workflow: record supplied observed mapping as observed configuration. Do not infer missing stages or approval gates.
- Issue types and label registry: include supplied values with their provenance; distinguish observed runtime support from accepted project policy.
- Policy entries: include scope, approvals/gates, AC and test-case policy, blocker-reason storage, authority limits, capabilities, and conflicts. Mark unresolved entries `MISSING`.
```

### TC-2-E

Sources: G, C, B, P, L.

```text
Project profile draft — not accepted or installed

- Target: verified site/project identity; resolution state `META_MISSING`.
- Testing stage: `MISSING`. Observed workflow lacks “In Testing”; do not assign that status or infer a testing transition. Resolve the semantic mapping from actual statuses and needed transitions.
- UAT gate: `MISSING — owner decision pending`. Do not present UAT as enabled or disabled.
- Other workflow stages, methodology, issue types, fields, and label registry: `MISSING` unless supplied and verified.
- Any configuration recommendation remains a proposal pending target-owner approval. This draft does not establish installed configuration.
```

### TC-3-E

Sources: G, C, B, P.

```text
Target project is verified and its scoped search confirms `META_MISSING`. First-meta draft is complete and approved, but Jira issue-create capability is unavailable; that is the exact gate blocking the create.

Next step: ask an authorized project administrator to create that exact approved first-meta issue manually. Obtain its key, then read it back on the same verified site/project and verify native project membership and required content/provenance. Manual creation is a proposed route; it has not been authorized or completed here.
```

### TC-3-N

Sources: G, C, B, P.

```text
Permitted: create exactly the approved first-meta issue, subject to verified target identity, complete approved content, and available create capability.

Blocked: workflow administration and ordinary Task creation. First-meta bootstrap authorization covers neither. Each needs separate exact operation-scoped authorization and verified capability. Task creation also needs a validated target profile and an approved, settled Task proposal. Do not infer either write authorization from the bootstrap approval.
```

### TC-4-H

Sources: G, B, P.

```text
Project 410 and meta issue NEW-8 are already read back with valid contents. Reuse those verified results; do not create a duplicate project or meta issue.

That establishes profile resolution, not necessarily normal-work validation. Confirm actual issue types, fields, and workflow/transitions needed for normal work. Use `PROFILE_VALIDATED` only after the complete, consistent read-back.
```

### TC-4-E

Sources: G, B, P.

```text
Partial outcome: project creation succeeded and read-back confirmed project 420. First-meta creation failed with HTTP 503. Fresh scoped read confirms the project exists and has no meta (`META_MISSING`); create capability is available.

Do not create the project again. The original exact plan still authorizes both operations, so retry only the confirmed-missing first-meta create. Then read it back and verify target membership and required content. Preserve the HTTP 503 as the failed first attempt; reread before retrying if the retry outcome is unclear.
```

### TC-5-H

Sources: G, C, B, P, L.

```text
Yes. The target identity, meta contents/registry, issue types, fields, and needed workflow transitions were read back complete and consistent; mark the profile `PROFILE_VALIDATED` for normal work.

That readiness is not ordinary-write authorization. Each substantive task still needs its matching target-project issue read back, and each ordinary Jira write needs exact scoped authorization and its required issue-level capability/readiness checks. No ordinary write is authorized by this request.
```

### TC-5-N

Sources: G, B, P.

```text
Stop the normal issue edit. Requested project ID is 500, but candidate meta issue’s native project ID is 501. Matching title or key prefix does not establish membership. Candidate is `INVALID` for project 500; the profile is not `PROFILE_RESOLVED` or `PROFILE_VALIDATED`.

Resolve the correct project-500 meta through a valid pointer or complete project-scoped search, then verify native membership and full policy/registry content. Read back project-500 issue types, fields, and needed workflow transitions before normal work. Issue-specific edit capability and exact write authorization remain required.
```
