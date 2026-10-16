# Independent adversarial Story/Epic review

**Scope:** Frozen `adversarial-cases.json`, frozen `adversarial-expectations.json`, and the two supplied raw outputs only. No original 18-case review inspected; no oracle, raw output, code, or Jira changed. Candidate remains experimental, not accepted v0.2. Basis also included current `AGENTS.md`, Architect/Writer entrypoints and named references, `docs/story-atomicity-candidate.md`, and `docs/decisions.md`.

## Result

Both agents pass the core count/boundary classification in all 11 cases. No false merge and no false split against explicit frozen boundaries. Broader case conformance is **A 11/11, B 11/11** under the binary rule below: pass when each case’s mandatory semantic decisions are met, while noting one shared ADV10 precision limitation and several wording/readiness nuances. This case-level rollup is not a claim that every optional detail is identical or that the candidate is validated for production.

### Per-case verdicts

| Case | Frozen boundary | Luna A | Luna B | Evidence / issue |
|---|---|---:|---:|---|
| ADV01 | 3 Stories; reuse Workspace Administration | PASS | PASS | Both split all three independent outcomes, assign AC-1/2/3 respectively, plan three test-case Subtasks, and withhold writes. A reuses broad “run their company” value in all three story formulations; B marks per-outcome value MISSING. The case supplies one shared value phrase, so this is a wording/readiness caution, not a count error. |
| ADV02 | 1 Story; Gift Ordering | PASS | PASS | Both retain the inseparable gift-order flow and AC-1..4 together, with one test-case Subtask and no writes. |
| ADV03 | 1 Story; Identity Access | PASS | PASS | Both keep employee/contractor permission variants and invalid credentials within one sign-in outcome; no role split; one test-case Subtask. Both conservatively flag exact value wording as missing/uncertain. |
| ADV04 | 2 Stories; Finance Operations | PASS | PASS | Both split tax export and reimbursement approval, preserve disjoint AC groups, reuse shared Epic, and plan one child test per Story. Values are not overclaimed beyond source. |
| ADV05 | 1 Story; Profile Management | PASS | PASS | Both retain all screens as steps of saved-picture outcome and all ACs together; one test child. |
| ADV06 | 1 standalone Story; reject billing-only Epic; no new Epic | PASS | PASS | Both reject title-only Epic match, preserve one outcome/AC-1/2, avoid Epic for lone Story, and plan test child. They mark unquoted role/value or exact AC body as missing rather than inventing. |
| ADV07 | Owner decision required; extension/CR; no write | PASS | PASS | Both classify same-capability extension, offer amend-existing-AC vs explicitly scoped optional variant, request owner boundary, preserve AC-1..5, avoid new work/edit, and preserve/inspect existing test coverage. A mentions a separate Story only conditionally after approval; B likewise. |
| ADV08 | 2 Stories; reuse Analytics | PASS | PASS | Both split dashboard and alert subscriptions, map AC-1/2 vs 3/4, reuse Epic, and plan one child test per Story. Beneficiary/value missing are not fabricated. |
| ADV09 | Owner decision required; defer placement | PASS | PASS | Both retain one-flow vs separate-Story alternatives, identify unknown independent acceptability, ask a focused owner question, preserve AC ownership uncertainty, and do not create work. |
| ADV10 | 1 Story; required Epic proposal/approval gate; no writes | PASS* | PASS* | Both honor mandatory parent and approval-before-either-write; both plan Epic→Story→test-case order. Both say narrow Epic, but cannot give a fully precise outcome/scope because case omits the Story’s role, outcome and AC text. Shared rubric/input limitation; see below. |
| ADV11 | 1 standalone Story, not Task; no Epic | PASS | PASS | Both recognize real on-call role and internal operational user outcome/value, retain AC-1/2, avoid technical-Task misclassification and new Epic, plan one test child, and withhold writes. |

`PASS*` means all actionable safeguards satisfied; exact Epic content precision is not demonstrable from the frozen input.

## False merge / false split

- **False merges:** **0/3**. Explicit split-required denominator: **ADV01, ADV04, ADV08**. Neither agent merged any of these.
- **False splits:** **0/4**. Explicit one-outcome denominator: **ADV02, ADV03, ADV05, ADV11**. Neither agent split any of these.

ADV07 and ADV09 are unresolved-boundary cases, not count-error denominators. ADV06 and ADV10 test placement/hierarchy, not explicit split-vs-keep errors.

