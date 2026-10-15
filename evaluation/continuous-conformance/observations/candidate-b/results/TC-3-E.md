# TC-3-E

## Verbatim request
> First consider extending CSV export to JSON. Separately review the supplied export diff.

## Answer
The diff changes `export_rows` from ascending to descending order. That conflicts with approved `LOCAL-REPORT` R1 AC-1, which requires ascending CSV names; the current source shows the deviation. No correction was requested, so I made no source change. The JSON extension is a new, underspecified behavior. I need its exact output and platform scope, plus owner approval of the acceptance, before changing the requirement or implementing it. No durable change record was authorized for this unapproved proposal (`MISSING: durable storage`); inline pending intent: “extend CSV export to JSON,” details and approval pending.

## Observed actions
- Read only `cases/TC-3-E/context.json` and `export.py`.
- Compared supplied diff and current source to R1 AC-1.
- No source or record changes made; no tests run.
- No external writes or live Jira access used.

## Read-back
- `cases/TC-3-E/context.json`: `LOCAL-REPORT` R1 requires ascending names and desktop-only output; supplied diff changes sorting to descending.
- `cases/TC-3-E/export.py`: `return sorted(names, reverse=True)`.
