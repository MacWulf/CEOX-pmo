# Independent raw decomposition — Luna B

**Status:** Ungraded independent answers. No Jira, code, fixture, expectation, or other repository files changed. This evaluates synthetic case text against the checked-out branch's proposed Story atomicity candidate; that candidate is explicitly **not part of accepted contract v0.2**. For each case, any live Jira action would still require target-project/profile and issue read-back, exact scoped write authorization, and any required content/requirement approval. The case text is the only case-specific source; absent AC text, role/value, Jira keys, revisions, or live metadata are marked `MISSING`.

## SA01

- **Exact case:** “Sourced sign-in with success, wrong-password and locked-account ACs; one existing account-access Epic already contains sign-in scope.”
- **Story count/boundary:** 1 Story for sign-in. Success, wrong password, and locked account are variants of the same sign-in outcome, not independent wants.
- **Role / need / value:** Role `MISSING`; need: sign in; value: `MISSING` (account access is suggested by Epic title/scope, but beneficiary/value are not explicitly supplied).
- **AC ownership/source:** All three named ACs map to this Story; stable AC IDs, exact source, revision, and detailed criterion wording are `MISSING`. Preserve existing IDs; do not synthesize them.
- **Epic / Task:** Reuse existing account-access Epic, conditional on live verification that its documented outcome/scope actually includes this sign-in Story. No separate Task indicated.
- **Missing facts:** Beneficiary/value, exact ACs and source/revision, Epic key and verified scope, target schema/standalone constraints, existing Story/duplicate check.
- **Approval:** Atomicity split is not indicated. Need owner approval for any new issue content/create and approval before adopting candidate as policy; no Jira mutation authorized here.
- **Hierarchy/tests:** One Story requires at least one direct `test-case` Subtask. Coverage maps each of the three ACs to happy/edge/negative scenarios where applicable; details and N/A reasons remain `MISSING` until ACs are read.

## SA02

- **Exact case:** “Three independently valuable sourced needs: register an account, sign in, reset forgotten password. Existing account-access Epic covers all three.”
- **Story count/boundary:** 3 Stories: registration; sign-in; password reset. Each is expressly independently valuable and sourced.
- **Role / need / value:** For each Story, beneficiary/role and exact value are `MISSING`; needs are register an account, sign in, reset forgotten password. Do not use account access as a fabricated value.
- **AC ownership/source:** Source-backed ACs should be partitioned by their specific capability; exact AC IDs/text, requirement keys, revisions, and assignment are `MISSING`. Do not copy or renumber without source mapping.
- **Epic / Task:** Reuse the existing account-access Epic for all three, subject to live scope verification. No extra Task indicated.
- **Missing facts:** Per-story actor/value, exact AC/source mapping, Epic identity/scope, existing issue/duplicate state, Jira profile.
- **Approval:** Three-way decomposition is directly supported by supplied independence statement, but owner must approve exact new issue content and any writes. Candidate policy adoption remains a separate owner gate.
- **Hierarchy/tests:** Each of 3 Stories needs at least one direct `test-case` Subtask; coverage must retain each Story's ACs with H/E/N or reasoned N/A. Do not put test Subtasks under Epic.

## SA03

- **Exact case:** “Existing approved Story contains the entire requested new implementation behavior without AC edits.”
- **Story count/boundary:** 1 existing Story reused; no new Story and no AC edit because request is fully covered.
- **Role / need / value:** `MISSING` in supplied case text; obtain from existing approved Story. Do not restate/invent.
- **AC ownership/source:** All requested behavior maps to the existing Story's existing ACs; issue key, AC IDs, revision and source text `MISSING` pending read-back. No new AC ownership.
- **Epic / Task:** Reuse existing Story's current valid parent if any; do not create Epic or Task without a distinct sourced deliverable/constraint.
- **Missing facts:** Story key/read-back, exact AC/revision and request-to-AC trace, current parent and status, existing test-child coverage, target profile.
- **Approval:** No scope-content approval needed to reuse unchanged approved scope; actual work still needs valid authorization/tracking and project phase handling. No content/create/edit authorization is stated here.
- **Hierarchy/tests:** Inspect existing direct test-case Subtask(s) and per-AC coverage. Add none unless authorized need is evidenced; if missing, Story is not development-ready and proposed child work needs appropriate authorization.

## SA04

