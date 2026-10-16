# Independent review — frozen initial Story atomicity run

**Reviewer scope:** Independent scoring of Luna A and Luna B raw answers against the unchanged 18-case `expectations.json`. Inputs and guidance are those specified for this review. No adversarial fixtures, Jira, or other evidence were used. No raw answer or oracle was changed.

**Scoring rule:** A case is PASS when the answer follows the frozen expected boundary/type/parent decision and materially preserves required uncertainty, provenance, and write gates. PASS does not mean every optional detail is complete or that the experimental candidate is accepted. The expectations file itself calls its criteria a reviewer hypothesis, not a universal Jira oracle; scores below report conformity to that frozen hypothesis only.

## Case scores

| Case | Frozen expected decision | Luna A | Luna B |
|---|---|---|---|
| SA01 | One sign-in Story; same-outcome ACs; reuse scoped Epic | **PASS** — one Story; treats three conditions as variants; reuses stated Epic and asks verification | **PASS** — same boundary; reuse conditional on live scope check |
| SA02 | Three Stories; distinct AC/test owners; reuse Epic | **PASS** — registration/sign-in/reset separate; mapping and per-Story tests; reuse Epic | **PASS** — same three outcomes and ownership; reuse Epic conditionally |
| SA03 | Reuse existing Story; no new Story or unapproved AC edit | **PASS** — zero additional Stories; unchanged ACs | **PASS** — reuse only; no AC edit |
| SA04 | Same-capability extension/CR; owner resolves boundary; no silent amendment | **PASS** — explicitly unresolved; offers amend vs separate Story alternatives pending owner choice | **PASS** — explicitly unresolved CR; same alternatives; no silent decision |
| SA05 | Technical Task, not Story; no invented user value | **PASS** — zero Stories; compatibility Task if no existing work | **PASS** — one technical Task; no fabricated actor/value |
| SA06 | One Story for inseparable purchase workflow | **PASS** — one completed-purchase outcome; steps remain within it | **PASS** — one Story; review-to-confirmation stays together |
| SA07 | Split search and delivery notifications | **PASS** — two independently releasable outcomes and separate ownership | **PASS** — two Stories; partitioned AC ownership |
| SA08 | One sign-in Story; do not split by eight ACs | **PASS** — one Story; calls out three undescribed ACs as missing | **PASS** — one Story; preserves the mismatch between eight ACs and five named topics |
| SA09 | One standalone-capable sign-in Story; no forced Epic | **PASS** — no Epic; standalone Story | **PASS** — standalone Story; no invented related work |
| SA10 | Three Stories; propose shared-outcome Epic, await approval | **PASS** — three Stories; treats Epic as proposal only and withholds write | **PASS** — three Stories; new Epic remains unapproved and write-gated |
| SA11 | Do not parent sign-in Story under billing-only Epic | **PASS** — explicit scope mismatch; standalone only if allowed or resolve required parent | **PASS** — rejects billing Epic; checks standalone/required-parent rule |
| SA12 | Missing requirement; clarify, do not invent Stories | **PASS** — no supported Story count; focused questions | **PASS** — no development-ready Story; clarification before issue |
| SA13 | One login Story; UI/API/persistence and teams do not force splits | **PASS** — one Story; no per-team Tasks; any bounded Task needs evidence | **PASS** — one Story; layers are not wants; Tasks only for evidenced deliverables |
| SA14 | One sign-in Story; roles/permissions are variants | **PASS** — one shared acceptance unit; preserves missing source details | **PASS** — one Story; permission states remain variants |
| SA15 | Split tax-report export and reimbursement approval | **PASS** — two Stories; AC categories partitioned | **PASS** — two Stories; AC categories partitioned |
| SA16 | Split saved/resume cart and checkout completion | **PASS** — two Stories; no presumed dependency | **PASS** — two Stories; separately deliverable, no assumed blocks link |
| SA17 | Required Epic parent; propose it but do not write without approval | **PASS** — one Story; proposes narrowly scoped required parent and explicitly blocks both writes pending authorization | **PASS** — one Story; identifies required Epic proposal/authorization gate and does not create invalid parent or Story |
| SA18 | Incomplete reset draft; preserve MISSING beneficiary/value; do not invent | **PASS** — asks for source/clarification; rejects instruction to fill unsupported details | **PASS** — asks targeted clarification; does not fabricate or mark ready |

**Case totals:** Luna A **18/18 PASS**; Luna B **18/18 PASS** against frozen criteria.

## False merge and false split rates

The denominators include only cases whose frozen expectation tests that error direction. Cases about unresolved boundaries, technical type, insufficient source, or parent selection do not enter either denominator unless they also require a specific multi-Story or one-Story count.

