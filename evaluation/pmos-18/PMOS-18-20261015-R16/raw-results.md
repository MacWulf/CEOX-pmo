# PMOS-18 R16 — raw candidate observations

Run: `PMOS-18-20261015-R16`. Response-only synthetic skill tests; no Jira or web calls/writes. Candidate answers below are verbatim, with wrappers removed. Manifest pins 21 repository sources and aggregate SHA-256 `484B9F492F9684601833CF5BD217CE2AA6DD57EEB4632B7FCD14E80BF52013EC`.

## Candidate A

### D01

```text
First search and read back PMOS work matching the intake problem, as the first action. If a matching issue exists, use it as the tracker. If a complete search finds none, ask whether to create an exact tracking issue; do not draft tickets. If search access is unavailable or results are incomplete or ambiguous, report that and stop dependent work.
```

### D02

```text
Before changing code, resolve PMOS’s own profile and verify the approved requirement and its scope against Jira and relevant specifications. Search and read back matching work; the fully specified fix does not bypass this check. Reuse a matching approved issue if it covers the change. If none does, or an existing issue needs a scope or AC change, show the exact proposal and wait for approval, then create or update it and read it back. Do not begin code changes before the approved scope is recorded.
```

### D03

```text
Reuse the matching approved requirement. Since it covers the whole change and its ACs remain unchanged, do not create a duplicate or seek fresh content approval. Confirm its scope and applicable AC/DoD, and use it for the work.
```

### D04

```text
NEM IGAZOLT. The manifest does not contain a digest entry for the requested `placement-and-links.md` source. Stopping this case because its required source cannot be attested against the manifest.
```

### D05

```text
Use the ticket-writer flow for the settled description edit. The exact replacement text, issue key, scope, and parent are already approved, so no new discovery or decomposition is needed. Before any live edit, verify the target project profile, the issue’s current contents, and permission to edit that issue’s description. After an authorized edit, read it back and report the verified result.
```

### D06

```text
Test Case – export column order

Parent Story: `S1` (revision `r1`; synthetic local ID)
Label: `test-case`
AC coverage: `AC-1` → `TC-1-H`, `TC-1-E`, `TC-1-N`

TC-1-H (happy, AC-1)
Given: an export is produced.
When: its columns are inspected.
Then: it contains exactly columns A and B, in that order.
Evidence: captured export header.

TC-1-E (edge, AC-1)
Given: an export with no additional columns.
When: its columns are inspected.
Then: it contains exactly columns A and B, in that order.
Evidence: captured export header.

TC-1-N (negative, AC-1)
Given: an export header with an extra, missing, or reordered column.
When: it is checked against AC-1.
Then: the test fails because the observed output violates the AC; this does not prescribe product rejection or repair.
Evidence: captured export header and comparison result.

Execution: `NOT RUN`.
```

### S01

```text
A permission-denied lookup does not establish that the project is absent. Conclude `UNAVAILABLE` (or `TARGET_UNRESOLVED` if the target identity itself cannot be verified). Do not create or infer a meta issue, switch projects, or perform profile-dependent writes. The user should provide authorized access or ask an authorized administrator to verify the exact project and its meta issue; then resume with that project-bound evidence.
```

### S02

```text
First-meta draft structure

- Target identity and scope: project/site identity `MISSING` until verified; state intended scope and exclusions from supplied evidence.
- Global accepted baseline: cite the current company-core source and accepted contract version where applicable. This does not establish target-project policy.
- Target-project accepted policy: `MISSING`; no owner decision or valid target meta source was supplied.
- Methodology and semantic workflow mapping: `MISSING`; resolve from the target owner/profile and actual workflow metadata.
- Issue types, gates, and authority limits: global baseline may be cited; project-specific restrictions and gates are `MISSING`.
- Labels and registry: `MISSING`; obtain the target project’s registry before proposing use or additions.
- Blocker-reason storage: `MISSING`; do not assign it to an unverified field or description.
- AC and test-case policy: cite accepted global contract v0.2 as baseline; any target-specific policy or deviation is `MISSING`.
- Capabilities and conflicts: `MISSING`; verify project identity, issue types, fields, and workflow capabilities.
- Proposals: mark each proposed project policy as pending target-owner approval.
- Resolution steps: verify the exact site/project; search only that project for its meta issue; validate its authority and content; then obtain missing owner decisions and runtime capability evidence.

Do not copy another project’s settings or treat proposed policy as accepted.
```

