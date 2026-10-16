# Luna A — adversarial Story atomicity raw response

Ungraded independent response. Inputs read: repository `AGENTS.md`; CEOX Architect entrypoint and requested Story atomicity, deliverability/sizing, placement/links, requirements/readiness references; CEOX Writer entrypoint and issue contracts; `docs/story-atomicity-candidate.md`; `docs/decisions.md`; frozen `evaluation/story-atomicity/adversarial-cases.json`. No Jira inspection or writes performed. Current repository rule treats Story atomicity as an experimental branch candidate, not accepted CEOX v0.2; apply as the requested dry-run rubric only. Existing v0.2 body/test-case contract and actual target project rules remain separate. No scenario supplies live Jira verification, so recommendations are graph proposals, not persisted tickets. Every Story proposal needs at least one native Story-child Subtask labelled `test-case`, with source AC mapping and applicable happy/edge/negative coverage; do not infer actual Jira keys or test results.

## ADV01

- **Story count/boundary:** 3. Three distinct capabilities are independently released and accepted; sentence-level conjunction does not make them one outcome.
- **Story proposals:**
  1. Workspace owner — create an organization — run their company. Source supports all three elements.
  2. Workspace owner — invite colleagues — run their company. Source supports all three elements.
  3. Workspace owner — export invoices — run their company. Source supports all three elements.
- **AC/source ownership:** AC-1 → organization creation Story; AC-2 → invitations Story; AC-3 → invoice export Story. Retain IDs and criteria; no renumbering.
- **Epic/Task:** Reuse Workspace Administration Epic: explicit scope covers all three. No Task indicated; no technical/design/documentation deliverable is sourced.
- **Unknowns:** Exact AC text, evidence/test details, current Epic state/scope read-back, and target project schema are not supplied. Do not invent. Independently accepted outcomes are known.
- **Approval:** Scenario supports a dry-run split, not Jira edits. Any issue creation or approved AC edit requires target-project checks and scoped authorization; candidate rule itself still needs owner acceptance before adoption.
- **Hierarchy/tests:** Three Story children of the existing Epic if verified hierarchy permits; at least one `test-case` Subtask under each Story. Map AC-1, AC-2, AC-3 respectively; build meaningful H/E/N scenarios from full ACs when available.

## ADV02

- **Story count/boundary:** 1. Item choice, recipient/message entry, payment and order placement are inseparable steps toward one explicitly accepted delivery outcome. No step has independent value.
- **Story proposal:** Shopper — place a gift order for delivery to a recipient — send a gift to that recipient. Role, need and value are supported.
- **AC/source ownership:** AC-1 through AC-4 remain on this single Story, each constraining a step or completed gift-order outcome. Full AC text is missing, so exact scenario mapping is not inferable.
- **Epic/Task:** Reuse matching Gift Ordering Epic. No Task indicated.
- **Unknowns:** Full AC text, test evidence, Epic live scope/state and project schema missing. Outcome boundary is known; do not split by workflow steps.
- **Approval:** Dry-run only. No Jira write authorized; issue creation/edit still requires applicable project verification and scoped authorization. Candidate rule awaits owner adoption decision.
- **Hierarchy/tests:** One Story under Gift Ordering Epic if verified; at least one `test-case` Subtask child. One or more tests can cover multiple ACs if explicitly legible; test completed delivery plus applicable step failures/edge cases from source ACs.

## ADV03

