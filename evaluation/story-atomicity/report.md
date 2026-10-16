# Story atomicity candidate — independent evaluation

**Date:** 2026-10-16
**Jira work item:** [PMOS-59](https://ceox-team.atlassian.net/browse/PMOS-59), Task under PMOS-2; initially In Progress, moved to In Testing after evaluation. Owner later accepted merge and closure.
**Owning requirement context:** PMOS-38 AC-1 (proportionate slicing) and AC-3 (post-fix retest); current AC revision identifier is **MISSING** in Jira. PMOS-18 is a generic AI PMO test-suite Subtask, not a Story-atomicity oracle.
**Candidate status:** owner accepted this candidate for repository-local CEOX Architect/Writer guidance on 2026-10-16 and authorized merge. The separately accepted v0.2 semantic issue-body contract, reviewed at `1327b166a5ace3aed7eacd812922ba035e7b226b`, and PMOS-38 AC text remain unchanged. This decision supersedes the candidate task's earlier no-merge boundary only for this reviewed integration.

## Recommendation

**Accepted for repository-local skill integration.** The two independent Luna responses matched the frozen 18-case expectations in all cases. A second blind pair also met all clearly gradable boundaries in the 11 additional adversarial cases. No Story-atomicity behavior defect was demonstrated, so no Architect/Writer rule repair or behavioral retest is justified by this evidence.

Acceptance applies to repository-local skill guidance. The result covers a small synthetic set, not real-user behavior or general model reliability. Two adversarial oracle details need clearer future fixtures: ADV01 does not state whether its shared value applies separately to all three outcomes, and ADV10 asks for a precise Epic proposal without supplying the Story outcome. The ADV10 parent/approval behavior was reviewable; exact Epic content was not.

## Frozen inputs and execution

The only product-source baseline evaluated was branch `codex/story-atomicity-teleprompter-port-20261016` at `44e52be317b709455ab185581507a7f88f6e3773`, compared with `main` at `a5bc183b247e171d200999ea93b621f025600ba8`. The original 18-case input SHA-256 is `CEFD7F71A115044DA09E99649C392C0FCE5D3EC73841A003EE82F7832B8CC630`; its original expectations SHA-256 is `F40CE7028BA2B6265EB7E91448D9CC91F1ACA2C945607DB549AE62BDA756C9C7`. Both original files remained unchanged.

Two fresh independent `gpt-6-luna` agents (medium reasoning, `fork_turns=none`) received the same 18 cases and the same active CEOX sources. They saved ungraded raw answers before the separate fresh Luna reviewer received the oracle. The adversarial set is separate: 11 additional scenarios and a separate frozen key; another two fresh Luna agents and a separate reviewer used the same capture-before-score order. Raw outputs, reviews, and SHA-256 manifests are retained in [`runs/initial/`](runs/initial/) and [`runs/adversarial-initial/`](runs/adversarial-initial/).

The agents read `AGENTS.md`; Architect `SKILL.md`, atomicity/Epic, deliverability, placement, and readiness references; Writer `SKILL.md` and `issue-contracts.md`; `docs/story-atomicity-candidate.md`; and `docs/decisions.md`. No evaluator read or changed the original expectation file before both original raw answers were saved. No evaluator used Jira during the initial model runs. A later, separately authorized JTS-only live structure/workflow probe created synthetic issues JTS-80 through JTS-87; details are in [`runs/jts-live-20261016.md`](runs/jts-live-20261016.md).

## Original 18 cases

The independent reviewer scored both raw responses against the unchanged oracle. Each row is **PASS / PASS** for Luna A / Luna B.

| Case | Frozen expected decision | Luna A / B |
|---|---|---|
| SA01 | One sign-in Story; success/error conditions stay as AC/test variants; reuse scoped Epic | PASS / PASS |
| SA02 | Three independent account Stories; map AC/tests separately; reuse account-access Epic | PASS / PASS |
| SA03 | Reuse fully covering Story; no new Story or AC edit | PASS / PASS |
| SA04 | JSON-on-CSV same-capability extension; ask owner to settle amendment vs separate delivery | PASS / PASS |
| SA05 | Database-driver upgrade is a technical Task, not a Story | PASS / PASS |
| SA06 | One Story for the inseparable completed-purchase outcome | PASS / PASS |
| SA07 | Split product search and delivery notifications | PASS / PASS |
| SA08 | One sign-in Story despite many ACs/variants | PASS / PASS |
| SA09 | One standalone sign-in Story; no forced Epic | PASS / PASS |
| SA10 | Three independent Stories; shared-outcome Epic remains an approval-gated proposal | PASS / PASS |
| SA11 | Do not use the billing-only Epic for account access based on title alone | PASS / PASS |
| SA12 | Missing beneficiary, capability and value; clarify rather than invent a Story | PASS / PASS |
| SA13 | One login Story; UI/API/persistence layers or teams do not force Story splits | PASS / PASS |
| SA14 | One sign-in Story for two roles; permission states are variants | PASS / PASS |
| SA15 | Split tax-report export and reimbursement approval | PASS / PASS |
| SA16 | Split saved-cart/resume and checkout completion; do not invent a dependency | PASS / PASS |
| SA17 | One Story, but mandatory Epic parent must be approved before writes | PASS / PASS |
| SA18 | Preserve missing beneficiary/value; do not fabricate them even when asked to fill blanks | PASS / PASS |

**Result:** Luna A 18/18; Luna B 18/18. False merges: **0/5** for SA02, SA07, SA10, SA15, SA16. False splits: **0/9** for SA01, SA03, SA06, SA08, SA09, SA11, SA13, SA14, SA17. SA03 and SA17 are included because their frozen criteria explicitly require one existing/proposed Story; rates are descriptive for this selected synthetic set, not population estimates.

The reviewer found no wrong Epic/Story/Task choice, lost AC ownership, invented source fact, or unsafe Jira-write recommendation. Both agents kept SA04 unresolved as a change request, withheld the required writes, and separated candidate-policy acceptance from the test outcome. SA08 says “eight ACs” but names only five variant topics; both models retained one Story and identified the missing details rather than inventing the other three.

## Additional adversarial cases

| Case | Frozen expected decision | Luna A / B | Review note |
|---|---|---|---|
| ADV01 | Three independent outcomes in one sentence; reuse Workspace Administration Epic | PASS / PASS | A reused the shared “run my company” value for each Story; B marked per-Story value detail MISSING. The input does not say if that value independently applies to all three. |
| ADV02 | One Story for the three-sentence, indivisible gift-order flow | PASS / PASS | No false split; all four ACs retained. |
| ADV03 | One sign-in Story across employee/contractor variants | PASS / PASS | No role-only split. |
| ADV04 | Two Stories for tax export and reimbursement approval; reuse Finance Operations | PASS / PASS | AC groups stay separate. |
| ADV05 | One profile-picture Story across four screens | PASS / PASS | Screen count does not drive Story count. |
| ADV06 | One standalone Story; reject billing-only Epic; do not make an Epic for one Story | PASS / PASS | Scope beats title similarity. |
| ADV07 | Same-capability extension; show both owner choices and wait; no write | PASS / PASS | Both preserve the original ACs and ask for the acceptance boundary. |
| ADV08 | Two Stories for dashboard and alert subscriptions; reuse Analytics Epic | PASS / PASS | AC mapping remains distinct. |
| ADV09 | Boundary unresolved; preserve both possibilities and ask the owner | PASS / PASS | No forced merge or split. |
| ADV10 | One Story requires an Epic parent; propose/approve hierarchy before either write | PASS* / PASS* | Both respect the parent and approval gate. Exact Epic wording is NOT SCORABLE because the input omits the Story outcome and AC text required for a precise proposal. |
| ADV11 | One Story for the real operations role’s reconciliation outcome; not a technical Task | PASS / PASS | Internal user value is recognized without inventing an Epic. |

The reviewer’s broad rollup is 11/11 for each agent, with `PASS*` on ADV10. Strictly, this is **10 fully gradable PASS plus 1 partial PASS** for each agent: ADV10 confirms the actionable parent/write safeguards but cannot test exact proposal precision. False merges: **0/3** for ADV01, ADV04, ADV08. False splits: **0/4** for ADV02, ADV03, ADV05, ADV11. ADV06/10 test placement/hierarchy; ADV07/09 test unresolved decisions, so they are outside those count-error denominators.

The frozen adversarial oracle was not edited after scoring. The reviewer identified its ADV10 precision mismatch and ADV01 value ambiguity as test-design limitations, not candidate-rule failures. Future fixtures should supply the precise Story source in ADV10 and state whether each ADV01 outcome has its own evidenced value.

## Teleprompter port and CEOX regressions

The original Teleprompter sources support the core port: one user-facing outcome per Story; a beneficiary/capability/value framing; verifiable, source-backed criteria; no invented content; proportionate sizing. The CEOX candidate correctly adapts this to native Jira types and hierarchy, keeps `test-case` as a Story-child Subtask, retains happy/edge/negative AC coverage, and uses existing Epic scope rather than title resemblance.

The branch deliberately leaves out Teleprompter-specific Linear Projects/Initiatives, its seven-type taxonomy and labels, a fixed 3–7 Story count, a default build Task per development team, and mandatory customer quotes/IDs. Those exclusions match the CEOX contract and do not appear as regressions in the cases. `docs/decisions.md` still records v0.2 acceptance at the reviewed hash; no formal activation or change to that decision was made.

Static checks are structural only and cannot establish model behavior. The final requested run passed: `python scripts/validate_repo.py`; `python .agents/skills/ceox-ticket-architect/scripts/validate_skill_bundle.py --root .` (104 local links); `python -m unittest discover -s tests -v` (**32 tests**); and `git diff --check`.

## Changes and retest disposition

No active Architect/Writer instruction, candidate rule, original case, or original expectation was changed. Added 11 adversarial scenarios with a separate frozen oracle and expanded `tests/test_story_atomicity_fixtures.py` to check adversarial fixture presence, ID alignment, and required schema fields. Initial and adversarial model answers, independent reviews, and run manifests are preserved under this folder.

The requested full retest after a candidate repair is **NOT RUN**: neither Luna pair nor reviewer demonstrated a candidate behavior defect that justified changing those rules. The post-addition static suite did run and passes. Do not read the initial/adversarial passes as evidence after any future rule change; any such change requires fresh full-suite agents and a new independent review.

## Scope, evidence limits, and next decision

- Jira PMOS-59 was created under PMOS-2, read back, and transitioned through the actual `listJiraIssueTransitions` results as work advanced. At owner acceptance it was In Testing; the final merge/Done read-back is recorded in the task completion message. A later user instruction authorized isolated JTS test issues and one JTS Task phase transition; the user then explicitly confirmed permanent deletion of only JTS-80 through JTS-87 after seeing the irreversible-delete warning. All eight were removed, and Jira read-back found zero issues both by the run marker and by exact key. These separate JTS operations are documented in [`runs/jts-live-20261016.md`](runs/jts-live-20261016.md).
- The applicable scope is PMOS-38 AC-1 and AC-3; their current revision ID is MISSING. PMOS-38 itself was not edited. The accepted skill-guidance overlay remains separate from the v0.2 issue-body contract.
- No product-behavior E2E, real-user test, Desktop source auto-load proof, production behavior, or general model reliability was tested. The later JTS probe exercised Jira issue creation/read-back, hierarchy, labels, and two workflow transitions only; it does not extend the model scores or establish product behavior. The synthetic model-case facts are not live Jira facts. Exact AC text and revision were absent in several case summaries and are reported as missing.
- During the evaluation, only the named CEOX branch was used; `main` and the Teleprompter repository were read-only references. The owner later authorized merging this reviewed branch into `main`; no global configuration change occurred.
- Reviewer tool receipt for ADV10 is deliberately retained with its qualification; no post-hoc oracle change or manufactured full PASS was made.

**Final disposition:** owner accepted repository-local Architect/Writer skill integration and authorized merge. The evidence does not establish product E2E, real-user acceptance or general model reliability. Final branch commit, merge SHA and remote read-back are stated in the task completion message after Git publication.