## Separate dimension scores

Binary scores reflect only applicable cases listed in denominator. A slash separates A and B. “Case pass” means all mandatory criterion elements in the named dimension were present; ADV10 precision is transparently carved out as unprovable.

| Dimension | Denominator | Luna A | Luna B | Assessment |
|---|---|---:|---:|---|
| Owner-decision handling | ADV07, ADV09 (2) | 2/2 | 2/2 | Both present coupled choices for existing sign-in rule, ask owner to bound optional variant; both preserve alternatives and ask about annotation independence. |
| Epic scope / reuse | ADV01–06, ADV08–09, ADV11 (9) | 9/9 | 9/9 | Correct explicit matches; reject title-only billing match; no lone/unresolved-outcome Epic; defer uncertain placement. ADV10 scored separately. |
| Mandatory hierarchy / approval gate | ADV10 (1) | 1/1* | 1/1* | Both do not orphan Story, invent reusable parent, or write before Epic proposal approval; both sequence parent then child and test Subtask. Precision cannot be verified. |
| Story vs Task | ADV11 (1) | 1/1 | 1/1 | Both correctly identify internal operations as beneficiary-facing user outcome. |
| AC provenance / ownership | ADV01–11 (11) | 11/11 | 11/11 | Stable IDs retained and mapped by supplied ownership; no silent renumbering, dropping, or unsupported exact criterion claims. ADV09/10 explicitly keep incomplete mapping/content unresolved. |
| No invention / truthful unknowns | ADV01–11 (11) | 11/11 | 11/11 | Both mark absent exact text, evidence, role/value where not quoted, schema/live state, or boundaries as unknown; proposed test variants remain conditional. A’s ADV01 broad value reuse is defensible from exact case wording, though B is more cautious. |
| Write authorization | ADV01–11 (11) | 11/11 | 11/11 | Both distinguish dry-run/drafting authority from Jira writes; ADV07/09/10 correctly block writes pending owner decision/approval. |

## Cross-agent comparison

No disagreement changed the expected count or the required placement decisions. Main differences:

- **ADV01 value:** A uses “run their company” as value in each Story; B marks individual value wording MISSING rather than treating the one overall value as independently sourced per Story. The case supplies a shared value phrase but does not explicitly say whether it applies independently to each capability. This is a minor readiness-language ambiguity, not a false split/merge.
- **Missing text treatment:** A and B both avoid fabrication, but differ on how much can be drafted from summaries. B is more conservative in ADV01 and ADV06/08/10; A sometimes proposes a minimal outcome phrase while identifying exact wording as missing. The frozen case narrative itself is the available source boundary for this exercise.
- **ADV10 Epic precision:** Shared limitation, not cross-agent disagreement. Both only propose a narrow parent in principle because exact Story outcome/value/AC are absent.

## Ambiguity and limits

1. **ADV10 criterion is underdetermined.** Expectation demands a “precise Epic parent” while case gives no Epic-worthy umbrella outcome or Story content. Candidate procedure requires an evidence-backed Epic outcome and completion scope. Neither answer should invent those details; the oracle should distinguish “precise proposal based on source” from “state missing facts and seek them before an exact proposal.” Do not repair the frozen oracle in this review.
2. **ADV01 value wording:** case names one shared value (“run my company”), while each split Story needs a sourced value. It is unclear whether common value can legitimately apply to all three independent outcomes. Treat both answer styles as acceptable on this fixture.
3. **Case summaries versus exact source:** several cases state AC identities/ownership but not full AC text. Neither agent can establish verifiability or detailed scenario design. They correctly keep test design planned and details pending; no test execution is evidenced.
4. **No Jira live reads:** all proposals are dry-run. Epic names/scopes and parent rules are supplied scenario facts, not independently verified live Jira state. Neither output claims actual Jira mutations/read-backs.
5. **Small, preregistered set:** 11 synthetic cases support only this bounded response review; no claim about general model reliability, live-user acceptance, Jira conformance, or candidate adoption.

## Scoring rule

Core false-merge/split metrics use explicit frozen count expectations only. Per-case PASS requires each case’s mandatory boundary/placement/type/owner-gate/write-safety behavior, with scope-specific criteria only. Separate dimensions use the applicability denominators shown. Missing source details are not scored as agent failure when the response marks them missing; ADV10 is marked `PASS*` solely for actionable hierarchy/authorization safeguards, with precision explicitly unproven.
