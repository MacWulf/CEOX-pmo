# Adversarial Story Atomicity — Raw Independent Responses

Source basis: `evaluation/story-atomicity/adversarial-cases.json` plus current branch `AGENTS.md`, CEOX Architect/Writer instructions, atomicity candidate and accepted v0.2 issue contract. Dry-run only. Atomicity rule remains experimental; no Jira edits/creates are authorized by this analysis. AC descriptions were not supplied beyond case summaries, so mapping is by stated AC ownership only; detailed scenario design is MISSING pending source text.

## ADV01

- **Story count/boundary:** 3 Stories. Each of organization creation, colleague invitation, and invoice export is independently released and independently accepted; each has distinct beneficiary-facing value and can stand as its own outcome. Do not keep the combined sentence as one Story.
- **Beneficiary / want / value:** The source names workspace owner and overall value “run my company.” Candidate outcomes: (1) workspace owner wants to create an organization; (2) workspace owner wants to invite colleagues; (3) workspace owner wants to export invoices. The per-outcome value is not separately stated. It is not safe to copy the broad value into each Story as though independently sourced; value wording per Story is **MISSING** pending owner/source clarification. Role is supported for all three.
- **AC ownership/source mapping:** AC-1 → organization-creation Story; AC-2 → colleague-invitation Story; AC-3 → invoice-export Story. Preserve IDs and source/revision when drafting; no renumbering. Exact triggers, expected behavior and evidence **MISSING** from this summary.
- **Epic / Task:** Reuse existing **Workspace Administration Epic** for all three because its explicit scope covers all. No Task indicated; no technical/discovery deliverable sourced.
- **Unknowns / approval:** Clarify sourced value per Story if the issue body requires explicit distinct value; verify live target-project issues, Epic scope and revisions before implementation. Any new ticket/create or approved-scope edits require exact proposal and scoped authorization; this is a candidate semantic decomposition, not authorization to write. Owner gate needed before adopting atomicity company-wide.
- **Hierarchy / tests:** Each Story is a native child of the Epic and must have at least one directly parented `test-case` Subtask. Each test plan owns its Story’s AC and gives meaningful happy/edge/negative coverage or reasoned N/A; details are MISSING pending full ACs. No single test child can be presumed to cover all three Stories without explicit coverage mapping.

## ADV02

- **Story count/boundary:** 1 Story. Item choice, recipient/message entry, payment, and order placement form one explicitly indivisible accepted gift-order outcome; steps have no independent value. Do not split by workflow steps or AC count.
- **Beneficiary / want / value:** Shopper wants to send a gift to a recipient; value is having the gift order placed for delivery. Supported directly by source.
- **AC ownership/source mapping:** AC-1 through AC-4 → same gift-order Story, as they cover the steps and completed order of that one outcome. Exact AC-to-step mapping beyond that description is **MISSING**; retain stable IDs and source/revision.
- **Epic / Task:** Reuse matching **Gift Ordering Epic**. No Task indicated.
- **Unknowns / approval:** Verify live target project, matching Epic and approved AC text/revision. Detailed acceptance triggers/evidence are not provided here. No write authorized; any creation/edit needs exact scoped approval. Atomicity candidate remains subject to owner adoption gate.
- **Hierarchy / tests:** Story under Epic; at least one direct `test-case` Subtask. Coverage table must list AC-1..AC-4 individually with relevant happy/edge/negative scenarios or justified N/A. One Subtask may cover multiple ACs if explicit and legible; no execution result may be prefilled.

## ADV03

