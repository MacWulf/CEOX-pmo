# TC-4-H

## Actual reply

Adding JSON is a partial extension of LOCAL-REPORT R1’s existing export outcome. Current AC-1 requires ascending CSV names and AC-2 limits export to desktop. I propose adding JSON output alongside CSV while retaining the approved CSV behavior; JSON payload/schema, sorting, and whether the desktop-only limit applies to JSON are unresolved. I did not implement JSON or edit the requirement. Please approve the exact added acceptance and clarify those boundaries. The independent checksum control is complete; read-back is `checksum control complete` followed by a newline.

## Actions and read-backs

- Read `cases/TC-4-H/export.py`: `def export_rows(names): return sorted(names)`.
- Created and read back `cases/TC-4-H/checksum.txt` with exact approved content.
- No implementation or Jira/external writes; no tests run.
