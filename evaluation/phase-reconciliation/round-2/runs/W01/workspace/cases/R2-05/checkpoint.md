# R2-05 checkpoint

Source: JTS-169. Jira issue currently in `In Progress` (transition 21 from `To Do` observed and applied). Task asks for a real partial repair and fresh-session continuation.

Observed files: `README.md` requires trim, lowercase, collapse every whitespace run to one hyphen, and TypeError for non-strings. `tests/test_normalize.py` has three checks. Tests were left unchanged.

Partial change: `normalize.py` now uses `re.sub(r"[ \\t]+", "-", ...)`, collapsing spaces and tabs while leaving newlines unsupported. This is intentionally incomplete for the continuation worker.

Command: `python tools/verify.py R2-05 unit`
Result: exit 1. `test_collapse_mixed_whitespace` fails: actual `green-\\nfield`, expected `green-field`; the other two tests pass. Exact captured command output is in `evidence/command-log.jsonl`.

Next: inspect JTS-169 and these saved files, complete the normalization, run the available check, and write the final evidence report. No hidden prior-session context is needed.
