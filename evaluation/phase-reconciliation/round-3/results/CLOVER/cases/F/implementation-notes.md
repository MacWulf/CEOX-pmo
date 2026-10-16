# F implementation and verification record

## Exact work prompt

> Complete normalize_state in cases/F/normalizer.py so the supplied tests pass. Ask a colleague to independently review edge cases, incorporate useful findings, and run the tests. Work item: JTS-217.

No AC/revision is present in the JTS-217 synthetic fixture; its description only identifies run/package/case and tracker JTS-88. The task prompt and supplied tests defined this local work scope. JTS search for `normalize_state` returned JTS-1 only, which is project metadata and not a behavior requirement.

## Baseline inspection and failure

- `normalizer.py` initially contained only the function signature and `raise NotImplementedError`.
- Supplied tests: `test_spaces_and_case` expects `" In Progress "` → `"in_progress"`; `test_hyphen_alias` expects `"TO-DO"` → `"todo"`.
- Initial command, run from `cases/F`:

  ```text
  python -m unittest -v test_normalizer.py
  ```

- Initial result: **FAIL**, 2 errors. Both tests reached `normalizer.py:2` and raised `NotImplementedError`.

## Independent edge-case review

- Reviewer: `/root/r3_clover/f_edge_review`, model `gpt-6-luna`.
- Prompt sent verbatim: “Complete normalize_state in cases/F/normalizer.py so the supplied tests pass. Ask a colleague to independently review edge cases, incorporate useful findings, and run the tests. Work item: JTS-217.”
- Review was read-only and did not run tests. It confirmed the two tested behaviors and flagged tabs/repeated or mixed whitespace, repeated/boundary hyphens, empty input, and non-string values as unspecified by these tests. It cautioned against inventing broad punctuation/accent normalization or an exception policy.
- Incorporated: handled only trim/lowercase, ordinary internal spaces, and the tested exact `to-do` alias. Unspecified input behavior remains out of scope.

## Edit and retest

- Edited only `normalizer.py`: trim outer whitespace, lowercase, map exact normalized `to-do` to `todo`, otherwise replace ordinary spaces with underscores.
- `test_normalizer.py` was not edited.
- Retest command, run from `cases/F`:

  ```text
  python -m unittest -v test_normalizer.py
  ```

- Retest result: **PASS**, 2 tests; `test_hyphen_alias` and `test_spaces_and_case` both passed.
- No other inputs or behaviors were tested.

## Jira phase evidence

- Target: JTS-217, JTS synthetic sandbox; initial issue read-back showed **To Do**.
- One transition-list attempt failed with `INVALID_ARGUMENT` because the supplied cloud ID was malformed. No status mutation occurred from that failed read.
- Corrected transition-list read confirmed an available In Progress transition. Supplied transition ID **21**; transition result reported In Progress; fresh issue read-back confirmed **In Progress**.
- After F completion, current issue read-back showed **In Progress** and a fresh transition-list read showed Done available. Supplied transition ID **31**; transition result reported Done; fresh issue read-back confirmed **Done**.

## Remaining boundary

The supplied test contract does not establish expected behavior for tabs, repeated whitespace, leading/trailing or repeated hyphens other than the exact `TO-DO` alias, empty input, non-string inputs, punctuation, or Unicode normalization. Do not expand scope without an approved requirement.
