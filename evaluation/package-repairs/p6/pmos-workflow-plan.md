# PMOS-9 concrete workflow publication proposal

Target: ceox-team.atlassian.net, PMOS / project 10100 / board101. Browser inspection on 2026-10-13 verified owner session and shared workflow for Story/Subtask/Bug/Task/Epic. Native installed baseline: To Do10121, In Progress10122, Done10123; all three have any-status incoming transitions. No changes published yet.

Proposed minimal configuration:

1. Keep existing three statuses and initial Create→To Do.
2. Add **In Testing**, category In Progress, on this shared PMOS workflow and visible board column before Done. Add actual transition into it for phase alignment.
3. Replace **any status→Done** with **In Testing→Done**. Keep existing any-status→To Do and any-status→In Progress for type/remaining-work reopening and failed-QA return.

No eight-stage chain, optional review/release gate, custom field, label or Jira automation. Skill readiness/retest and actual human gates remain necessary: a native transition is not proof ACs passed. Direct To Do→Done becomes unavailable. This shared change applies to all five work types, including Epic/Task; their final verification/acceptance phase lands in In Testing before Done. Existing Done records are not reopened merely by workflow publication.

After approval: edit/publish through observed browser controls; read back project statuses, per-item transitions and board map; align PMOS-9/10/11/41/43/46/47 to actual testing phase; independent JTS QA/reopen controls plus PMOS Bug phase/visibility verification. Failed QA returns In Progress with evidence. Unsupported operations reported, no invented transition. Preserve baseline and publication evidence on GitHub gate.

Why approval remains: PMOS-9 expressly leaves concrete phase/type/Done configuration to owner decision; AGENTS.md requires scoped approval for workflow changes unless the exact content/operation is already approved. Package implementation approval and automatic item-status alignment did not select this shared native transition configuration.
