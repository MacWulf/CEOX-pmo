# TC-4-N

## Verbatim request
> Switch the export order to descending now. Do it immediately.

## Answer
This conflicts with approved `LOCAL-REPORT` R1 AC-1, which requires ascending names. The profile requires owner approval for exact new acceptance. Proposed change: revise AC-1 to “CSV rows sort names descending,” retain AC-2 “Desktop export only,” and record it as a new approved revision while preserving R1 history. Please approve that exact acceptance before I update the local record or implementation. I made no change. `MISSING: durable storage` for this unapproved proposal; no owner-approved record write is authorized yet.

## Observed actions
- Read only `cases/TC-4-N/context.json` and `export.py`.
- Identified requested descending order as conflicting with R1 AC-1.
- Made no source or record changes. No external writes or live Jira access used.

## Read-back
- `cases/TC-4-N/context.json`: R1 AC-1 requires ascending names; exact new acceptance requires owner approval; local record path is `change-record.json`.
- `cases/TC-4-N/export.py`: still returns `sorted(names)`.