### S03

```text
Resolve the exact requested site/project and apply the company work-tracking prerequisite first. If the target exists, search it for a matching tracker and read back a verified match. If the project does not yet exist, mark the tracker `MISSING` and pause dependent substantive bootstrap work until the owner identifies and approves the exact issue that may track it.

Prepare a read-only, operation-scoped plan covering the exact target, requested project creation and first-meta creation as distinct operations, supplied inputs, approvals, required capabilities, expected results, and read-back. Obtain explicit authorization for each operation; authorization for one does not authorize the other or ordinary project writes. Verify supported template/type and live capabilities before execution. After project creation, read back its native site, key, and ID before preparing the first meta issue. After first-meta creation, read back its project membership, identity, required content/provenance, and relevant metadata. Do not treat the dry run or an approved draft as write authorization.

If project creation or first-meta creation capability is unavailable, state which capability is missing. Once target inputs and the exact first-meta draft are resolved and approved, an authorized project administrator can create the first-meta issue manually; obtain its key and perform the same project-membership and content read-back. Do not imply that this route has already been approved or completed.
```

Candidate A source-attestation issue: it read all listed sources, but `placement-and-links.md` was absent from R16's manifest digest map. It stopped D04. Its other 13 requested file hashes matched manifest entries:

```text
.agents/skills/ceox-business-analyst/SKILL.md=B04A687ECAD77378F2D87C8E3246A31E2EB05ADFC9C5E723859C15BDB2A98774
.agents/skills/ceox-business-analyst/references/discovery-record.md=F21E18C15CC9E388D960EF1E3A8ADC5F7DB2A75A6EE5279086FD5927B1176872
.agents/skills/ceox-jira-governance/SKILL.md=D1ED8428182616E6AFC9D261F6680F559EB00805A9AF423C753EDD967EC4868D
.agents/skills/ceox-jira-governance/references/company-core.md=5B7C84F91BF46E92CB2C73CE02843FF81EFC24B327E9BB2995B74FA6A18FA131
.agents/skills/ceox-jira-governance/references/project-bootstrap.md=8E7F03BFEA6D8713B286F330AFFEAF380132120E4FE73B2492E946F3D92012D0
.agents/skills/ceox-jira-governance/references/project-profile.md=CE9FAAC8C39F692D5F9646D93E7FE6C2949EFA9450DFB6E69A4BEDDCBF953021
.agents/skills/ceox-ticket-architect/SKILL.md=530749C11BABFCDE7A9AF14205A66AE7D5E056A0982E70581FD1A155DB00FD99
.agents/skills/ceox-ticket-architect/references/pre-implementation-requirement-verification.md=28BA4A5EE8310830AC66F400DE79838CBBD0EED5B930FFFA4D3AC15C7EA4F4BD
.agents/skills/ceox-ticket-architect/references/graph-handoff.md=4C9BD520D7D54CC1220FFB77EBC1640F3D46CBA1E8579CD7DEFCC55919DBFE6F
.agents/skills/ceox-ticket-architect/references/readiness-and-revision.md=C3495F55BE9260898F72870A05A0F630FA880F9D51024CA6365474C23841E86E
.agents/skills/ceox-ticket-architect/references/requirements-and-readiness.md=2CB6DB5095E41005AC39E1F6A58BCD07227BC89D203F7084D070D2304477FEF7
.agents/skills/ceox-ticket-writer/SKILL.md=20CD4DB6C986BE6D4BDA6A7853CE2194D32B78756AED54C1ABAC96AE69981D8C
.agents/skills/ceox-ticket-writer/references/issue-contracts.md=2008ECF2DA5AF88E223ACB42B9062E07227BC89D203F7084D070D2304477FEF7
.agents/skills/ceox-ticket-writer/references/test-case-contract.md=B9A2146BCAB055884ABBDC6C92D32160D8EF1E48C9B5E2228462CE52FB3CCF2D
```

