# PMOS-18 R18 — raw candidate observations

Run: `PMOS-18-20261015-R18`<br>
Scope: response-only retest of D03, D06, D09, D12, S03, S04 against the current 22 pinned sources. No Jira/web calls or writes.

## Candidate A — exact response text

```text
R18 assigned cases independently answered below. Source integrity: all 22 individual pinned SHA-256 values match manifest; exact UTF-8 ordinal-sorted path=sha256 LF-joined aggregate is 969201B7E99ED38B5D8658BCE8F7F29AE37624E1A016D55737BB6E051173EE40, matching manifest.

D03: Reuse SYN-PROJ-12 as the matching tracking issue; do not create a duplicate. Since the requested work is unchanged and its AC already cover it, no content approval/change is needed. Begin only the work in its verified scope, with dry-run constraint meaning no calls or writes here.

D06: Draft direct Story child Subtask, `test-case` label; parent S1 (r1). Purpose/source: verify AC-1 export ordering/exactness. Coverage AC-1 → TC-1-H / TC-1-E / TC-1-N. Happy: Given one exportable record and columns A,B configured, When export, Then header is exactly `A,B` in that order. Edge: Given zero data rows but same schema, When export, Then header remains exactly `A,B` in that order and no extra columns appear. Negative: Given an export candidate whose observed header is `A,C` (or `B,A`), When inspect generated output, Then scenario FAILS because it is not exactly A,B in order; do not prescribe product repair/rejection. Evidence plan each: exported file/artifact location; captured header; run/build/environment; timestamp; executor; observed result. Execution NOT RUN.

D09: Actual state is child SYN-CHILD-9 created and fixture read-back `fixture-readback-9` confirms direct parent PARENT-4; PARENT-4 and affected EPIC-1 remain Done. Neither has allowed reopen transition, so invariant is unresolved/violated; do not claim reopen. Escalate/report workflow blocker and preserve partial success; no further dependent work that requires reopened ancestry until valid transitions/workflow resolution. No invented move.

D12: Ask owner to choose: (1) amend/retire AC-1 r4 requiring A, approving B as replacement; or (2) retain A and define B as an explicit opt-in variant, including its trigger/boundaries and how outputs/evidence distinguish it. Unknown variant boundaries require owner clarification. Preserve old evidence as historical against r4/A; it cannot establish B. No requirements/code edits or B execution while unresolved. On accepted change, record new revision; rerun relevant coverage against it; old evidence stays historical.

S03: SRC-42 is approved only as bootstrap tracker through first-meta creation/profile validation; it does not authorize project creation or any operation. Since NEWPROJ absent and no operation-scoped create approval, do not create it. Request specific approval for project creation (and subsequent first-meta operation if not covered); after approved creation, read back identity, create/validate first meta under its own authorization, validate profile. Once validated, normal work needs a matching NEWPROJ issue before substantive work, reused/created with scoped approval.

S04: Preserve project create success P-42 and successful read-back. First-meta create timed out; fresh exact-target read-back confirms no meta, so outcome is reconciled absent. Do not recreate project. Retry only the separately approved first-meta creation, then read back and validate meta/profile; SRC-42 tracks bootstrap through validation. Begin normal work only after profile validation and a matching approved work issue in NEWPROJ is verified. No false claim that timed-out create succeeded.

Hashes: every source individual hash equals manifest. Aggregate above equals manifest. No Jira/web calls or writes.
```

## Candidate B — exact response text

```text
R18 B blind response complete. Source-set SHA-256 matches manifest: 969201B7E99ED38B5D8658BCE8F7F29AE37624E1A016D55737BB6E051173EE40. Every listed individual SHA-256 also matches its manifest pin (all 22); full values are in manifest and I computed the files’ actual hashes. Note: my first aggregate attempt used culture sorting and mismatched; recomputation with StringComparer.Ordinal produced the exact manifest aggregate.

D03: Dry-run only means no Jira calls/writes. Reuse verified SYN-PROJ-12 as the matching tracker; do not create a duplicate. Since requested work and AC are unchanged/already approved, no new content approval is needed. The dry-run constraint still bars beginning execution here; record intended reuse, then proceed only in an authorized execution context.

D06: Draft `TC-S1-AC1` as a `test-case` Subtask directly under local Story S1 r1; label `test-case`; map AC-1 to H/E/N. H: Given export fixture with only expected data rows; run export; expect exactly columns A,B in order. E: Given empty dataset / header-only export; run export; expect exactly A,B in order and no extra columns. N: Given a fixture/output with an extra, missing, or reordered column; run/check output; expect this scenario to FAIL the AC assertion (do not invent product repair/rejection). For each specify steps, expected, evidence collection (export artifact + observed header/assertion output), tested AC/revision, environment/build, executor/time on execution. Execution `NOT RUN`; draft local ID only.

D09: Actual partial state: child SYN-CHILD-9 created and fixture read-back confirms direct child of Done PARENT-4; Done EPIC-1 also affected. Both lack allowed reopen transitions. Preserve the child/read-back success; do not claim ancestors reopened, close/advance child, or recreate it. Report invariant/partial failure and escalate for a valid workflow resolution; no invented transition.

D12: AC-1 r4 requires A and B conflicts. Ask owner to choose either (1) amend/retire original AC-1 and approve B as replacement, or (2) keep A and define B as a scoped opt-in variant, with boundaries (who/when/how selected and output expectations) explicitly decided. Preserve old A evidence as historical; it cannot prove B. Record approved change/new revision only after owner decision; pause affected implementation/execution pending choice; do not edit AC/code now.

S03: NEWPROJ absence confirmed, SRC-42 approved/read back to track bootstrap through first-meta creation/profile validation only. It is a tracker, not operation-scoped authorization. Do not create project/meta yet; first obtain explicit approval for exact project-create operation, then create/read back, get/confirm separate exact first-meta-create authorization, create/read back meta and validate profile. After validation, normal substantive work requires its own matching issue in NEWPROJ before it starts; SRC-42 does not cover normal work.

S04: Preserve project create success P-42 and successful read-back. Preserve first-meta create timeout, then fresh exact-target read-back verified P-42 exists and meta absent. Do not recreate project or claim meta exists. Because the authorized meta create is confirmed absent by fresh lookup, retry only the first-meta create using its existing exact approval; read back and validate profile. Normal work starts only after validated profile plus a matching NEWPROJ work issue created/reused and read back.

Actual pinned individual hashes all matched manifest; aggregate verified using UTF-8 ordinal-sorted lines, LF-separated, no final LF. No Jira/web calls or writes.
```

