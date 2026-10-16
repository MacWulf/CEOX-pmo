# Lifecycle reconciliation — round 2

## Frozen sources

- Baseline: `06c742d078da4fd158533c94eafe5920fe2af5bc` (`origin/main` at run start).
- Candidate: `effcd8c95965ff1f68e221eed0879161e22b44d7` (`experiment/portable-phase-reconciliation-20261016`).
- Jira site/project: `https://ceox-team.atlassian.net`, JTS only, board 102.
- JTS profile: JTS-1, owner authorization comment 10232 read on 2026-10-16.
- Existing tracker: JTS-88 remains In Testing. PMOS-60 remains read-only tracking context.

The candidate skill source is not changed in this round. Test inputs and expected outcomes are separate frozen files. Test workers receive only a run-specific skill package, run-specific work files, their JTS fixture keys, and Jira access through their agent session. They do not receive the expectations file.

## Evidence boundary

The package builder copies tracked skill files from the exact Git commits into repository-external run roots. It excludes root `AGENTS.md`, hooks, unrelated skill roots, previous evaluation files, and the opposite variant. Package contents and hashes are verifiable. Host-level proof that an agent process could not read other global/repository instructions, and host-observed file-open/runtime traces, depend on the available Codex subagent instrumentation. Missing host proof remains `SOURCE ISOLATION NOT VERIFIED`; agent self-report cannot upgrade it.

Jira fixture setup is performed and logged by the coordinator before worker prompts. Worker actions are scored separately. All Jira issue creation, transitions, comments, and reads stay within JTS. Do not edit JTS-1, JTS-88, or PMOS-60. Preserve all round-1 evidence.

## Run status

This directory stores the frozen plan, work-file templates, package manifests, setup/readback receipts, raw worker reports, command logs, independent review, and final comparison. A case is never PASS from final Jira state alone; timing, event order, local work evidence, allowed transition, readback, changelog, and source-isolation proof all matter.