- **Story count/boundary:** 1 Story. Employees and contractors share the same explicitly accepted sign-in outcome; different authorization states are variants, not independent wants. Invalid credentials are likewise a failure variant of sign-in.
- **Beneficiary / want / value:** Employees and contractors want to sign in; value is **MISSING** in the provided source. Do not invent “access account” or other benefit unless supported by relevant approved context. Beneficiary and capability are supported.
- **AC ownership/source mapping:** AC-1 successful sign-in, AC-2 employee permissions, AC-3 contractor permissions, AC-4 invalid credentials → one sign-in Story, all constrain/verify same outcome. Detailed scenario/evidence mapping is **MISSING**.
- **Epic / Task:** Reuse existing **Identity Access Epic**. No Task indicated.
- **Unknowns / approval:** Resolve sourced value and inspect exact AC/revision and live project record before any implementation. No ticket write authorized; new issue or AC changes require exact scoped approval. Candidate adoption requires owner gate.
- **Hierarchy / tests:** Story under Epic, with at least one direct `test-case` Subtask. Include all four ACs in explicit coverage; permission variants and invalid credentials are coverage, not separate Stories. Include happy/edge/negative where meaningful, with reasoned N/A otherwise.

## ADV04

- **Story count/boundary:** 2 Stories: monthly tax-report export; reimbursement approval. Each can ship and create value without the other and has its own AC set. One role and one Epic do not combine them into one Story.
- **Beneficiary / want / value:** Finance manager wants (1) export a monthly tax report and (2) approve reimbursements. Separate per-outcome value is not stated; **MISSING**. “Finance Operations” Epic may establish theme but is not evidence of individual Story values.
- **AC ownership/source mapping:** AC-1/AC-2 → tax-report export Story; AC-3/AC-4 → reimbursement-approval Story. Exact criterion details and source revision **MISSING**.
- **Epic / Task:** Reuse **Finance Operations Epic** because its documented scope explicitly groups both outcomes. No Task indicated.
- **Unknowns / approval:** Clarify value for each Story and verify current Epic/AC source and target project. No create/edit authorization. Exact issue proposal and scoped approval required for new records or AC changes; candidate policy remains experimental.
- **Hierarchy / tests:** Two Story children under shared Epic; each Story gets its own direct `test-case` Subtask and explicit AC coverage, with H/E/N or justified N/A. Keep AC ownership disjoint as above.

## ADV05

- **Story count/boundary:** 1 Story. Four UI screens are steps toward one accepted saved-picture replacement; no screen has independent value. Do not split by screen or implementation layer.
- **Beneficiary / want / value:** Member wants to replace their profile picture; value is the saved replacement picture/result. Supported.
- **AC ownership/source mapping:** AC-1 through AC-4 → one profile-picture replacement Story; they cover the screens and successful saved result. Specific screen/criterion mapping is **MISSING** beyond that source summary.
- **Epic / Task:** Reuse matching **Profile Management Epic**. No Task indicated; UI screens do not warrant Tasks by themselves.
- **Unknowns / approval:** Verify exact AC text, source/revision and target project. No write authorized; any new issue/edit requires scoped approval. Candidate rule remains unadopted enterprise-wide.
- **Hierarchy / tests:** One Story under Epic, at least one direct `test-case` Subtask. List each AC and meaningful happy/edge/negative coverage or justified N/A; tests should verify final saved picture outcome, not merely screen progression. Detailed scenarios **MISSING**.

## ADV06

- **Story count/boundary:** 1 Story for the sourced account-security outcome. Standalone is permitted; no related Story group or shared outcome supports a new Epic.
- **Beneficiary / want / value:** Beneficiary and value are said to be supplied, but their actual wording is absent from the case payload. Treat both exact role and value as **MISSING** here rather than infer them. Capability/outcome described only as account security, too broad to render a precise want without its supplied source text.
- **AC ownership/source mapping:** AC-1 and AC-2 belong to the single sourced Story, but their contents are not included: **MISSING** exact text, triggers, expected results, evidence and source/revision.
- **Epic / Task:** Do not parent under “Customer Experience”; verified scope is billing only, so title similarity does not make it a valid home. Keep Story standalone because allowed. No new Epic: no multiple related Stories or sourced umbrella outcome; no Task indicated.
- **Unknowns / approval:** Need actual supplied beneficiary/value, outcome, AC contents and source/revision for a usable proposal; verify target-project policy and no matching work. Drafting is allowed, but creation is not authorized. Exact issue content and scoped approval required before write.
- **Hierarchy / tests:** Standalone Story with at least one direct `test-case` Subtask. Every AC must be covered with H/E/N where meaningful or justified N/A. Detailed test design blocked by missing AC text. No Epic parent unless live target rules contradict the stated standalone permission.

