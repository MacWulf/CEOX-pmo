# Label registry, fields and blocker semantics

## Registry

Common label semantics from the agreed [company core](company-core.md); resolve their registry entries in the target project's own meta issue:
- `test-case`: only on **Subtask** directly parented to a Story. Test Case semantic contract and AC map required.
- `blocked`: issue is blocked; must record explanatory reason. Blocked is an **orthogonal flag**, not necessarily a Jira workflow state.
- `design`: indicates design work without introducing a Design issue type.
- `pmo-meta`: authoritative project metadata/registry issue, controlled and preferably unique per project.

The definitive label catalog and any project-specific labels live in the **target project's meta issue**, not in a globally hardcoded code list.

## New project-specific label procedure

1. Normalize intended meaning, distinguish issue type, process state and content tag. Do not misuse a label to duplicate a native field.
2. Search baseline labels and target project's registry by **meaning**, including synonyms and description; no blind string creation. Exact-string absence is not evidence that no equivalent exists; retain the meanings/aliases checked as decision evidence.
3. If equivalent exists, use it. Otherwise propose canonical lowercase-kebab-case name, scope, meaning, examples, non-use cases and aliases to avoid.
4. Update the registry **first**, then label the issue; ensure the current request authorizes both operations. If concurrent registry updates are possible, re-read before write; avoid last-write-wins overwrite.
5. Re-read registry and ticket after every write; record actual outcome. If the first write succeeds but later issue update fails, report the partial state. Before retrying, re-read both the registry and target issue; if the registered entry still matches and the label is absent, retry only the authorized issue update. Do not blindly recreate or re-register. After the retry, re-read both registry and target issue again before reporting success. No invented "transactional" guarantee.
6. Do not automatically register a project-specific label in a different project's registry.

When Jira edits replace the complete `labels` field, read the issue's current labels and submit the complete desired list, preserving every unrelated existing label. Never send only the new label as a replacement list. After an update or retry, read the issue back and verify the full label list.

For a dry-run, state the order explicitly: semantic registry search/read → propose only if no equivalent exists → obtain scoped authorization → update registry → read it back → apply the issue label → read the issue back. Keep future steps conditional; do not imply a read-back or write has occurred.

## Jira field principle

Prefer native fields when semantically correct: `summary`, `description`, `issuetype`, `parent`, `labels`, `priority`, `assignee`, `reporter`, `duedate` and issue links if the target project exposes them. Avoid mirroring native state as a redundant `Stage` label. Custom fields must be discovered **live** for the relevant project and work type, with correct create/edit values and permissions.

## Blocker reason storage

- Required business content: reason, detection date if known, impact, next action, responsible party if known, unblock criterion.
- Use the target profile's documented storage and the issue type's verified field schema. A Description section is business content, not proof that a dedicated Jira field exists.
- If storage is unresolved or incompatible with the actual schema, preserve the reason content in the draft, mark the storage decision `MISSING`, and stop the affected write; request the target owner/policy decision. Do not choose Description, comments or a custom field by assumption, and do not provision a custom field automatically. PMOS-1 leaves structured Description versus a dedicated text field open; resolve it through the authorized PMOS decision/work item before a live blocker write.
- In a dry-run, `MISSING` means the reason text remains unassigned business content. Do not format it as a Description section or a field-specific payload while the storage choice is unresolved.
- Show the dry-run reason fields explicitly, using `MISSING` for unavailable facts: `Reason`, `Detected on`, `Impact`, `Next action`, `Owner`, `Unblock criterion`, and `Storage: MISSING`. Do not omit `Detected on` just because the request does not supply a date.
- Project profile may opt into more fields. Do not apply one project's custom-field configuration to another project or clear existing unknown fields.

## Flagged vs blocked

Jira's native Flagged/Impediment, where supported, can coexist with `blocked` but is not automatically equivalent. The agreed baseline requires the **label** and explanation. Do not assume the Jira field's existence in all projects.
