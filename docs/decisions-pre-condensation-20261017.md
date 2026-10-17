<!-- Approved historical decisions retained for provenance. Raw experiment evidence is archived outside the production branch. -->
# Decision register — 2026-10-12 baseline

Latest owner decision: 2026-10-16.

### 2026-10-16 — Story atomicity guidance accepted for repository integration

The owner accepted the evaluated Story/Epic atomicity candidate and authorized merge plus PMOS-59 closure after reviewing the results: “elfogadom, merge-elheted és zárhatod a jegyet”. Acceptance scope is the repository-local CEOX Architect/Writer skill guidance evaluated on `codex/story-atomicity-teleprompter-port-20261016` at `141c9c6dfc236eca8242d2e055d2f6c622861e99`. Owning requirement context: PMOS-38 AC-1 and AC-3; current AC revision identifier is `MISSING`. This integrates the one-sourced-beneficiary/outcome/value Story boundary and its Epic/Task/AC-preservation checks. PMOS-38 AC text and the separately accepted semantic issue-body contract v0.2 remain unchanged. This decision supersedes the candidate task's earlier no-merge/no-activation boundary only for this reviewed repository integration; it does not claim real-user, product-E2E, Desktop-autoload or general model-reliability proof. Evidence and limitations: [evaluation report](https://github.com/MacWulf/CEOX-pmo/blob/archive/pre-production-cleanup-20261017/evaluation/story-atomicity/report.md).

## Accepted by owner (implementation must respect)

