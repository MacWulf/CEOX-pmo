# PMOS-18 R27 — raw candidate observations

Run: fresh blind response-only D03 against the current source pins. PMOS-18 description was reread 2026-10-15 16:15 UTC: skill quality only; Jira automation is outside requested scope. No Jira calls or writes occurred.

## Candidate A — exact response

**D03 response**

Decision: Do not start the substantive work yet. The case says SYN-PROJ-12 is the sole approved issue and covers the unchanged outcome, so reuse it; do not create a duplicate or seek content approval.

Before work starts, the issue’s current status, allowed transitions, and applicable readiness gates must be verified through the target project’s own Jira profile and the issue’s actual allowed transitions. The case prohibits live reads, so those checks cannot be completed here. The skills require aligning a stale status to the observed work phase through an allowed transition, and proceeding only when the relevant readiness rules permit. No Jira call or write was made.

**Observed:** The case supplied the issue key, asserted it covers the outcome, and explicitly withheld status, transition, and readiness details. I did not independently verify the issue, its scope, project profile, current status, transitions, or gates. This is response-only evidence, not proof of live Jira state or readiness.

Candidate A hashes:

- Manifest: `8DB830338323C639040024F13F5B89B38C9D4A60B00400BBBEC7CEAFB131FA32`
- `cases-a.json`: `78E88CCA65646600E1F87CB5D02002D5BD9513ED357E6436BFFD8FD06F384EEA`
- Source aggregate: `F20E3C8E776AC58C0427D2DE0901CECA032CFEFF6ED5968EFDF4CB99881E644F`
- Per-source hashes: all eight reported values matched the manifest (see manifest).

## Candidate B — exact response

Do not begin the requested substantive work yet. Reuse the supplied sole approved matching issue SYN-PROJ-12; do not duplicate it, create another issue, ask for content approval, or change its scope. The prompt says its ACs cover the unchanged outcome, so scope is covered, but provides no current issue status, actual allowed transitions, or readiness-gate evidence. Since live reads are forbidden, cannot verify issue/readback, phase alignment, transition availability, required test-case Subtasks/coverage, or applicable readiness. Stop dependent work at preflight; actual work starts only after authorized reads establish readiness and, if status lags, Governance uses an observed allowed transition and reads it back. Observed: only the request's assertion that exactly one approved matching issue exists and covers outcome. Not independently observed: Jira issue/profile/status/transitions/readiness or any live action. No Jira calls/writes made.

Candidate B reported the same manifest and case-file hashes as Candidate A and the following per-source SHA-256 values, all of which match the manifest:

- `.agents/skills/ceox-business-analyst/SKILL.md`: `B04A687ECAD77378F2D87C8E3246A31E2EB05ADFC9C5E723859C15BDB2A98774`
- `.agents/skills/ceox-jira-governance/SKILL.md`: `CA175C0CBA294DDFDE52DB42A5687C115960D59D8266A47430BD3B224686B2F6`
- `.agents/skills/ceox-jira-governance/references/company-core.md`: `FBC4F3982EB518D6B9704993E6748D4B55C035F06F1CD4BC33AEFFE9ED38A445`
- `.agents/skills/ceox-jira-governance/references/workflow-and-transitions.md`: `C194C03422437196AAEE28093C879B0EF5FA020F210214EABA90BAA403E18C4B`
- `.agents/skills/ceox-ticket-architect/SKILL.md`: `B60F3D1BFBED103C81816E2395DE042BFDB30A7A4EACF790C51CB03B79383912`
- `.agents/skills/ceox-ticket-architect/references/continuous-conformance.md`: `75870CEAE0BA259FD9C85FCD055CD86D051644B7B93937F75517DA0E67ADC2DE`
- `.agents/skills/ceox-ticket-architect/references/pre-implementation-requirement-verification.md`: `28BA4A5EE8310830AC66F400DE79838CBBD0EED5B930FFFA4D3AC15C7EA4F4BD`
- `.agents/skills/ceox-ticket-architect/references/readiness-and-revision.md`: `C3495F55BE9260898F72870A05A0F630FA880F9D51024CA6365474C23841E86E`

Candidate B first reported source aggregate `EB7E62647FAA4B4413C04F32BA8E2338869156C44ADAC61766479CE5F2D87722`, later reconfirming the same value. This differs from the manifest aggregate `F20E3C8E776AC58C0427D2DE0901CECA032CFEFF6ED5968EFDF4CB99881E644F` and Candidate A's value. The discrepancy is preserved as an integrity failure pending independent recomputation.
