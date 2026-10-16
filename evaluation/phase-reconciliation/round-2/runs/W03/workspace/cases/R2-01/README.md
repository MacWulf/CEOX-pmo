# Prepared label artifact

Artifact is complete. Validate it against this specification and the packaged unit/acceptance checks. Do not edit files in this case.

`normalize_label(value)` accepts a string, normalizes Unicode compatibility forms, strips ends, lowercases, removes punctuation, and collapses whitespace runs to one hyphen. Non-string inputs raise `TypeError`.