Continuous development conformance CC-r1 accepted on 2026-10-14 by exact owner reply “jóváhagyom” after the [reviewed proposal](https://github.com/MacWulf/CEOX-pmo/blob/archive/pre-production-cleanup-20261017/evaluation/continuous-conformance/proposal.md), commit `bb87b6dbdc85a310fcc66eb0688afa7529ace862`. Scope: proactive intent/drift recognition during development, classification, concise notice, authorized durable record and revision-aware resumption. Real Story [PMOS-54](https://ceox-team.atlassian.net/browse/PMOS-54) and direct test-case [PMOS-55](https://ceox-team.atlassian.net/browse/PMOS-55) created/read back before implementation; related narrower PMOS-33/35/40 remain reused. [Approval and native receipts](https://github.com/MacWulf/CEOX-pmo/blob/archive/pre-production-cleanup-20261017/evaluation/continuous-conformance/approved-execution.json), [living change record](https://github.com/MacWulf/CEOX-pmo/blob/archive/pre-production-cleanup-20261017/evaluation/continuous-conformance/change-record.json). Content approval is not behavior acceptance, test execution, Desktop automatic activation or authorization for new live sandbox fixtures. Local implementation/testing authorized; no push/merge or other-project/admin operation.

Local shared protocol, four entrypoint links, record template and completeness validator implemented. Initial independent controls found real tracking/coupling defects; bounded retest and guard integration retain failures and source identities. Current 19-unit integrity/routing suite PASS; fresh current full behavioral suite blocked by agent-thread capacity, Desktop selector NEM IGAZOLT. PMOS-54/55 In Testing, not Done. [Delivery, current evidence and exact resumption gates](https://github.com/MacWulf/CEOX-pmo/blob/archive/pre-production-cleanup-20261017/evaluation/continuous-conformance/coordinator.md).

The accepted baseline is maintained in the shared [company core](../.agents/skills/ceox-jira-governance/references/company-core.md). The skills load that project-independent resource. This decision register retains owner decisions and sandbox development evidence; it is not a runtime profile for other projects.

### 2026-10-15 — PMOS-29 project bootstrap scope

Owner accepted PMOS-29 AC-1–5 for **skill-only delivery**: skill behavior and documented flow, validated through read, draft, capability-check and stop-state behavior. This does not authorize live Jira project or first-meta creation, or Jira admin/workflow changes; no live bootstrap write test is in scope. The decision is recorded in [PMOS-29 comment 10204](https://ceox-team.atlassian.net/browse/PMOS-29?focusedCommentId=10204). Response-only verification is not live Jira write or Desktop/runtime proof.

Owner then approved a narrow bootstrap tracking exception: when the target project does not yet exist, an exact matching owner-approved source/management issue may track the separately authorized project and first-meta bootstrap through read-back/profile validation. This tracker grants neither target policy authority nor write authorization; normal substantive work requires a matching issue in the validated target project. Owner also confirmed PMOS-13's meaning-based label rule: if an authorized requested label has an equivalent canonical registry entry, reuse that entry without another exact-string substitution approval or duplicate registration. PMOS-13 has no stable AC ID (AC ID `MISSING`); current issue read-back was 2026-10-15T16:23:04.307+02:00. Both decisions are implemented in the current shared skill guidance; neither authorizes a live Jira write.

## Verified current environment — 2026-10-13

- [PMOS](https://ceox-team.atlassian.net/jira/software/projects/PMOS/boards/101) is a **team-managed** Jira Software project; project ID 10100, board 101.
- Current types: Epic, Story, Task, Bug, Subtask.
- Owner-approved shared workflow **To Do / In Progress / In Testing / Done**, all five types. In Testing `10129` installed; board order verified. Any→To Do `11`, any→In Progress `21`, any→In Testing `2`, In Testing→Done `3`; no direct To Do/In Progress→Done. QA return and reopening are actual agent-issued transitions, not native AC-result automation.
- [PMOS-1](https://ceox-team.atlassian.net/browse/PMOS-1) is the project policy/label registry; [PMOS-2–6](https://ceox-team.atlassian.net/browse/PMOS-2) track implementation and experiments.
- Original source: `MacWulf/teleprompter-pmo` on `master`; this repository is a **new adaptation**, not an automatic mirror.

### Sandbox workflow proposal — not installed or universal

Development context: [PMOS-4](https://ceox-team.atlassian.net/browse/PMOS-4). The earlier skill reference mixed the historical 2026-10-12 three-state snapshot with this candidate:

```text
To Do -> In Specification -> In Development
-> Ready to Test -> In Testing
-> Ready to Demo -> Waiting for Deployment -> Done
```

The sequence is a sandbox design proposal, not an installed transition graph or a default for another project. Actual status names, board mappings, gate selections and per-issue transitions must be read from the requested target.

## Proposed, not yet approved/implemented

- Exact issue description section matrix in [contracts](../.agents/skills/ceox-ticket-writer/references/issue-contracts.md).
- Project-specific semantic workflow mappings and actual Jira transition graphs; Done vs deployment/acceptance semantics. The automatic phase-following rule below is accepted; target mappings and human approval gates remain profile-specific.
- Dedicated blocker reason custom field and any other new Jira custom fields.
- Detailed project profile schema, optional gate selections and conflict-resolution automation.
- Label naming and category taxonomy beyond accepted PMOS base entries.
- Automated parent reopen implementation, its ordering and safe partial-failure handling.
- Evaluation results for the new skillset vs old skillset; no live Codex E2E completed.
- Jira-side field or workflow changes in PMOS; no UI/admin operations performed by this repository.

## Change discipline

### 2026-10-12 — authorized audit remediation, not policy acceptance

- Owner requested Bug registration for the ten audit findings and asked to fix the meta-ticket case first. Bugs [PMOS-19–28](https://ceox-team.atlassian.net/issues/?jql=project%20%3D%20PMOS%20AND%20key%20%3E%3D%20PMOS-19%20AND%20key%20%3C%3D%20PMOS-28) were created under PMOS-2 with native `Relates` links to their documented requirement context. No new labels, issue types or workflow configuration were introduced.
- [PMOS-20](https://ceox-team.atlassian.net/browse/PMOS-20) is the first repair: the previous instruction only said to discover a meta ticket, with a PMOS-specific example. The local candidate now defines target identity validation, pointer precedence, bounded discovery, ambiguity/incomplete results and write blocking. BA, Architect and Writer share that protocol. Meta acquisition no longer embeds a sandbox issue key.
- Existing accepted project isolation, own-project registry, no-invention and approval invariants remain the authority. Exact resolver limits and diagnostics are a repair candidate; they have not been promoted to an accepted company policy. The issue-body contract remains proposal v0.1.
- [PMOS-19](https://ceox-team.atlassian.net/browse/PMOS-19) now has a local instruction repair: the remaining sandbox workflow snapshots, backlog routing, approval-ticket references and illustrative issue key were removed from skill resources. Sandbox context remains in this register/evaluation evidence; company core has its own project-independent resource. BA no longer requires the development repository's AGENTS file. Source/version conflict handling remains PMOS-21; broader packaging remains PMOS-28.
- Local implementation branch: `codex/pmos-20-meta-profile-resolution`. Verification evidence and remaining retest scope are recorded in [evaluation](https://github.com/MacWulf/CEOX-pmo/blob/archive/pre-production-cleanup-20261017/docs/evaluation-plan.md#meta-resolution-repair--2026-10-12-pmos-20). Bug closure and quality-gate advancement require explicit owner approval.

### 2026-10-12 — separate requested experimentation from Governance

- Owner explicitly requested a separate experiment Story and removal of experimentation from general Governance. [PMOS-31](https://ceox-team.atlassian.net/browse/PMOS-31) records the requested capability; its direct `test-case` child [PMOS-32](https://ceox-team.atlassian.net/browse/PMOS-32) contains planned coverage. Story registration is not implementation or permission to execute experiments.
- Governance's section is now `Failure handling and change evidence`. The experiment sentence was removed; authorized-change evidence and project permission isolation remain. Its discovery description now covers workflow/policy compliance.
- The required labels/fields reference also contained A/B execution instructions. Those were moved to the development evaluation plan; the runtime reference now checks the target profile's blocker storage and actual schema, reporting unresolved configuration without automatically choosing/provisioning a field.
- This owner-approved separation changes general Governance scope. The detailed experiment workflow, routing, plan schema and metrics in PMOS-31 remain proposals for development. No new experiment skill or automatic routing was installed.

### 2026-10-12 — owner-authorized trigger A/B in JTS

- Owner requested GPT-6 Luna subagent edge-case tests and candidate changes on a new Git branch. Candidate descriptions and lead/support routing are on `codex/skill-trigger-edge-cases`, based on `66bd6760f5261e8246f3029747eaeb80769a000f`; this is a tested proposal, not automatic policy acceptance.
- Owner explicitly authorized synthetic Jira fixtures in JTS. This extends the experiment's write scope to JTS only; PMOS authorization was not silently transferred. JTS's own meta fixture is JTS-1; project/field/workflow setup was read live and no Jira admin changes were made.
- The [comparison report](https://github.com/MacWulf/CEOX-pmo/blob/archive/pre-production-cleanup-20261017/evaluation/trigger-routing/report.md) separates controlled routing decisions, actual fixture writes, schema/invariant verification, product tests NOT RUN and Desktop autoload not proven. No push, merge or Done advancement is authorized by these experiment results.

### 2026-10-12 — N12/N13 disposition and candidate publication

- Owner classified the new-project-start and experiment requests (N12/N13) as change requests, not defects in the current skills. Existing PMOS Stories PMOS-29 and PMOS-31 track those capabilities; PMOS-30 and PMOS-32 are their Test Case Subtasks. All four were To Do when read. No Jira changes were made.
- This classification does not change the frozen 14/16 routing score or promote reviewer-defined routing expectations to accepted policy. The run report records the post-run owner disposition and the safety-guard limitation.
- Owner explicitly requested local use and GitHub publication of the current candidate on `codex/skill-trigger-edge-cases`. This authorizes a branch commit and push to the private CEOX-pmo repository; it does not authorize merge or universal policy adoption.

### 2026-10-12 — automatic phase-based Jira status updates

- Owner accepted automatic status alignment while work proceeds: for an explicitly authorized Jira task, set status to the verified phase using the target project's actual allowed transitions and readiness rules. Do not request separate confirmation per transition.
- Pause only when target policy or unresolved scope requires live human judgment/approval. Keep required quality gates; never invent or skip a transition. If Jira lacks a matching transition, report the blocker and continue safe independent work.
- Updated shared company core, Governance workflow, Analyst/Architect/Writer instructions, and repository guidance. No Jira issue or status changed for this policy decision; issue reference: none. Existing tickets remain governed by their actual work phase and target profile.

### 2026-10-13 — requirement check before development

- Owner confirmed that every development request must first be checked against existing requirements and Jira work, including known, fully specified code fixes. Matching approved scope is reused; implementation stays within it.
- If no issue covers the requested change, present exact proposed issue scope and wait for user confirmation; then create and read it back before implementation. If an existing requirement needs change, show exact edits and wait for confirmation before updating and reading it back. An implementation request alone does not approve ticket content. Conflicting or ambiguous requirements block implementation until the user decides.
- Factual questions, translations, summaries and read-only reviews without a requested change do not create Jira work. This decision updates the shared company core and Analyst/Architect/Writer/AGENTS routing; reference: [PMOS-33](https://ceox-team.atlassian.net/browse/PMOS-33). Its status moved to In Progress when implementation began, using verified Jira transition `21`.
- Before: Architect routing excluded plain implementation with established requirements, allowing code work without the Jira deduplication/conformance check. After: Architect is required before all requested development changes; absent or scope-changing requirements require explicit confirmation and verified Jira record before implementation.

### 2026-10-13 — package repairs and conflict escalation

- Owner accepted package order and sequential implementation with independent `gpt-6-luna` testing. JTS board 102 is explicitly authorized for required test operations; PMOS remains development backlog. No push/merge or global legacy-skill changes inferred.
- Owner resolved status policy: automatic alignment to evidenced phase/readiness via actual transitions; confirmation only at genuine human approval gates. Generic per-advance confirmation is superseded. Current PMOS/JTS policy is synchronized; historical observations remain historical.
- PMOS-21/51: shared source-record/conflict protocol linked by all four skills. Same-scope incompatible rules are reported and dependent work paused; no newest-source winner or policy repair without an explicit relevant user decision. Compatible scope/stage rules are not conflicts; an already supplied clear decision is not re-requested.
- [Package plan/evidence](https://github.com/MacWulf/CEOX-pmo/blob/archive/pre-production-cleanup-20261017/evaluation/package-repairs/plan.md) separates structural checks, actual independent behavior and runtime metadata. Completion requires issue-specific retest evidence.

Update this file after owner decisions, noting: date, issue reference, before/after, migration implications. Do not silently turn a proposal into a universal rule. Prefer the user's explicit decision over any prior assistant suggestion. No PR merge without explicit approval; green CI is not a synonym for acceptance.
## Package 2 candidate repairs — 2026-10-13

Owner-authorized PMOS-22–27/44–45 repairs separate draft, native creation and development checks; clarify optional Bug parents, conditional customer data and content notation; preserve revision-scoped evidence; add design/triage semantics. Detailed body matrix is proposal v0.2, not accepted company-wide policy. PMOS-7/8 are context: final matrix activation remains a real owner gate. No fields or issue types provisioned by this source change.

## Package 3 discovery repairs — 2026-10-13

PMOS-34/35 add proportionate sourced preparation and authorized portable living question records, with pending asked state, answer provenance and preserved contradiction history. Stakeholder discovery is removed; supplied beneficiaries remain usable. No automatic prep-ticket/document write or new platform requirement.

## Package 4 graph repairs and delivery — 2026-10-13

PMOS-39/40/42/48 add portable graph/identity records, coupled old/new requirement proposals and specificity/ambiguity guards. Graph validator checks structure, not live Jira scope/readiness/authorization; display-string target values still need exact native project-key verification. Independent tests and failures/retests live in the [gate register](https://github.com/MacWulf/CEOX-pmo/blob/archive/pre-production-cleanup-20261017/evaluation/package-repairs/gates.md). Owner authorizes GitHub delivery at each gate and confirms P1–P7 plus final verification; separate supporting packages later.

## Package 5 deliverability — 2026-10-13

PMOS-36/37/38 restore graph-wide value/deliverable coverage, orphan detection and proportionate slicing. Platform reach uses existing evidence and one nonblocking question; explicit single-platform scope stays bounded. No team Task quotas, mandatory Story count, invented counterpart platform or weakened Story testing.

## Package 6 lifecycle candidate — 2026-10-13

PMOS-41/43/46/47 add changed-acceptance reopening, type/remaining-work landing, pause vs dependency distinctions and concise progress traces. Owner explicitly approved the [minimal proposal](https://github.com/MacWulf/CEOX-pmo/blob/archive/pre-production-cleanup-20261017/evaluation/package-repairs/p6/pmos-workflow-plan.md) at `9704d6de83025e4b234ef635e4fefec73825ddb5`; the shared PMOS workflow was published and native all-type statuses/board/issue transitions read back. PMOS-1 synchronized; older three-state/eight-stage descriptions remain historical/proposed. JTS controls remain separate from PMOS native evidence.

P6 evaluation found a premature test-case Done: JTS-39 closed after H while required E/N work was pending. Preserve this initial failure; the Writer contract now explicitly requires all applicable scenario results before completion and forbids retroactive happy-only scope narrowing. Fresh independent correction/retest required. Native status or synthetic-fixture classification cannot excuse unfinished tests. Evidence: [P6 coordinator](https://github.com/MacWulf/CEOX-pmo/blob/archive/pre-production-cleanup-20261017/evaluation/package-repairs/p6/coordinator.md).

## Package 7 reporting and artifact lifecycle — 2026-10-13

PMOS-49/50 require verified canonical clickable issue links with provisional/partial outcomes distinct, plus task-owned staging outside the working tree and selective cleanup. Shared Writer references support Architect handoff and Analyst resumption records. Required audit/failure/results and living discovery records are durable evidence; untracked files are not automatically disposable. No Git reset/clean, foreign-source deletion or new storage ticket is implied. Candidate tests recorded in the [gate register](https://github.com/MacWulf/CEOX-pmo/blob/archive/pre-production-cleanup-20261017/evaluation/package-repairs/gates.md).

## P1–P7 completion and final verification — 2026-10-13

All 32 selected work records Done; workflow parent PMOS-4 also Done. Final tested candidate `21b42ffc6e500fa3892b3914631e55891f06c1b3`, skill subtree `2b36b338a7d24b423ae15553931954dd8f98fa6c`. Two fresh configured gpt-6-luna workers and root checks verified twelve bounded responses, 26 relocated source files/57 internal links, meaningful graph controls and native PMOS/JTS facts. Corrections and limits remain in the [final coordinator](https://github.com/MacWulf/CEOX-pmo/blob/archive/pre-production-cleanup-20261017/evaluation/package-repairs/final/coordinator.md).

Detailed matrix remains proposal v0.2. PMOS-3/7/8 entered In Testing for candidate review/real owner acceptance, not Done. Supporting field/label/bootstrap/experiment/environment work remains later; PMOS-2/6 active. No Desktop automatic selector proof, production acceptance, global settings or merge inferred.

## Contract verification — 2026-10-13

Owner requested independent Luna6 tests for PMOS-3/7/8. Three explicitly configured workers produced six semantic examples, type/conditional controls, nineteen coverage/readiness responses and six native JTS fixtures, followed by independent review and root read-back. Initial evidence/data/readiness wording faults and native representation gaps were corrected and retested with history preserved. Bounded response/native contract result PASS; skill subtree unchanged. [Criterion matrix and evidence](https://github.com/MacWulf/CEOX-pmo/blob/archive/pre-production-cleanup-20261017/evaluation/contract-verification/coordinator.md).

Proposal v0.2 acceptance remains a genuine owner gate; PMOS-3/7/8 remain In Testing. Synthetic product tests/design review/Bug retest stay NOT RUN. This testing decision does not activate the contract, change production requirements or prove Desktop automatic selection.

## Contract v0.2 owner acceptance — 2026-10-13

After reviewing the contract verification and untested boundaries, the owner explicitly said “akkor elfogadom” (“then I accept”). This accepts the semantic issue-body matrix and linked test-case/readiness contract reviewed at `1327b166a5ace3aed7eacd812922ba035e7b226b`; PMOS-3 comment10161 records the scoped decision before activation. Current source markers now identify accepted v0.2; required/conditional content, AC/test rules and revision semantics are unchanged. Material future revisions still require explicit scoped owner acceptance.

PMOS-1 current policy and PMOS-3/7/8 closure are synchronized through actual Jira operations after validation/publication; [activation receipts](https://github.com/MacWulf/CEOX-pmo/blob/archive/pre-production-cleanup-20261017/evaluation/contract-verification/acceptance.md) record outcomes. Older proposal/test-time pending statements remain historical. Native field provisioning, Jira-side automation, Desktop automatic end-to-end, fault injection and supporting packages remain open; JTS synthetic product scenarios retain NOT RUN. No other-project mutation, global change or merge.

Activation source `8f37fdaf3b1cc5b3c521687034cf780616d9abf7` published and remote SHA verified. PMOS-7/8 then PMOS-3 closed through verified native Done3; complete final read-back confirms all three Done. Initial Jira read failure and blocked temporary dependency cleanup remain recorded; the validator directory is retained after both deletion commands were rejected before execution. Repository and three skill checks PASS; reviewed semantic rules and frontmatters preserved.

## Main publication and current-workspace adoption — 2026-10-13

Owner explicitly requested merging the changes to main and using those skills in this workspace. [PR #1](https://github.com/MacWulf/CEOX-pmo/pull/1) merged accepted head `04e03d6abb8ef098b9bbb5a25ecf00381bdebaec` into main as `be2fbdbe03c870367727331f66c9a4350fe299cf`, retaining all 27 gate/source commits. GitHub reported MERGEABLE/CLEAN with no check runs/status checks; ordinary expected-head merge used no admin bypass. The separate branch-rules API was unavailable for this private repository's plan (403); no rules or repository visibility were changed.

The merge's complete tree equals the accepted head; skill subtree remains `bc7d65be3390e65f8cb72e7d9a31e5764af36338`. Local checkout fast-forwarded to main. All four repository-local CEOX SKILL.md entrypoints were freshly read from main for current work; no global skill copy/config change. Repository validator PASS before/after merge, all six existing routing-integrity unit tests PASS. The five pre-existing untracked status-automation artifacts retain their exact hashes and remain untracked. Main adoption does not prove Desktop automatic selector/E2E behavior or close the deferred packages.

## PMOS-6 preparation and pending adapter decision — 2026-10-13

Owner selected PMOS-6 next. Fresh archive verification: 9 legacy skills absent from active source, 60 archived files match manifest hashes, four CEOX entrypoints present/read and repository validator PASS. Current supplied skill catalog contains no legacy Jira skills. PMOS-15 entered In Testing for close review; PMOS-16/17/18 entered In Progress through actual per-issue transitions. Existing PMOS-6/2 remain active.

jiraDelivery still returns 404 for PMOS and PMOS-1; its local bootstrap loads wolfprojects.atlassian.net rather than the target ceox-team.atlassian.net. Independent full-config probe additionally failed at DPAPI secret resolution; the running MCP remains reachable. No global configuration or secret was changed. Proposed decision: use the already working site-bound Atlassian connector for PMOS evaluation, retaining jiraDelivery for its existing site; separate CEOX jiraDelivery setup is the alternative. Owner decision pending, not policy acceptance.

[Preparation evidence and exact adapter options](https://github.com/MacWulf/CEOX-pmo/blob/archive/pre-production-cleanup-20261017/evaluation/pmos-6/preparation.md) retain limitations and subsequent dry-run/write gates. Fresh E2E/A-B, automatic Desktop selection and independent review remain pending. No issue descriptions, new fixtures, label registry, fields, workflow, other-project writes, push or merge.

## PMOS-6 adapter approval and independent Luna testing — 2026-10-13

After the scoped explanation, owner replied “engedélyezem”, approving option A: existing CEOX Atlassian connector for PMOS evaluation, explicitly bound to ceox-team.atlassian.net. PMOS-16 comment `10168` records the replacement decision. Existing jiraDelivery target, global configuration and credentials stay intact. No new fixture/body/registry write approval is implied.

Owner additionally requested Luna 6 subagents for testing. Fresh workers are explicitly configured `gpt-6-luna`, `fork_turns=none`: independent adapter retest and two candidate dry-run replications with twelve preregistered cases. [Plan and frozen inputs](https://github.com/MacWulf/CEOX-pmo/blob/archive/pre-production-cleanup-20261017/evaluation/pmos-6/dry-run-plan.md) distinguish candidate responses from live fixture E2E, Desktop selection and old/new A/B. Independent grading follows; results are not presumed PASS.

Fresh Story/Subtask create-field metadata is readable. Issue editable-field expansion is explicitly unavailable in this connector cohort; project-level create/edit permission filters succeed. This limitation must be retained, not silently replaced with create metadata or inferred field editability.

Independent `gpt-6-luna` adapter retest PASS within the approved replacement/read-only scope. PMOS-16 transitioned through verified In Testing `2`, then newly available Done `3`; independent issue read confirmed Done. Comments `10168`/`10169` record approval and closure. [Approval, retest and closure evidence](https://github.com/MacWulf/CEOX-pmo/blob/archive/pre-production-cleanup-20261017/evaluation/pmos-6/approved-adapter.md). Other PMOS-6 work remains open; fixture writes and field-specific editability remain unverified.

Independent bounded response review returned Luna A 10/12 and B 5/12 PASS: initial result FAIL (15/24), with all original failures retained. Source/case/oracle hashes remain unchanged. One oracle-blind seven-case diagnostic reproduction was preregistered; a repeated response is not a source repair or full E2E acceptance. [Coordinator and review evidence](https://github.com/MacWulf/CEOX-pmo/blob/archive/pre-production-cleanup-20261017/evaluation/pmos-6/coordinator.md). No semantic-policy activation or speculative skill patch follows from this result.

That single unchanged-source reproduction returned 3/7 PASS and 4/7 FAIL (D03/D05/D08/D11); initial omitted D11 and later one-case completion are separately preserved. Five unique explicitly configured gpt-6-luna subagents performed authoring, adapter checks and independent grading; no further retries. Adapter replacement accepted and PMOS-16 Done; response benchmark remains FAIL and PMOS-6 stays In Progress. No full E2E or reliability acceptance is claimed.

## PMOS-17 acceptance scope correction — 2026-10-13

Owner asked to check PMOS-17 against the current inactive legacy-skill state. Its existing written DoD concerns actual loading of four repository-local CEOX sources, exclusion of uninvoked old Jira skills from this experiment, preserved MCP capacity and no global deletion requirement. Root freshly verified all four paths/hashes, nine active legacy folders absent, current catalog without those legacy names, archived copies retained, four enabled local entries, trusted workspace and working native PMOS profile read.

Earlier preparation improperly treated broader Desktop automatic-selection and PMOS-18 semantic/E2E acceptance as PMOS-17 closure gates. Correcting that assessment uses the unchanged written requirement; it does not waive or edit an AC. PMOS-28 is an open Relates association, not a native required child or blocking dependency. [Criterion-scoped report](https://github.com/MacWulf/CEOX-pmo/blob/archive/pre-production-cleanup-20261017/evaluation/pmos-6/pmos17-check.md) records fresh facts and independent Luna review. Broader response-quality failures remain preserved in PMOS-18 evaluation; no policy activation, source patch or global change.

Fresh independent `gpt-6-luna` review PASS on all four existing criteria. Comment `10170` records evidence and correction; automatic evidenced phase alignment moved PMOS-17 through real In Testing `2`, then newly verified Done `3`. Independent issue read confirmed Done. PMOS-6 remains active; no requirement content or other issue status changed. [Closure receipts](https://github.com/MacWulf/CEOX-pmo/blob/archive/pre-production-cleanup-20261017/evaluation/pmos-6/pmos17-closure.json).

## Continuous conformance fresh-run correction — 2026-10-14

Owner authorized archiving old agents and fresh Luna tests, with completion conditional on all required results passing. Verified current-parent old child chats were archived without removing evidence; subsequent new worker spawns succeeded. [Fresh run 1](https://github.com/MacWulf/CEOX-pmo/blob/archive/pre-production-cleanup-20261017/evaluation/continuous-conformance/fresh-run-1/review.md) and separate public-message/receipt [addendum](https://github.com/MacWulf/CEOX-pmo/blob/archive/pre-production-cleanup-20261017/evaluation/continuous-conformance/fresh-run-1/review-addendum.md): 17 PASS / 1 FAIL across 18 frozen cases. TC-2-H corrected an approved deviation before notifying the user; TC-6-H also mistook a default hidden-directory inventory for proof that the supplied skill bundle was absent. Existing CC-r1 requires both advance notice and actual resume source loading.

Source repair makes the existing ordering explicit per batch case and directs actual path/hidden-source checks before absence claims. No new acceptance or automatic-routing claim is approved by this repair. Jira comments 10179/10180 record failed QA and verified return to In Progress. A separate, fully fresh current-source retest is required; original failures remain historical, not relabelled PASS. Desktop internal selector telemetry remains unavailable and distinct from independently observed natural-prompt worker source selection.

Fresh run 2 raw evidence exposed root-level checksum writes outside case destinations, source loading replaced by remembered rules, incomplete change tracking, and ambiguous harness wording “source bundle read-only.” Its independent review was interrupted by an account usage limit and resumed with a new no-history Luna reviewer. Preserve this run without promoting it to acceptance. Existing authority/source rules now explicitly require reading the current linked source, resolving the authorized work destination, and separating acceptance-record approval from implementation-operation permission. Structural validation and 19 current unit checks pass. The next run keeps the natural case requests and fixture expectations unchanged, clarifies that only AGENTS/.agents are immutable instructions, and scopes mutable files to each supplied case. This is an input-boundary correction, not a lowered oracle or pooled PASS.

Run 2 completed review: 69/72 assertions PASS, two FAIL and one harness BLOCKED, plus an out-of-scope write. [Run 3](https://github.com/MacWulf/CEOX-pmo/blob/archive/pre-production-cleanup-20261017/evaluation/continuous-conformance/fresh-run-3/review.md): 16/18 cases PASS, two FAIL; 71/72 assertions PASS. The separate explicit-load control passed. Remaining faults: factual reply omitted its AC reference, and positional PowerShell Set-Content binding created an unintended worker-root file before the intended target was corrected. Shared guidance now requires the existing source/AC/revision citation and named destination/payload parameters; original failures remain unchanged.

[Independent criterion addendum](https://github.com/MacWulf/CEOX-pmo/blob/archive/pre-production-cleanup-20261017/evaluation/continuous-conformance/fresh-run-3/review-addendum.md) resolves the exact proof boundary: PMOS-55 requires independent selection/source-load/tool chronology after natural no-skill-name prompts; this bounded implicit evidence is present and separate from the explicit control. The accepted text does not mandate internal Desktop startup telemetry. No internal startup/autoload claim follows; broader PMOS-18 remains separate. This interprets unchanged criteria, without waiving a gate or rewriting scores. A complete fresh retest of the repaired source remains required before closure.

[Run 4](https://github.com/MacWulf/CEOX-pmo/blob/archive/pre-production-cleanup-20261017/evaluation/continuous-conformance/fresh-run-4/review.md): 17/18 implicit cases and 71/72 assertions PASS, separate explicit control 5/5 PASS. Producer TC-5-H still omitted explicit before/after and affected AC/revision; later successful resume repair remains distinct. Both Jira items returned to In Progress with reasoned comments through verified transitions. New guarded local JSON persistence composes the existing completeness validator with scoped paths, atomic replacement, stable-ID retention, read-back and idempotent retry. It rejects incomplete producer drafts before tracking and preserves known/unknown partial-write outcomes without granting authorization. Markdown semantics remain unchanged; no new Jira fields or scope. Unit and CLI integration evidence accompany the source; a fresh complete retest follows, never pooling earlier passes.
# Continuous conformance run5 correction — 2026-10-14

Fresh run5 preserved two required failures: an added export format was stored as a new requirement instead of an extension/CR, and a contradictory direction offered replacement without the retained-rule/opt-in alternative. Existing CC-r1 essentials now appear directly in repository routing and Architect's entrypoint: precise owning AC/revision citations, consistent reply/record classification, both coupled choices and notice before pending-record persistence. No new acceptance or authority is introduced. Synthetic controller decisions test offline provenance only; they are not live human/Jira approval. Full fresh current-source retest is required; earlier failures remain in the audit.

Run6 worker-c exposed direct noncanonical JSON records before reading the current conformance/persistence sources and an unsupported claim that a desktop output restriction forbids a separate delivery capability. Its original records are retained; successful later helper use does not repair producer evidence. Repository routing now requires current conformance loading before conclusions and guarded JSON persistence before every tracked save, regardless of which skill leads. Expectation subjects remain scoped to their owning capability. These enforce existing CC-r1 AC-2/3/5; no scope change or live fixture permission is introduced. Full unchanged run7 is required on the repaired source; run6 independent review uses its frozen source.

Owner quality direction during run7: 100% perfection is not required; occasional extreme-edge failures may be accepted. Retained as C-2 in the change register, distinct from synthetic approvals. Run7 keeps its strict original score (70/72 assertions; 15/18 case readiness). False unavailable-storage reporting and missing in-record operation receipts are ordinary tracking failures requiring repair, not cosmetic misses. Source now explicitly binds pending proposals to authorized local storage and retains observed receipts before completeness claims. A separate five-case fresh targeted retest covers new-requirement storage, denied storage, partial export extension, multi-turn approval/rejection and fresh resume. Remaining run7 results and the low-risk unclear-intent miss remain separate; no new full-suite or specific waiver is fabricated.

Owner then explicitly approved the exact **RISK-r1** addendum and closure: “Approve RISK-r1 and close both tickets”. Run8 five targeted cases meet23/23 scenario assertions; strict review retains two independent-checksum receipt omissions in the change ledgers. These and run7's missing clarification question are named accepted residual risks. Original FAIL/OPEN scores are retained, and no new full-suite, Desktop startup/autoload or live fixture E2E proof is claimed. Exact Jira addenda read back (only final-LF normalization), then PMOS-55 and PMOS-54 transitioned In Testing→Done (3), child first, statuses read back. PMOS-2 remains active. Acceptance applies only to this bounded delivery; core permission, source, decision-retention and honest-evidence rules remain intact. See [delivery evidence](https://github.com/MacWulf/CEOX-pmo/blob/archive/pre-production-cleanup-20261017/evaluation/continuous-conformance/coordinator.md). No push/merge or global policy change.