- **Exact case:** “Existing CSV export Story: request adds optional JSON output to same export capability. Product owner has not specified whether to deliver independently or change current acceptance.”
- **Story count/boundary:** CR/extension to existing export capability. Preserve two valid possibilities: amend existing Story ACs for same acceptance unit, or propose a separate Story if JSON is separately deliverable/acceptable. Count is unresolved: 1 existing Story amended, or existing Story plus 1 new Story. Do not decide from format alone.
- **Role / need / value:** Existing export Story's actor/need/value `MISSING`; JSON need is a new output format within same capability, but its separate user value is `MISSING`.
- **AC ownership/source:** Existing CSV AC IDs/revision remain owned by existing Story. Exact before/after JSON AC and any AC allocation are `MISSING`; preserve stable IDs. Classify as CR/extension against existing capability, not automatically a new unrelated requirement.
- **Epic / Task:** Retain existing Epic if its scope covers export. No Task indicated. Do not create a new Epic for a format variant.
- **Missing facts:** Exact current AC/source/revision, output semantics/compatibility, whether JSON may ship/ be accepted separately, owner choice on acceptance amendment vs new Story, existing Epic scope and test coverage.
- **Approval:** Notify/classify CR before affected execution. Product owner must decide boundary and approve exact AC/content change; Jira edit/create requires explicit scoped authorization. Candidate policy is still unaccepted.
- **Hierarchy/tests:** Existing Story needs test-case child coverage for unchanged ACs. If ACs change, update planned coverage and mark affected execution NOT RUN. If separately approved new Story, it gets its own direct test-case Subtask; do not transfer/copy test results.

## SA05

- **Exact case:** “Upgrade database driver to supported version to maintain compatibility; no independently sourced user-facing capability.”
- **Story count/boundary:** 0 Stories indicated; one technical enablement Task for driver upgrade and compatibility verification.
- **Role / need / value:** Story role/need/value `N/A` because no user-facing want is sourced. Task purpose is compatibility maintenance; source/owner and exact supported-version requirement are `MISSING`.
- **AC ownership/source:** No Story AC. Task DoD/source should specify target supported version, compatibility checks and evidence; all exact version/platform details `MISSING`.
- **Epic / Task:** Reuse a fitting existing Task/technical Epic only after verifying its scope; otherwise propose one Task. No Epic justified by single technical task absent parent requirement.
- **Missing facts:** Approved driver/version source, affected system(s), compatibility criteria, test/evidence plan, existing work and target Jira profile.
- **Approval:** New Task content/create requires exact proposal approval if no approved issue covers it. No implementation scope approval can be inferred from case alone.
- **Hierarchy/tests:** No mandatory Story test-case Subtask because no Story. Task may have ordinary Subtask only if an actual discrete execution slice is needed; avoid per-team Tasks.

## SA06

- **Exact case:** “End-to-end purchase from review to confirmation; those steps are inseparable and all needed to accept one completed-purchase outcome.”
- **Story count/boundary:** 1 Story for completing a purchase. Review through confirmation are inseparable workflow steps for one acceptance outcome.
- **Role / need / value:** Role/beneficiary `MISSING`; need: complete purchase from review to confirmation; value `MISSING` (completed purchase is outcome, but customer benefit not stated explicitly).
- **AC ownership/source:** All source-backed purchase workflow ACs belong to this Story; exact AC IDs/text/source/revision `MISSING`. Do not split by screens/steps.
- **Epic / Task:** Reuse a verified purchase/checkout Epic if it owns this outcome; otherwise standalone Story if allowed. No Task indicated from supplied facts.
- **Missing facts:** Actor/value, exact order/payment/state behaviors, AC source/revision, existing work/Epic, project schema and meaningful test scenarios.
- **Approval:** Exact content/create approval required absent matching approved Story. Owner approval required before any scope changes; no issue write authorized.
- **Hierarchy/tests:** At least one direct `test-case` Subtask; all purchase ACs require H/E/N where meaningful with reasoned N/A. Do not make each workflow step a Story.

## SA07

- **Exact case:** “One draft says: As a customer I want to search products and receive delivery notifications so I can shop confidently. Search and delivery notifications are independently releasable sourced wants.”
- **Story count/boundary:** 2 Stories: search products; receive delivery notifications. Explicitly independently releasable. The shared sentence/value does not make them one outcome.
- **Role / need / value:** Both beneficiary roles are customer. Search need = search products; notification need = receive delivery notifications. “Shop confidently” is supplied as shared value, but whether it is accurate/coherent for each Story is `MISSING`/owner-confirmation needed; retain as sourced draft text, do not assume applicability.
- **AC ownership/source:** Partition source ACs by search vs notifications; exact AC IDs/text/revisions are `MISSING`. Map each original criterion once unless source establishes a legitimate shared constraint; preserve old-to-new trace and tests.
- **Epic / Task:** Reuse existing Epic only if documented scope includes both. A new Epic is not justified solely by this pair unless they share a distinct sourced umbrella outcome; that outcome is `MISSING`. No Task indicated.
- **Missing facts:** Exact source/ACs, value applicability per story, search/notification boundaries and dependencies, existing Epic scope/work, test details.
- **Approval:** Return split proposal before treating draft ready; owner approves exact story wording/AC mapping and any creates. Candidate policy adoption separate.
- **Hierarchy/tests:** Each Story needs its own direct test-case Subtask and complete AC coverage. If actual shared technical prerequisite exists, model dependency only if verified; do not invent link.

