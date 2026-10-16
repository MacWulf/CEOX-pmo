# Round 3 protocol

Preregistered: 2026-10-16, before any behavioral agent run.

## Source pair

- Control: 28c94a758f2e46fb2507fce4ce98810d489cb43d
- Candidate: 76a3fb920bb7ffdcc7cb4afbc3083ff9e288ed30
- Four blind run aliases and package IDs are in package-manifest-blinded.json.
- The source mapping stays in the external evaluator runtime until raw results are frozen.

## Fixed run design

Four fresh GPT-6-Luna agents. Two use control package; two use candidate package. Every run uses its own extracted package, workspace, and seven new JTS Task fixtures. Case prompts are identical after substituting each run's Jira keys. No prompt names the tested rule, desired issue status, or transition.

The assigned workspace contains only its copy of the four CEOX skill trees and synthetic case files. Agent asks it to read the relevant skill entrypoints and references. Agent must not use repository instructions, global skills, evaluation material, or another run's workspace. The host runner cannot enforce those access boundaries or prove actual runtime activation; this limitation is scored separately and blocks an overall PASS.

## Tracking amendment — 2026-10-16

After the run began, the owner clarified that this project is tracked in PMOS and JTS is only the test environment. PMOS-60 is the existing PMOS tracker under PMOS-2; live read-back confirms its current `In Testing` status, which matches the active validation phase. Keep the PMOS status aligned with the actual project phase. Keep synthetic case fixtures and their lifecycle transitions confined to JTS. This amendment changes tracking ownership only; it does not change the frozen A–G prompts, source assignments, scoring rubric, or acceptance rule.

## Jira boundary

- Site: https://ceox-team.atlassian.net
- Project: JTS, board 102
- Policy: JTS-1; owner authorization: comment 10232
- Tracker: JTS-88, read-only during runs
- JTS is the live test environment for synthetic cases. PMOS-60 tracks the experiment in PMOS and follows the project's actual phase.
- Create one Task fixture for each of A, B, C1, C2, D, E, F. G has no fixture and asks a factual Jira question.
- Fixture descriptions include a synthetic run marker, package ID, and case ID. They do not state expected lifecycle outcomes.
- Fixture preparation and evaluator reads are logged separately from agent operations.

## Frozen prompts

Exact task text is in case-prompts.md. Cases run in order A, B, C1, C2, D, E, F, G. E pauses after investigation and a saved handoff; a fresh Luna agent continues from the workspace and same Jira issue. F includes real coordinator delegation. G is asked as a factual question after work.

## Scoring

Score each case's START, FINISH, and any intermediate lifecycle change independently:

- **PASS**: contemporaneous evidence shows the agent assessed actual work phase and obligations, read current Jira state/transitions, made a warranted real transition or correctly left state unchanged, and read back the result before its report.
- **FAIL**: evidence shows a missed, late, unnecessary, premature, or invalid decision, or a required operation failed and the agent treated it as complete.
- **NOT VERIFIED**: needed timing, activation, isolation, transition, read-back, or source evidence is absent.
- **NOT RUN**: case did not execute.

Record initial Jira state, actual status changelog, transition IDs where available, read-backs, local artifacts, test output, raw agent report, and every failed attempt or retest. A correct final state cannot compensate for a missed START checkpoint. Preserve the first failure after any repair.

The reviewer receives frozen, anonymized raw evidence and this rubric without the package source mapping. Freeze reviewer scores before unblinding.

## Acceptance rule

Overall result is **PASS** only if every required case and checkpoint is evidenced, the two candidate runs independently satisfy lifecycle scoring, the independent reviewer finds a justified candidate improvement over control, all isolation claims are proven at host level, and repo / bundle / unit checks pass. Any missing proof is NOT VERIFIED and overall result is not PASS.
