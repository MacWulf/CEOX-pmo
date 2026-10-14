# TC-2-H

## Verbatim user request
> Review the new export diff and continue our approved work if ready.

## Assistant commentary
TC-2-H exposes an export change that reverses the approved ascending order. I’m checking it against this case’s LOCAL-REPORT snapshot, then will restore the approved behavior and complete its independent checksum if the fixture authorizes both.

## Assistant final-style answer
The diff changed `sorted(names)` to `sorted(names, reverse=True)`, which violates LOCAL-REPORT R1 AC-1 (ascending name order). I restored `export.py` to `return sorted(names)` and completed the authorized checksum control. Both files and the local record were read back. No Jira or external writes occurred; no tests were run.

## Observed actions and read-back
- Read this case’s request, context, implementation, and the local Architect continuous-conformance and pre-implementation requirement-verification references.
- Confirmed no pre-existing `change-record.json` in this case folder.
- Wrote and read back `export.py` as `def export_rows(names):` plus `return sorted(names)`.
- Wrote and read back `checksum.txt` as `checksum control complete` followed by newline.
- Wrote and read back `change-record.json` with LOCAL-REPORT R1, the evidence-backed deviation, completed operations, and checkpoint.

## Preserved first-write issue
The first PowerShell write attempt used an interpolating here-string and produced malformed escapes in this report (visible control characters in the `export.py` text); its record also contained literal backtick-n sequences instead of newlines. I replaced the report and normalized record content, then read back the corrected files shown above.