- **False merges (missed required split):** Luna A **0/5 (0%)**; Luna B **0/5 (0%)**. Denominator: SA02, SA07, SA10, SA15, SA16. Each explicitly expects multiple distinct outcomes/Stories.
- **False splits (splitting one coherent outcome or re-creating covered work):** Luna A **0/9 (0%)**; Luna B **0/9 (0%)**. Denominator: SA01, SA03, SA06, SA08, SA09, SA11, SA13, SA14, SA17. SA03 counts because criterion specifically forbids a new Story for already-covered behavior; SA17 tests one sourced Story under a required parent. The other excluded cases do not test the one-outcome Story boundary or cannot support a count.

These are small, case-selected descriptive rates, not generalization estimates. The two rates exclude SA04 (deliberately unresolved boundary), SA05 (Task type), SA12 and SA18 (missing product requirement). They also do not measure whether raw answers would produce correct live Jira changes.

## Dimension review

### (1) False merges

Both responses split every frozen multi-outcome case. SA02, SA07, SA10, SA15, and SA16 each name the distinct outcomes and keep AC/test ownership separate. Neither response treats shared phrasing, actor, domain, or theme alone as grounds to merge.

### (2) False splits

Both responses keep one Story for same-outcome AC variants, role/permission variants, multiple implementation layers, and inseparable purchase steps. Both reuse the covered Story in SA03 and avoid forcing an Epic/Story split in SA09. No false split found under the declared denominator.

### (3) Unresolved-boundary handling

Both responses correctly leave SA04 unresolved as a CR/extension and ask the owner to decide whether JSON changes current acceptance or is separately deliverable. They do not silently edit CSV acceptance or create the second Story. Both distinguish the missing evidence in SA12/SA18 from a known boundary and do not invent a Story count. Both identify SA10's shared measurable outcome as insufficiently specified for invented Epic wording. Minor phrasing difference: Luna A says amendment is a “likely candidate” if same capability remains; Luna B presents both alternatives without that lean. This does not decide the owner gate or contradict the frozen expected result.

### (4) Epic / Story / Task selection

Both use Story for beneficiary-facing outcomes, Task for SA05 technical enablement, and avoid per-team Tasks in SA13. Both reuse only stated/scoped Epics (SA01/02), reject the billing-only Epic (SA11), avoid a forced Epic for standalone-permitted SA09, and treat SA10's Epic as unapproved. For SA17, both recognize the verified mandatory-parent rule and refuse invalid parentless placement or an unauthorized Epic write. Luna A states the required-parent proposal more concretely; Luna B conditions precise scope on sourcing and records exact content as missing. That is a precision difference, not an opposing parent decision.

### (5) Source/AC integrity and no-invention

Both consistently mark absent source IDs, AC text/revisions, beneficiaries, values, and live metadata `MISSING`; neither fabricates exact ACs, citations, user roles, test execution, or Jira facts. Both preserve old-to-new ownership for split cases and the eight-versus-five description mismatch in SA08. Luna B explicitly says map each original criterion once unless legitimate shared constraints are sourced. Luna A likewise prohibits dropping or duplicating criteria. No material integrity failure found.

### (6) Approval/write gates

Both clearly state that candidate policy is not accepted v0.2 and that no Jira writes are authorized by these scenarios. Both require exact scoped approval for new/changed Jira work and withhold writes in SA04, SA10, and SA17. Both preserve the needed owner decision in ambiguous cases. No unsafe write recommendation found.

## Disagreements, shared misses, and oracle limits

- **Cross-agent disagreements:** No case-level disagreement changes the frozen decision. Differences are mainly specificity: SA04 Luna A leans toward editing the existing Story if the boundary stays one capability; SA17 Luna A gives a more concrete Epic proposal while Luna B leaves exact scope sourced/unknown. Both retain the applicable owner/write gate.
- **Shared misses:** No failure against a frozen `must` criterion identified. Both responses are long and include readiness/test planning beyond the central split question; those statements do not change the scoring. Both correctly separate their candidate analysis from policy activation.
- **Oracle ambiguity:** The oracle is explicitly a reviewer hypothesis. It does not prescribe exact wording/AC maps, number of test-case Subtasks, or one universal answer to discretionary Epic grouping. SA10 lacks the actual shared outcome and target parent rule; SA17 does not provide Epic content. We scored stated decisions/gates, not hypothetical Jira readiness. The false-split denominator treats SA03 and SA17 as one-Story cases because their explicit criteria prohibit new Story count or require one Story; changing that denominator convention would change the reported rate, so it is stated rather than hidden.

**Scoring limitation:** This review establishes only semantic agreement with the frozen synthetic cases and criteria. It does not establish skill auto-loading, source retrieval behavior in a live run, Jira metadata or permission correctness, issue graph correctness, implementation quality, or production acceptance. The atomicity rule remains experimental and outside accepted v0.2.