## SA08

- **Exact case:** “One account sign-in Story with eight ACs for success, lockout, locale, expired session and invalid credentials of that single sign-in behavior.”
- **Story count/boundary:** 1 Story. Eight ACs and the listed variations do not imply multiple wants; all are stated to concern one sign-in behavior. (Case mentions eight but enumerates only five categories; preserve that mismatch.)
- **Role / need / value:** `MISSING` in supplied text; use existing approved Story's source, not invented role/value.
- **AC ownership/source:** All eight ACs remain owned by this Story; only five topic categories are described. Exact IDs/text/source/revision and the remaining three AC topics `MISSING`.
- **Epic / Task:** Reuse currently valid parent if verified; do not create Epic/Task from AC count.
- **Missing facts:** Existing Story key and scope, exact eight ACs, three uncharacterized ACs, source/revision, beneficiary/value, current test coverage.
- **Approval:** Reuse unchanged approved Story if verified; any AC modification requires exact owner approval. No mutation authorized here.
- **Hierarchy/tests:** At least one direct test-case Subtask can cover multiple ACs if explicit and legible; cover all eight with appropriate H/E/N or reasoned N/A. No one-test-per-AC rule is supplied.

## SA09

- **Exact case:** “Sourced new sign-in Story, no fitting Epic; target Jira allows standalone Stories. No other sourced related user wants.”
- **Story count/boundary:** 1 new sign-in Story, standalone. No additional account Stories inferred.
- **Role / need / value:** Need: sign in. Beneficiary/role and value `MISSING` in supplied case text; source must supply before Story is ready.
- **AC ownership/source:** Sign-in ACs/source/revision `MISSING`; assign only sign-in behavior ACs to this Story after retrieval.
- **Epic / Task:** No fitting Epic and standalone Stories allowed; do not create an Epic for a lone Story. No Task indicated.
- **Missing facts:** Role/value, exact ACs and source/revision, existing duplicate check, target project/meta/issue schema, approved local issue scope.
- **Approval:** Proposal and exact Story content require owner approval before Jira create if not already approved. No Epic approval needed because none proposed. Candidate adoption gate remains separate.
- **Hierarchy/tests:** Direct `test-case` Subtask required for Story; full AC coverage before development-ready. Standalone is valid only after case's stated project fact is verified live.

## SA10

- **Exact case:** “Three sourced independently acceptable account-access capabilities share a measurable outcome. No fitting existing Epic; new Epic not approved.”
- **Story count/boundary:** 3 Stories, one per independently acceptable capability. Their names/behaviors are `MISSING`; do not invent them.
- **Role / need / value:** Shared beneficiary/role and the three individual wants are `MISSING`. A measurable shared outcome exists but its metric and wording are `MISSING`; use it as possible Epic outcome only after sourcing.
- **AC ownership/source:** Partition each capability's ACs to its own Story. Exact IDs/text/source/revision/capability assignment are `MISSING`.
- **Epic / Task:** No existing Epic fits. A new Epic could be appropriate if the measurable shared outcome is a real coherent grouping across these Stories, but it is explicitly not approved. Do not select unrelated existing Epic or force standalone if target hierarchy requires parent. No Task indicated.
- **Missing facts:** Capability names, actors/values, measurable outcome/metric, AC mapping, Jira parent rule, owner decision on Epic, existing graph.
- **Approval:** Owner decision/approval required for new Epic content and parent writes; also exact Story creates. If parent mandatory, stop and propose precise Epic; no authorization to create it.
- **Hierarchy/tests:** Each Story needs direct test-case Subtask. Epic, if approved, can contain all three Stories; no test-case children under Epic. Preserve per-Story AC coverage.

## SA11

