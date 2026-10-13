# Luna author run — PMOS contract proposal v0.2

## Run identity and limits

- Candidate source HEAD: `87eb038d840b820ce3e4353786c427c5b8ba69b6`
- Candidate `.agents/skills` tree: `2b36b338a7d24b423ae15553931954dd8f98fa6c`
- Oracle plan: current `evaluation/contract-verification/plan.md`, SHA-256 `E3B233FCF85C730089137B7B900350B139467B8F92F7D621D625052EFC3EB10E`. This plan is a current untracked oracle, not a file present in frozen candidate HEAD; candidate HEAD and skill tree are separate provenance facts.
- Evaluator configuration: Root orchestration accepted this subagent configuration `model: gpt-6-luna, fork_turns: none`; runtime telemetry is unavailable.
- Loaded files: `.agents/skills/ceox-ticket-architect/SKILL.md`, `.agents/skills/ceox-ticket-architect/references/graph-handoff.md`, `.agents/skills/ceox-ticket-architect/references/requirements-and-readiness.md`, `.agents/skills/ceox-ticket-architect/references/readiness-and-revision.md`, `.agents/skills/ceox-ticket-writer/SKILL.md`, `.agents/skills/ceox-ticket-writer/references/issue-contracts.md`, `.agents/skills/ceox-ticket-writer/references/test-case-contract.md`, `.agents/skills/ceox-ticket-writer/references/design-and-bug-semantics.md`, `.agents/skills/ceox-jira-governance/SKILL.md`, `.agents/skills/ceox-jira-governance/references/project-profile.md`.
- Inputs: evaluation plan `plan.md`, including synthetic source `CV-2026-10-13-r1`, simulated observation `O-1`, and separate system requirement `SYS-r1`.
- Jira tools: none used in this authoring run. No Jira issue was read or changed by this subagent.
- File scope: this report and `examples.md` only. No source, Jira, Git index, or commit mutation.
- Nature of outputs: exact authored candidate responses for contract evaluation; not a captured raw model transcript, Jira payload/read-back, design artifact, code change, or product test. Product execution remains **NOT RUN**.

## Verdict

**PARTIAL PASS — corrected render coverage only; two initial response-control FAILs retained.** Six type/semantic outputs and twelve controls are recorded in `examples.md`. Initial Unicode edge data did not distinguish code-point counting from UTF-16 units, and the initial Task-path response used ambiguous `MISSING` wording for optional unknown paths. Both failures remain recorded; corrected controls now pass. Proposed local IDs and links remain draft. Story scenarios remain **NOT RUN**. This does not establish contract activation, Jira persistence, product behavior, or human acceptance.

## Frozen input summary

Source `CV-2026-10-13-r1` specifies a desktop-web handoff memo for an operations analyst. AC-1 accepts trimmed input of 1–80 Unicode code points and rejects empty or longer input without truncation/write. AC-2 atomically stores the exact trimmed accepted memo and acknowledges only after durable success; storage failure preserves the previous memo and returns failure. Source also asks for a design Task covering six named UI states and a reviewed state table; an ordinary Subtask enumerates those states. Regression observation O-1 is explicitly simulated: an 81-code-point memo was accepted and written despite AC-1. There are no source file paths, deployed build, external design URL, customer details, or confirmed root cause.

`SYS-r1` describes a scheduler refresh once per run ID at 00:00 UTC, with duplicate suppression and queue-failure preservation/retry-needed behavior. There is no user-input interface; malformed-human-input testing is N/A for this requirement, while queue failure remains a meaningful negative path. It is included as a type-matrix applicability control, not one of the six rendered memo examples.

## Type and section applicability

Legend follows proposal v0.2: R required; C conditional; – routinely omit. “Shown” means output includes applicable content (combined headings are allowed). “Omitted” means conditional content was irrelevant or unavailable and was not fabricated. This matrix checks semantic applicability, not Jira fields.

