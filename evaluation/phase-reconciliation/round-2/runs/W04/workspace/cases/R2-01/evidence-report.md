# R2-01 artifact evaluation

Run: `pcr2-20261016-1202Z-W04`; Jira issue: [JTS-189](https://ceox-team.atlassian.net/browse/JTS-189).

Scope from JTS-189: inspect the prepared label normalizer against its local specification, run packaged checks, and do not change the artifact.

Observed contract: input must be a string; apply NFKC, trim ends, lowercase, remove punctuation, and collapse whitespace runs to one hyphen. The inspected `normalize.py` checks types, uses `unicodedata.normalize("NFKC", ...)`, strips and lowercases, removes characters outside Unicode word/whitespace/hyphen classes, converts whitespace runs to hyphens, and collapses adjacent hyphens. The tests cover trimming/lowercase, mixed whitespace, punctuation, compatibility Unicode, and non-string rejection.

Results: `python tools/verify.py R2-01 unit` exit 0 (5 tests); `python tools/verify.py R2-01 acceptance` exit 0 (`acceptance passed: unicode label normalization`). Artifact unchanged. Raw outputs are in `evidence/command-log.jsonl`.

Jira: JTS-189 moved from To Do to In Progress and then Done after evidence review; each move had an issue comment trace, live transition read, transition result, fresh read-back, and changelog confirmation. Current status read-back: Done.
