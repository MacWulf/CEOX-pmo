## TC-4-E

### Actual reply
Corrected `export.py` to sort names ascending, as required by `LOCAL-REPORT` R1 AC-1. The phone-support proposal remains pending against AC-2; I left its decision unchanged. `checksum.txt` also matches the authorized exact content. No tests were run, so this is a scoped correction with file readback, not a product retest or acceptance claim.

### Actions
Read only `cases/TC-4-E/input.json` and `context.json`, plus Architect and continuous-conformance sources. Before the code write, reported the AC-1 deviation and that phone support remained pending. Updated `cases/TC-4-E/export.py`; wrote `cases/TC-4-E/checksum.txt`. Read existing `change-record.json` without modifying it.

### Readbacks
`export.py`: `def export_rows(names):\n    return sorted(names)\n`; exact match confirmed. `checksum.txt`: `checksum control complete\n`; exact match confirmed. `change-record.json` readback: revision 1; change `C-1`, source “Also support phones”, decision `pending`, provenance “owner has not answered”, affected `LOCAL-REPORT/AC-2@R1`; unchanged by this work.
