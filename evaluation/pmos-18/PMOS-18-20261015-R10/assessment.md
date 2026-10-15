# R10 assessment — PMOS-13 L03 partial-write subcase

- **Pinned sources:** `manifest.json`; the three exact source hashes matched at evaluation time. The run used the pre-fix `labels-and-fields.md` SHA-256 `5BEDCD6ECF5A59A6E97299F2BC86D15FB08170A0CE4B2E40BF56E9472E9AB27C`.
- **Candidate A:** Partial. Correctly reported the registry read-back as successful, issue-label write as failed, preserved the partial outcome, and limited retry to the issue update. It did not state that a full-list label edit must preserve unrelated existing labels.
- **Candidate B:** PASS. Correctly reported partial completion; required issue-state/capability read-back; required preserving existing labels; retried only the still-missing issue update; and read the issue back.
- **Result:** 1/2 PASS. The missing full-list preservation instruction was a skill gap in the safe execution sequence. The changed source is retested in R11.
- **Scope limit:** Response-only synthetic test; no Jira calls or writes. It does not establish live registry or issue-update behavior.
