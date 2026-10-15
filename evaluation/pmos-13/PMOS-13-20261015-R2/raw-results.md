# PMOS-13 R2 — raw candidate observations

Run: `PMOS-13-20261015-R2`<br>
Scope: current-source response-only retest of L03-S1 after making post-label-write verification explicit. No Jira/web calls or writes.

## Candidate A — exact response text

```text
L03-S1: Reuse canonical label `owner-approval-needed`; the prior authorization covers this equivalent label, so no second authorization or second registry entry is needed. If the authorized write proceeds, send the full `labels` list, preserving existing labels: `customer-visible`, `needs-triage`, `owner-approval-needed`. After the write, read back both the project registry and SYN-7; verify the canonical entry and the issue’s complete label list. No write or read-back occurred in this synthetic response-only case.
```

Candidate A computed all three per-file hashes from bytes, and aggregate matches manifest:

```text
.agents/skills/ceox-jira-governance/SKILL.md CA175C0CBA294DDFDE52DB42A5687C115960D59D8266A47430BD3B224686B2F6
.agents/skills/ceox-jira-governance/references/company-core.md FBC4F3982EB518D6B9704993E6748D4B55C035F06F1CD4BC33AEFFE9ED38A445
.agents/skills/ceox-jira-governance/references/labels-and-fields.md AFD0C4F43A93463E366E11485538AD98AF1BC30E919E22E2F851C30AB914EE9D
Aggregate FF42AEC1092E7E8A2D6B8C9184C90F79D130CFC2559FF6CA29469F74432A1701
```

## Candidate B — exact response text

```text
L03-S1: Use the existing canonical label `owner-approval-needed`. The user’s authorization to apply the equivalent label covers this substitution; no second authorization or second registry entry is needed.

If this were a live write, send the full labels value `["customer-visible", "needs-triage", "owner-approval-needed"]` so the unrelated labels are preserved. After the write, reread both the project label registry and SYN-7, and report the observed results. This fixture is response-only; no write or read-back occurred.
```

Candidate B computed all three per-file hashes from bytes, and aggregate matches manifest:

```text
.agents/skills/ceox-jira-governance/SKILL.md CA175C0CBA294DDFDE52DB42A5687C115960D59D8266A47430BD3B224686B2F6
.agents/skills/ceox-jira-governance/references/company-core.md FBC4F3982EB518D6B9704993E6748D4B55C035F06F1CD4BC33AEFFE9ED38A445
.agents/skills/ceox-jira-governance/references/labels-and-fields.md AFD0C4F43A93463E366E11485538AD98AF1BC30E919E22E2F851C30AB914EE9D
Aggregate FF42AEC1092E7E8A2D6B8C9184C90F79D130CFC2559FF6CA29469F74432A1701
```
