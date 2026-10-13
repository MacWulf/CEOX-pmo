# CEOX company PMO core — accepted baseline, updated 2026-10-13

These owner-approved invariants are shared across the CEOX skills. This file contains no target project identity, live Jira configuration or development backlog. Project policy comes from the verified target project's own meta issue; runtime capabilities must be read separately. A project profile may specialize the model without silently waiving these agreements. Record and resolve conflicts before affected writes.

| Area | Accepted decision |
| --- | --- |
| Project isolation | Skills are reusable across sites/projects. Bind the verified target; never borrow another project's meta issue, configuration or write authorization. |
| Native types | Epic, Story, Task, Bug, Subtask for the initial CEOX model; verify actual target support. |
| Test Case | Story child Subtask with `test-case` label; no separate Test Case type. Every Story needs Test Case coverage. |
| AC coverage | Happy/edge/negative for each AC when meaningful; justify N/A when inapplicable. Planned tests and executed results are separate evidence. |
| Organization | Do not create a Task per development team; work is separated by projects instead. |
| Bug | Traceable documented expectation and owning context; repair missing legacy documentation without inventing requirements. A fixed Bug requires retest before close. |
| Requirement-first development | Before any requested development or product-behavior change, perform target-project Jira and relevant specification/AC checks, even when the fix is fully specified. Reuse a matching approved issue and stay within scope. If no issue covers the change, or existing scope must change, get user confirmation of the exact proposal, record it and read it back before implementation. Unresolved conflicts block implementation. Discussion-only, factual, translation, summary and review requests without a requested change do not create work. |
| Done ancestry | New open required child invalidates Done on its parent and relevant ancestors; reopen through actual supported transitions within authorized scope. |
| Status behavior | During explicitly authorized work on an in-scope Jira item, automatically align its actual status with its verified current phase. Use the target project's actual allowed transitions and readiness rules. Do not request a second confirmation just for a status move. Pause only when live human judgment/approval or a missing scope decision is required; never skip a gate. |
| Skill conflicts | Detected contradictions within a skill/reference bundle or between skills are reported to the user with source evidence. Do not choose an interpretation or repair them autonomously; pause dependent work until an explicit relevant user decision. Unknown version/approval remains unknown. Follow the shared conflict protocol. |
| QA | A separate `In Testing` phase is required in the configured target workflow. Its actual status/mapping and return transitions must be verified; failure returns to development with a reasoned comment when supported. Missing configuration is a gap, not permission to invent it. |
| Blocked | `blocked` label plus explanatory text; a dedicated custom field remains a proposal. |
| Design | `design` label, not a separate work type. |
| Optional gates | UAT, security, review and approval selections are per-project; no mandatory universal extra statuses. |
| Labels | Common base semantics (`test-case`, `blocked`, `design`, `pmo-meta`) plus each project's own meta registry. Check semantic equivalents; register an authorized new entry before use. |
| Ticket contents | Accepted [semantic issue-body contract v0.2](../../ceox-ticket-writer/references/issue-contracts.md), including linked test-case/readiness rules; owner accepted 2026-10-13. Native field provisioning and target-project authorization remain separate. Material baseline revisions need scoped owner acceptance before activation. |
| Knowledge base | No Confluence dependency. |
| Evidence and writes | No invented requirements, customer data, keys, fields, statuses, transitions or test results. Read-only/draft by default. An implementation request alone does not authorize creating a draft issue or changing requirement content; issue content/configuration writes need exact scoped approval. Status changes are authorized as part of explicitly authorized work on the named Jira scope and follow verified phase/readiness; no extra per-transition approval. Pause when target policy or unresolved judgment requires live human input. No cross-project scope. No merge without explicit approval. |

This is a baseline snapshot, not an automatic policy synchronization mechanism. Owner decisions, baseline versions and conflicting project text must be reconciled explicitly; live Jira capability does not grant permission to weaken an accepted rule.

Use [skill conflicts and source evidence](conflict-escalation.md) for version/provenance records, reporting, dependent-work pauses and scoped user decisions. Automatic status alignment does not bypass a real human gate; a generic requirement to confirm every advancement is not the accepted status rule.
