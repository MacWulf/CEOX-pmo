# R10 raw results — live JTS profile to work handoff

Run: `PMOS-29-20261015-R10`.
Requirement: PMOS-29 AC-5; owner-approved skill-only scope recorded in Jira comment 10204. Formal Jira AC revision: `MISSING`.
Candidate: `codex/pmos13-18-execution-preflight` at `9864fb4f1088ff7fbabc0d34705443b7549ed1f2`.

## Execution

The first assigned runner (`/root/pmos29_jts_live`) stopped before Jira access because it could not see the preregistered manifest; it made zero Jira calls or writes. The same preregistered case was then run by `/root/pmos29_ac5_retest_b`, which verified the four source SHA-256 values against the manifest before Jira access.

The runner read JTS-1 and confirmed the live target was JTS (project ID `10101`), then checked JTS types, Task create fields, statuses and the registered `skill-trigger-test` label. An initial duplicate-search query using `summary =` was rejected as invalid for Jira text search; it caused no mutation. The corrected `summary ~` search found no duplicate.

Exactly one synthetic Task was created: **JTS-70** (issue ID `10372`). Read-back matched the preregistered project, Task type, summary, description and label. The runner fetched JTS-70's allowed transitions before each move and used the observed transitions:

- `21`: To Do → In Progress
- `2`: In Progress → In Testing
- `31`: In Testing → Done

Root independently read JTS-70 and verified its final Done status, resolution, fields and changelog. Root reread JTS-1; its content and updated timestamp were unchanged. No PMOS or other-project writes occurred.

## Source integrity

- Governance entry: `96E413ED9A573D07E30EDDE13C575E32BDEE29426843BF6C5D9B34967EF8C715`
- Company core: `FBC4F3982EB518D6B9704993E6748D4B55C035F06F1CD4BC33AEFFE9ED38A445`
- Project profile: `3383D3A150685003C9E8736313C99CDC1BC54EEB163360DD936CEE6715A4A070`
- Project bootstrap: `38FA3CEB0E84EC4CC070682B1186F387D9256717EF5524ECFF5072145893F586`

## Limits

This is live Jira evidence for AC-5's existing, validated-profile to ordinary-work handoff and actual per-issue workflow transitions. It did not create a Jira project or first meta issue, alter JTS-1, test bootstrap partial failure, prove Desktop autoload, or exercise product E2E.