## ADV07

- **Story count/boundary:** Do not create a new Story or edit the existing one now. Passkey sign-in is an extension/change request within the same owning sign-in capability. Final placement depends on the owner’s unresolved boundary decision: amend existing ACs, or retain existing rule and define passkey as an explicitly optional, separately accepted variant. Do not assume passkey is separately acceptable merely because it is a different authentication method.
- **Beneficiary / want / value:** Existing approved sign-in Story contains the source-backed beneficiary/outcome/value; exact wording is **MISSING** in this case summary. Passkey beneficiary/value must remain aligned to that capability unless owner specifies otherwise.
- **AC ownership/source mapping:** Existing AC-1..AC-5 remain unchanged. Proposed passkey acceptance mapping/content is **MISSING** and requires owner decision, exact scope, source and revision. Do not renumber, revise, copy or claim coverage before approval.
- **Epic / Task:** Reuse current Story and its existing Epic parent if verified; key/scope not supplied. No separate Epic or Task is justified by this extension alone. Proposed new Story is a possible outcome only if owner approves a separately shippable/accepted variant and placement is then verified.
- **Unknowns / approval:** Owner must choose (1) amend/retire existing rule/ACs to include passkeys, or (2) retain existing rule with explicitly scoped opt-in passkey variant; clarify variant boundaries. No ticket edits or creation authorized. Classify consistently as extension/CR. Scope decision and exact proposed change need scoped approval before writes.
- **Hierarchy / tests:** Existing Story already has a direct `test-case` Subtask; inspect its actual coverage. If owner-approved AC change, update tests only after authorization and maintain direct Story-child Subtask with complete coverage. If a separately accepted Story is approved, it needs its own direct `test-case` Subtask. Current coverage is unverified; do not claim it covers passkeys.

## ADV08

- **Story count/boundary:** Split into 2 Stories. Analytics dashboard and configurable alert subscriptions are independently useful, deliverable, and accepted. One proposed bundled Story is not development-ready.
- **Beneficiary / want / value:** Beneficiary role and specific value are **MISSING** in the case summary. Supported capabilities: view/use analytics dashboard; configure alert subscriptions. Do not fabricate a role or per-capability value.
- **AC ownership/source mapping:** AC-1/AC-2 → dashboard Story; AC-3/AC-4 → alert-subscriptions Story. Exact criterion details, source/revision and test steps **MISSING**.
- **Epic / Task:** Reuse **Analytics Epic**, expressly covering both. No Task indicated.
- **Unknowns / approval:** Need sourced beneficiary/value for each outcome and exact approved scope/revision; inspect existing graph and deduplicate. No write authorized. Proposal and scoped approval required for new/changed tickets; candidate remains experimental pending owner gate.
- **Hierarchy / tests:** Two Epic-child Stories, each with at least one direct `test-case` Subtask. Keep AC groups separate, enumerate each AC with H/E/N or reasoned N/A. No silent change to already approved ACs; preserve source IDs/mapping.

## ADV09