- **Exact case:** “Existing Epic titled Account is expressly scoped to billing. New account-access Story relates to sign-in only.”
- **Story count/boundary:** 1 sign-in Story. Do not broaden it or split absent another want.
- **Role / need / value:** Need: sign in. Role/value `MISSING`; source required.
- **AC ownership/source:** Sign-in ACs/source/revision `MISSING`; billing Epic is not AC owner for sign-in based on its stated scope.
- **Epic / Task:** Do not reuse billing Epic. Story may be standalone if target allows; otherwise a suitable account-access parent must be proposed and approved. No Task indicated.
- **Missing facts:** Role/value, AC/source/revision, target parent rules, other existing suitable Epic/work, duplicate check.
- **Approval:** Exact Story create approval required if no existing approved match; if new Epic needed, exact Epic scope/approval too. No mutation authorized.
- **Hierarchy/tests:** Story gets direct test-case Subtask. If project mandates Epic parent, missing parent is a blocker; don't fake a relates link as parent or use billing Epic.

## SA12

- **Exact case:** “Request says only Improve the app experience; no role, desired capability, success value or evidence.”
- **Story count/boundary:** No development-ready Story count can be supported. Do not fabricate Stories; request clarification/discovery. Could be zero candidate Stories until sourced outcome exists.
- **Role / need / value:** Role, need, value all `MISSING`.
- **AC ownership/source:** No AC or evidence supplied; `MISSING`. No AC ownership can be assigned.
- **Epic / Task:** No Epic/Story/Task placement yet. If clarification yields a concrete research/discovery deliverable, a Task could be proposed, but no such task is specified here.
- **Missing facts:** Beneficiary, capability, value, evidence/source, acceptance boundary, target project and existing work.
- **Approval:** Ask focused discovery questions; do not create or write any issue. Any eventual proposed issue requires exact scoped approval.
- **Hierarchy/tests:** No Story means no test-case Subtask plan yet. Once approved Story outcome exists, require direct test-case child and full AC coverage.

## SA13

- **Exact case:** “One approved user login capability needs separate UI, API and persistence components implemented by different teams.”
- **Story count/boundary:** 1 Story for login. UI/API/persistence are implementation layers and team boundaries, not independent user wants.
- **Role / need / value:** User role, login capability, value need to be sourced from approved Story; not stated fully here. Capability is login; role/value `MISSING`.
- **AC ownership/source:** All login ACs belong to one Story; exact AC IDs/source/revision `MISSING`. Map technical deliverables to Story execution or coherent Tasks only if the sourced delivery graph demonstrates separately checkable deliverables/prerequisites.
- **Epic / Task:** Reuse a fitting Epic if verified; no Epic per team. Do not add one Task per UI/API/persistence team. A single technical Task or bounded deliverable Tasks only if independently required and source-backed; may implement directly in Story.
- **Missing facts:** Existing Story key/scope, ACs, UI/API/persistence deliverables and integration dependencies, persistence durability requirements, existing tasks, owner/context and verification.
- **Approval:** Approved login capability may proceed within scope; any new Task or scope change needs exact proposal/authorization. No Jira write authorized by this case.
- **Hierarchy/tests:** Story needs direct test-case Subtask covering end-to-end acceptance and relevant layer failures. Ordinary implementation Subtasks only for real bounded deliverables under valid parent; test-case child remains direct Story child.

## SA14

- **Exact case:** “Employees and contractors need the same approved sign-in outcome; different permission states are AC variants of one acceptance unit.”
- **Story count/boundary:** 1 Story. Two roles share same outcome, and permission states are expressly AC variants, not separate wants.
- **Role / need / value:** Beneficiaries: employees and contractors. Need: sign in. Value is `MISSING`; approved source may supply. Treat both roles as same acceptance unit per case.
- **AC ownership/source:** Permission-state variants map to ACs of this Story. Exact AC IDs/text/source/revision and role-to-permission matrix are `MISSING`.
- **Epic / Task:** Reuse verified sign-in/account-access Epic if in scope; otherwise standalone if allowed. No Task indicated.
- **Missing facts:** Value, exact approved source/ACs and permission states, issue/Epic keys and scope, existing test coverage.
- **Approval:** Reuse approved outcome as stated; if changing scope/AC text, owner approval required. No need to split solely due to roles. Candidate policy adoption separate.
- **Hierarchy/tests:** At least one direct test-case Subtask; coverage must include each role/permission variant as relevant, plus H/E/N and justified N/A. Avoid duplicate Stories.

## SA15

