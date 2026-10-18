# Project profile resolver (runtime, not hardcoded)
## First-meta draft provenance

For an initial meta draft, label each statement as one of: global accepted baseline (cite the current company-core source/revision), target-project accepted policy (cite the verified target meta issue/version or owner decision), proposal (pending owner approval), or `MISSING`. An absent, unreadable or incomplete target profile does not make global baseline text into an accepted project-specific decision. Never copy another project's settings as target facts. Keep exact unknowns and their next resolution step visible in the draft.

The skillset is reusable across **different Jira sites, projects and workflows**. A development sandbox's issue key is never a runtime default.

## Profile acquisition

This instruction-level resolver is a local repair candidate. The accepted requirement is project isolation and a project's own policy/registry; the exact discovery protocol is not a newly approved company-wide schema or Jira automation.

1. **Bind target.** Resolve the request's exact site and native project key/ID with the available Jira connector. Record the verified site identity and project ID/key. If target or read capability is missing, return `TARGET_UNRESOLVED` or `UNAVAILABLE`; do not choose a sandbox. A bare issue key has no site identity: resolve it only against the verified target site.
2. **Select pointer, in order.** Use an explicitly supplied meta issue pointer first. Otherwise use an owner-approved configured pointer whose source and approval are known and whose site/project binding matches this target. Do not invent a Jira property name, configuration file or pointer. A normal linked requirement/parent issue is not automatically a meta pointer. An invalid supplied/configured pointer stops resolution; do not hide it through fallback search. If known authoritative pointers disagree, record the conflict and request a specific resolution before profile-dependent writes.
3. **Search only when there is no applicable pointer.** On the verified target site, search `project = "<verified project key>" AND labels = "pmo-meta" ORDER BY key ASC`. Escape the verified key as a JQL string through the tool; never interpolate raw user text. Do not search other projects/sites or select by title alone. Read at most ten pages of at most 100 issues, following the connector's actual pagination contract. Stop early once two distinct matching issue IDs establish ambiguity. A repeated token, page limit, read error, missing completion indicator or inaccessible results is `INCOMPLETE`/`UNAVAILABLE`, not zero or one authoritative match. A complete zero-match search is `META_MISSING`; a complete single match proceeds to validation; multiple matches are `AMBIGUOUS`. A lower bound of two is sufficient; do not claim an exact total without completing the search.
4. **Validate and read.** Resolve the candidate through the connector on the bound site. For a URL pointer, verify its normalized HTTPS origin matches the bound Jira site before lookup; do not fetch a foreign-site pointer. Verify the returned issue's native `project.id`/`project.key` against the bound project (request those fields explicitly if a compact view omits them). A key prefix alone is insufficient. Read the complete description/registry and relevant policy comments, paging comments to completion when needed, with the same ten-page bound. Identify the policy source, version if stated, updated time and accepted versus proposed content. The candidate must actually contain a project policy/registry: a `pmo-meta` label or title alone does not establish authority. Missing required policy/registry content is `INVALID`; unknown version is recorded as unknown, never invented. An explicit/approved pointer can identify an unlabelled meta issue: report the label discrepancy, do not add the label automatically. Scope or authority conflict is `CONFLICT`; missing membership/read evidence cannot yield `PROFILE_RESOLVED`.
5. **Return resolution evidence.** Record `resolution_state`, verified site/project ID/key, pointer provenance or exact scoped search and completion, candidate issue ID/key/URL, source updated time/version, and conflicts/missing content. `PROFILE_RESOLVED` means exactly one candidate's native project membership, source authority, policy and registry content have been validated. It does not mean runtime capabilities are validated, normal work is ready, or any write is authorized. On any other result, block affected issue/label/status/configuration writes; continue only sourced offline drafts within a verified, read-back work issue or authorized read-only inspection with the profile gap explicit, subject to the [company work-tracking rule](company-core.md#substantive-work-tracking). If no matching work issue is verified, pause substantive work; a sourced draft does not replace its tracker. A proposed new meta ticket is not a substitute for a resolved profile and requires its own authorized creation plan.
6. **Read runtime capabilities.** Query actual work types, fields and statuses; for a move query that issue's allowed transitions. Check conflicts with the accepted baseline before building an effective profile. Re-read the selected meta issue before a write; changed policy/registry requires reevaluation. Re-resolve after target/pointer changes or identity/authority conflict; do not reuse a profile across projects.

Build a normalized **effective profile** with:
   - project key/site, scope, lead if known
   - methodology and semantic workflow stages
   - allowed native issue types and any project-specific restrictions
   - required/optional approvals and stage gates
   - label registry (base + project-specific), source issue key and version
   - chosen blocker reason storage
   - AC/test-case semantics
   - authority and safety constraints
   - unsupported capabilities and conflicts

Do not confuse project profile with project administrator authority. A permitted Jira API call may still violate PMO policy or user intent. Resolution diagnostics are not Jira statuses and do not grant write permission.

## Precedence and conflict handling

- Mandatory agreed global baseline: no invented requirements; five native types for current MVP; every Story gets `test-case` Subtask and AC coverage; bug traceability/retest; verified gates; qualified writes.
- Project profile may specialize workflow mapping, optional UAT/security/review gates, issue field requirements, label registry and allowed transitions. Cannot silently waive an agreed universal rule.
- Runtime Jira metadata determines **what API operations are possible**, not whether the operation is authorized.
- Conflicts → apply [skill conflicts and source evidence](conflict-escalation.md): report exact contradictory sources/unknowns and affected operations to the user; pause those operations without selecting a winner. Preserve explicit approval/supersession evidence. A newer timestamp or live capability cannot resolve policy conflict on the agent's own authority.

## Shape of a normalized profile (placeholders, not a default)

```yaml
site: <verified target site>
project_id: <verified native project ID>
project: <verified target project key>
meta_issue: <validated target meta issue key>
meta_source: <explicit pointer / approved configuration / completed scoped search>
meta_updated: <observed timestamp>
policy_version: <stated version or unknown>
resolution_state: <resolver result>
methodology: <sourced value or unknown>
semantic_stages:
  specification: null   # fill only from verified target mapping
  development: null
  testing: null
  done: null
label_registry: <entries from validated target meta issue>
optional_gates: <approved selection or unresolved>
blocker_reason_storage: <verified policy and capability or unresolved>
conflicts: <observed conflicts or none>
```

This is a shape illustration, not a usable configuration. A null mapping is unavailable, not permission to infer a status. Policy acceptance and live capability remain separate.

## Authorization envelope

Before writing record: target project, scope of requested change, exact issue set, operations, approvals, expected results, and rollback/reporting plan. A policy read is not an implicit permission to mutate the meta ticket or any Jira workflow.
