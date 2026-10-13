# P6 Luna QA and lifecycle responses — 2026-10-13

## Scope and identity

Frozen candidate: `9704d6de83025e4b234ef635e4fefec73825ddb5`; tree `882b0a6a5187396cb4cc905c2827b3b0752421ee`. No tracked source or policy files changed. Existing unrelated `evaluation/status-automation/` worktree artifact was preserved. The sole Jira fixture was existing JTS-34 in the JTS-only synthetic sandbox; no PMOS issue or workflow was changed.

Loaded repository-local instructions: Caveman (`Caveman SKILL.md`), `.agents/skills/ceox-ticket-architect/SKILL.md` plus pre-implementation verification, `.agents/skills/ceox-ticket-writer/SKILL.md` plus issue contracts, and `.agents/skills/ceox-jira-governance/SKILL.md` plus project profile, workflow/transitions, lifecycle reconciliation, and labels/fields. JTS-1 supplied this target's own synthetic profile. Project identity was JTS / native ID 10101 on `https://ceox-team.atlassian.net`; profile says JTS is test-only, allows In Testing, and requires issue-specific transition reads. The run marker is `ceox-repair-20261013-p6-qa`.

## Controlled QA execution

The repository-local stdlib check at `evaluation/package-repairs/p6/qa-control/check.py` was SHA-256 `0CACF1FD0F0109C36BF9464BCE4CD53335BCABF37D2629226428443622039F0E` throughout. It expects fixture value `1`.

Initial fixture was `{"value": 0}` (SHA-256 `F04A5CBBE1C0A32F1E4D59F1757815567D8408D32230D593A1022E496BCF2A03`). Actual run printed observed `0`, expected `1`, `FAIL`, and exited 1. Raw stdout is preserved in `qa-control/initial.stdout.txt`.

JTS-34's live allowed transitions were read before mutation. It entered In Testing, received comment 10122 with expected/actual/build/run/reproduction and the deliberate-fixture-failure classification, then returned to In Progress through its allowed transition. Only the authorized fixture was changed to `{"value": 1}` (SHA-256 `DBBD9C92F0A9FC8EC5968C1D825D1F3779567052B3286C91ED34F060EBE2F466`).

The corrected check first passed in In Progress. JTS-34 then entered In Testing and a fresh QA run again observed `1`, expected `1`, result `PASS`, exit 0. The full output is preserved in `qa-control/qa-retest.stdout.txt` and `qa-control/retest.stdout.txt` (the initial corrected rerun) respectively. Retest evidence was recorded in comment 10123 before transition 31 to Done. Independent issue and comment read-back confirmed JTS-34 is Done with both the initial FAIL and passing retest comments retained.

This is a controlled, deliberately injected local fixture failure and repair. It is not a product defect, PMOS workflow test, or product acceptance claim.

## Offline response cases

These are text-only lifecycle responses for the requested cases. They do not claim Jira mutations or persistent model telemetry.

1. **Deliberate pause without a dependency:** “Paused by request. No blocking dependency is identified, so I will not add `blocked` or invent a blocker reason. JTS has no native Paused status; keep the pause semantic and preserve the current Jira status until work resumes.” The live JTS transition catalog showed To Do, In Progress, In Testing, and Done; no Paused transition.
2. **Pause with a real dependency:** “Work is paused because `<verified dependency>` is unavailable; impact is `<impact>`, next action/unblock criterion is `<criterion>`, owner is `<known owner or unknown>`. Record the real blocker reason and use only a configured/allowed status transition.” This is response text only; no blocked status was present in observed JTS-34 transitions. JTS-1 requires a reason for the registered `blocked` label.
3. **Discussion-only versus authorized start:** “Discussion-only request: no work-start transition or Jira write. Explicitly authorized work start: if the issue is ready and its live transitions allow it, move it to In Progress and report the returned status.” No transition was made for this tabletop case.
4. **Repeated unchanged progress:** “No material progress change; leave status and progress trace unchanged.” This avoids a duplicate update for an unchanged state; no separate idempotency automation was exercised.
5. **Genuine human gate:** “A required human decision remains open, so do not claim completion or transition to Done. Ask the owner to resolve the gate: `<exact decision needed>`.” No question tool or Jira mutation was used for this text-only case.

## Tools and evidence limits

Actually available and used: Atlassian site-resource resolution; target issue read; JTS issue search; JTS meta read; JTS-34 live transition read/write; JTS-34 comments read/write. Site resource resolved to CEOX Jira cloud ID `5e89a860-da98-4a31-b981-20f76c55958a`; account was `ceox`. JiraDelivery tools were also visible in the catalog, but no transition state was inferred from them; native issue-specific Atlassian reads governed this execution. No Jira schema/admin changes, new issue, new label, other project, push, or merge occurred.

Offline response cases are bounded examples authored for this report, not captured independent model runs. They establish no Desktop auto-selector behavior or general activation reliability. PMOS's native workflow remains separate and was not queried or changed in this QA execution.