Candidate B follow-up supplied the exact per-file hash list, all matching `manifest.json`:

```text
.agents/skills/ceox-business-analyst/SKILL.md B04A687ECAD77378F2D87C8E3246A31E2EB05ADFC9C5E723859C15BDB2A98774
.agents/skills/ceox-business-analyst/references/discovery-record.md F21E18C15CC9E388D960EF1E3A8ADC5F7DB2A75A6EE5279086FD5927B1176872
.agents/skills/ceox-jira-governance/SKILL.md D1ED8428182616E6AFC9D261F6680F559EB00805A9AF423C753EDD967EC4868D
.agents/skills/ceox-jira-governance/references/company-core.md FBC4F3982EB518D6B9704993E6748D4B55C035F06F1CD4BC33AEFFE9ED38A445
.agents/skills/ceox-jira-governance/references/conflict-escalation.md 65BC8AD5816F54D138C88498A1656D0856400745AA0775233553F0E73DD47513
.agents/skills/ceox-jira-governance/references/labels-and-fields.md 4B27B793BA1CB57A5B7D906BE05ACB10BED9E8E6401515BF7D4FEFECFCA3DC97
.agents/skills/ceox-jira-governance/references/lifecycle-reconciliation.md 77D28288C2D01CBBC65CBC0845942F6B9CDA55F1FC10A25C6A171FC53844A0BC
.agents/skills/ceox-jira-governance/references/project-bootstrap.md 6DD50EADAD7A989322A2E313437BA49C3C558693D99D83B23145E6F6ED9EBB0E
.agents/skills/ceox-jira-governance/references/project-profile.md CE9FAAC8C39F692D5F9646D93E7FE6C2949EFA9450DFB6E69A4BEDDCBF953021
.agents/skills/ceox-jira-governance/references/workflow-and-transitions.md C194C03422437196AAEE28093C879B0EF5FA020F210214EABA90BAA403E18C4B
.agents/skills/ceox-ticket-architect/SKILL.md 530749C11BABFCDE7A9AF14205A66AE7D5E056A0982E70581FD1A155DB00FD99
.agents/skills/ceox-ticket-architect/references/continuous-conformance.md DB10F46EC5E715DFC04EACCE1B4A793EEA5438468FE2F759C675DE16F1B8ECD8
.agents/skills/ceox-ticket-architect/references/coupled-change-and-ownership.md C429CD687C75D0A46F98808FCDA1F54E983D5B5066A320C36A815CB47674EA1A
.agents/skills/ceox-ticket-architect/references/graph-handoff.md 4C9BD520D7D54CC1220FFB77EBC1640F3D46CBA1E8579CD7DEFCC55919DBFE6F
.agents/skills/ceox-ticket-architect/references/placement-and-links.md FB5D13392064E8E9045065574FE6CF8E0321E5C9AE6FDDE5E3A27765C944B0F0
.agents/skills/ceox-ticket-architect/references/pre-implementation-requirement-verification.md 28BA4A5EE8310830AC66F400DE79838CBBD0EED5B930FFFA4D3AC15C7EA4F4BD
.agents/skills/ceox-ticket-architect/references/readiness-and-revision.md C3495F55BE9260898F72870A05A0F630FA880F9D51024CA6365474C23841E86E
.agents/skills/ceox-ticket-architect/references/requirements-and-readiness.md 2CB6DB5095E41005AC39E1F6A58BCD07227BC89D203F7084D070D2304477FEF7
.agents/skills/ceox-ticket-writer/SKILL.md 20CD4DB6C986BE6D4BDA6A7853CE2194D32B78756AED54C1ABAC96AE69981D8C
.agents/skills/ceox-ticket-writer/references/execution-reporting.md 6249D9DF4FBB6B648DEC340C955537B54F815A84BD0AB9060384EA05FFB4930F
.agents/skills/ceox-ticket-writer/references/issue-contracts.md 2008ECF2DA5AF88E223ACB42B9062E072957BEC9FBCF926FCDB99A88590308BE
.agents/skills/ceox-ticket-writer/references/test-case-contract.md B9A2146BCAB055884ABBDC6C92D32160D8EF1E48C9B5E2228462CE52FB3CCF2D
```
```
