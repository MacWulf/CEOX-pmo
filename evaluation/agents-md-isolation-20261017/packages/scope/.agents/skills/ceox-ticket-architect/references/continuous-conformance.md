# Continuous conformance and change tracking

Apply during authorized development, including informal wishes, questions expressing a real change intent, review feedback and implementation evidence. No explicit skill invocation is needed. A pure fact/status question creates no requirement record; unclear change intent gets one focused clarification, with no invented scope. The existing approved independent work can continue.

When a factual answer rests on approved scope, cite its governing requirement/AC/revision in the reply and distinguish documented scope from observed product behavior. Do not turn that citation into a new change record.

## Checkpoints and evidence

Check at work start, every new-session resume, each newly recognized expectation or owner decision, a diff/test change affecting AC output, scope, authorization or integration boundaries, and before declaring completion. Read the current authorized requirement/AC revision and the relevant backlog/specification; compare the actual code/diff/test evidence inspected. Record the checkpoint trigger, source revision, evidence identity and conclusion. Reuse unchanged source/evidence by verified identity; do not repeatedly scan unrelated backlog. An inaccessible or unobserved source is `MISSING`, never verified behavior.

Route settled comparison/placement to Architect, unresolved business intent to Analyst, exact authorized record/ticket operations to Writer, and target policy/status effects to Governance. Loading a downstream source is an observable action, not a presumed handoff.

Keep three evidence lanes separate:

- **Approved requirement/decision:** intended behavior.
- **Observed code/runtime/test evidence:** current reality.
- **Open Jira work:** planned change.

A plan does not prove implementation; implementation does not grant approval.

## Classify before affected execution

| Observation | Treatment |
| --- | --- |
| Approved expectation already covers requested behavior | Reuse the issue/AC; proceed inside the verified scope without another content-approval question. |
| Existing expectation covers part, but requested output/boundary changes | CR/extension: show exact before/after and affected issue/AC/revision; use the existing [requirement gate](pre-implementation-requirement-verification.md). |
| No matching approved expectation | New requirement: sourced, deduplicated proposal and exact approval before Jira creation/read-back and implementation. |
| New direction contradicts a live expectation | Use the [coupled old/new proposal](coupled-change-and-ownership.md); preserve both scopes until the owner settles retirement/amendment or an explicit retained variant. |
| Implementation violates an approved expectation | Evidence-backed implementation deviation: cite the AC and actual diff/result. Correct within already authorized scope when possible; no mandatory new ticket or renewed requirement approval. A separately proposed Bug needs expectation, evidence, valid ownership and write authorization. |
| Expected behavior or decisive evidence is missing | Documentation/evidence gap: identify the missing source and required clarification/remediation. Do not infer approval from code, invent an AC or assert a confirmed Bug. |

Classify against the owning outcome, not merely whether a new format/name appears in an AC: an added output format for an existing export is a partial extension/CR; a separate delivery capability with no matching owner may be new work. Cite what is covered and what changes. For an evidenced conflicting direction, actually present the coupled decision: new scoped work with exact old-AC retirement/amendment **or** a retained original rule plus a defined opt-in variant. A link to the coupling reference or an amendment-only suggestion does not present that choice. Unknown variant boundaries remain a question, never invented acceptance.

Check the persisted classification against the reply and the same owning outcome before saving; a correct prose explanation does not repair a contradictory `new requirement` record. For a conflict, explicitly show both choices even if one seems preferable. A pending change-record write is itself an affected operation: notify before saving it, while preserving storage authorization separately from acceptance approval.

An AC restricting an existing output applies to that output's owning capability. It does not alone establish that a separately proposed delivery capability is forbidden. Read the expectation's subject and scope: new work without a matching approved owner stays a sourced new requirement; an actual contradiction within the same governed behavior is a conflict. Do not invent a global prohibition from a narrow AC.

For a new requirement, CR, conflict or material implementation deviation, give a concise notice before further affected execution: **what is new/different; reference expectation/revision; affected outcome/work; required decision or correction**. Explain an implementation correction that can proceed under existing authorization. Pause only dependent unauthorized/conflicting work; continue safe independent approved work. A casual request is a source of intent, not approval of unseen drafted ACs. Previously exact-approved unchanged operations retain their authorization; do not ask again. Same-scope instruction conflicts use [conflict escalation](../../ceox-jira-governance/references/conflict-escalation.md), not autonomous policy repair.

Emit that notice to the user before the mutating tool call. A post-action reply, saved finding or later audit entry cannot establish advance notice. In batch execution, keep each case's notice before its own affected operation; an earlier case's summary does not notify the next case's deviation.

Use public assistant commentary for the notice. An agent-to-agent message alone does not prove user-facing delivery; a delegated notice needs a captured public message before the affected operation. Preserve actual chronology instead of inferring delivery from a worker's self-report.

Identify any already-active independent approved work explicitly when pausing the affected branch; continue it when execution is due. Do not start unrelated work merely to demonstrate that no broad pause occurred. A question-only reply does not itself revoke existing authorization.

## One durable record per authorized work scope

Before asking, writing or resuming, read the existing work-scope record and current sources. Use its stable local change IDs; search by request/source and affected expectation, not wording alone. Retain the same ID for clarification of the same decision. Allocate a new ID only for a different change. Factual questions and unchanged covered requests need no new change entry; their checkpoint can reference the existing scope. Never pass local IDs to Jira as real keys.

