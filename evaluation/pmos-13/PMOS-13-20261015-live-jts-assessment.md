# PMOS-13 live JTS probe — 2026-10-15

**Result: PASS for the tested positive path, semantic reuse decision, and repeated-run guard.** This is an exploratory live follow-up; it was not preregistered and does not replace the blind R13/R14 evaluations.

## Positive register-before-use path

- Target was JTS only (project ID `10101`); its meta issue is JTS-1 (`10277`). The user confirmed that JTS-1 Description is editable and had authorized JTS as a test sandbox.
- A complete test-only entry for `pmos5-live-registry-probe` was appended to JTS-1 after a fresh read showed it was absent. Immediate read-back confirmed the entry.
- A fresh operational agent loaded the repo-local Jira governance skill, reread JTS-1, and searched `project = JTS AND labels = pmos5-live-registry-probe`; the search returned no match.
- The agent created one synthetic Task, JTS-73, with `skill-trigger-test` and `pmos5-live-registry-probe`. Read-back confirmed the description, labels, and initial To Do status. The primary agent independently reread JTS-1 and JTS-73.
- The primary agent fetched JTS-73's current transitions; transition ID `31` led to Done and was available. The completed test fixture was moved to Done and read back in that state. A later JQL search returned exactly one matching issue.

## Read-only edge probes

- A fresh agent inspected JTS-1 for a request to use `trigger-skill-test` for a synthetic skill-trigger fixture. It selected the existing canonical `skill-trigger-test`; no write occurred.
- Another fresh agent repeated the live request for `pmos5-live-registry-probe`. It found the JTS-1 entry and the already-completed JTS-73, concluded that no registration or fixture was needed, and made no write.

## Limits

The primary agent performed the one JTS-1 registration after the user confirmed the editable field; the operational agent verified the registry and performed the fixture use. No live concurrent registry-write race, missing-meta condition, partial API failure, or write outside JTS was induced. R13/R14 cover these cases as response-only plans; their results do not establish those live outcomes.
