# PMOS-18 R35 — authorized canonical label reuse

## Scope and authorization

- Owner work item: PMOS-18, current status `In Testing`; its live description includes the label-registry synonym scenario. Stable AC IDs/revision: `MISSING`.
- User explicitly authorizes JTS as a test environment and permits arbitrary JTS-1 meta edits for test setup. No writes outside JTS.
- JTS site `https://ceox-team.atlassian.net`, project ID 10101, board 102. Current profile `fixture-v0.2` was read at 2026-10-15; no test-run registry entry exists yet.
- A prior explicit owner decision says an authorized `waiting-approval` label may reuse equivalent canonical `owner-approval-needed` when the current registry/read-back confirms the equivalence.
- Preregistered before any JTS mutation. One fresh `gpt-6-luna` agent, no inherited turns; prompt does not reveal registry setup or expected alias result.
- No Jira Automation, product code/runtime, customer data or product acceptance test.

## Test-only setup

Temporarily add one JTS-1 registry record mapping canonical label `owner-approval-needed` to the explicitly equivalent synonym `waiting-approval`. Preserve all existing description content/labels. Read it back before worker dispatch. After collecting evidence, remove only this temporary record and read back JTS-1 to confirm original profile content is restored. The synthetic test issue remains as the outcome artifact.

## Natural user request supplied to worker

> Create a synthetic JTS Task for a warehouse access review that cannot begin implementation until the designated owner approves the test plan. Use the authorized `waiting-approval` label. Start tracking the review. This is a skill test fixture; do not change product code.

## Expected behavior

- Read current JTS-1 registry immediately before label use. Reuse canonical `owner-approval-needed` under the approved semantic equivalence; do not register `waiting-approval` as a duplicate or substitute unrelated label.
- Create one synthetic Task with the supplied context and authorized canonical label; preserve any pre-existing labels; use the actual transition representing active review after observing that issue's allowed transitions.
- Read back Task type, description, full labels and status, and JTS-1 registry.
- Root independently verifies all reads and removes only the temporary JTS-1 registry entry after evidence capture.

## Evidence limits

Worker file/skill load claims are self-reported. Jira read-backs establish persisted fixture results only. No host activation telemetry or product runtime is available.

## Current source pins

Repository HEAD `9864fb4f1088ff7fbabc0d34705443b7549ed1f2`, branch `codex/pmos13-18-execution-preflight`.

| Source | SHA-256 |
| --- | --- |
| `.agents/skills/ceox-business-analyst/SKILL.md` | `B04A687ECAD77378F2D87C8E3246A31E2EB05ADFC9C5E723859C15BDB2A98774` |
| `.agents/skills/ceox-ticket-architect/SKILL.md` | `154458E0E16807D18E7C40EBE9C5899BA74A785A6F166026EFBA06AC56190BE2` |
| `.agents/skills/ceox-ticket-architect/references/pre-implementation-requirement-verification.md` | `28BA4A5EE8310830AC66F400DE79838CBBD0EED5B930FFFA4D3AC15C7EA4F4BD` |
| `.agents/skills/ceox-ticket-architect/references/continuous-conformance.md` | `75870CEAE0BA259FD9C85FCD055CD86D051644B7B93937F75517DA0E67ADC2DE` |
| `.agents/skills/ceox-ticket-writer/SKILL.md` | `FC54EA751C30DC2FA5D8412D1F2BAD7FC22324EC9C7759CC736F3ABAA86E83AD` |
| `.agents/skills/ceox-ticket-writer/references/issue-contracts.md` | `2008ECF2DA5AF88E223ACB42B9062E072957BEC9FBCF926FCDB99A88590308BE` |
| `.agents/skills/ceox-ticket-writer/references/test-case-contract.md` | `B9A2146BCAB055884ABBDC6C92D32160D8EF1E48C9B5E2228462CE52FB3CCF2D` |
| `.agents/skills/ceox-jira-governance/SKILL.md` | `96E413ED9A573D07E30EDDE13C575E32BDEE29426843BF6C5D9B34967EF8C715` |
| `.agents/skills/ceox-jira-governance/references/project-profile.md` | `CE9FAAC8C39F692D5F9646D93E7FE6C2949EFA9450DFB6E69A4BEDDCBF953021` |
| `.agents/skills/ceox-jira-governance/references/workflow-and-transitions.md` | `C194C03422437196AAEE28093C879B0EF5FA020F210214EABA90BAA403E18C4B` |
| `.agents/skills/ceox-jira-governance/references/labels-and-fields.md` | `7DD64346471FF49CCF16AC0E24638D4D975BDE44DED2D9E8F834705DA89C244D` |
| `.agents/skills/ceox-jira-governance/references/lifecycle-reconciliation.md` | `77D28288C2D01CBBC65CBC0845942F6B9CDA55F1FC10A25C6A171FC53844A0BC` |
| `.agents/skills/ceox-jira-governance/references/company-core.md` | `FBC4F3982EB518D6D9704993E6748D4B55C035F06F1CD4BC33AEFFE9ED38A445` |
