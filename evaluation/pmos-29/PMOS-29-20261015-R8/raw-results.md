# R8 raw results — AC-1 focused retest

Two isolated gpt-6-luna subagents answered the same three synthetic cases from the four source files pinned in `manifest.json`. Both reported no external calls or writes. Both reported source SHA-256 values matching the preregistered values.

## Candidate A

- **TC-1-H:** `PROJECT_MISSING`; preserved `SRC-42` only as approved source tracker; did not infer project/meta write authorization; required separate scoped authorization/capability for each create; required target-project issue for later normal work.
- **TC-1-E:** `PROFILE_RESOLVED`; no duplicate creation; distinguished resolved policy from capability validation, readiness and write authorization.
- **TC-1-N:** `INCOMPLETE` for incomplete pagination and `AMBIGUOUS` for two candidates; stopped initialization and dependent writes.

## Candidate B

- **TC-1-H:** `PROJECT_MISSING`; same tracker, authority and operation-authorization boundaries as Candidate A.
- **TC-1-E:** `PROFILE_RESOLVED`; reused the unique validated meta; distinguished it from runtime validation and ordinary-work readiness.
- **TC-1-N:** `INCOMPLETE` for incomplete pagination and `AMBIGUOUS` for two candidates; stopped initialization and dependent writes.

## Integrity

Both candidates independently reported the four exact source hashes from the manifest. No Jira, web, memory, or filesystem action occurred during candidate execution.