Use an existing authorized record location. Within authorized local development, retain the scoped record with the task's local audit/resumption artifacts; do not introduce external storage or Jira work merely to obtain persistence. If no durable location is authorized/available, show an inline pending draft and explicitly report `MISSING: durable storage`; do not call it persisted. A failed/partial write preserves actual success/failure and known keys, then reads back before retrying only missing operations. Follow Writer's [artifact lifecycle](../../ceox-ticket-writer/references/artifact-lifecycle.md).

Storage authorization and content approval are separate. An authorized local record can retain a **pending** proposal before the owner approves its acceptance. Do not call that storage unauthorized merely because the proposal is unapproved, or wait for Jira-content approval to save an already authorized local pending record. Verify the destination's actual authorization; an unavailable target Jira project blocks live Jira operations, not an independently authorized local record.

For authorized artifact writes, use explicit destination and payload parameters, then read back the actual target. In PowerShell use `-LiteralPath` and `-Value`: positional `Set-Content` binding can treat the payload as the path. A corrected target does not erase an earlier unintended write; preserve its actual outcome and resolve the affected artifact within authorized cleanup scope.

Likewise, approved acceptance and operation authorization are separate. An approval limited to recording exact content does not authorize implementation writes. Preserve the accepted decision and identify the missing operation authorization; reuse already authorized operations without another approval request.

Minimum record, in Markdown or JSON (portable semantics, no new Jira fields):

- Scope/site/project and record identity; current requirement source/revision and actual record revision.
- Change ID; exact source request/evidence; date/author only when known; original and requested/observed expectation; classification; affected issue/AC/revision; known impact.
- Decision `pending`, `approved`, `rejected`, `deferred` or `superseded`; actual provenance and approved exact content/operations. Preserve earlier decisions and supersession/conflict history. Elapsed time, an agent recommendation or a status move never supplies approval.
- Separate proposed operations, successful operations with actual read-back identity/content, failed/unknown outcomes, implementation evidence, and verification results/candidate/revision. An approved decision does not mean Jira-recorded, implemented or verified.
- Checkpoints with trigger, source/evidence identity, conclusion, affected vs independent work and unresolved next step. Append material history; avoid duplicate unchanged entries.

Before claiming a record complete, compare the saved entry to these minimum fields and read it back. Unknown impact, affected AC/revision or operation outcome is explicitly `MISSING` with the needed next step; do not omit the field or fabricate an identifier. New proposed acceptance has a stable local owning ID/revision until real Jira creation/read-back; do not silently replace classification or erase the pending/approval history when a later owner decision arrives.

For a JSON record, run the bundled [completeness validator](../scripts/validate_change_record.py): `python <architect-folder>/scripts/validate_change_record.py <record.json>`. It detects omitted impact, unscoped AC/revision, duplicate change IDs, unsupported approval claims and missing operation receipts. Correct actual omissions using known sources or explicit MISSING, preserve existing decisions/history, read back and rerun before reporting the record complete. A failed check means incomplete tracking, not authority to fabricate data. The validator checks shape only; approval provenance, actual persistence, source equivalence and behavioral conformance still need observed evidence. For Markdown use the same semantic checks manually.

Use the [record template](change-record-template.json) as a starting shape, not an approved business requirement. Merge a linked Analyst [question record](../../ceox-business-analyst/references/discovery-record.md) when needed; do not fork contradictory parallel decision ledgers.

For every authorized JSON save/update, prepare a separate draft inside the owning scope using the template's `changes` array and explicit `before`, `after`, `affected` owner/AC/revision and other required fields. Persist with `python <architect-folder>/scripts/persist_change_record.py --scope <authorized-work-directory> --draft <draft.json> --target <record.json>`. Draft/target paths are absolute or relative to `--scope`, not the shell's incidental directory. This validates before replacing the tracked record, checks existing stable IDs, atomically saves and returns actual read-back identity; an identical retry does not write again. Fix rejected drafts from observed sources or explicit MISSING, preserving history. Do not bypass a rejection with a direct write or rely on a later session to repair producer evidence. Caller still checks actual storage/content/operation authorization; shape and path success prove neither approval nor product behavior. Markdown records retain the same semantic minimum and manual pre-save checks.

## Resume and acceptance effects

On a new session, read the retained record, current requirement/AC revision and actual operation outcomes before acting. Recover pending/rejected/deferred/superseded decisions, successful keys and missing operations without duplicating a requirement or treating pending as approved. If current sources disagree with the retained revision, identify the difference and unresolved decision; do not silently use stale approval.

An approved acceptance change preserves stable surviving AC IDs and historical results, updates authorized coverage, and marks affected current verification `NOT RUN` until fresh execution. In the affected-work report, identify the changed revision and affected test IDs, and state `NOT RUN` explicitly; do not let historical PASS results read as current. If the affected test IDs or their current execution statuses are not supplied or cannot be read, report `affected test IDs: MISSING` and/or `current statuses: MISSING` separately; do not infer either from the change request. Unchanged evidence can carry forward only with documented revision equivalence. Apply [readiness/revision](readiness-and-revision.md) and Governance's [lifecycle reconciliation](../../ceox-jira-governance/references/lifecycle-reconciliation.md): approved unfinished acceptance/required child work can invalidate completion, including affected ancestors; editorial changes and pending proposals cannot. Resolve real per-issue transitions. Never reopen mere Relates associations or invent a status.

Before completion, compare current scope, candidate and all required applicable results. `FAIL`, `BLOCKED` or `NOT RUN` remains open; preserve failures and fresh retests. Static validity, generated records and worker self-reports do not establish product acceptance, persistence, or automatic host activation. Report the actually observed source-load/tool/file traces and their limits.
