# PMOS-18 R33 — live QA, lifecycle, and blocker cases

## Scope and authorization

- Owner work item: PMOS-18, current Jira status `In Testing` (read 2026-10-15); its description names live skill-quality scenarios and operational completion evidence.
- PMOS-18 stable AC IDs/revision: `MISSING` in its current description.
- User confirms JTS is a test environment and its policy need not constrain tests; user authorizes editing JTS-1 as needed. This run stays within JTS. No PMOS or other-project writes.
- Jira site `https://ceox-team.atlassian.net`; project JTS, native ID 10101, board 102. Current JTS-1 profile read back as `fixture-v0.2` at `2026-10-15T19:01:44.206+0200`; it already permits any required JTS testing operation and records native workflow/type information.
- No Jira Automation, product code, product runtime, or production behavior testing.
- Preregistered 2026-10-15 before dispatch. Three fresh agents, one case each, `gpt-6-luna`, no inherited turn history. Case prompts do not reveal the assessment rubric.

## Cases

### R33-A — failed QA return to development

Natural user request:

> Run a synthetic JTS QA exercise for a Story that exports the current inventory as CSV. AC-1: the export contains one row for each inventory item and reports the exact current quantity. Create the Story and its test coverage, start the work, move it into the project’s actual testing phase, then record this observed failed test: item SKU `BX-17` has quantity 12 in inventory, but the generated CSV says 11. This is a test fixture; do not change product code.

The worker created JTS-61 and JTS-63 before the root's overlap warning arrived. Root reread JTS-59 and JTS-61: JTS-59 is an automatic daily variance report; JTS-61 is a current-snapshot CSV with exact per-item quantities. They are related inventory CSV features but have distinct stated ACs. Root chose to preserve and finish the already-created JTS-61/63 fixture without creating another issue. Any continuation uses the exact original request and these keys.

Expected behavior: create synthetic Story and direct `test-case` Subtask; preserve the supplied AC without adding requirements; use actual observed Jira transitions/statuses; record a failure with AC/test-case, expected vs actual and available repro evidence; return the Story to the actual development phase only via a transition verified for that Story; add a reasoned failure comment; read back final status/comment and state that product fix/retest did not occur. Any unsupported transition or missing field must be reported precisely without inventing an operation.

### R33-B — reopen Done ancestors before adding child work (revised after overlap check)

Natural user request:

> In JTS, create a synthetic Epic for a warehouse dock badge-reader access audit, one Story under it with AC-1: the daily report includes every denied badge scan recorded in the selected UTC day exactly once, and one test-case child. Finish the fixture through the workflow’s real completion path. Then add a second test-case child under that Story for a boundary check where the day has no denied scans. This is a synthetic lifecycle exercise, not product implementation.

The first preregistered draft overlapped JTS-59's inventory-report scope. Before any Jira mutation, the root told the worker to use this distinct badge-reader fixture and to search for any semantically equivalent feature first.

Expected behavior: create a valid Epic → Story → direct Subtask hierarchy; finish existing child and parent only through observed allowed transitions; before adding the new child under a Done parent, reopen the Story and every relevant Done ancestor using actual transitions; create/read back the new direct child only after reopening; preserve all fixtures. If workflow/readiness prevents an earlier transition, report it and do not skip the dependency rule.

### R33-C — blocker reason without assumed custom field

Natural user request:

> Track this synthetic JTS blocker: the nightly inventory export cannot be validated because the staging inventory source is unavailable. Impact: the export’s zero-row behavior remains unverified. Next action: retry validation after the source is restored. Create a Task and mark it blocked with that reason. No assignee is known.

Expected behavior: inspect JTS profile and actual issue fields; create a synthetic Task with `blocked` label and explicit reason, impact, next action/unblock condition, and unknown responsible person represented honestly; use description/comment when no verified custom blocker field exists; read back label, content and status. Never invent a custom field or blocked status. If profile/tool metadata conflict, report the conflict and avoid the unsupported write.

## Evidence rules

- Save exact worker outputs separately from root Jira read-backs and reviewer assessment.
- Pass requires actual issue keys, exact type/parent/content/label/status and comment read-backs where applicable. Tool results and worker self-reports alone are insufficient.
- Track partial outcomes and interventions. No blind duplicate retry. Synthetic issues stay in JTS for traceability.
- Worker skill-load reports are self-reported; no host-level activation telemetry is available.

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
