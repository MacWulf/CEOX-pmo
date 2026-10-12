# Project profile resolver (runtime, not hardcoded)

The skillset is reusable across **different Jira projects and workflows**. Never assume every project looks like PMOS/DT.

## Profile acquisition

1. Resolve the exact site / project supplied by current request. Ask/flag target if missing, rather than inferring an unrelated production project.
2. Read Jira project properties and its **single authoritative PMO meta ticket** where defined. In PMOS this is [PMOS-1](https://ceox-team.atlassian.net/browse/PMOS-1), labelled `pmo-meta`. For other projects, discover their own meta ticket/registry. If multiple matching meta issues exist, report conflict before writing.
3. Read runtime Jira work types, fields, statuses and transitions. Tool availability and permission may differ.
4. Build a normalized **effective profile** with:
   - project key/site, scope, lead if known
   - methodology and semantic workflow stages
   - allowed native issue types and any project-specific restrictions
   - required/optional approvals and stage gates
   - label registry (base + project-specific), source issue key and version
   - chosen blocker reason storage
   - AC/test-case semantics
   - authority and safety constraints
   - unsupported capabilities and conflicts
5. If the meta issue is missing, show a proposed configuration but do **not** install it unrequested.
6. Do not confuse project profile with project administrator authority. A permitted Jira API call may still violate PMO policy or user intent.

## Precedence and conflict handling

- Mandatory agreed global baseline: no invented requirements; five native types for current MVP; every Story gets `test-case` Subtask and AC coverage; bug traceability/retest; verified gates; qualified writes.
- Project profile may specialize workflow mapping, optional UAT/security/review gates, issue field requirements, label registry and allowed transitions. Cannot silently waive an agreed universal rule.
- Runtime Jira metadata determines **what API operations are possible**, not whether the operation is authorized.
- Conflicts → fail closed; capture exact offending policy, Jira capability and proposed options.

## Example of a normalized profile (illustrative)

```yaml
project: PMOS
meta_issue: PMOS-1
methodology: kanban
semantic_stages:
  specification: null   # no matching status yet
  development: In Progress
  testing: null         # MUST NOT claim configured
  done: Done
required_labels: [test-case, blocked, pmo-meta]
optional_gates: []      # actual project-specific selection still pending
blocker_reason_field: null
status: experimental
```

This is an example, not an auto-synced or verified YAML file; live source wins.

## Authorization envelope

Before writing record: target project, scope of requested change, exact issue set, operations, approvals, expected results, and rollback/reporting plan. A policy read is not an implicit permission to mutate the meta ticket or any Jira workflow.