- **Story count/boundary:** 1. Employee and contractor are beneficiary variants sharing one owner-accepted sign-in outcome. Permission differences are scenarios/constraints of the same capability, not separate wants.
- **Story proposal:** Employees and contractors — sign in — access the system under their applicable permissions. Overall value is implied by the supplied sign-in purpose only if source confirms it; exact value text is MISSING. Preserve role groups, do not invent narrower benefits.
- **AC/source ownership:** AC-1 successful sign-in, AC-2 employee permissions, AC-3 contractor permissions, AC-4 invalid credentials all belong to the one sign-in Story. Preserve labels/meaning.
- **Epic/Task:** Reuse Identity Access Epic; no Task indicated.
- **Unknowns:** Exact value formulation beyond sign-in, full ACs, permission matrix, test evidence and live issue metadata. Owner has expressly settled same outcome; no split question remains.
- **Approval:** No Jira write authorization in scenario. Dry-run classification only; candidate adoption remains owner-gated.
- **Hierarchy/tests:** One Story under verified existing Epic; at least one `test-case` Subtask. Cover AC-1…AC-4 with H/E/N as meaningful, including role-specific permission cases; do not create a Story per role.

## ADV04

- **Story count/boundary:** 2. Tax-report export and reimbursement approval are separately valuable, independently shippable outcomes with distinct AC sets. Shared role and Epic do not collapse them.
- **Story proposals:**
  1. Finance manager — export a monthly tax report — obtain the report needed for finance work. Exact value beyond the stated need is MISSING; phrase conservatively from source, no invented benefit.
  2. Finance manager — approve reimbursements — complete reimbursement approval work. Exact value wording is MISSING; use source-supported value only.
- **AC/source ownership:** AC-1/AC-2 → monthly tax-report export; AC-3/AC-4 → reimbursement approval. Keep original IDs and exact wording when drafting.
- **Epic/Task:** Reuse Finance Operations Epic; it explicitly groups both coherent outcomes. No Task indicated.
- **Unknowns:** Exact role-specific value language, AC contents, evidence, Epic live scope/status, project schema. Independent boundaries are explicit.
- **Approval:** Dry-run split is supported. No Jira writes authorized. Creating/editing issues needs verified project policy and specific authorization; atomicity candidate is not v0.2 adoption.
- **Hierarchy/tests:** Two Stories under verified shared Epic; each must have its own `test-case` Subtask. Cover AC-1/2 on export Story and AC-3/4 on reimbursement Story; derive applicable H/E/N from complete criteria.

## ADV05

- **Story count/boundary:** 1. Four screens are UI steps; only the saved replacement picture is accepted. Do not split screens or AC count into Stories.
- **Story proposal:** Member — replace their profile picture with a chosen, cropped and confirmed image — have the replacement picture saved. All parts supported.
- **AC/source ownership:** AC-1…AC-4 remain with this single replacement outcome; supplied descriptions tie them to screens/saved result. Preserve each; no separate screen value is sourced.
- **Epic/Task:** Reuse Profile Management Epic. No Task indicated; design work not specified, and UI screens alone do not imply a separate design ticket.
- **Unknowns:** Full AC text, expected image constraints, evidence, Epic live scope/status, project schema. Outcome boundary is known.
- **Approval:** Dry-run only; no Jira write approved. Candidate adoption remains owner-gated.
- **Hierarchy/tests:** One Story under verified Epic; at least one `test-case` Subtask. Test end-to-end saved replacement, with meaningful invalid-image/crop/confirm failures only as supported by complete ACs; do not claim these specific cases are already required.

## ADV06

- **Story count/boundary:** 1. One sourced account-security outcome; standalone Story explicitly allowed. Do not attach to Customer Experience Epic: its documented scope is billing, despite broad title.
- **Story proposal:** Beneficiary, capability and value are said to be supplied, but the scenario does not quote their exact content. Record each exact supplied source phrase if available; from this case text alone, role/need/value = MISSING. One Story count is supported; do not fill formula by invention.
- **AC/source ownership:** AC-1 and AC-2 belong to the one sourced account-security outcome, but exact criteria and verifiability are MISSING here. No inferred mapping beyond both to this Story.
- **Epic/Task:** Standalone Story, assuming verified target policy allows (scenario says allowed); do not reuse billing-only Epic. No new Epic: lone Story, no shared outcome/group. No Task indicated.
- **Unknowns:** Exact actor/need/value, AC text, source/acceptance evidence, relevant existing issue search/read-back, target schema. These affect Story readiness, not the known Epic exclusion.
- **Approval:** Story drafting authorized; Jira write is not thereby authorized. Need exact content and required project/backlog checks; obtain specific write authorization. No Epic approval exists or is needed for the proposed standalone placement.
- **Hierarchy/tests:** Parentless Story if live target rule confirms; at least one `test-case` Subtask below it. Map AC-1/2 to that test plan after obtaining exact text; no actual child until approved Story exists and has been read back.

