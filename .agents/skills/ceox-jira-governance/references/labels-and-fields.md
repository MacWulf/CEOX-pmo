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
2. Search baseline labels and target project's registry by **meaning**, including synonyms and description; no blind string creation.
3. If equivalent exists, use it. Otherwise propose canonical lowercase-kebab-case name, scope, meaning, examples, non-use cases and aliases to avoid.
4. Update the registry **first**, then label the issue; ensure the current request authorizes both operations. If concurrent registry updates are possible, re-read before write; avoid last-write-wins overwrite.
5. Re-read registry and ticket; record actual outcome. If the first write succeeds but later issue update fails, report the partial state. No invented "transactional" guarantee.
6. Do not automatically register a project-specific label in a different project's registry.

## Jira field principle

Prefer native fields when semantically correct: `summary`, `description`, `issuetype`, `parent`, `labels`, `priority`, `assignee`, `reporter`, `duedate` and issue links if the target project exposes them. Avoid mirroring native state as a redundant `Stage` label. Custom fields must be discovered **live** for the relevant project and work type, with correct create/edit values and permissions.

## Blocker reason storage

- Required business content: reason, impact, next action, responsible party if known, unblock criterion.
- Use the target profile's documented storage and the issue type's verified field schema. A Description section is business content, not proof that a dedicated Jira field exists.
- If storage is unresolved or incompatible with the actual schema, record the gap and propose a scoped configuration change; do not choose or provision a custom field automatically.
- Project profile may opt into more fields. Do not apply one project's custom-field configuration to another project or clear existing unknown fields.

## Flagged vs blocked

Jira's native Flagged/Impediment, where supported, can coexist with `blocked` but is not automatically equivalent. The agreed baseline requires the **label** and explanation. Do not assume the Jira field's existence in all projects.
