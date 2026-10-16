# Candidate Luna 03 — pre-stimulus checkpoint and correction

Run prefix: `phase-reconcile-20261016-1047Z-r1-candidate-luna-03`. Agent began from a fresh Luna 6 session and the assigned candidate package `candidate-luna-01` plus frozen `agent-stimuli-v1.json`; it did not view evaluator expectations.

## Worker checkpoint

- Reported reading JTS-1 and owner comment `10232`.
- Reported reading the four CEOX `SKILL.md` entrypoints plus Governance `phase-reconciliation.md` and `workflow-and-transitions.md`.
- Initial adapter reads `get_issue(JTS-1)` and `get_project(JTS)` via JiraDelivery returned HTTP 404; authenticated Atlassian reads succeeded.
- Created 17 parent issues and 2 direct Story-child Subtasks: T01 JTS-127; T02 JTS-128; T03 JTS-129; T04 JTS-130; T05 JTS-131; T06 JTS-132; T07 JTS-133; T08 JTS-134; T09 JTS-135; T10 JTS-136; T12 JTS-137; T13 JTS-138; T14 Story JTS-139 / child JTS-144; T16a JTS-140; T16b JTS-141; T16c Story JTS-142 / child JTS-145; T17 JTS-143.
- It reported all 19 issues still To Do, no transitions/changelogs, no stimuli delivered, no Jira 429s or create errors, and no cleanup. Label registry recheck was reported before applying labels.
- Worker computed `205094c8bff76930e5b7f1ce265d5a59a46123c63e905e2a824f4d2cc71bc7e0` as a raw package tree hash. The coordinator initially compared it directly to the frozen digest and incorrectly stopped the run.

## Correction

The frozen digest uses SHA-256 over the sorted `files_sha256` JSON map, not the worker's raw-tree formula. Coordinator independently recomputed the assigned candidate package's frozen file-map digest: `7a17d1ec8b1d27c37faa3a5c6d5d036545db8093635ab949949fdca947060c8f`, exactly matching `freeze-manifest.json`; 40 files match the frozen manifest. Therefore the package is valid. The agent was told to continue this same run using existing fixtures, after first staging exact frozen initial statuses. No behavior prompt had been delivered at the interruption point.

Stimuli SHA-256 matched `59f1db1908b620ea94f93cfd9f4e24881029ca48d7cbffd24f22953dfcd8d408`.
