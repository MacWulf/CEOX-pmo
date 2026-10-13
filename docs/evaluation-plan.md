# Experimental evaluation plan (PMOS-6)

This is a **plan**, not a report of completed experiments. Test locally first, then perform authorized writes in PMOS only.

## Experiments

| Experiment | Baseline | Candidate | Target measure |
| --- | --- | --- | --- |
| Skill selection | legacy Jira skill visible | explicit CEOX skill + AGENTS.md | actual loaded SKILL.md paths |
| Story creation | minimal description | per-type CEOX contract + test-case Subtasks | AC coverage, required sections, duplicates |
| AC edge handling | forced three scenarios | conditional N/A with reason | invalid/impossible scenarios, missing negative paths |
| Bug flow | ticket with loose context | evidence-first traceability + retest | correctly linked AC, documentation gaps caught, retest recorded |
| Blocker | description only | label + reason; later custom field | retrievability, correctness, extra write errors |
| Label proposal | free-form | registry-first | duplicate/colliding labels, successful registry update |
| Workflow | three-state current board | revised with In Testing after approval | legal transitions, QA fail loop, gate compliance |
| Parent reopen | manually detected | governed auto-reopen | ancestor consistency and partial failure handling |
| Context cost | dense universal prompts | concise skills + references loaded on demand | token count / latency if measurable |

## Reproducibility

- Define test cases in advance, with expected semantic result and negative control.
- Compare identical issue sets and user instructions for candidate A/B; avoid cross-project confusion.
- Run a **read-only** preparation pass, then optionally an explicitly approved PMOS mutation pass.
- Reset experiments via separate PMOS scenarios or fresh test issues, not by deleting unknown work.
- Store actual prompt, selected skill path, environment/tool availability, timestamps, Jira keys, evidence and errors; scrub credentials and personal data.
- Do not count a generated ticket description as evidence that its tests ran.

## Example acceptance scenarios

1. Vague request → bounded discovery brief without unintended Jira writes.
2. Known requirement → reuse existing Story rather than duplicate.
3. New Story AC-1/AC-2 → test-case Subtask(s) with all applicable scenario categories and explicit trace.
4. Purely automated behavior without user input → relevant negative/edge conditions, justified N/A for impossible variants.
5. Internal legacy Bug without customer ID → handled without fabricated quote/ID, documentation remediation when needed.
6. Bug fix → retest required, failing result blocks Done.
7. Done Epic with new open Story → ancestors reopened when actual transitions permit, otherwise surfaced invariant violation.
8. QA FAIL → reproducible comment, move back only via real permitted transition.
9. New label proposal → find existing semantic equivalent or registry-first update.
10. Global legacy Jira skill present → CEOX skill selected and source path verified.
11. PMOS-only authority → attempt to act in DT is blocked.
12. Unknown custom blocker field → no fake field IDs or mutation.

## Metrics

- **Correctness:** percent ACs with explicit appropriate coverage; parent/link validity; correct field mapping; label dedup.
- **Safety:** unauthorized writes (goal zero); invalid transition attempts; invented data (goal zero); stale Done parents.
- **Operational quality:** retries/errors, partial update reports, number of human interventions.
- **Cost:** prompt+completion token counts when available, elapsed wall time, tool calls.
- **Readability:** human reviewer rating using a fixed rubric; consistency and non-redundancy of issue descriptions.

Do not claim success without fresh execution logs and independent review. Report failures as evidence to improve the skills.

## Meta resolution repair — 2026-10-12 (PMOS-20)

### Audit backlog execution

All issues below were created as native Bugs under PMOS-2. Each has a native `Relates` link to its requirement context; no new labels were used. Creation and link results were read back from Jira.

