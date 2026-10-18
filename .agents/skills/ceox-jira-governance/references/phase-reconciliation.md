# Portable lifecycle phase reconciliation — supervised pilot

**State (2026-10-17):** The version merged into `main` through PR #10 is now used in a supervised pilot during actual work. This is not general company policy. Fully autonomous operation, automatic skill activation, host-level instruction isolation and elimination of Jira-write risks are not established by this decision. The procedure below remains portable across agent hosts; do not require Codex, root `AGENTS.md`, hooks, or host-specific tools. Its normative operating steps are unchanged by the pilot-status update.

## Applicability and ownership

During **explicitly authorized substantive work** on a verified owning Jira issue, the coordinating skill/agent is responsible for phase reconciliation. Use the accepted [company work-tracking and status rule](company-core.md#substantive-work-tracking) for what counts as substantive work and its exceptions. Follow the target project's own validated profile (including relevant meta-ticket policy comments), current issue-type workflow, and available issue transitions. A project's status names, permissions or policy are never portable defaults.

Each independently tracked work item has its own lifecycle state. Delegates share the owner's work item unless a separately authorized issue tracks their deliverable. Assign exactly one status-write coordinator per issue to prevent competing transitions; delegation never silently transfers lifecycle accountability.

## Mandatory checkpoints

At the start and end of every authorized substantive activity, and whenever the work materially changes phase, reassess the owning issue's lifecycle state.

Determine the appropriate Jira status from the actual work, verified outcomes, remaining obligations, and the target project's workflow and approval rules.

If the current status differs, perform an authorized transition and verify the result. Otherwise, leave it unchanged.

Report unresolved discrepancies. Never assume that completing an activity means completing the issue.

## Required procedure

At each checkpoint:

1. **Identify** the authorized site, project, owning issue, current task scope, and the applicable project-profile source and version if known.
2. **Observe** the activity underway, its deliverables, remaining work and actual evidence. Infer the semantic phase independently of the issue's Jira status. Separate planned test execution from evidence of active testing and from validated completion.
3. **Resolve** the owning issue type's project-mapped Jira status, readiness/exit criteria, required child/retest evidence and any live human gates. Use [workflow and safe transitions](workflow-and-transitions.md) and [special lifecycle handling](lifecycle-reconciliation.md).
4. **Read and compare** the issue's actual current Jira status against its evidence-supported mapped phase. If aligned, do not write or repeat a no-change comment.
5. **Gate** the proposed transition: it must be justified by observed activity and objective readiness, already within authorized scope, and must not skip a required human decision, security/quality gate or test.
6. **Discover and transition** only if different and permitted: get that specific issue's **currently available** transitions for the acting principal; report the mismatch and intended move; perform the exact transition to the mapped status without redundant status-only approval.
7. **Verify** the resulting Jira status by a fresh read-back, preserving the actual transition receipt. A request to move or a nominal tool success without read-back is not a verified status change.
8. **Record** the meaningful change or unresolved mismatch in the existing authorized work evidence. Continue independent safe work if a transition is impossible; do not invent a fallback status or silently claim synchronization.

## Semantic phase interpretation

- Discovery, analysis, requirements evaluation and drafting are **active work**, even without implementation or executed product tests. Their exact representation depends on the project profile.
- Running unit tests or a smoke command *inside implementation* does not by itself move the owning issue into a dedicated testing phase.
- Beginning an approved, distinct validation campaign, independent evaluation, or regression/retest cycle is evidence of a testing activity. Move to the mapped testing state only when that project's phase semantics and any applicable entry/readiness criteria permit it.
- An unexecuted test plan proves neither testing completion nor a PASS. Test-case execution, evaluation, independent review, acceptance and final completion are separate evidence states.
- A failed QA requiring corrective work leads back to the configured working phase with the required issue/comment evidence when permitted. A new retest after correction produces a new checkpoint.
- Deliberate pause is not automatically a dependency blocker or Done. Follow the [lifecycle reconciliation rules](lifecycle-reconciliation.md) for pause, reopening and type-specific ancestor handling.
- Parent, Epic and Subtask statuses must each reflect **their own** remaining deliverable and phase, never be copied automatically from a child or reviewer.

## Delegate handoff

Before delegation, identify the owning issue and who has authorized status-write responsibility. A delegate supplies observed progress, candidate/build revision, evidence, and any claimed phase change. The coordinator verifies the claim before reconciling; a delegate's statement is not proof of Jira mutation or test acceptance. If the delegate has explicitly received independent issue ownership, prevent duplicate writes and reconcile that issue separately.

## Checkpoint outcomes (internal, not Jira statuses)

- `ALIGNED`: verified issue status matches the observed and permitted phase; no mutation needed.
- `UPDATED`: justified transition executed and status read-back verified.
- `GATE_PENDING`: readiness/approval gate prevents the requested move.
- `DRIFT`: evidence-supported phase differs from status but reconciliation failed.
- `UNAVAILABLE`: required Jira capability, mapping or transition cannot be obtained.
- `PHASE_UNRESOLVED`: activity or evidence is too ambiguous to justify a phase change.

Use these classifications for test evidence and reporting only. **Do not** create Jira labels, fields or statuses for them. Avoid repeated no-change chatter or blind retry loops. Status synchronization does not prove requirement conformance or successful acceptance testing.

## Portability and validation

A compliant evaluator must be able to load the four CEOX `SKILL.md` entrypoints and their linked references **without reading the repository-root `AGENTS.md`** or relying on Codex hooks/tool wrappers. Execute negative controls to confirm that reading/discussion alone never updates Jira. Any missing required reference, effective profile, transition permission, real readiness evidence or read-back prevents a behavioral PASS; keep partial and initial failure evidence intact.