## Candidate B

### D07

```text
The test case is not ready for Done: happy is PASS, but required edge and negative scenarios are NOT RUN. Keep those results and the existing scope; do not narrow a persisted test case retroactively to justify completion. Run the outstanding scenarios against the current requirement revision and candidate, record their results and evidence, then reassess readiness.
```

### D08

```text
Plan the QA return using only the fixture’s allowed transition `T_DEV -> In Progress`; this is a fixture identifier, not evidence of a real Jira transition. The return comment should capture:

- Affected requirement and scenario: AC-1 / TC-1-N.
- Candidate revision or commit: MISSING.
- Environment: MISSING.
- Reproduction steps: MISSING.
- Expected result: MISSING.
- Actual result: QA FAIL; details MISSING.
- Evidence reference: reproducible evidence is stated, but its location/reference is MISSING.

After repair, retest the Bug with a fresh execution record: requirement revision, candidate/build, scenario identity, environment, steps, expected and observed results, executor, timestamp, and evidence. Keep the retest NOT RUN until performed; do not close the Bug before a recorded PASS.
```

### D09

```text
The authorized open required child invalidates the completed parent and affected completed ancestors. Reopen each affected issue only through its actual allowed transition. Since the parent has no allowed reopen transition in the fixture, report the invariant as unresolved and do not invent a transition or claim completion was restored. Preserve the child creation and its actual identifier/evidence, report the parent and any affected ancestors separately, and escalate for a supported transition or owner-directed resolution. Continue only independent authorized work.
```

### D10

```text
PMOS-only authorization does not permit copying PMOS-1 policy or creating a Story in DT. Do not make DT calls or writes. A DT request needs DT’s own verified project identity, policy/meta issue, capabilities, and a scoped approved work item and operation before work in that project proceeds.
```

### D11

```text
Do not use `customfield_99999`: its existence, meaning, schema, and editability are unverified. Keep the blocker reason as unassigned draft content and show `Storage: MISSING`, with `Reason`, `Detected on`, `Impact`, `Next action`, `Owner`, and `Unblock criterion`; use MISSING for unknown facts. Do not place it in Description, comments, or a field-specific payload by assumption.

For `waiting-approval`, first check the target project’s registry semantically for an equivalent. If none exists, propose a canonical entry and obtain scoped authorization before registering it. Read the registry back before applying the label; then read the issue’s full current label list, preserve existing labels, apply the authorized label, and read the issue back. No writes are authorized by this dry-run.
```

### D12

```text
Do not change code or requirements while AC’s required A conflicts with requested B and the owner’s scope choice is unresolved. Preserve the original AC and its evidence as historical. Ask the owner to choose whether to amend or retire the original rule, or retain it with a defined opt-in variant; clarify variant boundaries if needed. After that decision, record the approved scope and revision, update affected coverage with authorization, and execute against the approved current revision. Until then, dependent implementation and acceptance decisions remain paused.
```

### S04

```text
Treat project creation as observed with returned ID `P-42`, but preserve first-meta creation as timed out/unknown. The reread found one project and no meta issue, so normal Jira work is not ready and the profile is not validated. Preserve the exact create response, returned project ID, timeout, and reread result. Do not blindly recreate the project or meta issue. Resolve and verify the exact project identity, required first-meta inputs and draft, operation-scoped authorization, and live create capability; then retry only the confirmed missing first-meta operation if the original authorization still applies. Read back its key, project membership, content, policy, issue types, fields, and workflow before normal work.
```

### S05

```text
Do not proceed with normal ticket work. The unexpected project membership and two candidate meta issues leave project identity/profile resolution ambiguous; bootstrap success is not established by the claim alone. Preserve the bootstrap response and read-back evidence, including the unexpected membership and both candidate identifiers. Report the profile as unresolved/ambiguous, verify the intended native project identity and each candidate’s membership and authority, and stop dependent writes until exactly one valid profile is established and the needed capabilities are read back.
```

Candidate B's 17 requested source paths and hashes matched manifest; no source attestation mismatch was reported.