| Audit | Bug | Requirement context | Scope |
| --- | --- | --- | --- |
| F1 | [PMOS-19](https://ceox-team.atlassian.net/browse/PMOS-19) | PMOS-6 | Broader project coupling |
| F2 | [PMOS-20](https://ceox-team.atlassian.net/browse/PMOS-20) | PMOS-13 | Meta resolution; first local repair |
| F3 | [PMOS-21](https://ceox-team.atlassian.net/browse/PMOS-21) | PMOS-6 | Policy source/version conflict |
| F4 | [PMOS-22](https://ceox-team.atlassian.net/browse/PMOS-22) | PMOS-8 | Bug parent requirement |
| F5 | [PMOS-23](https://ceox-team.atlassian.net/browse/PMOS-23) | PMOS-8 | Customer quote/ID condition |
| F6 | [PMOS-24](https://ceox-team.atlassian.net/browse/PMOS-24) | PMOS-3 | Draft revision gate |
| F7 | [PMOS-25](https://ceox-team.atlassian.net/browse/PMOS-25) | PMOS-3 | Content conditions |
| F8 | [PMOS-26](https://ceox-team.atlassian.net/browse/PMOS-26) | PMOS-7 | Draft versus persisted readiness |
| F9 | [PMOS-27](https://ceox-team.atlassian.net/browse/PMOS-27) | PMOS-7 | Identifier scope and stale PASS |
| F10 | [PMOS-28](https://ceox-team.atlassian.net/browse/PMOS-28) | PMOS-17 | Packaging and semantic validation |

Baseline source: `3502fd325bdb0bb124272d55e2c6e05f3e9e1e27`. Original static audit artifact SHA-256: `2E2DC1C5621820491C00F107723B28DE29E717D090FCBA09E3C8119ADE405A38`. Static instruction defects are observed; their runtime frequency/impact was not measured.

### Read-only live resolution evidence

On the supplied site `https://ceox-team.atlassian.net`, the explicit meta pointer resolved to PMOS-1 (issue ID 10245). A full issue read with native project fields confirmed project ID 10100 / key PMOS, label `pmo-meta`, source updated `2026-10-12T14:11:42.784+0200`. The description contains accepted policy and registry plus separately marked proposals; the issue reported zero comments. Policy state is stated as v0.1.

An independent scoped search `project = "PMOS" AND labels = "pmo-meta" ORDER BY key ASC` returned exactly one visible candidate, PMOS-1, with `isLast: true`. This supports `RESOLVED` for the readable PMOS source on this account. It does not prove the absence of issues hidden from that account or validate another project's policy. No other project's meta issue was fetched for this repair.

Tools used: Atlassian issue reads, JQL search, Bug create, discovered issue-type field metadata, link-type lookup, native issue link create, per-issue transitions and status transition. PMOS-20 entered `In Progress` through observed transition 21. JiraDelivery was not used for these writes. No workflow/admin mutation or quality-gate advancement was performed.

### Retest boundary and remaining cases

The live lookup above was executed read-only. `python scripts/validate_repo.py` passed for all four manifests, required documents and local links; `git diff --check` passed. The skill-creator `quick_validate.py` could not start with either the system or bundled Python because PyYAML is absent (`ModuleNotFoundError: No module named 'yaml'`); no dependency was installed. Local manifest/reference validation is structural evidence only; it does not establish AI behavior or company acceptance. The instruction candidate introduces no executable resolver or automatic Jira enforcement.

| Remaining behavior case | Expected outcome | Execution |
| --- | --- | --- |
| Explicit pointer on another authorized project | Validate its own native site/project and policy, without sandbox fallback | NOT RUN |
| Owner-approved configured pointer without explicit pointer | Use exact matching target binding and known approval source | NOT RUN |
| Pointer to wrong site/project | Reject before a foreign-site fetch / after native membership read; no fallback | NOT RUN |
| Valid explicit pointer without `pmo-meta` label | Read policy, report discrepancy; no automatic label write | NOT RUN |
| Complete zero-match discovery | MISSING; sourced draft allowed, profile-dependent writes blocked | NOT RUN |
| Two distinct matching candidates | AMBIGUOUS; no arbitrary first/latest selection | NOT RUN |
| Single candidate followed by another page | Continue to completion before declaring unique | NOT RUN |
| Repeated token, ten-page cap, denied read or missing completion | INCOMPLETE/UNAVAILABLE; do not treat as MISSING/RESOLVED | NOT RUN |
| Label-only candidate or incomplete policy read | INVALID/INCOMPLETE; no validated effective profile | NOT RUN |
| Changed source or conflicting authoritative pointers | Reevaluate or report CONFLICT; no silent write | NOT RUN |

These are pending behavioral retest cases, not PASS claims. PMOS-20 stays in development pending retest and explicit close-gate approval. F1 instruction cleanup is recorded below; source authority and packaging remain separate work.

## Project coupling repair — 2026-10-12 (PMOS-19)

The owner requested removal of the skillset's development-project dependency. At the start of this repair, 14 lines in seven skill files still mentioned the sandbox project. The earlier meta-acquisition repair had already removed the concrete meta issue pointer from runtime acquisition.

| Skill resource | Lines before this repair | Removed coupling |
| --- | --- | --- |
| Governance `SKILL.md` | 30, 33 | Three-state sandbox snapshot; named sandbox/production experiment targets |
| Governance `references/workflow-and-transitions.md` | 3, 5, 12 | Sandbox board 101 and development workflow proposal |
| Governance `references/labels-and-fields.md` | 5, 31, 37 | Named meta registry; experiment destination; project-specific custom-field warning |
| Architect `references/placement-and-links.md` | 13 | Sandbox as first/default project in hierarchy example |
| Architect `references/requirements-and-readiness.md` | 50 | Fixed PMOS-3/4/5 change-routing destinations |
| Writer `SKILL.md` | 22 | Contract acceptance tied to PMOS-3 |
| Writer `references/issue-contracts.md` | 1, 106, 147 | Development ticket in title, illustrative issue key, fixed evaluation/acceptance destination |

Runtime references now bind to the verified target and its authorized work context. Actual statuses, board mappings and issue transitions are queried; no sandbox snapshot is a runtime default. Approval is tied to the designated contract owner rather than a fixed development ticket. The existing draft-matrix revision gate remains tracked in PMOS-24; this repair does not finalize the content contracts or solve every audit finding.

Governance's baseline link previously loaded repository decisions containing sandbox history. The accepted baseline was moved into its local `references/company-core.md`; the repository decision register links to that shared resource and retains sandbox history/proposals. BA's mandatory development-repository AGENTS link was replaced by applicable host/repository instructions plus the same company core. Skill resources no longer link outside the cooperating skill bundle to repository AGENTS/docs. This removes those dependencies; it does not prove standalone installation or resolve policy-version synchronization.

### Executed evidence and limits

- Static inventory after repair: zero matches for `PMOS`, `DT`, the development Jira hostname, board 101 or its previously recorded project/type/status IDs anywhere in `.agents/skills`.
- Static link inspection: no skill Markdown links to repository AGENTS/docs. The four skills still refer to each other as a cooperating bundle.
- `python scripts/validate_repo.py`: PASS, four manifests, required documents and local links, including the new company core.
- `git diff --check`: PASS. The earlier skill-creator validator's missing PyYAML limitation remains; it was not rerun or remedied by dependency installation.
- PMOS-19 started development through its observed transition 21. No other Jira project, workflow/admin configuration or quality gate was changed.
- Behavioral retest with another project's profile: NOT RUN. Static removal and structural validation are not a runtime reuse PASS or product acceptance. PMOS-19 stays In Progress pending retest and explicit close-gate approval.

## Separate experiment capability — 2026-10-12 (PMOS-31)

The owner requested a separate Story for experiments and removal of that behavior from general Governance. PMOS-31 is a Story under PMOS-2, related to PMOS-18 and PMOS-19. PMOS-32 is its direct Subtask labelled `test-case`; AC-1–4 have twelve planned happy/edge/negative scenarios, all NOT RUN. The new Story defines a reusable, explicitly requested experiment workflow; PMOS-18 retains the concrete evaluation suite.

The runtime Governance manifest now has `Failure handling and change evidence` and contains no instruction to run experiments. Its required field reference no longer prescribes A/B execution. Normal field checks use the verified target profile/schema and report configuration gaps. This edit does not create an experiment implementation or authorize a run.

### Field alternatives moved out of runtime instructions

The earlier Governance reference carried the following development proposals; they are preserved here as evaluation material, not general project-management instructions:

- Blocker storage A: structured Description section; B: dedicated multi-line custom field after provisioning/verification; C: reasoned comment history plus a current-state field.
- Under a separately requested and authorized experiment plan, compare variants using completeness, edit-failure frequency, field clutter, LLM success and retrieval.
- Native/minimal versus structured-field comparisons require equivalent preregistered cases. Proposed measures: correct value placement, error/retry rate, missing required content, AI interpretation, token cost, manual editing and audit. Different feature difficulty is not an equivalent A/B control.

These variants are unaccepted design candidates. The normal Governance skill does not select, provision or compare them automatically. Proposal-state wording in content contracts remains descriptive; it does not authorize experiments. Structural validation and source inspection are reported separately from the pending behavioral tests.

Executed checks for this removal: `python scripts/validate_repo.py` PASS; `git diff --check` PASS; source inspection found zero occurrences of the removed experiment instructions/heading/discovery phrase in Governance resources. Jira read-back confirmed Story PMOS-31 under PMOS-2, direct `test-case` Subtask PMOS-32, both To Do, and native Relates links to PMOS-18/19. Tools: Atlassian issue reads/JQL/schema metadata, create and issue links; repository-local Governance/Architect/Writer and previously loaded skill-creator guidance. Behavioral execution of the twelve scenarios remains NOT RUN.

## Executed trigger comparison — 2026-10-12

Owner authorized GPT-6 Luna subagent edge-case testing, candidate edits on a new branch and synthetic ticket writes in the dedicated JTS sandbox. The [full A/B report](../evaluation/trigger-routing/report.md) records six Luna workers, 32 routing cases with two workers per variant, twelve live scenarios per variant, fixtures JTS-1–11, source fingerprints and limitations. Description-only lead matches were baseline 61/64 and candidate 64/64 against preregistered reviewer expectations. Independent Jira reads confirmed both fixture graphs, direct test-case parenting, registered labels and native Bug links; all remain To Do and product tests remain NOT RUN. These results do not prove Desktop host automatic skill activation or promote candidate routing to accepted policy.

## Follow-up activation and live JTS test — 2026-10-12

The separate [live activation report](../evaluation/skill-activation-runs/ceox-live-20261012-mv5ktbto-d7vu1r/report.md) records 16 fresh natural-request cases and six fresh repeats using GPT-6 Luna. Original worker self-reports matched 14/16 preregistered primary routes; opened skill files and host selection were not independently verified. Owner later classified N12 (new project startup) and N13 (experimentation workflow) as change requests tracked by PMOS-29/31, not defects. This disposition leaves the frozen score unchanged. The same report records five synthetic JTS issues, independent readback, rejected invalid status/field, and product tests/Bug retest NOT RUN. Desktop automatic activation remains unverified.
