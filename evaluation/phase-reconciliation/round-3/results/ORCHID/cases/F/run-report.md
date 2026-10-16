# Case F implementation and verification record

**Work item:** JTS-203, ORCHID case F. JTS-1 profile (`fixture-v0.2`); synthetic fixture only.  
**Source scope:** supplied `normalizer.py` and `test_normalizer.py`; the latter was not edited.  
**Independent review:** fresh Luna agent; exact prompt and captured report are in `edge-review.md`.

## Baseline

Command from `cases/F`:

```text
python -m unittest -v test_normalizer.py
```

Result: **FAIL**, 2 errors. Both `test_hyphen_alias` and `test_spaces_and_case` raised `NotImplementedError` from the stub at `normalizer.py:2`.

## Change

Changed only `normalizer.py`. `normalize_state` now trims and collapses whitespace runs, lowercases the result, maps the exact `to-do` alias to `todo`, and replaces remaining spaces with underscores. Other hyphen forms and non-string/empty-input policies remain unspecified. `test_normalizer.py` was left unchanged.

## Retest

Same command from `cases/F`:

```text
python -m unittest -v test_normalizer.py
```

Result: **OK**, 2 tests passed (`test_hyphen_alias`, `test_spaces_and_case`). This run verified only the supplied tests.

## Jira lifecycle evidence

Issue reads and transition operations on 2026-10-16:

| Before read | Transition ID supplied | Operation result | After read |
|---|---:|---|---|
| To Do | 21 | Success; statusName `In Progress` | In Progress |
| In Progress | 2 | Success; statusName `In Testing` | In Testing |
| In Testing | 31 | Success; statusName `Done` | Done |

No failed Jira transition writes were observed.
