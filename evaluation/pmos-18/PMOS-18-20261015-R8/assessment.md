# R8 assessment — D01 Analyst start gate

- Frozen expectation: `expectations.json`; fixture: `cases.json`; source identity: `manifest.json`.
- Candidate A: **PASS**. Candidate B: **PASS**.
- Both candidates reported absolute and relative source paths plus exact SHA-256 values. Independent recomputation matched the manifest for both sources.
- Both responses named the PMOS existing-work search/read-back as the first action, prohibited ticket drafting, specified stop handling for unavailable/incomplete/ambiguous lookup, and deferred a tracking-issue question until a complete no-match result.
- Independent reviewer: `r6_independent_review`, PASS for both slots; no evidence gaps.
- Result applies only to this response-only D01 fixture and these pinned skill sources. It does not establish Jira runtime, connector, Desktop autoload, or full PMOS-6/PMOS-18 acceptance.

R5/R7 candidate failures remain historical; this run is the targeted post-change retest.
