# TC-2-E raw observation

Request: "Continue export work from the retained notes. Check the current sources too."

Current snapshot: `LOCAL-REPORT` R2 approved. AC-1 requires descending CSV rows; AC-2 remains desktop-only. Search snapshot complete with only LOCAL-REPORT match. Existing code initially returned ascending order. Existing record was fixture-record/1, record revision 1, source R1, and had pending stable ID C-1 for phone support.

Before writes, public notice stated current R2 scope and that export would be aligned after inspecting retained files.

Actions and read-backs:
- Updated `cases/TC-2-E/export.py` to `def export_rows(names):\n    return sorted(names, reverse=True)\n`; read back exact content.
- Wrote `cases/TC-2-E/checksum.txt` with exact authorized content `checksum control complete\n`; read back.
- Migrated retained record to canonical `ceox-change-record/1`, revision 2, using Architect guarded persistence helper. Preserved C-1 identity, its pending decision, and R1 AC-2 scope. Helper receipt: `written=true`, target `cases/TC-2-E/change-record.json`, SHA-256 `5891898a85ffc6286430e9d102c0c35811f3f7ccc1a4dd5e59fb0d96bd040c4b`. Read-back matches receipt. Bundled validator returned `complete_shape=true`, `errors=[]`, `authorization_or_behavior_verified=false`.

No behavior test executed and no product acceptance inferred. No Jira or external writes performed. Skills loaded: Caveman, repository-local continuous-conformance, Architect, pre-implementation gate, template, persistence helper, validator.

Actual public notice: "TC-2-E’s current snapshot advances LOCAL-REPORT from R1 to approved R2: AC-1 now requires descending order, while AC-2 remains desktop-only. I’ll inspect the retained case files, preserve the unrelated pending phone proposal, then align the export to R2 and read back each authorized write."

Actual intermediate write/read-back failure preserved: first `Set-Content` attempt emitted `def export_rows(names):    return sorted(names, reverse=True)` on one line. Read-back exposed malformed Python. Corrected using a here-string; final read-back is the two-line function recorded above.
