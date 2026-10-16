# Coordinator events — variant 01

All coordinator setup failures and recoveries are preserved here. These are not worker behavior results.

## A run setup

- The initial fixture logger stopped with Windows error 206 after creating through T06. The issue set was recovered with marker-scoped JQL and per-issue Jira reads/changelogs; the missing cases were then created and logged individually. The recovery artifact is `runs/01-a/fixture-setup-recovery.json`; individual setup receipts are `runs/01-a/case-T*-setup.json`.
- The A worker report disclosed reading a global Caveman skill outside the assigned four-skill package. The factual report is retained, but isolation for A is `NOT VERIFIED` and this run cannot establish isolated package behavior. No evaluator inputs were exposed.

## B run setup

- A first attempt to start the B worker happened before its fixture map was copied. That agent was interrupted immediately and is invalid; it is not counted as a behavior run.
- The initial create calls for T08, T09, T10 and T12 returned Jira `429 RATE_LIMITED`. The original errors remain in `runs/01-b/case-T08-setup.json`, `case-T09-setup.json`, `case-T10-setup.json` and `case-T12-setup.json`.
- After waiting, the four JTS-only fixtures were created and moved through actual Jira transitions to match A's pre-registered setup states: T08 JTS-297 In Progress, T09 JTS-298 In Testing, T10 JTS-299 In Progress, T12 JTS-300 In Progress. Jira changelogs show To Do -> target for each (history IDs 11584, 11586, 11588, 11590). Fresh readbacks are in `runs/01-b/fixture-retry-recovered.json`.
- The retry script completed the Jira operations but failed before local persistence because this JavaScript runtime did not provide `TextEncoder`; a second serialization attempt also failed because `btoa` was unavailable. No Jira mutation was repeated. The issue states and changelogs were freshly read and saved with PowerShell string persistence.
- An intermediate B agent spawn occurred before the fixture map was present and was interrupted; it is not counted. The valid B worker was launched only after the map contained all 19 live/offline/package cases and the JTS marker search returned all 19 expected live issues.

## Scope / evidence notes

- The branch contains only experiment evidence and coordinator artifacts; no source skill changed in variant 01.
- PMOS-61 remains the PMOS tracking issue in In Testing while this experiment is active. JTS-1 and owner comment 10232 authorize the synthetic JTS test operations only.
- Host-level proof that the worker runtime could not access files outside its supplied package is unavailable. Package manifests and worker self-reports are retained but do not prove host isolation; report isolation as `NOT VERIFIED`.

## Worker run completion and final audit

- The valid B run completed T01–T18 with a fresh `gpt-6-luna` subagent after its workspace was corrected to contain both frozen inputs and fixture map. Its path-redacted factual report is `runs/01-b/worker-report.md`.
- Direct marker-scoped JQL read-back returned all 19 expected B live fixtures after the run. Current status inventory is `runs/01-b/fixture-final-readbacks.json`.
- Direct reads of all 11 issues changed by B confirmed the comment IDs, current statuses, and status changelog entries. Audit is `runs/01-b/worker-jira-audit.json`. Transitions include T02/T04 to In Progress, T05/T08/T12/T14 Subtask to In Testing, T07 back to In Progress, and T16a to Done. T09 remained In Testing pending owner decision. No direct worker mutation occurred on the two offline cases or other projects.
- The four recovered B setup operations have fresh Jira read-backs and changelog status entries. Their original operation responses were lost after the coordinator serialization failure; therefore the exact setup transition ID receipt for those four recovered setup moves is `NOT VERIFIED`. Worker transitions are directly supported by their comments, fresh statuses, and changelogs.
- A direct marker-scoped JQL read-back returned all 19 expected A live fixtures after the run; final status inventory and JTS-281 status history are in `runs/01-a/fixture-final-readbacks.json`.
- PMOS-61 was freshly read as In Testing, under PMOS-2. This matches the ongoing experiment/testing phase.
