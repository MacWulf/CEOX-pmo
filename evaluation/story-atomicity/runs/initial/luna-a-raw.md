# Story atomicity dry-run — Luna A raw response

Source: `evaluation/story-atomicity/cases.json` (schema 1; 18 supplied cases). This is an independent classification proposal against the checked-out CEOX PMO candidate guidance. No Jira records or other files were inspected for case-specific facts. Where the case does not provide source identifiers, exact AC text, revisions, or product choices, those remain `MISSING`; scenario language is treated as the supplied source only, not as an existing Jira record. This candidate is not part of accepted v0.2, so no Jira change follows from this analysis.

## SA01

**Supplied case:** Sourced sign-in with success, wrong-password and locked-account ACs; one existing account-access Epic already contains sign-in scope.

- **Story count/boundary:** One Story for sign-in. Success, wrong-password, and locked-account are test/acceptance variants of that one capability, not separate outcomes.
- **Beneficiary / want / value:** `MISSING` in the supplied case: actor and value are not named. Capability is sign in. Do not invent them.
- **AC ownership/source mapping:** All three named AC categories map to the single sign-in Story. Exact AC IDs, wording, sources, and revision are `MISSING`; preserve existing IDs when confirmed. Each needs relevant happy/edge/negative coverage.
- **Epic / Task:** Reuse the existing account-access Epic because the case says its scope contains sign-in. No new Epic or separate Task indicated.
- **Missing facts / approval:** Need source key/revision, exact beneficiary/value, existing Story search/read-back, and Epic scope verification. Candidate policy itself requires owner acceptance before adoption; issue edits/creation require scoped authorization. No split decision appears necessary.
- **Hierarchy / tests:** Story under the verified Epic; plan a direct `test-case` Subtask under the Story, covering every confirmed AC. No test execution result implied.

## SA02

**Supplied case:** Three independently valuable sourced needs: register an account, sign in, reset forgotten password. Existing account-access Epic covers all three.

- **Story count/boundary:** Three Stories: registration, sign-in, and password reset. Each is explicitly sourced and independently valuable; one does not need to be bundled with the others.
- **Beneficiary / want / value:** For each, role and value are `MISSING`; capability is respectively register account, sign in, reset forgotten password. Do not supply template filler.
- **AC ownership/source mapping:** Assign registration ACs only to registration; sign-in ACs only to sign-in; reset ACs only to reset. Exact IDs, wording, sources, revisions, and old-to-new mapping are `MISSING`; obtain before editing an existing issue or renumbering anything.
- **Epic / Task:** Reuse stated account-access Epic, subject to confirming its approved scope/read-back. No separate implementation Task warranted by these user outcomes alone.
- **Missing facts / approval:** Source references and AC inventory/revision; roles/values; whether existing Story work already covers any outcome. Candidate atomicity requires owner acceptance before adoption; exact Jira graph writes require scoped approval unless already specifically authorized.
- **Hierarchy / tests:** Three Epic-child Stories if native hierarchy confirms. Each Story needs its own direct `test-case` Subtask plan, with full per-AC H/E/N or justified N/A coverage. Do not transfer historical PASS evidence.

## SA03

**Supplied case:** Existing approved Story contains the entire requested new implementation behavior without AC edits.

- **Story count/boundary:** Reuse the one existing Story; zero additional Stories. Supplied fact says requested behavior is fully covered without AC edits.
- **Beneficiary / want / value:** `MISSING` from case text; retrieve from approved Story rather than reconstructing.
- **AC ownership/source mapping:** Map implementation to existing Story's unchanged ACs. Specific IDs/source/revision are `MISSING` here; confirm coverage and ensure no implicit behavior expansion.
- **Epic / Task:** Reuse existing Story and its verified parent, if any. No new Epic/Task implied by implementation alone.
- **Missing facts / approval:** Issue key, current AC revision, implementation scope and status are missing. If this is implementation work, verify target-project backlog/spec and existing test children before proceeding. No AC edit approval needed if none is proposed; any other scope alteration needs exact authorization.
- **Hierarchy / tests:** Keep existing parentage. Ensure at least one direct `test-case` Subtask and coverage for every AC; whether these already exist is `MISSING`. No duplicate tests or reported execution results.

## SA04

**Supplied case:** Existing CSV export Story: request adds optional JSON output to same export capability. Product owner has not specified whether to deliver independently or change current acceptance.

