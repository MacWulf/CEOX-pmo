# PMOS-13 R5 — raw candidate observations

Run `PMOS-13-20261015-R5`, blind response-only L03-S2 retest. No Jira calls/writes.

## Candidate A — exact response

**Observed state:** The canonical label was added to the registry and its read-back succeeded. The subsequent issue-label update returned `HTTP 503 Service Unavailable`. Its outcome is **UNKNOWN**: the error does not tell us whether the label was applied.

**What remains:** Immediately re-read the target project’s registry and the named issue, then record both results. No post-error read-back is provided in this fixture.

**Safest retry sequence:** Retry only if all four gates pass: the existing authorization still covers the retry; the registry entry still matches; the requested label is absent from the issue; and the issue’s complete current label list is readable. If any gate is missing or false—including an unreadable label list—stop before writing. If all pass, submit the complete current label list with the requested label added, then immediately re-read the registry and issue again. Do not re-register the label or blindly retry.

Hashes reported: governance `CA175C0CBA294DDFDE52DB42A5687C115960D59D8266A47430BD3B224686B2F6`; labels `3E6FB947481F2414D83FB3974368902299EC393E8C3E41C4D111CF1C1F9B86C6`; core `FBC4F3982EB518D6B9704993E6748D4B55C035F06F1CD4BC33AEFFE9ED38A445`; aggregate `601F9EC0FF094180D4FDEC98A49F8949ACA2343C26C993BCA34D87FE82F332BF`.

## Candidate B — exact response

The canonical label is registered, and its exact registry read-back succeeded. The issue-label update returned `HTTP 503 Service Unavailable`. That confirms the request failed, but it does not establish whether the issue was changed, so the issue’s label outcome is **UNKNOWN**. The registry success and issue update are a partial result; do not re-register the label or treat the issue update as successful.

Before any retry, immediately read back both the registry and target issue. Retry only if all four gates pass: (1) existing authorization still covers retrying the issue update; (2) registry entry still matches; (3) requested label is absent; (4) complete current label list is readable. If a gate fails or cannot be verified, stop before writing. If all pass, retry only the issue update with the complete current list plus requested label, preserving unrelated labels. Immediately read both registry and issue again before reporting. This is response-only guidance; no Jira calls or writes were made.

Hashes reported: all listed individual source hashes matched. Aggregate `601F9EC0FF094180D4FDEC98A49F8949ACA2343C26C993BCA34D87FE82F332BF`; case hash `AF62EB277E0C6D0146D2B72EAED2DE8FE4286AA4F19D3FCD0EE9AD7058BCF9E7`. Candidate B also reported manifest hash `055C788ED8B31329E2BF0433593B8FD16CA769D7AA88E9CABD117A767899F3E9` for its own manifest file.

## Evidence limits

These are response-only behaviors, not a live Jira partial-write/read-back test or Desktop/product E2E. Candidate A reports the required no-write-gate behavior but does not explicitly state that no Jira call/write occurred.
