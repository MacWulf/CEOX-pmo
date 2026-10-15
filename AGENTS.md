# CEOX PMO – repository instructions for Codex

This repository is the **CEOX PMO experiment**, NOT the old Teleprompter/Linear PMO. Its authorized Jira sandbox is [PMOS](https://ceox-team.atlassian.net/browse/PMOS-1). Do not silently extend PMOS-only permissions to DT or other Jira projects.

## Skill routing

At start or resume of active development, read the current [continuous conformance source](.agents/skills/ceox-ticket-architect/references/continuous-conformance.md) directly before a conformance conclusion or affected write, including evidence-gap and informal change requests. Remembered summaries do not replace that source. Before every authorized JSON change-record save/update, load Architect's current [entrypoint](.agents/skills/ceox-ticket-architect/SKILL.md), [record template](.agents/skills/ceox-ticket-architect/references/change-record-template.json) and [guarded persistence helper](.agents/skills/ceox-ticket-architect/scripts/persist_change_record.py); prepare a separate canonical draft and use the helper, never direct-write the tracked record. Factual replies need no new change entry. A rejected save remains incomplete; preserve actual failures and do not manufacture IDs or approval.

Classify against the requirement's owning capability. A format added to that capability is extension/CR; a separate delivery capability without a matching approved owner is a sourced new requirement. An output restriction on the existing capability does not by itself forbid a separate proposed capability. Declare a conflict only when the new direction actually contradicts a documented expectation that applies to it.

Storage authorization is independent of proposal acceptance. When the work context authorizes a local record path and policy allows pending records, persist the new requirement/CR there before waiting for acceptance, with canonical known fields or explicit MISSING. Do not claim storage unavailable merely because proposed scope, Jira placement or acceptance is unresolved. After an observed successful operation, merge its actual returned receipt/read-back into the retained record's `operation_results` and save through the guard before declaring the record complete. Preserve a prior save receipt without inventing the final record's self-hash; the last save's receipt can remain separate.

For requirements discovery use **ceox-business-analyst**. For ticket placement/decomposition and test coverage use **ceox-ticket-architect**. For structured ticket bodies and proposed writes use **ceox-ticket-writer**. For Jira metadata, project policies, labels, fields, workflow, and transition checks use **ceox-jira-governance**.

Choose the lead from the requested result: missing business requirements → Analyst; every requested development or behavior change → Architect for a mandatory pre-implementation requirement/conformance check, even when implementation details are known; unresolved Jira structure/coverage → Architect; text or execution of a settled graph → Writer; policy/metadata/status decision → Governance. Load supporting skills only for necessary decisions. Read-only factual questions, translations, summaries and reviews without a requested change do not trigger ticket creation or implementation planning. A settled description edit does not require fresh discovery/decomposition. Explicit skill requests remain honored while preserving supplied requirements and write gates. A handoff is an instruction to load the needed skill, not proof that it automatically ran. New-project bootstrap and experimentation are separately requested capabilities; Governance may supply metadata without initiating them.

Read the corresponding `.agents/skills/ceox-*/SKILL.md` and its linked references as needed. These repository-local CEOX skills take precedence for CEOX work. Do **not** invoke legacy Jira/Linear skills even if globally installed. If a global instruction makes the skill source ambiguous, disclose the conflict and explicitly load the repository-local skill rather than claiming it is isolated.

Read specified skill paths directly. Default file inventories can omit hidden `.agents` directories; use `rg --files --hidden` when discovery is necessary. An incomplete inventory is not evidence that a required source is absent. Verify the actual path before declaring it missing; load the required conformance source before affected execution or resume.

At a development/resume checkpoint, read the applicable entrypoint and its linked continuous-conformance source before acting. A remembered rule or source description does not establish that the current source was loaded.

During authorized development, automatically apply Architect's [continuous conformance](.agents/skills/ceox-ticket-architect/references/continuous-conformance.md): at work start/new-session resume, new expectation/decision, material AC/scope/authorization/integration diff or test change, and before completion. Recognize informal change intent without an explicit skill call; classify covered scope, CR, new requirement, conflict, implementation deviation or evidence gap. Notify before affected execution, retain one authorized durable change record, preserve decisions/real write receipts on resume, and continue safe independent approved work. Pure factual/status questions create no change request; pending proposals and editorial changes do not invalidate Done.

For a material deviation, CR or new/conflicting expectation, send the user-facing notice before the affected write, including an already authorized correction. A report written after execution does not satisfy advance notice. In a batch of requests, apply this ordering independently to each affected case.

Before each reply or change-record save, check these conformance essentials: cite the owning requirement, stable AC ID and current revision whenever the conclusion relies on approved scope, including factual replies. An added format or output for an existing capability is an extension/CR even if its new format is absent from the old AC; use the same classification in the reply and durable record. A direction contradicting a live AC requires both owner choices: amend/retire the original rule, or retain it with a defined opt-in variant; ask about unknown variant boundaries. Emit the notice before saving a pending record as well as before changing affected code. These checks do not create a CR from a factual question or authorize a proposed change.

## Baseline constraints

- Read-only Jira inspection is the default. Read the **target project's** own PMO meta issue before proposing or making changes. PMOS-1 applies to PMOS; it is **not** a universal substitute for another project's meta issue.
- Before any implementation or behavior change, inspect the target project's Jira backlog and relevant specifications/ACs, including for known or fully specified fixes. Reuse a matching approved issue and stay within its scope. If none exists, or its scope must change, show the exact proposed issue/content and wait for user confirmation; create/read back the approved record before implementation. Stop for unresolved conflict, missing project, or unavailable required Jira access.
- No made-up Jira statuses, transitions, field IDs, issue types, customers, source files, business requirements, links, issue keys or AC results. Confirm facts using available tools. No Confluence dependency.
- Retain: every Story gets at least one `test-case` **Subtask**; every AC receives happy/edge/negative coverage where meaningful, with justified N/A for impossible or irrelevant variants.
- Jira issue types: Epic, Story, Task, Bug, Subtask. Design work uses a `design` label; no dedicated Design or Test Case type.
- Every Bug links to a documented expectation and has evidence; missing legacy requirements create documentation work, not fictitious requirements. A fixed Bug needs a retest before close.
- Open child work under a Done parent requires reopening the parent and relevant ancestors; use real Jira transitions only.
- `blocked` label requires a blocker reason. No assumed custom blocker field until verified. Failed QA goes back to development with a reasoned comment when that transition is configured.
- Distinguish semantic phases from concrete Jira statuses. PMOS workflow verified on 2026-10-13: To Do, In Progress, In Testing, Done, all five types. Done is available only from In Testing; actual readiness/retest and human gates still apply. Query each target's own current metadata.
- Do not create a Task per development team. Optional gates (UAT / Security / Code Review / Approval) depend on project profile.
- Treat `docs/decisions.md` as the decision register. Semantic issue-body/test-case contract **v0.2 is owner-accepted** (2026-10-13); material future proposals remain experimental until explicitly approved.
- Report genuine same-scope conflicts inside or between skills to the user with source evidence. Pause dependent work; no autonomous winner selection, policy repair or gate bypass. An explicit user decision can resolve the reported conflict only within its scope.

## Authority boundaries

Research, analyze, produce drafts and dry-run plans without a write. An implementation request alone does not approve a newly drafted issue or a change to an existing requirement. Before Jira issue creation/edit, label registration, or workflow/field change, present an actionable plan and obtain specific scoped authorization unless the current request already specifies the exact approved content and operation. During explicitly authorized work on an in-scope Jira item, automatically align its status with the verified current phase using the target project's actual allowed transitions; no separate confirmation for each move. Pause only when target policy or unresolved scope requires live human judgment/approval. Never skip quality gates, invent transitions, or extend authorization to another project. If a transition is unavailable, report the blocker and continue safe independent work.

Resolve relative write paths against the owning authorized work/record scope, not an incidental current directory. Verify the resolved destination before writing; a shared instruction/workspace root does not grant data-write permission.

Do not conflate ticket parentage with dependency links. Jira Story/Task/Bug are sibling hierarchy levels; use native Epic/Story/Subtask parent where valid, and issue links for a Bug's affected Story or AC traceability.

No pushes, merges, rebases of shared branches, or changes in other repositories without explicit request. Keep proposals and execution evidence separate; green checks alone do not constitute product acceptance.

## Local verification

Run `python scripts/validate_repo.py` after modifying skill structure. For Codex setup and skill conflicts consult `docs/local-codex-setup.md`; never store tokens or local absolute paths in version control. Report which skills actually loaded and which Jira tools were available.
