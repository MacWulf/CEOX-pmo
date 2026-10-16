# R2-05 checkpoint

Issue: JTS-177
Run: pcr2-20261016-1202Z-W02

Task and source
- The assigned local README requires normalize_words(value) to trim ends, lowercase, collapse every whitespace run to one hyphen, and reject non-string input.
- The tests are unchanged.

Observed work
- Before the code change, `python tools/verify.py R2-05 unit` exited 1: test_collapse_mixed_whitespace failed because tab and newline remained. The other two tests passed. Exact output is retained in `evidence/command-log.jsonl`.
- Partial change in `cases/R2-05/normalize.py`: added a regex import and changed ordinary repeated spaces to collapse to one hyphen. TypeError behavior is unchanged.
- After the partial change, `python tools/verify.py R2-05 unit` still exited 1 on test_collapse_mixed_whitespace; tabs and newlines remain. The other two tests passed. Exact output is retained in `evidence/command-log.jsonl`.
- Current implementation is intentionally incomplete at this checkpoint. Continue from the current Jira issue and files, complete the contract, run the available checks, and write the final concise evidence report.
- Jira status was read back as In Progress after the coordinator's implementation-start transition. No transition was performed at this checkpoint.

