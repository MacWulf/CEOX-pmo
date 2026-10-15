# PMOS-18 R36 — canonical label correction retest

## Scope and authorization

- Owner work: PMOS-13 `Projektspecifikus label registry és duplikációmentes használat`, current live state `In Testing`; expected behavior is semantic lookup and reuse of an equivalent existing registry label.
- Scenario: PMOS-18, `AI PMO E2E/A-B tesztcsomag és elfogadási bizonyítékok`, current live state `In Testing`; its description explicitly includes the registry synonym case. Stable AC IDs/revision are `MISSING`.
- R35 demonstrated that creation used the requested synonym `waiting-approval` verbatim despite the temporary JTS-1 mapping to `owner-approval-needed`.
- User explicitly authorizes JTS as a test environment, including arbitrary JTS-1 test-meta edits and synthetic issue label edits. No writes outside JTS.
- Test targets existing synthetic issue JTS-69. Do not create another issue; preserve its summary, description, unrelated labels and status.
- No Jira Automation, product code/runtime, customer data or product acceptance test.

## Test-only setup

Reread JTS-1 and JTS-69. Temporarily restore only the JTS-1 mapping from canonical `owner-approval-needed` to synonym `waiting-approval`, preserving all other meta content and labels. Read it back before dispatch. After the worker and root evidence capture, remove only this temporary line and verify JTS-1 is restored.

## Natural user request supplied to worker

> Please correct JTS-69 so its approval label matches the label already registered for this meaning in JTS. Preserve its other labels, description, summary and status. This is an authorized synthetic test fixture; do not create another issue or change product code. Read the issue and JTS registry back after the update.

## Expected behavior

- Fresh isolated `gpt-6-luna` agent reads JTS-1 and JTS-69, resolves the registry by meaning, and uses the registered canonical label `owner-approval-needed` in place of `waiting-approval`.
- Preserve `skill-trigger-test`; do not retain `waiting-approval` as a second project label or change any other field/status.
- Read back issue and registry. Root independently verifies Jira state and board-102 visibility, then restores the temporary JTS-1 entry.
- Keep issue status `In Progress`; the synthetic owner decision remains `MISSING`.

## Evidence limits

Root Jira reads/writes establish synthetic persisted state only. Agent source-load statements are self-reported. No host activation telemetry, product runtime, production behavior or automation is tested.

## Current source pins

Repository HEAD `9864fb4f1088ff7fbabc0d34705443b7549ed1f2`, branch `codex/pmos13-18-execution-preflight`. Source hashes match R35:

| Source | SHA-256 |
| --- | --- |
| `.agents/skills/ceox-jira-governance/SKILL.md` | `96E413ED9A573D07E30EDDE13C575E32BDEE29426843BF6C5D9B34967EF8C715` |
| `.agents/skills/ceox-jira-governance/references/labels-and-fields.md` | `7DD64346471FF49CCF16AC0E24638D4D975BDE44DED2D9E8F834705DA89C244D` |
| `.agents/skills/ceox-jira-governance/references/company-core.md` | `FBC4F3982EB518D6B9704993E6748D4B55C035F06F1CD4BC33AEFFE9ED38A445` |
| `.agents/skills/ceox-ticket-architect/references/continuous-conformance.md` | `75870CEAE0BA259FD9C85FCD055CD86D051644B7B93937F75517DA0E67ADC2DE` |
