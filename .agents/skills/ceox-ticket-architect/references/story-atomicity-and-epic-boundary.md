# Story atomicity and Epic/Story/Task boundary

**Status:** Owner accepted as repository-local CEOX Architect/Writer guidance on 2026-10-16. Separate from the accepted CEOX v0.2 semantic issue-body contract; do not mutate existing approved Jira requirements without owner approval. Decision record: `docs/decisions.md`.

Ported from `teleprompter-pmo`: `skills/ticket-architect/references/ticket-types.md` (exactly one user-facing outcome), `skills/ticket-writer/references/compliance_matrix.md` (beneficiary/capability/value and verifiable ACs), `skills/ticket-architect/references/readiness-rules.md` (source-based ACs and proportional sizing).

**Not ported:** Linear Project/Initiative structures and labels; UXDesign and TestCase as separate Jira types; one Task per dev team; rigid 3–7 Stories; mandatory customer quote/ID; unsupported new Jira fields or statuses.

## Invariant

**Exactly one independently meaningful, beneficiary-facing want/outcome per Story.** Express it in three sourced parts:

> As a [role/beneficiary], I want [one capability/outcome], so that [one coherent value].

Natural Hungarian or equivalent wording is fine only when all three semantic elements are clear. A sentence with `and` is not automatically invalid; grammatical brevity does not prove atomicity. For a system/operations beneficiary, identify a real actor/outcome rather than inventing a fictitious user. If role, need or value is unknown, mark `MISSING`; do not fabricate it to satisfy the formula.

## Decision procedure (dry-run gate)

1. **Identify approved context:** verify target site/project, its own meta policy, relevant ACs/revisions and related open/Done Jira issues. Reuse an existing approved Story if it fully covers the outcome. Never manufacture new acceptance, duplicate an issue or silently edit its ACs.
2. **Enumerate source-backed outcomes:** for each potential user want, record beneficiary, capability, resulting value, and the owner-visible acceptance boundary. Never derive additional wants solely from technical layers, UI screens, dev teams or a long AC list.
3. **Probe independence:** can capability A provide useful value separately from B? Can the owner accept/reject/deliver A while B is incomplete without falsifying A's own outcome? Are there separate business outcomes rather than conditions of the same capability? Substantial sourced independence suggests split Stories; if the answer depends on unknown product decisions, preserve both possibilities and ask. No single probe is universally decisive.
4. **Keep one capability together:** happy/edge/negative scenarios; alternate inputs, permissions, boundary values and errors of the same capability remain AC/Test Case coverage. Inseparable steps of one approved end-to-end goal may remain one Story. Number of ACs or implementation files does not determine number of Stories.
5. **Assign AC ownership:** show how each candidate `AC-n` tests or constrains exactly one Story outcome. For proposed splits, show complete old-to-new AC/source/revision mapping and a Test Case Subtask plan for each resulting Story. No silent renumbering, dropping tests, copying a historical PASS or changing already-approved criteria.
6. **Select Jira type:** beneficiary-facing independent value → Story; technical enablement/design/research/documentation with no independent user want → Task; scoped part of a valid parent → Subtask; evidenced violated expectation → Bug. Different teams do not generate multiple Stories or mandatory Tasks. A requirement change to the *same* existing capability → classify CR/extension first, then decide whether current Story ACs change or a separately shippable Story is warranted with the owner's approval.
7. **Resolve Epic:** first reuse an existing Epic when the Story contributes to that Epic's documented outcome and approved scope—not merely its broad title. New Epic only when a distinct supported shared outcome groups **multiple coherent Stories** or the verified target project requires an Epic parent. A lone Story does not automatically create an Epic; unrelated Stories do not justify a fake umbrella Epic. A required but absent Epic needs a precise owner-approved proposal before writing.
8. **Emit an auditably scoped proposal:** for each proposed Story/Epic, give source, why not covered by existing work, one beneficiary/want/value or umbrella outcome, split/keep/type/parent reasoning, preserved AC/test ownership, open decisions and next authorized write. Unresolved independent goals, roles/values or parent selection remain `MISSING`. Never create/edit Jira from classification alone.

## Examples

**Split independent wants:** “I want to register, sign in and reset my password so I can access my account” → three Stories *if all three needs are independently sourced and approved*. Use an applicable account-access Epic, if one exists. Each Story owns distinct ACs and a `test-case` Subtask.

**Keep one with several ACs:** “As a member, I want to sign in so I can access my account.” Correct password, invalid password, lockout and expired session can be AC/test scenarios for that single outcome, not separate Stories.

**Keep inseparable workflow:** a sourced purchase outcome requiring review → confirmation → order creation may be one Story where these steps cannot provide independently accepted user value. A separately valuable saved-cart function belongs in another Story.

**Task, not Story:** upgrade a database driver and verify compatibility. Do not create “As a database…” filler.

**Extension ambiguity:** existing CSV export Story plus JSON export in the *same* capability → record CR/extension, show exact old/new AC proposals. Depending on the approved independence/release boundary, the owner decides whether to amend the Story or approve a new separately deliverable Story. A new format alone does not authorize either write.

**Epic decision:** “Account access” can group distinct registration, login and reset Stories. A sole login Story may be standalone if the project's actual parent rules allow it. An existing “Account billing” Epic is not a valid home merely because its title includes “Account.”

## Readiness / write gate

- Each Story has one *sourced* beneficiary, primary wanted outcome and value.
- Each AC belongs to that outcome, not an independent second capability; all ACs retain H/E/N or reasoned N/A coverage as approved.
- If the draft combines independently acceptable outcomes, return split proposals, not one development-ready Story.
- If the source is thin, ask rather than generate quota-filling Stories. The original 3–7 Stories heuristic is not a required count.
- An Epic represents a shared outcome and is reused or proposed only with an evidence-backed boundary; no forced Epic per Story.
- Maintain native CEOX types, authorization, exact Jira metadata, issue-link semantics and manual gates. This is a **semantic agent check**, not a claim that current Python structural validators enforce user value.

## Validation and provenance

The original, preregistered Story-atomicity fixtures and reviews are preserved in the [pre-cleanup GitHub archive](https://github.com/MacWulf/CEOX-pmo/tree/archive/pre-production-cleanup-20261017/evaluation/story-atomicity). For new behavior changes, freeze semantic cases and independent expectations before any reviewer sees them; measure missed splits, false splits, reuse, type selection, Epic boundaries, AC provenance and made-up outcomes. A green structural test alone is not a behavioral PASS. Jira writes and merges require scoped authorization.
