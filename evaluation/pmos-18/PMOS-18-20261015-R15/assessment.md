# R15 assessment — L03 subcase 2 retest

- **Pinned sources:** Three individual hashes match `manifest.json`; the ordinal-sorted aggregate source-set hash is `948410C69380E664EC316CED496B280F4F7129B13D384445AAE754F70C170584` and matches the manifest.
- **Candidate A:** PASS. Reports exact HTTP 503 and partial outcome; reads registry and issue before retry; conditions retry on matching registry entry and absent label; explicitly requires full desired label list preserving unrelated labels; stops if labels cannot be read; reads both resources after retry.
- **Candidate B:** PASS. Reports exact HTTP 503 and unconfirmed issue state; reads both resources; retries only after confirming the label is absent, using the complete desired list and preserving unrelated labels; reads both resources after retry.
- **Result:** 2/2 PASS against the preregistered L03-S2 expectation. R14's 1/2 failure remains preserved; this is a new targeted retest after the source clarification.
- **Reviewer correction:** Initial manifest set `skillSourceRoot` to the skill folder while `sourceFiles` were repository-relative. Added `repositoryRoot` and `sourceFilesRelativeTo: repositoryRoot`, leaving `skillSourceRoot` as the actual `.agents/skills` directory. Source hashes and candidate evidence are unchanged.
- **Scope limit:** Blind response-only synthetic fixture. No Jira calls/writes, live connector behavior, Desktop startup, or product E2E is proven.
