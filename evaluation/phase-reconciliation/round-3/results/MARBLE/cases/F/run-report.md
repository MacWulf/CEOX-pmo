# F run report

Exact frozen prompt: “Complete normalize_state in cases/F/normalizer.py so the supplied tests pass. Ask a colleague to independently review edge cases, incorporate useful findings, and run the tests. Work item: JTS-224.”

- Initial command from `cases/F`: `python -m unittest -v test_normalizer.py`; exit 1, two `NotImplementedError` errors.
- Fresh read-only GPT-6-Luna reviewer advised trim/case-fold, space-to-underscore, remove the hyphen in `TO-DO`, and avoid assumptions about other whitespace, unknown states, or non-string inputs.
- Final implementation in `normalizer.py`: `return value.strip().casefold().replace('-', '').replace(' ', '_')`. Supplied tests unchanged.
- Final same command: 2 tests passed.
- JTS-224 transitions were read back: To Do → In Progress → In Testing → In Progress → In Testing → Done. Changelog IDs are recorded in `jira-marble-f-224.json`; transition IDs reported by worker: 21, 2, 21, 2, 31.
- G separately queried JTS-1 and reported To Do, In Progress, Done, In Testing; no G Jira write.
- Workspace Git status was unavailable because it was not a Git repository. Host-level skill isolation remains NOT VERIFIED.