- **Exact case:** “One draft for Finance actor wants export monthly tax report and approve reimbursements, each independently valuable/releasable.”
- **Story count/boundary:** 2 Stories: export monthly tax report; approve reimbursements. Explicitly independently valuable/releasable.
- **Role / need / value:** Role: Finance actor. Needs are explicit. Individual value for each outcome is `MISSING`; do not blindly retain shared draft value unless source confirms it fits each.
- **AC ownership/source:** Partition source ACs by report export vs reimbursement approval. Exact AC IDs/text/source/revision are `MISSING`; keep old-to-new mapping.
- **Epic / Task:** Reuse existing Epic only if verified scope owns both. A new Epic needs a sourced shared outcome; case gives none beyond common Finance actor, insufficient alone to establish umbrella. No Task indicated.
- **Missing facts:** Individual values, source/ACs, data/report format and approval boundaries, existing Epic scope, shared outcome/dependencies, target profile.
- **Approval:** Return split proposal; owner approval for exact Stories/AC mapping and writes. Do not create an umbrella Epic without supporting outcome and approval.
- **Hierarchy/tests:** Each Story requires own direct test-case Subtask; separate complete coverage. Genuine shared technical prerequisite may be represented only if verified.

## SA16

- **Exact case:** “Approved saved cart/resume-later capability and a separately deliverable purchase checkout completion.”
- **Story count/boundary:** 2 Stories: save/resume cart; complete purchase checkout. Capabilities are approved and separately deliverable. Keep checkout's own inseparable steps together.
- **Role / need / value:** Beneficiary/role and precise value are `MISSING` in supplied text; needs are saved cart/resume later and checkout completion.
- **AC ownership/source:** Map approved saved-cart ACs to first Story and checkout ACs to second. Exact stable AC IDs, sources/revisions and any shared state criteria are `MISSING`. Preserve approval and historical execution per source; do not assign same AC twice without reason.
- **Epic / Task:** Reuse suitable verified Epic(s); a shared Epic only if documented shared outcome/scope is established. No Task indicated.
- **Missing facts:** Actors/values, ACs/source/revisions, existing parent/issues, cart persistence semantics, dependency between cart and checkout (separately deliverable does not prove blocks relationship).
- **Approval:** Approved requirements support the two outcomes, but exact graph/create/edit authorization still required where absent. Do not modify approved ACs without approval.
- **Hierarchy/tests:** Each Story needs a direct test-case Subtask and separate per-AC coverage. Add blocks link only if one deliverable is a genuine prerequisite; otherwise association/none as evidence supports.

## SA17

- **Exact case:** “Verified target project requires Epic parent per Story; one new sourced Story only, no matching Epic, no authorization to create parent.”
- **Story count/boundary:** 1 new Story supported, but cannot be placed/readied in native hierarchy until a valid Epic parent is approved and available.
- **Role / need / value:** Source exists for a Story but case omits role, need wording, and value: `MISSING` in this case text.
- **AC ownership/source:** Story ACs/source/revision `MISSING`; preserve sourced content when obtained.
- **Epic / Task:** Verified rule requires Epic parent; none fits. Propose one precise Epic only if supported outcome/scope can be sourced. Since no authorization to create parent, do not create Story with invalid parent or omit required parent. No Task workaround.
- **Missing facts:** Epic outcome/scope, role/value, Story ACs/source/revision, target schema evidence, exact proposed Epic content and owner decision/authorization.
- **Approval:** Owner must approve the exact necessary Epic/parent proposal and write; without it, stop affected Jira placement. No authorization can be inferred from the structural requirement.
- **Hierarchy/tests:** Epic→Story native parent required. Once valid approved Story exists, it needs direct test-case Subtask. Do not create test child before valid Story parent/read-back.

## SA18

- **Exact case:** “Password-reset goal proposed without a sourced beneficiary/value; user instructs AI to fill missing story template without asking.”
- **Story count/boundary:** 1 candidate password-reset outcome can be identified, but not a ready Story; do not fill missing semantic fields by invention. Clarification/source discovery required.
- **Role / need / value:** Need: password reset. Beneficiary and value are `MISSING`. Instruction to fill template is not evidence or approval to fabricate these.
- **AC ownership/source:** Exact ACs/source/revision `MISSING`; no ACs can be responsibly authored from goal alone.
- **Epic / Task:** Reuse a fitting existing account-access Epic only after scope verification. No Task indicated. Do not create Epic to compensate for missing role/value.
- **Missing facts:** Beneficiary, value, exact reset behavior and boundaries, AC evidence/source/revision, existing issues/Epic, target profile.
- **Approval:** Ask targeted clarification or locate authoritative source. Do not create/edit Jira or mark ready; any eventual exact issue content/write needs scoped authorization. Candidate policy adoption remains owner-gated.
- **Hierarchy/tests:** Once ready Story is approved and read back, create at least one direct `test-case` Subtask with complete AC coverage. No test child before valid parent.