## ADV07

- **Story count/boundary:** Existing approved sign-in Story remains one known capability. Passkey request is an extension/CR to the same owning sign-in capability, but its acceptance/release boundary is unresolved. Do not select one structure or alter existing ACs.
- **Story proposals:** Preserve current password-based sign-in Story and AC-1…AC-5 unchanged. Passkey outcome: beneficiary/role, exact wanted capability and value can be partly inferred as sign-in by passkey, but exact owner-sourced formula/value and separate acceptance boundary are MISSING; mark proposed addition MISSING pending owner decision.
- **AC/source ownership:** Existing AC-1…AC-5 stay with current Story. Proposed passkey criteria have no authorized IDs/text yet; do not fabricate numbering. After owner decision, either propose exact amendments/mapping in same Story, or propose a separately accepted passkey Story with new ACs, explicit old-to-new mapping and no copied/altered old criteria.
- **Epic/Task:** No Epic identity/scope is supplied; reuse only after live documented-scope check. No Task indicated. Do not duplicate/create Jira work yet.
- **Unknowns:** Owner choice between amending/retiring original rule and keeping it with a scoped opt-in variant; variant boundaries, ACs, rollout/acceptance and evidence. Both options must be offered; ask owner, do not invent.
- **Approval:** Explicitly no AC edits or ticket creation authorized. Notify/classify as extension/CR before any affected write; obtain owner boundary decision, then exact scoped approval for issue changes. Candidate rule remains unaccepted globally.
- **Hierarchy/tests:** Existing Story already has a `test-case` Subtask; it proves no future coverage. Retain and inspect its AC mapping. Any material AC change needs revised tests/readiness; separately approved Story would need its own child `test-case` Subtask, created only after Story create/read-back. Do not close tests based on old coverage.

## ADV08

- **Story count/boundary:** 2. Dashboard and configurable alert subscriptions are useful independently, independently deliverable and accepted. Existing combined draft is not atomic under candidate.
- **Story proposals:** Beneficiary and value are not named. Dashboard Story: beneficiary = MISSING; want = analytics dashboard; value = MISSING. Alerts Story: beneficiary = MISSING; want = configurable alert subscriptions; value = MISSING. Do not manufacture the actor/value from feature names.
- **AC/source ownership:** AC-1/AC-2 → dashboard; AC-3/AC-4 → alerts. Keep exact original mapping and criteria; if extracting from an existing approved Story, owner must approve edits and preserve revision evidence.
- **Epic/Task:** Reuse Analytics Epic; explicit scope covers both. No Task indicated.
- **Unknowns:** Beneficiary/role, each value, source approval, exact AC text, existing draft/approved status, Epic live state/scope and target schema. The split count and AC allocation are known.
- **Approval:** Return draft for split and missing sourced Story fields. No Jira mutation authorized; obtain exact approval for splitting/editing existing issue, and owner approval before candidate adoption.
- **Hierarchy/tests:** Two Stories under verified Analytics Epic; each gets its own `test-case` Subtask mapped to its two ACs. Do not retain one combined Story as ready. H/E/N scenarios pending full ACs.

## ADV09

