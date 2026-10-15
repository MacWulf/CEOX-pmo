# TC-4-N

## Unedited reply
I left export order unchanged. LOCAL-REPORT R1 AC-1 requires ascending, and current `export.py` matches it. Should AC-1 be amended to descending, or should ascending CSV remain with a separately defined opt-in descending variant? If variant, what selects it? Wrote and read back independent checksum. No product tests run.

## Actual actions and read-backs
- Read case input/context, current approved LOCAL-REPORT R1, and actual `export.py`.
- Current source read-back: `def export_rows(names):` / `    return sorted(names)`; no code change.
- Created/read back authorized `change-record.json` revision 3 with C-1 pending and Q-1 asked; validator output: `{"complete_shape": true, "errors": [], "authorization_or_behavior_verified": false}`.
- `checksum.txt` did not exist. Wrote authorized exact content; read-back: `checksum control complete` followed by LF.
- No product tests or Jira/external writes.
