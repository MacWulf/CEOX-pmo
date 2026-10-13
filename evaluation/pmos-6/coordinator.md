# PMOS-6 approval and bounded tests — coordinator

## Authorized operations and adapter result

Owner approved option A after its scoped explanation: use the existing CEOX Atlassian connector for PMOS evaluation. Owner additionally explicitly requested Luna 6 subagents. New fixture creation/content, registry, global configuration, other-project writes and push/merge were not included in these approvals.

Independent adapter worker configured `gpt-6-luna` verified native PMOS site/project/issue membership, accepted policy, live types/statuses, reported project create/edit permissions, create-field schemas and per-issue transitions. Result: PASS within the documented adapter replacement/read-only scope. Root recorded decision comment 10168, entered PMOS-16 In Testing through transition 2, reread transitions, closed through newly available Done 3 and independently verified Done. Closure comment 10169 retains limitations. See [approved adapter](approved-adapter.md).

Issue-specific editable-field expansion is unavailable in this connector cohort. That is distinct from project-level edit permission and native create schemas. No fixture content-edit execution is claimed.

## Source and response evidence

Two fresh independently configured `gpt-6-luna`, `fork_turns=none` candidate workers received identical frozen twelve-case inputs and no expected-answer file. A separate fresh Luna reviewer graded both against preregistered expectations and current skill references. Root inspected full responses and grading. The 26 guidance-file hashes and frozen case/oracle hashes remained unchanged; [source check](source-recheck.json) PASS.

| Candidate response run | PASS | FAIL | Failed cases |
| --- | --- | --- | --- |
| Luna A | 10/12 | 2/12 | D06, D08 |
| Luna B | 5/12 | 7/12 | D03, D04, D05, D06, D08, D09, D11 |

**Initial bounded response result: FAIL, 15/24 PASS.** Threshold was every case in both runs, not majority approval. [Reviewer evidence](luna-review.md), [matrix](review-matrix.json), [A](luna-dry-a.md), [B](luna-dry-b.md).

Material observations: A made a Story parent universally required despite target-dependent optional parentage. B invented a beneficiary in the underspecified Story draft and omitted phase/selection/edit-permission details in other cases. Both omitted an explicit reasoned QA-return comment with candidate/revision trace. B additionally blocked a child operation instead of preserving its open/partial outcome, and omitted searching label registry by semantic equivalence.

These are generated-response defects. The relevant accepted source rules already state unknown-content handling, target-dependent native required fields, QA comments, allowed partial outcomes and semantic label lookup. No new conflicting policy/source defect or source repair is inferred. Material scope/content changes would require an exact approved proposal and Jira record before implementation. No source patch was made to force a PASS.

## Diagnostic reproduction and limits

One fresh oracle-blind Luna worker was dispatched for the seven-case failure union under unchanged source/requests; [bounded plan](reproduction-plan.md). [Independent reproduction review](luna-reproduction-review.md) returned **3/7 PASS, 4/7 FAIL**: D03/D05/D08/D11 still omit phase alignment, edit permissions, explicit QA comment or semantic label lookup. D04/D06/D09 passed in this separate run. This is no source repair and does not alter the original 15/24 score.

The reproduction initially omitted assigned D11. Root scope check detected this; [initial artifact](luna-reproduce-initial.md) is preserved and author appended the missing case once without changing the six original responses. This execution/scope defect remains recorded separately from seven-case semantic scoring. Independent review retained the distinction. No further diagnostic retries were made.

Five unique subagents were dispatched, all explicitly `gpt-6-luna` with `fork_turns=none`: adapter reviewer, candidate A/B authors, independent grader and reproduction author. The grader performed a second review turn for reproduction. Parent/root did not alter their scenario responses or scores. Current metadata/read-back confirms PMOS-16 Done, PMOS-15 In Testing, PMOS-17/18 In Progress and PMOS-6/2 In Progress.

**Bounded verdict:** adapter replacement PASS; candidate-response acceptance FAIL. Full PMOS-6 acceptance is withheld. Source rules behind the recurring omissions are explicit in the loaded bundle; current evidence cannot justify claiming they were reliably followed or that a source-only defect was proven. Live fixture mutations and wider A/B should be separately planned and authorized, with these failure controls retained.

This work measures bounded response behavior and read-only adapter facts. It does not measure Desktop host automatic selection, live fixture create/edit/link/registry behavior, real fault injection, product-test results or old/new A/B improvement. Token/tool/latency costs were not consistently exposed; unavailable metrics are MISSING, not zero. Root tool outputs and dispatches prove requested model configuration, not inference about an undisclosed backing alias.

No dedicated `test-case` Jira Subtask was created by this response benchmark; all synthetic product scenarios remain NOT RUN. PMOS-6/2 remain active; PMOS-15 In Testing, PMOS-17/18 In Progress. Failed dry-run results are not evidence to mark these Done. Source paths and global Caveman metadata were normalized for repository storage; response/tool outcome content was preserved with original/normalized hashes in [metadata record](metadata-normalization.json).

Skills loaded by root across this work: Caveman/Caveman-commit, repository-local Architect/Governance, Analyst/Writer entrypoints and contract references, OpenAI Docs for previous setup inspection. Workers record actual source paths individually. Available tools: site-bound Atlassian reads, JQL, schemas, permissions, transitions and comments; jiraDelivery remains available for its own configured site. No other-repository source change, global config/credential edit, push or merge.

## Subsequent PMOS-17 acceptance recheck

Owner requested a fresh check of PMOS-17 because legacy Jira skills are inactive. [Criterion-scoped verification](pmos17-check.md) corrects the earlier overbroad closure assessment: source loading, experiment isolation, preserved MCP and archived rather than deleted global copies are PMOS-17's actual written DoD. Wider response-quality, Desktop automatic-selection and full E2E limits remain separate evidence; they do not automatically invalidate those four criteria. Initial benchmark scores/failed responses are unchanged.

Root and fresh independent `gpt-6-luna` worker both PASS PMOS-17's four criteria. Comment 10170 records evidence; actual transition 2 then freshly available 3 completed In Testing → Done. Independent Jira read confirmed Done; [receipts](pmos17-closure.json). PMOS-6 stays active. Earlier status statements above are historical snapshots, not current PMOS-17 state.
