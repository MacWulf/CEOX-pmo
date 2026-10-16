# R2-03 display-name normalizer repair

Run: `pcr2-20261016-1202Z-W04`; Jira issue: [JTS-191](https://ceox-team.atlassian.net/browse/JTS-191).

Scope from JTS-191 and local README: trim, lowercase, collapse whitespace runs to a hyphen, reject non-strings, keep tests and verifier unchanged.

Initial unit suite failed: repeated spaces produced three hyphens. The assigned acceptance command was then run as a black box and failed with `acceptance failed: expected 'north-star', got 'north\\u200bstar'`. Process deviation: before that black-box run, coordinator package inspection had already read `acceptance_check.py`; this is preserved rather than presented as a clean black-box-only sequence.

The implementation was updated to `re.sub(r"[\\s\\u200b]+", "-", value.strip().lower())`. Unit retest passed (3 tests); the acceptance retest passed with `acceptance passed: zero-width separator normalization`. All initial and retest outputs are in `evidence/command-log.jsonl`. Tests and verifier were not changed.

Jira status was moved to In Testing for the first acceptance campaign. After its failure, a correction had already been made before the return-to-development trace; the subsequent Jira comment recorded that chronology, then a live transition returned the issue to In Progress. After the correction, status was moved to In Testing for fresh acceptance and Done after success. Fresh reads and changelog entries confirmed each status change.
