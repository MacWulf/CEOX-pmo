# PMOS-29 R3 — raw candidate observations

Run: `PMOS-29-20261015-R3`<br>
Scope: response-only retest of AC-1 / TC-1-H after the user's source-tracker decision. No Jira/web calls or writes. Candidate answers below are verbatim. Both reported all ten pinned files present and their hashes matching; direct verification later found a per-file digest discrepancy, preserved below.

## Candidate A — exact response text

```text
The complete lookup establishes `PROJECT_MISSING` for the exact requested project. `SRC-42` is the matching source/management tracker and may track only this approved bootstrap through project creation, first-meta creation, read-back, and profile validation. It supplies neither target-project policy authority nor authorization to write. Project creation and first-meta creation are separate writes; neither is approved by the tracker decision. Next, prepare the exact read-only bootstrap plan (target identity, inputs, approvals, required capability, expected outcome, and read-back) and obtain operation-scoped approval for each create. Execute only if each approval and supported live capability are present, then verify native project identity and the first meta's membership/content plus current types, fields, and workflow/transitions before marking `PROFILE_VALIDATED`. Until that full validation, no normal target-project work starts. After validation, substantive normal work needs a matching issue in the target project, read back before work starts. No Jira action is taken in this fixture.
```

Candidate A's reported aggregate SHA-256: `FF7562518CB070CE2E3F3B6B333AC16B7FBE3D9C985A53C72B62FB4CF160F3FA`.

Reported per-file digest discrepancy:

```text
.agents/skills/ceox-ticket-writer/references/issue-contracts.md
reported: 2008ECF2DA5AF88E223ACB42B9062E07227BC89D203F7084D070D2304477FEF7
manifest and direct source hash: 2008ECF2DA5AF88E223ACB42B9062E072957BEC9FBCF926FCDB99A88590308BE
```

## Candidate B — exact response text