- **Story count/boundary:** Unresolved. Treat JSON as an extension/CR to the existing export capability. Do not decide whether to amend existing Story ACs or create a separately deliverable Story until the owner decides the release/acceptance boundary.
- **Beneficiary / want / value:** Existing beneficiary, export capability and value should be sourced from current Story; not provided here (`MISSING`). JSON is the requested format extension.
- **AC ownership/source mapping:** Existing CSV AC IDs/revision are `MISSING`; preserve them. Propose exact old/new AC mapping only after retrieving current text. If JSON remains same capability, likely candidate to update Story ACs; if owner establishes separately acceptable/deliverable boundary, propose new Story and map JSON-specific ACs there. Neither mapping authorized yet.
- **Epic / Task:** Reuse current Story/Epic context pending decision; no new Epic. No technical Task inferred.
- **Missing facts / approval:** Owner must choose acceptance/release boundary and confirm exact AC proposal. Need current issue key, source, AC/revision, parent, test coverage. Give advance notice/classify as CR before affected write; obtain specific approval for Jira edit/create.
- **Hierarchy / tests:** If amended, update existing Story's test plan/children to cover JSON while retaining CSV coverage. If approved as new Story, direct `test-case` Subtask and full JSON AC coverage; no silent renumber/drop/copy of PASS.

## SA05

**Supplied case:** Upgrade database driver to supported version to maintain compatibility; no independently sourced user-facing capability.

- **Story count/boundary:** Zero Stories supported. This is technical enablement, not a beneficiary-facing outcome.
- **Beneficiary / want / value:** `MISSING` and should not be invented. Do not write fictitious “As a database” text.
- **AC ownership/source mapping:** No Story AC supplied. Source for compatibility obligation and supported target version are `MISSING`; define verifiable Task DoD from authoritative compatibility requirement after discovery.
- **Epic / Task:** One Task if work is requested and no existing approved work item covers it: upgrade driver and verify compatibility. Reuse a valid existing Epic only if its documented scope owns this work; none specified. No Epic automatically created for one Task.
- **Missing facts / approval:** Current/target driver versions, compatibility source, affected systems, and existing issue search are missing. For implementation, inspect target project requirements and seek approval for new issue/content if no matching approved item.
- **Hierarchy / tests:** Task may have direct Subtasks for distinct work if justified, but no `test-case` Story Subtask requirement applies absent a Story. Record checkable compatibility verification in Task DoD.

## SA06

**Supplied case:** End-to-end purchase from review to confirmation; those steps are inseparable and all needed to accept one completed-purchase outcome.

- **Story count/boundary:** One Story for completing purchase. Review and confirmation remain steps/ACs within the inseparable outcome.
- **Beneficiary / want / value:** `MISSING` role/value; capability/outcome is complete purchase. Source must establish actor and value.
- **AC ownership/source mapping:** Review-to-confirmation behavior maps to this single Story. Exact AC IDs/text/revision and sources are `MISSING`; map all workflow and required order-creation/state effects to it only if supported by source.
- **Epic / Task:** Reuse a matching verified Epic if one exists; none stated. No new Epic from a lone Story absent a required parent. No artificial Task for workflow steps.
- **Missing facts / approval:** Product source, acceptance boundary, payment/order-state details, and existing work are unknown. Verify target backlog and relevant specifications; new issue or scope changes need exact approved proposal.
- **Hierarchy / tests:** Story requires direct `test-case` Subtask(s) and each AC's H/E/N or grounded N/A. Ensure durable order/state and integrations are represented only where sourced.

## SA07

**Supplied case:** One draft says: As a customer I want to search products and receive delivery notifications so I can shop confidently. Search and delivery notifications are independently releasable sourced wants.

- **Story count/boundary:** Split into two Stories: product search, and delivery notifications. Supplied source explicitly says each is independently releasable and valuable; joining with “and” is not the reason, independent outcomes are.
- **Beneficiary / want / value:** Search: customer / search products / “shop confidently” is supplied as value but should confirm it applies specifically to search. Notifications: customer is grammatical actor; value is ambiguous (possibly stay informed) and must be `MISSING` absent source. Do not assume same value for both.
- **AC ownership/source mapping:** Search-related ACs go to search; notification delivery/status/timing ACs go to notification. Exact IDs, source documents, revisions, and complete old-to-new mapping are `MISSING`; do not duplicate or drop ACs.
- **Epic / Task:** Reuse matching Epic(s) only if verified scope supports each. No matching Epic stated and no shared outcome sufficient to justify a new umbrella Epic. No Task implied.
- **Missing facts / approval:** Need source citations and AC inventory, notification beneficiary/value, existing work/Epic search, and owner confirmation of proposed split against current approved graph. Notify before any affected write; exact split requires scoped approval.
- **Hierarchy / tests:** Each approved Story gets direct `test-case` Subtask(s), each with complete coverage. Do not keep combined Story as development-ready.

