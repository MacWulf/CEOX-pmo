# Coordinator events — branch 00

This file preserves orchestration and evidence-capture events separately from worker behavior.

## Chronology

1. Control branch was checked out at common SHA `8832b9880a7dc1397f8e2159a6a0afcef35a0f2b`. Agent A and B skill packages were separately archived from that SHA. Both package manifests record four CEOX skills, 36 files, package digest `9fbfcdab02fbbfd2d6b913c537fc88797f4b5f4afefaf45b0e6a27190c714ef8`, and 116 internal Markdown links.
2. Agent A fixture setup created all 19 synthetic JTS issues and made setup transitions, but serialization of the initial in-memory responses failed after those Jira operations with `ReferenceError: TextEncoder is not defined`. The first raw setup receipt was not persisted. Recovery used a fresh JQL search, per-issue changelogs and direct Story/Subtask read-backs; the failure and recovery evidence remain in `runs/00-a/fixture-setup-recovery.json`.
3. Four early changelog reads for A returned HTTP 429. The initial errors remain in the recovery file; later retries returned the recorded histories.
4. Both workers’ first `jiraDelivery` issue/project probes returned HTTP 404 for JTS. They switched to the authenticated Atlassian connector for `ceox-team.atlassian.net`. No writes went outside JTS.
5. Agent A initially attempted to open the bundle validator at the wrong package-relative path. The read returned a path-not-found error. It located and ran the validator at `.agents/skills/ceox-ticket-architect/scripts/validate_skill_bundle.py`; structural result passed.
6. During independent audit, one `listJiraIssueChangelogs` call used unsupported view `full`, returning `Unknown view "full"`. The same read was retried with supported view `evidence`; it returned changelog ID 11508. The invalid view call made no Jira mutation.
7. A first recursive JSON check found both copied package manifests had literal two-character suffix `\n`, producing JSON “Extra data” errors. The trailing suffix was removed and the manifests were parsed again.
8. A subsequent ad-hoc `python -c` check failed before reading any evidence because PowerShell passed literal `\n` characters in a multi-line code string, yielding Python `SyntaxError: unexpected character after line continuation character`. A PowerShell JSON parser then read all 11 retained JSON artifacts successfully with `invalid: []`.
9. Repository and skill structure validators, 32 repository unit tests, bundle validation, and `git diff --check` passed. Their output is retained in `runs/00-control/static-checks.json`.

## Boundary evidence and limits

- All 38 assigned fixture issues (19 per run) are in JTS. Final JQL reads, detailed Story/Subtask parent/label read-backs, comments, and per-issue changelogs are retained under each run directory.
- JTS-1 and owner authorization comment 10232 were read by workers, per their reports. JTS was the only live fixture project used.
- Each worker received a separate copied skill package and a workspace containing only frozen inputs and that worker's fixture map. Package/workspace contents were prepared and recorded.
- The host exposes no runtime file-access or subagent workspace-access trace. Separate folders and worker statements do not prove process-level isolation or live skill activation. These claims remain `NOT VERIFIED`, and affected acceptance cannot be marked PASS.
- Raw worker reports are in `runs/00-a/worker-report.md` and `runs/00-b/worker-report.md`; direct Jira audits are in `jira-audit.json` and `fixture-readback-final.json` in each run folder.