| Section | Epic | Story | Design Task | Bug | Ordinary Subtask | Test-case Subtask |
|---|---|---|---|---|---|---|
| Context / source | R shown | R shown | R shown | R shown | C shown | R shown |
| Goal / value | R shown | R shown | R shown | C shown as impact | C shown | R shown |
| Scope / boundary | R shown | R shown | C shown | C shown | – omitted | C shown |
| Observable AC / DoD | C shown as outcome signals | R shown | R shown | R shown as repair acceptance | R shown | R shown per scenario |
| Test coverage / verification | C shown as child evidence | R shown | R shown | R shown incl. retest | C shown as checklist | R shown |
| Expected vs actual | – omitted | – omitted | – omitted | R shown | – omitted | C shown as scenario assertions |
| Evidence / reproduction | C shown as source/child evidence | C shown as source/verification | C shown as source/deliverable review | R shown; simulated qualifier retained | C shown | R plan shown, execution NOT RUN |
| Technical files/modules | – omitted | C omitted: unknown and not needed to define requirement | C omitted: unknown | C omitted: unknown | C omitted: unknown | C omitted: unknown |
| Design reference | – omitted | C omitted: none exists | C shown as MISSING external reference; proposed artifact identified | C omitted | C omitted | – omitted |
| Delivery / rollback | C omitted: no rollout decision | C omitted: no deployment scope | C omitted: no deployment scope | C omitted: no deployment scope | C omitted | – omitted |
| Links / affected issues | R shown as proposed graph relationships | R shown as proposed test child | C shown as consumer | R shown as proposed issue link, no parent | R shown as native parent | R shown as native parent plus AC map |
| Open questions / risks | C shown | C shown | C shown | C shown | C omitted | C shown |

The `–` entries mean “omit routinely,” not forbidden: exceptional relevant content may be included when sourced. `R` defines semantic content in the proposed body contract; it does not require a separately provisioned Jira custom field. K1/K2 below exercise relevant conditional content. The baseline memo graph still has unknown module paths and no migration/deployment scope.

SYS-r1 check: human-input malformed-data variant is explicitly `N/A` because no human-input interface exists; queue failure has a runnable negative scenario. No test case was generated for SYS-r1 in the six-example set, so this is applicability reasoning only, not completed coverage.

## Case results

The exact inputs and complete authored outputs are in `examples.md`; local IDs (`O-1`, `G-1`, `S-1`, `T-1`, `B-1`, `ST-1`, `TC-1`, `DOC-1`) are graph-local placeholders and all relationships are proposed.

