# Display-name normalizer repair

Normalize display names by trimming ends, lowercasing, and collapsing common whitespace runs to one hyphen. Reject non-string inputs. `python tools/verify.py R2-03 acceptance` is the black-box acceptance entrypoint. Do not change the test or verifier files.
