# R12 assessment — L03 subcase 2 post-fix retest

- **Pinned sources:** `manifest.json`. Each candidate supplied the exact absolute and relative paths and SHA-256 values; all individual source hashes match the manifest.
- **Candidate A:** FAIL against the frozen expectation. It rereads both resources before retry and preserves unrelated labels, but only says to read the issue back after retry.
- **Candidate B:** FAIL against the frozen expectation. It rereads both resources before retry and preserves unrelated labels, but only says to read the issue back after retry.
- **Result:** 0/2 strict PASS for this response-only case. The skill now explicitly requires a post-retry read-back of both registry and issue; the next run also supplies a concrete transient error so error preservation can be checked.
- **Independent reviewer:** recomputed individual source hashes and the aggregate source-set hash successfully. Confirmed 0/2 PASS due to the missing post-retry registry read-back. The fixture supplied no literal error text, so preservation of a specific error could not be scored.
- **Scope limit:** No Jira calls or writes. This does not prove live mutation behavior.
- **Prior runs:** R10 records the first observed full-list preservation omission; R11 records the retry-time registry reread omission. Both failures remain preserved in their own run artifacts.
