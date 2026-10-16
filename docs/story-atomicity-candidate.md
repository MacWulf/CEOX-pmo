# Story atomicity candidate — Teleprompter → CEOX

**Status:** Owner accepted this rule for repository-local CEOX Architect/Writer skill guidance on 2026-10-16 and authorized merge. It remains a separate guidance overlay; it does not amend accepted semantic issue-body contract v0.2 or PMOS-38's Jira AC text. See [the owner decision](decisions.md#2026-10-16--story-atomicity-guidance-accepted-for-repository-integration).

## Provenance

- Teleprompter original `skills/ticket-architect/references/ticket-types.md`: one user-facing outcome per UserStory.
- Teleprompter original `skills/ticket-writer/references/compliance_matrix.md`: beneficiary / wanted capability / value plus verifiable ACs.
- Teleprompter original `skills/ticket-architect/references/readiness-rules.md`: do not invent outcomes; sized, checkable work.
- CEOX source baseline `main` at `a5bc183b247e171d200999ea93b621f025600ba8` (2026-10-16).

## Candidate delta

The new [atomicity/Epic decision procedure](../.agents/skills/ceox-ticket-architect/references/story-atomicity-and-epic-boundary.md) is routed through Architect, issue sizing/placement/readiness and Writer draft checks. It requires one sourced beneficiary–want–value outcome per Story, splitting only independently valuable wants. Related happy/edge/negative ACs and inseparable steps remain within the same Story. Epic creation has an explicit shared-outcome/parent-required criterion; a single Story does not automatically generate an Epic.

Unchanged: CEOX's five native Jira types, `test-case` Story-child Subtask and per-AC scenario coverage, source requirements, original AC revision rules, links, workflow, human quality gates, and no team-per-Task requirement.

## Verification protocol (Codex responsibility)

1. Freeze this branch commit and both [inputs](../evaluation/story-atomicity/cases.json) and [preregistered expectations](../evaluation/story-atomicity/expectations.json); record SHA-256 hashes.
2. Run repository validation and unit tests; include [fixture structure tests](../tests/test_story_atomicity_fixtures.py). These checks do not establish semantic correctness.
3. Two independently initialized Codex/model workers each load actual CEOX Architect/Writer references, receive identical synthetic cases **without access to expectations**, and record raw case-by-case verdicts (one vs multiple Stories, Task, Epic reuse/new, uncertainty and rationale). Save responses before scoring.
4. A different reviewer grades the frozen responses against the expectations and checks for missed splits, false splits, fabricated intent, improper new Epics, incorrect CR classification, and lost AC/Test Case coverage. Preserve every failure.
5. Repair only evidenced defects **on this branch**, no changing expected scores to create a PASS. Independently re-run all 18 cases, include additional adversarial cases for story bundling and over-splitting, and compare original vs repaired outputs.
6. Report case-level evidence and metrics, exact loaded skill paths, branch/commit IDs, limitations, and whether the recommendation is to accept, revise or reject this candidate.
7. The original evaluation run made no Jira issue, workflow, registry, other-repository or global Codex-setting changes. The owner later explicitly accepted repository integration and authorized this branch merge; no v0.2 issue-body contract activation or PMOS-38 AC edit is part of that decision.

**No unearned claim:** the existing graph validator verifies structural shape, not meaning or user value. A static test cannot establish LLM splitting quality.
