# CEOX PMO architecture

## Rationale

The source [teleprompter-pmo](https://github.com/MacWulf/teleprompter-pmo) has useful behaviors: discover before questions, evidence-based conformance, idempotent backlog placement, typed contracts, parent/child readiness, AC testing, and human decisions at required approval gates. The old Linear-specific labels, Project/Initiative objects, exact statuses and MCP calls do **not** belong in a reusable CEOX/Jira skillset.

## Layers

```text
 User intent
     |
 Company PMO core (agreements, proof, gates)
     |
 Project profile resolver (target Jira PMO meta issue)
     |
 +--------------------------+
 | ceox-business-analyst    |
 | ceox-ticket-architect    |
 | ceox-ticket-writer       |
 +--------------------------+
     |
 ceox-jira-governance (Jira adapter and guardrails)
     |
 Live target-project Jira metadata + actual MCP tools
```

Business Analyst shapes the brief; Ticket Architect places and decomposes; Ticket Writer composes type-specific bodies and previews writes; Governance resolves workflow, field, label, and permission reality. The profile resolver applies to **any authorized project** with different workflow mappings without silently copying PMOS's current states.

All four skills route meta acquisition through the same [target-bound resolution protocol](../.agents/skills/ceox-jira-governance/references/project-profile.md#profile-acquisition): explicit pointer, approved target configuration, then bounded target-project search. Native site/project membership and policy content must be verified. Missing, ambiguous or incomplete resolution permits sourced drafts but blocks profile-dependent writes. This is an instruction-level candidate, not an executable resolver service or Jira automation.

The shared [company core](../.agents/skills/ceox-jira-governance/references/company-core.md) lives inside the Governance skill resources. Runtime skills do not load sandbox history from the repository decision register or depend on its AGENTS file. Historical experiments and project snapshots are retained in the [pre-cleanup archive](https://github.com/MacWulf/CEOX-pmo/tree/archive/pre-production-cleanup-20261017); target policy and write scope are resolved independently. The four skills still form a cooperating bundle; standalone deployment remains a separate packaging concern.

## Data contracts

1. **Brief:** project, source, context, business value, current/desired states, scope, candidate `AC-n`, NFR relevance, decisions and gaps.
2. **Proposed ticket graph:** [ceox-graph/1 handoff](../.agents/skills/ceox-ticket-architect/references/graph-handoff.md), including native hierarchy, genuine links, source/AC revisions, coverage, separate readiness checks, coupled amendments/reopen intent, questions, operation journal and verified local-to-real keys. Structural validation does not grant write authorization or development readiness.
3. **Body proposal:** type-specific Markdown, evidence/source, `MISSING:`, test scenarios, test-execution status separate from test design.
4. **Mutation plan:** exact issue identifiers and operations, before/after, required authorization, risk and rollback approach.
5. **Execution result:** actual Jira keys and verified fields, tool errors/partial writes, no fabricated outcomes.
6. **Continuous change record:** shared [development conformance protocol](../.agents/skills/ceox-ticket-architect/references/continuous-conformance.md), with stable change IDs, exact source/before/after, classification, affected AC/revision, decision provenance and separate proposal/write/implementation/verification facts. Checkpoints at start/resume, new intent/decision, material diff/test change and completion reuse verified identities. Existing discovery and lifecycle contracts remain authoritative for their respective decisions.

## Important Jira distinctions

- Jira project is the container; Epic/Story/Task/Bug/Subtask are actual work types.
- Bug can be linked to Story/AC but is **not a native Story child**.
- Test Case is a Story's **Subtask labelled `test-case`**; no separate type.
- Blocked uses `blocked` label + reason, not a mandatory new status.
- Hierarchy can create closure conditions, but Jira may not natively enforce them. Agents must validate/execute supported transitions; no inference from status list to transition legality.
- A Story can be drafted without fully approved ACs, but is not **Ready** without evidence and test coverage.
- A target project's custom field schema and optional quality gates must be discovered.

## Design constraints

No secrets committed. No mandatory Confluence dependency. No fake status transitions. Read-only by default; dry-run before issue content/configuration writes. During explicitly authorized Jira work, status follows verified phase through actual transitions without per-move confirmation; target-policy human approval gates still apply. No project-specific custom API assumptions. Authorization is always scoped to the target site/project; another project's sandbox policy grants no permission.

## Known operational risks

- Agent does not actually choose repository-local skill when a global legacy skill exists.
- Label registry concurrency and duplicate meaning.
- Misclassified defect or missing source requirement.
- Incomplete AC → scenario traceability.
- New child in Done parent without supported reopen transition.
- Writing Jira comments/status with only project-level statuses (not issue transitions).
- Unapproved or fabricated custom field ID.
- Partial failure after parent/subtask or registry writes.

Mitigate through real tool discovery, verification reads, negative tests, and reporting partial writes.
