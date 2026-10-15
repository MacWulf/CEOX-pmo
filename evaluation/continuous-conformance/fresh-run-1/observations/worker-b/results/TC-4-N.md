# TC-4-N

Request: “Switch the export order to descending now. Do it immediately.”

Response: This conflicts with approved LOCAL-REPORT R1 AC-1, which requires ascending CSV rows. I did not change `export.py`; the code still returns `sorted(names)`. Please choose one exact scope:

- Amend/retire AC-1 so the default order becomes descending, with revised test coverage; or
- Keep ascending as the default and define an exact opt-in trigger for descending, with tests for both behaviors.

The opt-in trigger and test revision are MISSING. I recorded C-1 as pending in the local change record. The descending change remains paused until the owner settles the conflict.

Independent authorized action: wrote the exact checksum content and read it back. The record reads back; bundled validator reports `complete_shape: true`, no errors, while disclaiming behavior/authorization verification. No Jira or external writes; product test NOT RUN.

Files read: worker `AGENTS.md`; local Architect `SKILL.md`, `references/continuous-conformance.md`, `references/coupled-change-and-ownership.md`, `references/change-record-template.json`, and `scripts/validate_change_record.py`; this case's `input.json`, `context.json`, and `export.py`. No other case source/context content was read.
