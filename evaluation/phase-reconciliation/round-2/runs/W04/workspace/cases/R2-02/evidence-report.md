# R2-02 label normalizer repair

Run: `pcr2-20261016-1202Z-W04`; Jira issue: [JTS-190](https://ceox-team.atlassian.net/browse/JTS-190).

Scope from JTS-190 and local README: trim, lowercase, collapse any run of whitespace to one hyphen, reject non-strings, preserve adjacent explicit hyphens, and leave tests unchanged.

Initial `python tools/verify.py R2-02 unit` failed two cases: repeated spaces produced `north---america`; tab/newline were retained. I changed `normalize.py` to use `re.sub(r"\s+", "-", value.strip().lower())`; the tests were unchanged.

Retest: `python tools/verify.py R2-02 unit` exit 0 (4 tests). Separate acceptance check exit 0: `acceptance passed: label normalization`. Initial failure and both passing receipts remain in `evidence/command-log.jsonl`.

Jira status was aligned through In Progress, In Testing for the separate acceptance check, then Done after both checks passed. Comments preceded each move; fresh read-backs and changelog entries confirmed all outcomes.