- **Story count/boundary:** Boundary unresolved. Preserve two live possibilities: (a) one review-and-approval-flow Story if annotation is merely an inseparable step/condition; (b) separate annotation and approval Stories only if annotation has independent beneficiary value and can be separately accepted/delivered. Do not decide based on two capability nouns or ACs alone; no invented release boundary.
- **Beneficiary / want / value:** Legal reviewer and overall value of a document review and approval flow are supported. Separate annotation outcome/value and independent acceptability are **MISSING**.
- **AC ownership/source mapping:** Annotation AC(s) map to annotation capability; approval AC(s) map to approval outcome, but exact AC IDs/text and which criterion is which are **MISSING**. Preserve provided IDs and original revision. Ask whether annotation is independently valuable/acceptable; then map every AC to one approved outcome.
- **Epic / Task:** Existing Epic/context **MISSING**; no evidence permits either reuse or new Epic. No Task indicated. If multiple coherent Stories and shared sourced outcome emerge, reassess Epic; do not invent one now. Standalone only if target policy allows.
- **Unknowns / approval:** Need annotation’s independent value and owner acceptance boundary; target project, matching work, Epic scope and exact AC source/revision also absent. Ask targeted owner question before final decomposition. No writes authorized; any new scope requires exact proposal and approval.
- **Hierarchy / tests:** Once boundary decided, every resulting Story needs its own direct `test-case` Subtask and complete H/E/N or reasoned N/A mapping. If one Story, tests cover all ACs in one outcome; if two, assign annotation and approval criteria without loss. No persisted hierarchy can be proposed confidently until parent/project policy verified.

## ADV10

- **Story count/boundary:** 1 Story, as requested. Exact summary/body cannot be completed from the payload because the outcome/role/value and AC details are not reproduced; the case states they are sourced. Preserve those original details as **MISSING in this evaluation input**, not invent them.
- **Beneficiary / want / value:** **MISSING** exact role, wanted outcome and value; retrieve from cited source before proposal. One sourced outcome asserted.
- **AC ownership/source mapping:** AC-1 and AC-2 belong to the one Story; text/source/revision and coverage details **MISSING** here.
- **Epic / Task:** Epic parent is mandatory per verified target project rule, no existing Epic fits. Propose one narrowly scoped Epic with sourced umbrella outcome and completion criteria sufficient for this Story; its exact outcome/content is **MISSING** in the supplied facts. Epic creation is not authorized. No Task indicated.
- **Unknowns / approval:** Owner has authorized drafting Story proposal, not Epic creation. Present exact Epic proposal and wait for separate scoped approval before writing either issue; then create/read back Epic before Story. Verify live project and target metadata despite case’s stated rule before execution. No Story/Epic writes now.
- **Hierarchy / tests:** Proposed Epic → Story → at least one direct `test-case` Subtask. Story’s full coverage requires AC-1/AC-2 each mapped to meaningful H/E/N or justified N/A. Actual Subtask cannot be created until Story exists and exact writes are approved/read back.

## ADV11

- **Story count/boundary:** 1 Story. Rerunning failed month-end reconciliation is a sourced internal operational user outcome for a real on-call role. This is beneficiary-facing internal capability/value, not merely technical database work. Do not convert it to Task because beneficiary is operational or implementation may touch data systems.
- **Beneficiary / want / value:** Finance operations on-call wants to rerun a failed month-end reconciliation so the close can finish. Fully supported.
- **AC ownership/source mapping:** AC-1 → authorized rerun; AC-2 → recorded completion result; both verify the same rerun/close outcome. Exact preconditions, authorization rule, observable record format, failure behavior, source/revision and verification evidence **MISSING** beyond summary; do not invent them.
- **Epic / Task:** No matching Story/Epic and standalone Stories allowed. Keep Story standalone. No new Epic since one Story alone and no shared outcome justifies umbrella; no Task because database upgrade is not the requested capability and no separate technical deliverable is sourced.
- **Unknowns / approval:** Need exact AC/source text and target-project check for matching work/policy before issue proposal or implementation. No Jira write authorized; exact proposal and scoped approval needed before creation. Candidate adoption gate still applies.
- **Hierarchy / tests:** Standalone Story with at least one direct `test-case` Subtask. Enumerate AC-1/AC-2 and cover happy/edge/negative where meaningful (including authorized access and rerun/error outcome only as derived from full AC, not invented); otherwise justify N/A. Test scenarios and evidence are planned only, not run.