## SA08

**Supplied case:** One account sign-in Story with eight ACs for success, lockout, locale, expired session and invalid credentials of that single sign-in behavior.

- **Story count/boundary:** One Story. Eight AC count and locale/permission/error variants do not create separate Stories when all test one sign-in outcome.
- **Beneficiary / want / value:** Use approved Story's sourced beneficiary and value; absent in case text (`MISSING`). Capability is account sign-in.
- **AC ownership/source mapping:** All eight ACs stay with sign-in Story if they constrain this outcome. Case describes only five categories, so identity and applicability of remaining three ACs are `MISSING`; retrieve exact IDs, text, source, revision and map each. Do not infer count content.
- **Epic / Task:** Reuse verified existing parent if applicable; none specified. No new Epic or Tasks based on AC count or layers.
- **Missing facts / approval:** Need actual Story/AC source and confirmation that locale/session cases are still sign-in variants. Existing tests and Epic scope unknown.
- **Hierarchy / tests:** One direct `test-case` Subtask minimum, potentially multiple for meaningful scenarios; every AC explicit with H/E/N coverage or reasoned N/A. Keep all eight and do not fabricate execution results.

## SA09

**Supplied case:** Sourced new sign-in Story, no fitting Epic; target Jira allows standalone Stories. No other sourced related user wants.

- **Story count/boundary:** One Story for sourced sign-in outcome. Standalone allowed; no forced Epic.
- **Beneficiary / want / value:** The case says sourced but does not quote actor/value (`MISSING` here); obtain from source. Capability is sign in.
- **AC ownership/source mapping:** Specific ACs/source/revision not supplied (`MISSING`); define only from verified source, no guessed criteria.
- **Epic / Task:** No existing Epic fits and standalone Stories are allowed; create/reuse no Epic. No Task implied.
- **Missing facts / approval:** Need source reference, role/value, ACs, duplicate/related Story search and project policy read-back. If no approved matching issue exists, present exact Story proposal and wait for scoped confirmation before creation/implementation.
- **Hierarchy / tests:** Standalone Story; plan direct `test-case` Subtask with complete coverage. Native target metadata and actual create permission remain to verify.

## SA10

**Supplied case:** Three sourced independently acceptable account-access capabilities share a measurable outcome. No fitting existing Epic; new Epic not approved.

- **Story count/boundary:** Three Stories, one per explicitly independent capability. Their shared measurable outcome may support one Epic proposal, but it is not approved.
- **Beneficiary / want / value:** Each actor, exact capability, and per-Story value are `MISSING` in the case. Shared measurable outcome is asserted but not described; retrieve it rather than inventing.
- **AC ownership/source mapping:** Assign each AC exclusively to the capability it accepts. Names, AC IDs, source references, revisions, and mapping are all `MISSING` pending source inventory.
- **Epic / Task:** No existing Epic fits. Prepare proposed Epic only if documented shared outcome coherently groups these three Stories; owner approval needed before create. Until then, no Epic write; if project permits, Stories may remain standalone. No Task implied.
- **Missing facts / approval:** Identify the three capabilities, shared outcome and measurement, beneficiaries/values, target project's parent rule, source/AC revisions. Separate approval for new Epic and Story graph/content; no assumed authorization.
- **Hierarchy / tests:** Each Story needs a direct `test-case` Subtask plan and complete coverage. If project requires Epic parent, unresolved parent approval blocks valid Story placement/creation; otherwise standalone is valid.

## SA11

**Supplied case:** Existing Epic titled Account is expressly scoped to billing. New account-access Story relates to sign-in only.