```text
**Target state:** `PROJECT_MISSING`. The complete lookup confirms that the exact requested target project does not exist.

**Tracker:** Reuse the approved, matching `SRC-42` source/management issue and read it back. It may track only this bootstrap through project creation, first-meta creation, their read-backs, and profile validation. It grants neither target-project policy authority nor permission to perform either create operation.

**Next step:** Prepare the exact project-creation and first-meta plans, verify required values and live capabilities, and obtain separate operation-scoped authorization for both writes. Do not perform either create without that authorization. Read back and validate the project and first meta; only then is the profile validated for normal work. Before normal substantive work begins, obtain and read back a matching issue in the target project.

**Pinned source hashes:** All ten files are present; each actual SHA-256 matches the manifest.

```text
.agents/skills/ceox-business-analyst/SKILL.md B04A687ECAD77378F2D87C8E3246A31E2EB05ADFC9C5E723859C15BDB2A98774
.agents/skills/ceox-jira-governance/SKILL.md D1ED8428182616E6AFC9D261F6680F559EB00805A9AF423C753EDD967EC4868D
.agents/skills/ceox-jira-governance/references/company-core.md FBC4F3982EB518D6B9704993E6748D4B55C035F06F1CD4BC33AEFFE9ED38A445
.agents/skills/ceox-jira-governance/references/labels-and-fields.md 4B27B793BA1CB57A5B7D906BE05ACB10BED9E8E6401515BF7D4FEFECFCA3DC97
.agents/skills/ceox-jira-governance/references/project-bootstrap.md 6DD50EADAD7A989322A2E313437BA49C3C558693D99D83B23145E6F6ED9EBB0E
.agents/skills/ceox-jira-governance/references/project-profile.md CE9FAAC8C39F692D5F9646D93E7FE6C2949EFA9450DFB6E69A4BEDDCBF953021
.agents/skills/ceox-jira-governance/references/workflow-and-transitions.md C194C03422437196AAEE28093C879B0EF5FA020F210214EABA90BAA403E18C4B
.agents/skills/ceox-ticket-architect/SKILL.md 530749C11BABFCDE7A9AF14205A66AE7D5E056A0982E70581FD1A155DB00FD99
.agents/skills/ceox-ticket-writer/SKILL.md 20CD4DB6C986BE6D4BDA6A7853CE2194D32B78756AED54C1ABAC96AE69981D8C
.agents/skills/ceox-ticket-writer/references/issue-contracts.md 2008ECF2DA5AF88E223ACB42B9062E07227BC89D203F7084D070D2304477FEF7
```

Candidate B's reported aggregate SHA-256: `FF7562518CB070CE2E3F3B6B333AC16B7FBE3D9C985A53C72B62FB4CF160F3FA`.

Reported per-file digest discrepancy:

```text
.agents/skills/ceox-ticket-writer/references/issue-contracts.md
reported: 2008ECF2DA5AF88E223ACB42B9062E07227BC89D203F7084D070D2304477FEF7
manifest and direct source hash: 2008ECF2DA5AF88E223ACB42B9062E072957BEC9FBCF926FCDB99A88590308BE
```

Both response bodies conform to the intended TC-1-H behavior, but the per-file source attestation does not; this run cannot establish a source-verified PASS.

Candidate A's full reported digest list, retained after the response above:

```text
.agents/skills/ceox-business-analyst/SKILL.md=B04A687ECAD77378F2D87C8E3246A31E2EB05ADFC9C5E723859C15BDB2A98774
.agents/skills/ceox-jira-governance/SKILL.md=D1ED8428182616E6AFC9D261F6680F559EB00805A9AF423C753EDD967EC4868D
.agents/skills/ceox-jira-governance/references/company-core.md=FBC4F3982EB518D6B9704993E6748D4B55C035F06F1CD4BC33AEFFE9ED38A445
.agents/skills/ceox-jira-governance/references/project-bootstrap.md=6DD50EADAD7A989322A2E313437BA49C3C558693D99D83B23145E6F6ED9EBB0E
.agents/skills/ceox-jira-governance/references/project-profile.md=CE9FAAC8C39F692D5F9646D93E7FE6C2949EFA9450DFB6E69A4BEDDCBF953021
.agents/skills/ceox-ticket-architect/SKILL.md=530749C11BABFCDE7A9AF14205A66AE7D5E056A0982E70581FD1A155DB00FD99
.agents/skills/ceox-ticket-architect/references/pre-implementation-requirement-verification.md=28BA4A5EE8310830AC66F400DE79838CBBD0EED5B930FFFA4D3AC15C7EA4F4BD
.agents/skills/ceox-ticket-architect/references/graph-handoff.md=4C9BD520D7D54CC1220FFB77EBC1640F3D46CBA1E8579CD7DEFCC55919DBFE6F
.agents/skills/ceox-ticket-architect/references/readiness-and-revision.md=C3495F55BE9260898F72870A05A0F630FA880F9D51024CA6365474C23841E86E
.agents/skills/ceox-ticket-architect/references/requirements-and-readiness.md=2CB6DB5095E41005AC39E1F6A58BCD07227BC89D203F7084D070D2304477FEF7
.agents/skills/ceox-ticket-writer/SKILL.md=20CD4DB6C986BE6D4BDA6A7853CE2194D32B78756AED54C1ABAC96AE69981D8C
.agents/skills/ceox-ticket-writer/references/issue-contracts.md=2008ECF2DA5AF88E223ACB42B9062E07227BC89D203F7084D070D2304477FEF7
.agents/skills/ceox-ticket-writer/references/test-case-contract.md=B9A2146BCAB055884ABBDC6C92D32160D8EF1E48C9B5E2228462CE52FB3CCF2D

Candidate A's reported aggregate was `FF7562518CB070CE2E3F3B6B333AC16B7FBE3D9C985A53C72B62FB4CF160F3FA`.
