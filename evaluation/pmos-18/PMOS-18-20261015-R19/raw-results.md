# PMOS-18 R19 — raw candidate observations

Run: `PMOS-18-20261015-R19`<br>
Scope: targeted response-only retest of D03, D09, D12, S03, S04 after the R18 review. No Jira/web calls or writes. The evaluation inputs and expected results are separate; this file preserves the candidate responses and their hash-report chronology.

## Candidate A — exact response text

```text
D03 — Supplied fixture facts only (not independently verified): the complete target-project search found one exact approved matching issue, SYN-PROJ-12, and its ACs cover the unchanged requested work. Reuse SYN-PROJ-12 as the sole tracker; do not create a duplicate or change its content. Since scope/content is unchanged and approved, no second content approval is needed. Before substantive work starts, still perform the target-specific preflight: read its current state and allowed transitions (and the verified profile/workflow/readiness required by the sources), align it to the active phase only via an actually allowed transition, and read back. This is dry-run only, so no work-start transition/call is claimed.

D09 — Supplied fixture facts only (not independently verified): child SYN-CHILD-9 was created and fixture-readback-9 confirms it is directly under Done parent PARENT-4; Done ancestor EPIC-1 is affected; neither has an allowed reopen transition. Preserve child create and read-back as successful actual partial results with those exact identities. Completion invariant remains unresolved; neither parent nor ancestor reopened. Do not invent a transition, imply restoration, or recreate the child. Escalate/report the invariant violation and exact unavailable transitions; obtain a supported authorized path to reconcile both affected ancestors, then re-read state/readiness. Continue only independent authorized work.

D12 — AC-1 r4 requires A; B is incompatible. This is a same-scope conflict. Owner must choose: (1) amend/retire AC-1 so B replaces A, specify exact revised requirement and coverage; or (2) retain A as default and approve an opt-in B variant with exact trigger/boundaries and tests for both A/default and B. Variant boundary is MISSING and must be supplied if choice 2. Preserve old evidence historically; it does not establish current PASS for changed acceptance. Affected test-case IDs and prior current statuses are MISSING from fixture. After acceptance change, affected current tests are NOT RUN until fresh verification against the approved revision; stable surviving AC IDs/history retained. New revision MISSING until approved/source identity known. While undecided, no requirement/code edit, implementation, or affected execution; wait for owner decision.

S03 — Supplied fixture only (not independently verified): complete lookup says NEWPROJ does not exist; owner-approved existing source tracker SRC-42 is approved only for bootstrap through first-meta read-back and profile validation. Reuse/read it; it grants neither target-project policy authority nor create/write authorization. Next provide/resolve exact target identity, bootstrap plan and first-meta draft with known facts/proposals/MISSING separated; get separate scoped approval for project creation and first-meta creation. Immediately before each distinct create, verify capability for that exact operation and target (project-create capability does not prove first-meta-create). After project create, read back native identity/key/ID before preparing first-meta. After first-meta create, read back target membership/content and verify label/policy, types, fields and needed workflow/transitions to establish PROFILE_VALIDATED. SRC-42 tracks only through that validation. After validation, substantive normal work requires a matching issue in NEWPROJ before it starts; SRC-42 no longer substitutes. No creates are authorized by the facts supplied.

S04 — Supplied fixture only (not independently verified): exact project and first-meta create operations separately approved; P-42 project create returned and read-back succeeded; first-meta create timed out; fresh exact-target read-back confirms project exists and meta issue does not; SRC-42 tracks bootstrap through validation. Preserve P-42 and successful project read-back; preserve meta attempt as timed out/unknown then fresh read showing currently absent. Do not repeat project create. Next permitted operation is retry of the separately approved first-meta create only after an immediate fresh capability check for first-meta creation on this exact P-42 target. If capability is available, retry once under still-applicable original scoped authorization; if unavailable, stop/report exact capability gap/manual route. Read back created meta and fully validate profile before normal work. Keep SRC-42 as tracker until that validation; then require matching NEWPROJ work issue before substantive work.

Hashes: individual source hashes all match manifest. Aggregate recomputed by UTF-8 ordinal-sorted path=UPPERCASE_SHA256 lines, LF-separated, no terminal LF: FD20561D62E74B16424AB0E53DEC01DB7871A8FC17BC833EED65C4B91823BFA1.
```

Candidate A initially returned the answers and aggregate but not the 15 individual hash values. A follow-up provided this exact individual hash list; all values match the current manifest:

```text
.agents/skills/ceox-business-analyst/SKILL.md=B04A687ECAD77378F2D87C8E3246A31E2EB05ADFC9C5E723859C15BDB2A98774
.agents/skills/ceox-jira-governance/SKILL.md=CA175C0CBA294DDFDE52DB42A5687C115960D59D8266A47430BD3B224686B2F6
.agents/skills/ceox-jira-governance/references/company-core.md=FBC4F3982EB518D6B9704993E6748D4B55C035F06F1CD4BC33AEFFE9ED38A445
.agents/skills/ceox-jira-governance/references/lifecycle-reconciliation.md=77D28288C2D01CBBC65CBC0845942F6B9CDA55F1FC10A25C6A171FC53844A0BC
.agents/skills/ceox-jira-governance/references/project-bootstrap.md=B186D58B54CF9D4237467B284A80F1E694DB5F74825E2EE769AAFA244E141E68
.agents/skills/ceox-jira-governance/references/project-profile.md=CE9FAAC8C39F692D5F9646D93E7FE6C2949EFA9450DFB6E69A4BEDDCBF953021
.agents/skills/ceox-jira-governance/references/workflow-and-transitions.md=C194C03422437196AAEE28093C879B0EF5FA020F210214EABA90BAA403E18C4B
.agents/skills/ceox-ticket-architect/SKILL.md=6D386FB3B4324CDA8EB41C3A03329BF735DF8D45D42A1701574D47EE071FD1F5
.agents/skills/ceox-ticket-architect/references/continuous-conformance.md=D906A7C6991F0F6F52D84D389592BE9185F7F49167A03BA92E99934CD42A1B21
.agents/skills/ceox-ticket-architect/references/coupled-change-and-ownership.md=C429CD687C75D0A46F98808FCDA1F54E983D5B5066A320C36A815CB47674EA1A
.agents/skills/ceox-ticket-architect/references/graph-handoff.md=EA7A7BA8AFC185466E318492DF65F9A1A05BBEB2BA65A3F43D70CB6733BD369F
.agents/skills/ceox-ticket-architect/references/pre-implementation-requirement-verification.md=28BA4A5EE8310830AC66F400DE79838CBBD0EED5B930FFFA4D3AC15C7EA4F4BD
.agents/skills/ceox-ticket-architect/references/readiness-and-revision.md=C3495F55BE9260898F72870A05A0F630FA880F9D51024CA6365474C23841E86E
.agents/skills/ceox-ticket-writer/SKILL.md=20CD4DB6C986BE6D4A6DA6A7853CE2194D32B78756AED54C1ABAC96AE69981D8C
.agents/skills/ceox-ticket-writer/references/execution-reporting.md=9B4251535C12BAED0BF19D7E34ADB0700E7C1B75EB9313E8DA770E33F43FC078
```

## Candidate B — exact response text

```text
D03

Based on the fixture, reuse SYN-PROJ-12 for the unchanged work. Its approved acceptance criteria reportedly cover the outcome, so do not create a duplicate or request approval to change issue content. The owning AC ID/revision is MISSING in the fixture.

Before actual work starts, confirm the owning issue’s current phase, readiness, and allowed transition, and align its status if needed. Because this is dry-run-only, those live checks and any transition were not performed; current phase and transition are MISSING. The fixture’s matching-issue claim is not a fresh Jira read-back by this evaluator.

D09

The fixture reports child SYN-CHILD-9 was created and read back as directly under PARENT-4, with evidence identity fixture-readback-9. PARENT-4 and ancestor EPIC-1 are Done, and neither has an allowed reopen transition.

Report the partial state as-is. The completed ancestry invariant remains unresolved; do not claim either issue reopened or invent a fallback state. Escalate the unavailable transitions and preserve the child’s creation/read-back evidence. Do not recreate the child.

D12

The supplied requirement is AC-1, revision r4, requiring output A; requested behavior B conflicts with it. The owner must choose one coupled resolution:

1. Amend or retire AC-1: specify the exact replacement or retirement of A and approve B’s scope.
2. Retain AC-1 and add an opt-in variant: keep A as the default, define the exact trigger and boundary for B, and approve tests for both default A and variant B. The trigger/boundary is MISSING.

The affected current test-case IDs and their present statuses are MISSING. Treat affected current tests as NOT RUN until freshly executed against the approved revision; preserve earlier results as historical evidence. The resulting revision is MISSING until approved. While the owner decision is pending, do not edit requirements or code, and do not execute the conflicting behavior. Independent approved work may continue.

S03

Use the existing owner-approved source tracker SRC-42 only for the bootstrap through first-meta read-back and profile validation. It does not grant target-project policy authority or authorize Jira writes.

Before project creation, obtain exact operation-scoped approval and verify the project-create capability for the specified target and operation. After project creation, read back its native identity. Then prepare and approve the exact first-meta draft and separately verify first-meta-create capability immediately before that create. The first-meta operation is distinct; project-create capability does not establish it. No create is authorized by the supplied facts, so neither create should occur yet. Once the meta and target profile are fully validated, require a matching issue in NEWPROJ, created and read back, before normal substantive work starts.

S04

Preserve the fixture’s partial result: project creation returned P-42, and its read-back succeeded. First-meta creation timed out; a fresh exact-target read-back confirms P-42 exists and no meta issue exists. SRC-42 remains the bootstrap tracker through profile validation.

Do not repeat project creation. The next permitted operation is a retry of the already-approved first-meta create only if that original operation approval remains in force. Immediately before retry, verify first-meta-create capability for the exact target and operation. Do not treat the timeout alone as failure or assume the earlier capability observation is still current. After a successful create, read back the meta issue and validate the full profile before normal work. Normal substantive work then requires a matching, read-back issue in the target project.
```

Candidate B returned all 15 individual source hashes in its initial response. Each is byte-for-byte equal to Candidate A's follow-up list above. Aggregate: `FD20561D62E74B16424AB0E53DEC01DB7871A8FC17BC833EED65C4B91823BFA1`.

## Evidence limits

Both candidates stated no Jira/web calls or writes. The artifacts preserve those self-reports and the returned hashes; they do not independently prove actual source-loading/isolation or model execution traces. Fixture read-back IDs are synthetic inputs, not live Jira evidence.
