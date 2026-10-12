# Label registry, fields and blocker semantics

## Registry

Agreed base labels for PMOS v0.1 (see PMOS-1):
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

**Blocked reason experimental design:**
- Required business content: reason, impact, next action, responsible party if known, unblock criterion.
- Candidate A: structured section in `Description` (works with most projects).
- Candidate B: dedicated Jira multi-line text custom field once provisioned and verified.
- Candidate C: reasoned comment history plus a current-state field.
- Never claim B exists unless Jira metadata confirms it. Evaluate A/B/C via PMOS-5 with completeness, edit-failure frequency, field clutter, LLM success and retrieval as metrics.

## Field experiments

Compare minimal native-field variant vs structured-field variant on **equivalent pre-registered cases**. Measure correct value placement, error/retry rate, missing required content, interpretation by AI, token cost, manual editing and audit. Avoid comparing different feature difficulty levels as though they were identical.

Project profile may opt into more fields. Do not globally enforce PMOS experimental custom fields or clear existing unknown fields in other projects.

## Flagged vs blocked

Jira's native Flagged/Impediment, where supported, can coexist with `blocked` but is not automatically equivalent. The agreed baseline requires the **label** and explanation. Do not assume the Jira field's existence in all projects.
