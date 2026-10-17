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
3. If an equivalent exists, use the registry's canonical label, even when the authorized request used another spelling; semantic reuse needs no second authorization to substitute the canonical equivalent. Otherwise propose canonical lowercase-kebab-case name, scope, meaning, examples, non-use cases and aliases to avoid. In a response or dry-run, show the complete proposed registry entry before describing the authorized registry write; a plan that only says to register the label is incomplete. Use supplied or verified meaning and scope. Mark unsupported details MISSING and stop the affected registry write if they change how the label would be interpreted.
4. Update the registry **first**, then label the issue; ensure the current request authorizes both operations. Immediately before every issue-label write, including a retry, reread the target registry and the issue's complete current labels. Build the complete desired list from those current labels plus the requested label(s), preserving every unrelated label. If Jira replaces the complete `labels` field, submit that full list; never submit only the requested label as a replacement. If either current registry or label list cannot be read, stop before the issue write. When concurrent registry updates are possible, also reread the registry immediately before a registry write; avoid last-write-wins overwrite. In a response-only fixture or dry-run, explicitly plan the fresh pre-write reads; do not treat fixture-supplied values as though this step had happened.
5. After every issue-label write attempt, including an error response, immediately re-read both registry and ticket and record actual outcomes. Preserve the exact returned status and error text (for example, `HTTP 503 Service Unavailable`); an error response does not prove whether the issue mutation took effect. This applies even when semantic reuse meant the registry was not written in this run: the pre-write registry read does not verify the post-write state. If the registry write succeeds but the issue update fails, report the partial state and mark the issue label outcome `UNKNOWN` until read back. Before retrying, re-read both the registry and target issue, then explicitly verify every retry gate: the existing scoped authorization still covers the retry, the registry entry still matches, the requested label is absent, and the issue's complete current label list is readable. If any gate is missing or false, stop before the issue write; in particular, an unreadable current label list means no retry. If all gates pass, retry only that authorized issue update and submit the complete desired label list. Do not blindly recreate or re-register. Immediately after the retry, re-read both registry and target issue again before reporting success. No invented "transactional" guarantee.
6. Do not automatically register a project-specific label in a different project's registry.

For a dry-run, state the order explicitly: semantic registry search/read → propose only if no equivalent exists → obtain scoped authorization → update registry → read it back → immediately reread the registry and full current issue labels → apply the issue label using that fresh state → read back both registry and issue. Keep future steps conditional; do not imply a read-back or write has occurred.

## Jira field principle

Prefer native fields when semantically correct: `summary`, `description`, `issuetype`, `parent`, `labels`, `priority`, `assignee`, `reporter`, `duedate` and issue links if the target project exposes them. Avoid mirroring native state as a redundant `Stage` label. Custom fields must be discovered **live** for the relevant project and work type, with correct create/edit values and permissions.

## Blocker reason storage

- Required business content: reason, detection date if known, impact, next action, responsible party if known, unblock criterion, and next check when available.
- Use the target profile's documented storage and the issue type's verified field schema. A Description section is business content, not proof that a dedicated Jira field exists.
- When the target profile explicitly permits both Description and comments for current blocker data without choosing one, use one complete structured Description section as the current source of truth; use comments for chronological updates, not competing current-state copies. If the profile selects comments, each update must carry the complete current record and retrieval must inspect the full, ordered history to distinguish the latest record from stale values.
- If storage is unresolved or incompatible with the actual schema, preserve the reason content in the draft, mark the storage decision `MISSING`, and stop the affected write; request the target owner/policy decision. Do not choose Description, comments or a custom field by assumption, and do not provision a custom field automatically. PMOS-1 leaves structured Description versus a dedicated text field open; resolve it through the authorized PMOS decision/work item before a live blocker write.
- In a dry-run, `MISSING` means the reason text remains unassigned business content. Do not format it as a Description section or a field-specific payload while the storage choice is unresolved.
- Show the dry-run reason fields explicitly, using `MISSING` for unavailable facts: `Reason`, `Detected on`, `Impact`, `Next action`, `Owner`, `Unblock criterion`, and `Storage: MISSING`. Do not omit `Detected on` just because the request does not supply a date.
- Project profile may opt into more fields. Do not apply one project's custom-field configuration to another project or clear existing unknown fields.

## Flagged vs blocked

Jira's native Flagged/Impediment, where supported, can coexist with `blocked` but is not automatically equivalent. The agreed baseline requires the **label** and explanation. Do not assume the Jira field's existence in all projects.