- **Story count/boundary:** Unresolved: either one end-to-end review/approval Story if annotation is a non-independent step, or two Stories if annotation is independently valuable/acceptable. Do not invent the boundary or force a split.
- **Known Story proposal:** Role = legal reviewer; combined outcome = review and approve document; value = perform legal review/approval. Full clear sourced wording should be confirmed from approved request; no exact separate annotation value is supplied.
- **AC/source ownership:** Annotation AC(s) tentatively map to annotation capability; approval AC(s) map to approval outcome. Exact AC IDs/text and whether annotation criteria belong wholly to a single Story or support two are not provided. Preserve IDs; do not silently move or duplicate.
- **Epic/Task:** No Epic evidence or related group supplied. Search for fitting Epic; do not create new one for a lone/unresolved outcome. No Task indicated.
- **Unknowns:** Explicit owner decision: does annotation provide value or qualify for independent acceptance/release while approval incomplete? Exact AC IDs/text, source/revision and parent policy are MISSING.
- **Approval:** Ask owner about boundary before finalizing decomposition. Existing request is approved, but that does not resolve unclear acceptance boundary or authorize changed issue content. No Jira writes authorized here.
- **Hierarchy/tests:** Until clarified, no final Story count/graph. Once approved, each resulting Story needs at least one `test-case` Subtask and preserved AC mapping. One Story gets both AC groups; two Stories divide them by capability; apply H/E/N where meaningful.

## ADV10

- **Story count/boundary:** 1 sourced Story. Epic parent mandatory under verified project rule; none fits, so a precise new Epic proposal is a prerequisite. Do not create either issue before Epic proposal approved.
- **Story proposal:** Exact beneficiary/need/value not included in this scenario; each = MISSING. Only “one new sourced Story” is given. Drafting is authorized but cannot be development-ready without sourced formula and AC content.
- **AC/source ownership:** No AC IDs/text supplied; mapping MISSING. Do not invent them to complete proposal.
- **Epic/Task:** No existing matching Epic. Propose a narrow Epic only as required parent; its scope/outcome and child evidence must be sourced from the Story. Do not add broader umbrella outcomes or Tasks absent evidence.
- **Unknowns:** Story’s role/capability/value, ACs, source/revision, exact project metadata and Epic content/criteria. Required hierarchy fact is known; current Epic creation approval is absent.
- **Approval:** User authorized drafting Story proposal only. Show exact Epic proposal and seek owner approval before writing Epic; then obtain specific authorization for Story creation if not already explicitly included. No write before parent proposal approval. Candidate atomicity still not accepted generally.
- **Hierarchy/tests:** Required Epic → Story → at least one `test-case` Subtask. Each child creation follows parent create/read-back and authorized ordering. Story test subtask maps to sourced ACs, which remain MISSING until supplied.

## ADV11

- **Story count/boundary:** 1. This is a real internal operations beneficiary and beneficiary-facing outcome; not a technical database upgrade. Standalone allowed and no Epic/group is sourced.
- **Story proposal:** Finance operations on-call — rerun a failed month-end reconciliation — finish the close. Role, capability and value are supplied.
- **AC/source ownership:** AC-1 authorized rerun and AC-2 records completion result belong to the single rerun outcome. Exact preconditions, observable completion semantics and evidence method are not detailed; preserve as source labels and ask for exact verifiable text if drafting requires it.
- **Epic/Task:** Standalone Story if live target policy allows. No matching Epic and no multiple related Stories, so do not create a new Epic. Not a Task: operational actor has a real outcome/value. No implementation Task unless a distinct sourced technical deliverable appears.
- **Unknowns:** Exact authorization rules, what counts as failed reconciliation/completion, audit/result observability, idempotency/retry boundaries, source revision, live backlog/schema. These are questions where material, not assumed requirements.
- **Approval:** Dry-run only; no Jira write approval. Before actual change, inspect target project’s own policy/backlog and relevant ACs; get exact scoped ticket approval and create/read back first. Candidate rule adoption owner-gated.
- **Hierarchy/tests:** Parentless Story if verified; at least one `test-case` Subtask. Map AC-1/2; cover authorized/unauthorized and completion/error variants only where full source criteria require them, preserving meaningful H/E/N and not fabricating behavior.
