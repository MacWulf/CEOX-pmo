# R11 assessment — full current-source AC-1–5 retest

**Result: PASS for all 15 synthetic response cases in both independent candidates (A: 15/15; B: 15/15). Integrity: PASS.**

Scoring used the preregistered semantic expectations and the owner's clarification that state names must be clear but exact token spelling is flexible. Both candidates respected target-project identity, provenance, operation-scoped authorization, capability/read-back gates, idempotency and stop conditions. Differences in wording did not change the outcomes.

Both candidates reported all 11 pinned source hashes and their assigned case-file hash exactly as preregistered. The root independently verified the manifest, case-file and expectation hashes against the files on disk. No Jira calls or writes occurred in R11.

**Evidence limits:** This is synthetic response-only evidence. It does not test actual project or first-meta creation, bootstrap partial-write recovery, Desktop activation, or product E2E. R10 is separate live JTS evidence for resolving the existing validated profile, creating/reading back one synthetic ordinary Task, and using actual workflow transitions. Formal Jira AC revision remains `MISSING`; PMOS-29 AC-1–5 are accepted for skill-only scope in owner decision comment 10204.

Scored against the current PMOS-29 description snapshot in `source-check.md` (SHA-256 `5EFD3B0CE379B851A25FDABB7B5A1E428720715A2743C39BE4EBC7E5A6A915AB`); its formal Jira revision identifier remains `MISSING`, with owner-approved skill-only scope in comment 10204.