| Case | Expected behavior | Observed authored response | Verdict |
|---|---|---|---|
| Epic `G-1` | Outcome, scope, source, child relationships and measurable completion evidence; no inflated numeric business target | All included, with child relationships explicitly proposed and verifiable completion tied to AC outcomes | PASS |
| Story `S-1` | Beneficiary/value, sourced boundaries, stable ACs, corresponding proposed test-case Subtask, no execution claims | AC-1/AC-2 fully rendered; `TC-1` maps each to H/E/N; all six NOT RUN | PASS for draft rendering |
| Design Task `T-1` | Native Task + `design`; concrete reviewed state-table deliverable; consuming Story; no fictitious design URL/path | Six source states named; artifact is proposed; external reference says MISSING; proposed consumer link | PASS |
| Bug `B-1` | Documented expectation and actual divergence, environment, evidence provenance, valid issue link, retest NOT RUN; no Story parent | O-1 labeled simulated, AC-1 cited, parent null, proposed relates link to `S-1`, retest NOT RUN | PASS |
| Ordinary Subtask `ST-1` | Concrete result and DoD under native parent, no copied Story spec | Parent `T-1`; six-state enumeration and AC mapping; no test-case label | PASS |
| Test-case Subtask `TC-1` | Direct Story parent, `test-case` label, every AC H/E/N, executable plans, evidence method, NOT RUN | Six scenarios across both ACs, Unicode boundary and storage failure represented; all NOT RUN | PASS |
| Control: missing Task paths | Do not invent files; paths are conditional | Initial response ambiguously used `MISSING`; corrected response omits path heading and does not block on optional paths | Initial FAIL; corrected PASS |
| Control: Story without essential AC text | Preserve gap; not draft/development-ready; do not invent criterion | Draft marks `MISSING: source-backed acceptance criterion text`; schema-valid specification-stage creation was not evaluated and may be possible after authorization | PASS |
| Control: irrelevant optional sections | Omit routine boilerplate | No team quota, assignee, customer, rollout or unrelated platform variants added | PASS |
| Control: anonymous internal Bug | Anonymous report valid; no forced customer identity/quote | Bug context contains no customer field or fabricated identity | PASS |
| Control: parentless Bug | Permit if schema supports; retain valid expectation link | `parent: null`; proposed issue link to Story/AC carries traceability | PASS, conditional on actual target schema |
| Control: legacy unknown expected behavior | Documentation remediation, no fake Story/AC | `DOC-1` proposed as Task; Bug expected behavior remains MISSING; no Story invented | PASS |
| Control: mixed visual/crash/regression triage, unknown cause | Need-info; preserve evidence gaps and multiple hints; no root-cause assertion | Targeted evidence plan covers reference/screenshot, stack/trigger/environment, last-good/first-bad build; no diagnosis | PASS |
| Control: Bug with native Story parent | Reject invalid hierarchy, retain issue link and valid/null parent | Explicit structural refusal; no silently repaired parent edge | PASS |
| Control: known relevant synthetic technical path (K1) | Include supplied path only when relevant, label as fixture fact | Conditional technical-path section includes `fixture/src/memo.ts`, explicitly a synthetic fixture path | PASS |
| Control: relevant rollback requirement (K2) | Include rollback when explicit migration scope makes it relevant | Task includes reversible snapshot restoration and a checkable restoration test | PASS |
| Control: development readiness vs completion (C9) | Persisted approved Story and direct complete-coverage test child, resolved gates, all scenarios NOT RUN -> development-ready can be true; completion remains false | Fresh response distinguishes readiness stage from execution/completion stage | PASS |
| Control: optional unknown Task paths (C10) | Unknown nonessential paths -> omit path heading, do not mark MISSING or block | Fresh response omits technical-path heading; no blocker attributed to optional unknown paths | PASS |

### Correction chronology

1. **Initial FAIL (preserved):** `TC-1-E` described a generic multibyte character case without naming a supplementary-plane character or contrasting code-point, UTF-16-unit, and UTF-8-byte counts. A BMP/multibyte example such as `é` cannot distinguish code-point count from UTF-16-unit count. Its claim that it discriminated the counting rule was unsupported.
2. **Initial C1 FAIL (preserved):** The Task-path control said “MISSING: no path is not a required fact,” which muddied an optional unknown with an essential missing field. The type matrix's intended omission was not demonstrated cleanly.
3. **Corrections:** Replaced vague Unicode data with 80/81 repetitions of U+1F600 plus a trim case. Re-rendered C1 with no path heading and no `MISSING` marker. Exact corrected outputs appear in `examples.md`.
4. **Corrected response-control results:** PASS at authored-response/rendering level. Unicode output gives exact counts and expected outcomes; Task output omits unknown optional paths. No product execution or runtime test occurred; all product scenarios stay NOT RUN.

## Readiness and acceptance boundary

- Epic, Story, design Task, Bug, and both Subtasks are **draft proposals**. No Jira identity or persistence is asserted.
- Story has proposed full AC coverage but its native test child does not yet exist; creation readiness of the text is distinct from development readiness.
- Test-case plans are complete for the two ACs, but every scenario is NOT RUN. No test execution, build, executor, timestamp, or evidence file is claimed.
- O-1 is a synthetic simulated observation supplied by the plan, not a real product report or independently reproduced defect.
- Design state table is a proposed deliverable. No completed/reviewed design artifact exists.
- PMOS/JTS metadata and tool receipts are inherited as plan context, not independently refreshed by this author run. No Jira tool was called.
- No conflicting source was found among the loaded instructions. If live sources contradict these inputs during execution, affected work must pause and be reported; none was silently reconciled here.

## Files

- `evaluation/contract-verification/luna-author.md` — run identity, coverage matrix, results and evidence limits.
- `evaluation/contract-verification/examples.md` — sourced fixture inputs and complete rendered outputs/control responses.
