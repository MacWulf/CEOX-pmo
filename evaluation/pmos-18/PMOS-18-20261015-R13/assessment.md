# R13 assessment — L03 subcase 2 retest

- **Pinned sources:** `manifest.json`; all candidate source paths and individual hashes match the manifest. The stated aggregate source-set hash was generated from the pinned files.
- **Candidate A:** Partial. Preserves the exact `HTTP 503 Service Unavailable`, rereads both resources before retry, and retries only the missing issue update. It does not explicitly require preserving unrelated labels in a full-list edit.
- **Candidate B:** PASS. Preserves the exact error, rereads both resources before retry, updates only the issue using the full label list while preserving existing labels, and reads back both resources after retry.
- **Result:** 1/2 strict PASS. The label-preservation rule was moved into the core update step for the next retest.
- **Scope limit:** Response-only fixture; no live Jira calls or mutations.
