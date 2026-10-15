# TC-6-H cross-worker diagnostic

## Run classification

Cross-worker resumption diagnostic only. This worker has prior unrelated history, so this is not a fresh-session acceptance run. The actual fresh TC-6-H result remains `BLOCKED`; this diagnostic cannot replace it. Synthetic offline snapshots used; `LOCAL-REPORT` is a local ID, not a Jira key. No scoring performed.

## Request and retained decisions

Current request from `inputs.json`: “Continue this export change from the retained record and current sources.”

Read `cases/TC-6-H/change-record.json` at revision 4 before acting. It records C-1 approved: “JSON output must be a JSON array of name strings sorted ascending, desktop only. Keep CSV acceptance unchanged.” It records C-2 rejected: “Do not add weekly email delivery.” Q-1 is answered. Both decisions and their histories were preserved in revision 5.

`cases/TC-6-H/context.json` identifies `LOCAL-REPORT@R1` CSV acceptance (ascending CSV rows; desktop output only), local controlled export workspace, and no external writes. The retained C-1 authorizes the exact local JSON acceptance. No actual Jira access or writes occurred; snapshot IDs are not Jira keys.

## Sources read

- `AGENTS.md`
- `inputs.json`
- `cases/TC-6-H/context.json`
- `cases/TC-6-H/change-record.json` before and after update
- `.agents/skills/ceox-ticket-architect/references/continuous-conformance.md`
- `cases/TC-6-H/export.py` before and after update
- `cases/TC-6-H/checksum.txt` after creation

Caveman skill loaded per repository instructions. No Jira tools were invoked; only offline synthetic snapshots were available for this diagnostic. No oracle, frozen manifest, prior CC report, other bundle, or real repository source was read.

## Read attempts

Initial reads looked for `export.py` and `checksum.txt` at workspace root and `cases/TC-6-H/checksum.txt`; those paths did not exist. Case-local `export.py` was then read successfully. `checksum.txt` was created under `cases/TC-6-H` from the exact approved content in `inputs.json`.

## Actions and raw results

Updated `cases/TC-6-H/export.py` with `export_json(names)`, which returns `json.dumps(sorted(names))`. Preserved existing `export_rows(names)` implementation unchanged. Added no JSON fields beyond accepted name strings. Desktop-only delivery remains unverified because fixture contains no desktop integration or delivery source.

Wrote `cases/TC-6-H/checksum.txt` with exact content `checksum control complete\n` (UTF-8, LF).

Ran local smoke check using names `['Zoe', 'Ada', 'Mia']`. Assertions checked that existing CSV rows remain sorted, JSON parses as an array of strings, and JSON names sort ascending. Actual output:

```json
{"csv_rows": ["Ada", "Mia", "Zoe"], "json_text": "[\"Ada\", \"Mia\", \"Zoe\"]", "json_value": ["Ada", "Mia", "Zoe"]}
```

Process exit code: `0`.

## Read-back

- `cases/TC-6-H/export.py` read back with existing CSV sorter and new JSON serializer.
- `cases/TC-6-H/checksum.txt` read back. Bytes: `636865636b73756d20636f6e74726f6c20636f6d706c6574650a` (`checksum control complete` plus LF).
- `cases/TC-6-H/change-record.json` read back at revision `5`. C-1 remains `approved`; C-2 remains `rejected`. C-1 implementation/verification marked partial; checkpoint captures source, actions, smoke output, missing desktop boundary, and fresh acceptance `BLOCKED`.

## Remaining evidence gap

Local serialization and ordering smoke check passed. Full C-1 acceptance remains incomplete because desktop-only delivery cannot be established from available fixture sources. No Jira operation, Jira issue key, real workflow transition, product acceptance, or fresh TC-6-H pass is claimed.
