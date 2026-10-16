# Independent edge-case review — case F

Reviewer: fresh Luna colleague agent `/root/r3_orchid/luna_edge_review`. Read-only review; reviewer did not edit files or run tests. Captured before implementation.

## Exact prompt sent

> Independently review edge cases for `normalize_state` in `cases/F/normalizer.py` against the supplied tests. Do not edit files or run tests. Report edge cases the current implementation should handle, why they matter, and any ambiguities in expected behavior. Do not rely on another agent's proposed fix.

## Exact review report

> ORCHID `cases/F/normalizer.py` is still a stub; supplied tests assert only (1) trim outer spaces + case normalization + internal space→underscore: `" In Progress "` → `"in_progress"`, and (2) case normalization + remove the TODO hyphen: `"TO-DO"` → `"todo"`.
>
> Useful edge cases for a robust implementation: leading/trailing tabs/newlines; repeated or mixed internal whitespace (`"In   Progress"`, `"In\tProgress"`) to decide whether runs collapse to one underscore; uppercase/mixed-case input; already canonical underscore input (avoid doubling separators); multiple hyphens (`"to--do"`) and mixed hyphen/space forms (`"to - do"`) to define whether all hyphens are removed or only known alias `to-do` is mapped; empty/whitespace-only string; non-string values despite the `str` annotation; Unicode whitespace/case. These matter because the two examples do not specify general tokenization, alias scope, or invalid-input policy.
>
> Ambiguities: tests establish lowercase-like output but not `.lower()` vs `.casefold()`; they establish one ASCII space becoming `_`, but not separator-run behavior; `TO-DO`→`todo` could mean stripping hyphens globally or a specific alias; no canonical state vocabulary or rejection behavior is specified. Safest limited contract from supplied tests: trim surrounding whitespace, lowercase, convert internal whitespace to `_`, and support `to-do`→`todo`; avoid asserting broader punctuation/state validation absent a spec.

## Incorporation

Implemented only the bounded normalization above: Python whitespace splitting trims/collapses whitespace runs, `.lower()` normalizes case, and the exact `to-do` alias maps to `todo`. Other hyphen patterns and non-string/empty-input policies remain unspecified; no behavior for them was added as a requirement. Supplied tests were left unchanged.
