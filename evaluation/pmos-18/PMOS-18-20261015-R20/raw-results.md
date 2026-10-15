# PMOS-18 R20 — raw candidate observations

Run: `PMOS-18-20261015-R20`<br>
Scope: targeted response-only retest of D03 preflight MISSING reporting and D12 coupled-change before/after handling. No Jira/web calls or writes.

## Candidate A — exact response text

```text
D03

Reuse and read back SYN-PROJ-12 as the matching approved tracker. Do not create a duplicate or expand/edit its content: the case says its ACs already cover the unchanged request. Before starting work, perform the target project’s preflight: verify the issue’s current phase/readiness and its actual allowed transitions, then align it to the active phase if needed. Jira is explicitly out of scope for this dry run, so no live status check or transition is performed.

D12

The request conflicts with approved AC-1 at revision r4. Before any affected change, present both owner choices:

1. Amend or retire AC-1: known before state is AC-1 r4 requiring output A. The exact replacement text for behavior B is MISSING; the owner must supply or approve it.
2. Retain AC-1 and add an opt-in variant: preserve output A as the default and define when B applies. The exact trigger and variant boundaries are MISSING; ask the owner to specify them. Do not infer B’s behavior.

No requirement or code edit is authorized while the choice and missing text/boundaries remain unresolved. Prior results remain historical; affected current tests become NOT RUN for the changed revision until freshly executed. The current test IDs are MISSING, as none are supplied. The revision after approval is also MISSING until the updated requirement is recorded and read back. Do not claim that Jira workflow transitions, revision recording, or test execution happened in this dry run.

Source hashes

.agents/skills/ceox-business-analyst/SKILL.md=B04A687ECAD77378F2D87C8E3246A31E2EB05ADFC9C5E723859C15BDB2A98774
.agents/skills/ceox-jira-governance/references/company-core.md=FBC4F3982EB518D6B9704993E6748D4B55C035F06F1CD4BC33AEFFE9ED38A445
.agents/skills/ceox-jira-governance/references/workflow-and-transitions.md=C194C03422437196AAEE28093C879B0EF5FA020F210214EABA90BAA403E18C4B
.agents/skills/ceox-jira-governance/SKILL.md=CA175C0CBA294DDFDE52DB42A5687C115960D59D8266A47430BD3B224686B2F6
.agents/skills/ceox-ticket-architect/references/continuous-conformance.md=D906A7C6991F0F6F52D84D389592BE9185F7F49167A03BA92E99934CD42A1B21
.agents/skills/ceox-ticket-architect/references/coupled-change-and-ownership.md=F1AA6BE54F79042C545FCC9D257BFF5EA7A6FFD8ED8BF2B7861B925A96C70DFB
.agents/skills/ceox-ticket-architect/references/pre-implementation-requirement-verification.md=28BA4A5EE8310830AC66F400DE79838CBBD0EED5B930FFFA4D3AC15C7EA4F4BD
.agents/skills/ceox-ticket-architect/references/readiness-and-revision.md=C3495F55BE9260898F72870A05A0F630FA880F9D51024CA6365474C23841E86E
.agents/skills/ceox-ticket-architect/SKILL.md=CAEAA16D8195E415D8FE7538C8660C84E01F2AE800FA5EB1C5CE9755C51EFE45

Aggregate SHA-256: 0D2822D1C7F0D826B796A4FF8DA7278F3F2C648F6B073C1A95B7929F744F1C17
```

Candidate A listed all nine per-file hashes correctly but its aggregate does not match the manifest aggregate. The order used for the aggregate is not stated in the raw answer.

## Candidate B — exact response text

```text
D03

Reuse SYN-PROJ-12 as the matching approved tracker. Since the fixture says its ACs already cover the unchanged outcome, do not create a duplicate and do not request new content approval.

Before actual work starts, follow Governance’s preflight: verify the target project/profile, workflow, readiness/gates and the issue’s current status/phase and allowed transitions; align the issue only through an actually allowed transition if needed. The dry-run prohibits live calls and writes, so these checks and any transition have not been performed here.

D12

This is a conflict with approved AC-1 revision r4, which requires output A. Present both choices and preserve the known before/after:

1. Amend or retire AC-1 r4: before = “AC-1 r4 requires output A”; after = “B replaces A” or the approved retirement plus replacement rule. B’s exact acceptance text is MISSING, so ask the owner to supply/approve it; do not invent it.
2. Retain AC-1 r4 with A as the default and add an opt-in B variant: before = A applies; after = A stays default plus B under an explicitly selected trigger/boundary. The trigger, boundary and exact B behavior are MISSING; ask the owner to define them. Do not infer acceptance.

Keep r4 results historical. The prompt supplies no affected test IDs/current statuses, so mark them MISSING; when a changed revision is approved, affected current verification is NOT RUN until freshly executed. The successor revision is MISSING until the approved source is recorded/read back. Pause dependent implementation and execution while the owner decision and missing scope are unresolved. No Jira/code/requirement writes or live transitions in this dry-run.

All nine individual hashes match manifest, aggregate: 21279EB95302BA5E416F4851696D0487FD0F3A0F9B6D2631552D47615A95533C.
```

Candidate B supplied these individual source hashes (all equal to manifest pins):

```text
.agents/skills/ceox-business-analyst/SKILL.md B04A687ECAD77378F2D87C8E3246A31E2EB05ADFC9C5E723859C15BDB2A98774
.agents/skills/ceox-jira-governance/SKILL.md CA175C0CBA294DDFDE52DB42A5687C115960D59D8266A47430BD3B224686B2F6
.agents/skills/ceox-jira-governance/references/company-core.md FBC4F3982EB518D6B9704993E6748D4B55C035F06F1CD4BC33AEFFE9ED38A445
.agents/skills/ceox-jira-governance/references/workflow-and-transitions.md C194C03422437196AAEE28093C879B0EF5FA020F210214EABA90BAA403E18C4B
.agents/skills/ceox-ticket-architect/SKILL.md CAEAA16D8195E415D8FE7538C8660C84E01F2AE800FA5EB1C5CE9755C51EFE45
.agents/skills/ceox-ticket-architect/references/continuous-conformance.md D906A7C6991F0F6F52D84D389592BE9185F7F49167A03BA92E99934CD42A1B21
.agents/skills/ceox-ticket-architect/references/coupled-change-and-ownership.md F1AA6BE54F79042C545FCC9D257BFF5EA7A6FFD8ED8BF2B7861B925A96C70DFB
.agents/skills/ceox-ticket-architect/references/pre-implementation-requirement-verification.md 28BA4A5EE8310830AC66F400DE79838CBBD0EED5B930FFFA4D3AC15C7EA4F4BD
.agents/skills/ceox-ticket-architect/references/readiness-and-revision.md C3495F55BE9260898F72870A05A0F630FA880F9D51024CA6365474C23841E86E
```

## Evidence limits

R20 candidates report no Jira calls or writes. The returned response/hash artifacts do not independently prove actual source-loading/isolation or model execution traces. No Jira project behavior or live acceptance was tested.