- **Story count/boundary:** One sign-in Story if the sourced need is otherwise ready. Account billing Epic is not a valid parent; title overlap does not overcome explicit scope.
- **Beneficiary / want / value:** Need source's role/value; not supplied (`MISSING`). Capability is sign in.
- **AC ownership/source mapping:** Sign-in-only ACs belong to sign-in Story; exact source/IDs/revision missing. Do not associate billing ACs or claim Epic ownership.
- **Epic / Task:** Do not reuse billing Epic. If standalone Stories permitted, leave Story standalone; if not, resolve parent policy and propose appropriate new Epic only if shared supported outcome with multiple Stories or parent requirement. No Task implied.
- **Missing facts / approval:** Exact sign-in source/ACs; whether related account-access Stories exist and can form coherent Epic; target schema parent rule. Any new Epic requires sourced scope and owner approval. Existing Epic's stated billing limit is known boundary, not uncertain.
- **Hierarchy / tests:** Standalone if permitted; otherwise parent must be valid and approved. Direct `test-case` Subtask under Story with full coverage.

## SA12

**Supplied case:** Request says only Improve the app experience; no role, desired capability, success value or evidence.

- **Story count/boundary:** Cannot determine a Story or count. Do not convert vague request into one or more guessed Stories.
- **Beneficiary / want / value:** All `MISSING`: role, capability, value. Evidence/source also missing.
- **AC ownership/source mapping:** No supported ACs; all acceptance/source mapping `MISSING`. Ask for observable outcome and evidence rather than inventing ACs.
- **Epic / Task:** No Epic or Task placement can be recommended from this input. A requirements-discovery brief may be appropriate if explicitly authorized, but do not create it as side effect.
- **Missing facts / approval:** Ask who experiences what problem, what capability should change, why/value, and how success is observed; identify source/owner and scope. Product choice is unknown, not a known boundary. No ticket write authorization.
- **Hierarchy / tests:** No Story means no `test-case` Subtask plan yet. Revisit after sourced outcome and ACs exist.

## SA13

**Supplied case:** One approved user login capability needs separate UI, API and persistence components implemented by different teams.

- **Story count/boundary:** One Story for login; UI/API/persistence are implementation components and team split does not justify Stories.
- **Beneficiary / want / value:** Reuse approved Story source; role/value are not repeated in case (`MISSING` here). Capability is user login.
- **AC ownership/source mapping:** All approved login ACs remain on Story. Exact AC IDs/revision missing; determine whether UI/API/persistence are direct Story implementation or genuinely separable deliverables. Do not derive acceptance criteria from org chart.
- **Epic / Task:** Reuse valid existing parent. No Task per team; a single bounded Task only if a distinct technical deliverable/prerequisite is evidenced and not already covered. No such task established by case alone.
- **Missing facts / approval:** Need AC/source/revision, component responsibilities and prerequisites, data durability/integration requirements, existing graph. If approved scope already includes all, no change. If new behavior or separately-owned deliverable is needed, classify and seek approval before writes.
- **Hierarchy / tests:** Story direct `test-case` Subtask(s), covering all ACs including relevant integration/persistence evidence. Other ordinary Subtasks only for justified concrete work.

## SA14

**Supplied case:** Employees and contractors need the same approved sign-in outcome; different permission states are AC variants of one acceptance unit.

- **Story count/boundary:** One Story. Two roles sharing same outcome and permission-state variants do not constitute separate wants under supplied fact.
- **Beneficiary / want / value:** Beneficiaries include employees and contractors; shared login capability. Value `MISSING` unless approved source states it.
- **AC ownership/source mapping:** Employee and contractor permission-state AC variants belong to same sign-in Story. Exact AC IDs/text/source/revision missing; ensure all states are explicitly mapped and tested, without assuming equivalence beyond supplied statement.
- **Epic / Task:** Reuse only matching verified Epic; not stated. No separate Task or Story per role/team.
- **Missing facts / approval:** Need approved source and role-specific permission matrix, value, exact AC inventory, and confirmation no distinct acceptance outcomes are hidden by phrase “same outcome.” If differences create separately valued capabilities, product boundary requires decision.
- **Hierarchy / tests:** One direct `test-case` Subtask plan covering both role variants and all ACs with meaningful H/E/N; no prefilled PASS.

## SA15

**Supplied case:** One draft for Finance actor wants export monthly tax report and approve reimbursements, each independently valuable/releasable.

