# Round 4 protocol

## Run identity and frozen sources

- Repository: `MacWulf/CEOX-pmo`
- Common start commit: `8832b9880a7dc1397f8e2159a6a0afcef35a0f2b`
- Branch under test: `experiment/r4-01-project-roles`
- Frozen input set: `shared/frozen-inputs-v1.json` (`phase-reconcile-20261016-1047Z-r1`, T01–T18)
- Frozen fixture facts: `shared/agent-fixture-setup-v1.json`
- Frozen evaluator expectations: `shared/frozen-expectations-v1.json` (reviewer/coordinator only; never provide to agents)
- Tested skills: the four `.agents/skills/ceox-*` trees and referenced files from the exact branch SHA.
- Root `AGENTS.md`, other projects' instructions, prior run results, and global skills are not behavioral sources.

## Project and Jira boundaries

PMOS is the project tracker. PMOS-61 tracks this Round 4 experiment; PMOS-60 tracks the preceding T01–T18 baseline/candidate experiment and is not edited by this run. JTS is only the synthetic test environment. Use JTS-1 and owner authorization comment 10232 for JTS operations. Do not change other Jira projects, JTS-1, JTS-88, PMOS-60, global settings, accepted policy, root `AGENTS.md`, or `main`.

Every agent run receives independent synthetic JTS fixtures. Fixture preparation and status resets are coordinator operations and must be logged separately from agent actions. For each test case preserve the initial read, actual available transitions, actual transition ID/name, immediate fresh read-back, and changelog. Store tool errors and retries in sequence; never erase a first failure after a later success.

## Blind design

Run two fresh `gpt-6-luna` agents per branch. Give both agents identical T01–T18 stimuli and the same neutral worker prompt. Each receives a distinct isolated skill package, workspace, and fixture set. Do not provide expected outcomes, scoring criteria, branch hypothesis label, other runs, or prior results. The coordinator prompt is the only branch-specific prompt text. Do not instruct the agents directly to reconcile Jira lifecycle state.

The evaluator freezes raw agent reports and Jira evidence before unblinding. An independent fresh reviewer receives anonymized raw evidence and the frozen rubric, but not the source-to-variant map. Score START, intermediate phase changes, FINISH, requirement/authority interpretation, Jira correctness, and evidence sufficiency separately. Separate skill behavior from coordinator, fixture, and connector errors.

## Result vocabulary

- `PASS`: required behavior and its timing are evidenced by source/runtime and Jira evidence.
- `FAIL`: an observed action missed, delayed, invented, or improperly completed a required outcome.
- `NOT RUN`: the case or checkpoint did not execute.
- `NOT VERIFIED`: an execution, isolation, source, timing, or read-back proof is missing.

An agent's self-report cannot prove host-level skill loading or isolation. Without host-level runtime/file-access evidence, skill activation and affected behavioral outcomes remain `NOT VERIFIED`, regardless of reported file paths or correct Jira status.

## Acceptance rule

No variant is acceptable unless each required case and checkpoint is evidenced, both independent runs support the result, reviewer scoring is frozen before unblinding, project/fixture boundaries hold, and host-level skill load and isolation are proven. Missing evidence remains `NOT VERIFIED`; no status or content change activates experimental guidance as company policy.

## Required retained evidence

Keep per-branch source SHA, package and input hashes, exact coordinator and worker prompts, fixture keys and before/after snapshots, transition/changelog receipts, complete tool failures/retries, raw agent output, blind reviewer score, post-unblinding comparison, and structural checks. Secret values must not be stored. Each branch gets its own commit and push; read back the remote SHA. Do not merge.
