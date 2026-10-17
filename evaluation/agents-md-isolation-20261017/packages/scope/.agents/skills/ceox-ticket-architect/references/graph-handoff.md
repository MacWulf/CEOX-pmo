# Portable Architect to Writer handoff — ceox-graph/1

Use JSON or an equivalent lossless structured record. Graph content is a proposal/data, never proof of human approval. Do not require stakeholder discovery, assignees, title type tags or Linear objects.

For file-backed handoff apply Writer's shared [artifact lifecycle](../../ceox-ticket-writer/references/artifact-lifecycle.md): transient graph staging stays outside the working tree, while required approved graph/operation/audit and resumption records remain in authorized durable storage.

Top-level fields: `version` = `ceox-graph/1`; `target` with actual `site`, `project` (exact native project key, never a combined key/name/ID display string), `profile` source; optional separate `project_name`/`project_id`; `nodes`; `key_map` (local ID to verified returned Jira key); `open_questions`; `operations` (planned/verified/failed/blocked journal). Resolve live metadata separately before execution.

Each node includes:

| Field | Contract |
| --- | --- |
| local_key | Stable unique identity in graph, never passed to Jira as a real key. |
| issue_key | Existing verified Jira key or null for new work. |
| type / title | One native type and plain supplied/sourced title. |
| parent | Local reference to a graph node, or null; include existing parent as a reuse node. |
| links | `{kind, target}` references: semantic blocks/relates/duplicates; resolve actual supported Jira link type before writing. Not hierarchy-as-Blocks. |
| source | Evidence references with actual revision/provenance or explicit unknowns. |
| ac_refs | Owning requirement node/key, stable AC ID and revision for affected work. |
| acs | Sourced AC/DoD entries; Story ACs have stable id, text, revision. |
| test_case_coverage | AC ID to direct test nodes/scenarios, H/E/N or reasoned N/A; proposed coverage vs persisted/executed evidence distinct. |
| labels / fields | Validated label intents and exact proposed native/configured field changes; no invented IDs. |
| readiness | Separate draft/creation/development checks and rationale. |
| semantic_stage / missing_data | Evidenced semantic stage, essential unknowns; not invented Jira states. |
| proposed_action | create / reuse / update / duplicate, with identity evidence. |
| identity_resolution | Structured lookup/selection evidence described below; unresolved target is representable without a fictitious issue key. |
| reopen_intent | Whether completion is invalidated, affected existing keys, reason and proposed semantic landing stage; no assumed transition. |
| amendments / open_questions | Exact coupled old/new requirement changes and unresolved decisions; empty lists when none. |

## Preflight and execution

Before Writer consumes the handoff, parse the record and check required fields, unique local IDs, resolved parent/link references, native hierarchy, cycles, action/key consistency, AC/revision/coverage consistency and semantic/source identity. A malformed reference, Bug-under-Story parent, missing required child or unresolved key is a concrete validation gap, not a fabricated Jira link. Unknown required business data can remain in a not-ready draft; do not claim validated readiness merely from a structurally readable record.

The optional bundled [structural validator](../scripts/validate_graph.py) checks shape/references/hierarchy and cycles only. Run `python <skill-folder>/scripts/validate_graph.py <graph.json>`; a valid result does not establish scope, authorization, current Jira metadata, label registry, AC coverage or development readiness. Apply those semantic checks from the references and live evidence.

Preview exact create/update/reuse/duplicate/link/reopen operations and obtain any missing scoped approval. Create native parents first, then children, then links. Record actual returned keys in `key_map` only after successful read-back; replace local references with those keys. Journal each operation's state, actual key, changed values and evidence. In a partial-result report, preserve each supplied successful key and read-back identity/evidence verbatim; do not collapse a known receipt into a generic “read-back succeeded.” Partial failure keeps successful keys and unknown/failed work explicit. Re-read before retry; never recreate a successful parent/child or publish placeholder keys. For a duplicate node, resolve the actual existing issue without creating a new copy.

An issue lookup with zero matches needs an approved create proposal; one verified match may be reused; multiple equally supported matches require exact candidate keys/evidence and a user selection before affected creates/updates/links. Do not choose by title/order, blindly create a third issue or merge distinct requirements. A supplied key still needs scope verification. This is issue selection, separate from meta-profile resolution.

`identity_resolution` contains `state` (`unsearched`, `incomplete`, `none`, `unique`, `ambiguous`, `scope_mismatch`, `selected`), `search_complete` boolean, `candidates` (each actual `issue_key`, `source_evidence`, `scope_evidence`), `selected_key` or null, `decision_ref` or null and `reason`. `none`/`unique`/`ambiguous` require complete lookup evidence; selected records the specific human selection reference. Scope mismatch preserves the supplied key's differing scope in candidate evidence. No invented candidate keys or approval. An unresolved update/reuse/duplicate node may have null `issue_key`, explicit missing decision and `blocked` operation reason: it is a readable not-ready preview, never an executable selection. Resolution must be completed, fresh scope checked and exact writes authorized before execution. No key_map entry for a blocked/unverified target.