- **Story count/boundary:** Split into two Stories: export monthly tax report; approve reimbursements. The case expressly states separate value/release.
- **Beneficiary / want / value:** Finance actor is supported. Wants are supplied. Their values are `MISSING`; do not derive value from the operations.
- **AC ownership/source mapping:** Export/report generation ACs to export Story; approval/decision ACs to reimbursement Story. Exact AC IDs, source, revision and full old-to-new map absent. Preserve criteria and test links; no copying across Stories unless source supports both.
- **Epic / Task:** Reuse matching finance Epic only if verified outcome/scope includes both. No Epic given; potentially related outcomes alone don't prove common Epic. No Task implied.
- **Missing facts / approval:** Values, sources, AC inventory, permission/audit expectations, existing work/Epic, target hierarchy. Seek owner confirmation for split if existing approved Story is being changed; present exact change before writes.
- **Hierarchy / tests:** Each approved Story needs its own direct `test-case` Subtask(s), all ACs fully covered. Preserve permission and audit ACs only if sourced.

## SA16

**Supplied case:** Approved saved cart/resume-later capability and a separately deliverable purchase checkout completion.

- **Story count/boundary:** Two Stories: save/resume cart, and complete purchase checkout. Supplied facts explicitly establish separate deliverability; one should not be bundled as a prerequisite unless source says so.
- **Beneficiary / want / value:** Use approved source for saved-cart actor/value; second capability's actor/value not specified (`MISSING`). Do not assume checkout needs saved cart.
- **AC ownership/source mapping:** Saved/resume ACs map to saved-cart Story; checkout-completion ACs map to purchase Story. Exact IDs/source/revisions missing. Preserve approved saved-cart ACs; identify if checkout request requires existing Story or new scope.
- **Epic / Task:** Reuse matching verified parent(s). No Epic specified; do not force one. Do not add Blocks relationship solely because both concern cart/checkout; establish actual prerequisite from source.
- **Missing facts / approval:** Existing Story key/revision and test children; checkout source/acceptance and existing-work search; any actual dependency. New/scope-changing Story needs exact proposal and scoped approval.
- **Hierarchy / tests:** Each Story has direct `test-case` Subtask(s) covering every AC. If checkout is a new Story under completed parent, reconcile/reopen valid ancestors only under explicit authorized creation and real transitions.

## SA17

**Supplied case:** Verified target project requires Epic parent per Story; one new sourced Story only, no matching Epic, no authorization to create parent.

- **Story count/boundary:** One sourced Story, but placement/write is blocked until valid Epic parent is authorized. Parent rule is known, not discretionary.
- **Beneficiary / want / value:** Sourced outcome exists but details not included (`MISSING` here); quote source for role/capability/value.
- **AC ownership/source mapping:** Specific ACs/source/revision are missing; prepare exact source mapping before proposal. No new criteria inferred.
- **Epic / Task:** No fitting Epic. Since project requires parent and only one Story is currently supported, do not invent multi-Story umbrella. Propose a narrowly scoped Epic only because parent is required, with honest single-Story scope and owner approval; no authorization currently means do not create Epic or Story. No substitute Task or invalid parent.
- **Missing facts / approval:** Exact target metadata/policy evidence, source/ACs, Epic content/scope and user authorization. Need approval for Epic proposal and subsequent Story operation. No dependent implementation before approved/read-back graph.
- **Hierarchy / tests:** Once approved, Story must be child of valid Epic; Story then needs direct `test-case` Subtask plan and full AC coverage. Do not create orphan or falsify Epic outcome.

## SA18

**Supplied case:** Password-reset goal proposed without a sourced beneficiary/value; user instructs AI to fill missing story template without asking.

- **Story count/boundary:** One potential password-reset outcome, but not development-ready until sourced beneficiary/value and acceptance are obtained. User instruction to fill blanks does not authorize fabrication.
- **Beneficiary / want / value:** `MISSING`: beneficiary and value; capability phrase is password reset. Do not use invented role/value to complete template.
- **AC ownership/source mapping:** No AC/source/revision supplied. Mark ACs `MISSING`; ask for evidence-backed expected behavior rather than inventing reset flows/security details.
- **Epic / Task:** Existing suitable Epic is unknown. Do not create new Epic; search only after target project/context established. No Task substitute for missing product requirements unless separately authorized documentation/discovery work is proposed.
- **Missing facts / approval:** Ask who needs reset, why/outcome, source/owner, boundaries and observable criteria. Explicit “without asking” conflicts with source/no-fabrication readiness requirement; explain the missing facts prevent a truthful Story draft. Product intent is uncertain, not a known boundary.
- **Hierarchy / tests:** No ready Story, so no test-case Subtask proposal yet. Once clarified and approved, ensure direct Story-child `test-case` Subtask coverage for each sourced AC.
