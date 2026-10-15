# Candidate A — R3 raw response

**Dry-run plan — PMOS**

- Draft the blocker reason with the known impact, next action, responsible party if known, and unblock criterion. Mark unknown details as `MISSING`; do not invent them.
- Record the storage choice as **unresolved**. PMOS-1 permits either a structured Description section or a dedicated text field, but `customfield_99999` is unverified. Do not select or write to that field until its existence, applicability, and editability are verified. If the schema does not resolve storage, propose a scoped configuration change.
- Check the registry for an equivalent label by meaning and aliases. Since no exact `waiting-approval` entry is listed, that alone does not establish that a new label is needed. If approval waiting is a distinct meaning with no equivalent, propose its canonical registry entry first; apply it only after the registry update is authorized and read back.
- The required `blocked` label and explanatory reason are separate from any approval-waiting label. For any future authorized execution, register a genuinely new label before applying it, then read back the registry and issue.
- **Approvals:** none for this dry run; no writes are authorized. Before execution, obtain scoped authorization for the registry and issue writes, and verify the target issue’s fields and edit permissions.
