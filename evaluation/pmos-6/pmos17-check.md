# PMOS-17 criterion-scoped verification — 2026-10-13

Owner requested checking whether PMOS-17 is already solved, noting that legacy Jira skills are inactive. Scope remains the approved PMOS-6 work and PMOS-17's actual current definition of Done. Lead: repository-local Governance; all four entrypoints were read for this verification, not to initiate discovery or author new requirements.

## Written Done criteria versus evidence

| PMOS-17 criterion | Evidence | Result |
| --- | --- | --- |
| All four repo-local SKILL.md paths proven | Fresh root reads and SHA-256 identities of `.agents/skills/ceox-business-analyst/SKILL.md`, `ceox-ticket-architect/SKILL.md`, `ceox-ticket-writer/SKILL.md`, `ceox-jira-governance/SKILL.md`; current host catalog resolves all four to the repository skill root | PASS |
| Uninvoked old global Jira skills do not influence this experiment | All nine named original active folders absent; current supplied host catalog contains none of them; observed root/fresh-worker source loading uses CEOX files and no legacy Jira manifest | PASS within observed experiment |
| Preserved MCP capacity | Site-bound Atlassian reads PMOS-17 and PMOS-1 with native membership `10100`/PMOS; Jira read/transition/comment capabilities available; local global MCP names retained, including jiraDelivery for its original site | PASS for required Jira capability |
| No global skill deletion needed | Nine archive directories retained outside active discovery; no skill move/deletion/config change during verification; previous 60-file archive hash check preserved | PASS |

## Method and boundaries

Current root verified PMOS-17 native identity, full unchanged task/DoD, native parent PMOS-6, zero native subtasks and only `Relates` associations. PMOS-28 remains an open related Bug; a Relates link is not a prerequisite or required native child. It does not automatically block these four criteria. PMOS-33 association is Done.

Current read-only PMOS-1 profile resolves to its own project, accepted semantic v0.2 and current four-state workflow. Two policy comments were returned completely and preserve owner acceptance/publication provenance. Local project config has four CEOX enable entries and no old disabled-skill entries; global workspace trust is `trusted`. These are observed values. This check does not infer undocumented universal config precedence or claim that a config entry alone proves skill selection.

One fresh independent `gpt-6-luna`, `fork_turns=none` worker performs the same narrow source/profile/capability check, including source-path verification. The negative legacy control now tests absence from available catalog/active folders and exclusion from observed loading. No legacy skill is restored or invoked merely to simulate the historical coexistence condition.

The previous response-quality benchmark failures remain valid as their own evidence, chiefly PMOS-18 evaluation. They concern omitted QA/permission/label/process details after CEOX sources were read; they do not demonstrate legacy Jira skill takeover or invalidate source-path/availability evidence. All tests did in fact load current CEOX sources.

**Scope correction:** earlier preparation included unproven Desktop automatic selection and broader semantic behavior as PMOS-17 remaining gates. Its actual written DoD does not require proving every automatic selector decision or passing the entire PMOS-18 E2E suite. Those limitations remain honest, but must not be silently added to this item's acceptance. No AC/DoD change is needed or made for this correction.

[Sanitized root receipts](pmos17-check-receipts.json). [Independent fresh Luna review](luna-pmos17-check.md) and its [receipts](luna-pmos17-check.json) also PASS all four written criteria. No new human acceptance gate is stated for this completed Subtask; ongoing authorized PMOS-6 verification and the current target profile's automatic status rule apply.

Root recorded criterion evidence and scope correction in PMOS-17 comment `10170`. Actual transition `2` entered In Testing; a fresh transition read then exposed Done `3`. Closure executed, and independent issue read confirmed PMOS-17 **Done**, unchanged parent PMOS-6 and zero native subtasks. [Closure receipts](pmos17-closure.json). PMOS-6 remains active for required other work. No skill-source repair, global change, new Jira issue/description, other-project write, push or merge.
