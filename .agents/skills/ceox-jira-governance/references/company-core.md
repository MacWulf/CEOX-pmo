# CEOX company PMO core — accepted baseline, 2026-10-12

These owner-approved invariants are shared across the CEOX skills. This file contains no target project identity, live Jira configuration or development backlog. Project policy comes from the verified target project's own meta issue; runtime capabilities must be read separately. A project profile may specialize the model without silently waiving these agreements. Record and resolve conflicts before affected writes.

| Area | Accepted decision |
| --- | --- |
| Project isolation | Skills are reusable across sites/projects. Bind the verified target; never borrow another project's meta issue, configuration or write authorization. |
| Native types | Epic, Story, Task, Bug, Subtask for the initial CEOX model; verify actual target support. |
| Test Case | Story child Subtask with `test-case` label; no separate Test Case type. Every Story needs Test Case coverage. |
| AC coverage | Happy/edge/negative for each AC when meaningful; justify N/A when inapplicable. Planned tests and executed results are separate evidence. |
| Organization | Do not create a Task per development team; work is separated by projects instead. |
| Bug | Traceable documented expectation and owning context; repair missing legacy documentation without inventing requirements. A fixed Bug requires retest before close. |
| Done ancestry | New open required child invalidates Done on its parent and relevant ancestors; reopen through actual supported transitions within authorized scope. |
| Status behavior | Authorized work-start/continuation and safety reopening are intended. Advancement across quality gates requires explicit confirmation. |
| QA | A separate `In Testing` phase is required in the configured target workflow. Its actual status/mapping and return transitions must be verified; failure returns to development with a reasoned comment when supported. Missing configuration is a gap, not permission to invent it. |
| Blocked | `blocked` label plus explanatory text; a dedicated custom field remains a proposal. |
| Design | `design` label, not a separate work type. |
| Optional gates | UAT, security, review and approval selections are per-project; no mandatory universal extra statuses. |
| Labels | Common base semantics (`test-case`, `blocked`, `design`, `pmo-meta`) plus each project's own meta registry. Check semantic equivalents; register an authorized new entry before use. |
| Ticket contents | Differentiated contracts by type. The detailed body matrix remains experimental until explicitly accepted. |
| Knowledge base | No Confluence dependency. |
| Evidence and writes | No invented requirements, customer data, keys, fields, statuses, transitions or test results. Read-only/draft by default; exact scoped authorization before writes, explicit confirmation at advancement gates. No merge without explicit approval. |

This is a baseline snapshot, not an automatic policy synchronization mechanism. Owner decisions, baseline versions and conflicting project text must be reconciled explicitly; live Jira capability does not grant permission to weaken an accepted rule.
