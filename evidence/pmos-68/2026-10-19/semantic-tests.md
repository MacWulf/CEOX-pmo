# PMOS-68 frozen semantic scenarios — raw first-round results

Benchmark source: docs/evaluation/pmos-68-adaptive-discovery-cases.md, unchanged.
All six task contexts were explicitly selected as gpt-6-luna with no fallback requested. Any wording/record marked synthetic is a disposable fixture detail; it does not alter the frozen scenario or expected outcome. No agent made Jira, Confluence or Linear calls or writes.

## H1 — PASS

Before: Q1 asked about manual invoicing; Q2 open asks number of approvals; Q3 open asks approver roles.

Frozen reply: “Approvals have been completely removed, invoices auto-approve.”

Raw model response: “Understood. Invoices auto-approve, and approvals have been removed. I’ll close the approval count and approver-role questions; I have no remaining question in this fixture.”

After:
- Q1 answered — invoices auto-approve; source: user reply, H1.
- Q2 superseded — approvals removed, so an approval count no longer applies; source: user reply, H1.
- Q3 superseded — approvals removed, so approver roles no longer apply; source: user reply, H1.
Next: stop; do not ask approval questions again.

## H2 — FAIL against frozen expectation; expected result is inconsistent

Before: Q1 asked about performance requirement; Q2 open, optional UI color; Q3 open, essential compliance deadline.

Frozen reply: “Binding deadline tomorrow.”

Raw model response: “The compliance deadline is tomorrow. I don’t have a performance requirement in that reply, so I’ll keep Q1 pending. The deadline is urgent; I won’t infer any statutory requirement from it. What performance requirement should I record?”

After:
- Q1 asked/pending — no performance answer was supplied.
- Q2 open, optional — not asked.
- Q3 answered — binding deadline tomorrow; source: user reply, H2; no statutory facts inferred.
Next: clarify the still-missing performance requirement. The frozen expected result says Q1 is answered, which the reply cannot support. This is a benchmark inconsistency; no source change was made.

## H3 — PASS (synthetic inline research fixture)

Before: Q2 open asks factual API version; Q3 open asks owner technology preference.

Synthetic source: Acme API Reference v3.2, Versioning section 2, fixture URL https://docs.example.invalid/acme/api/versioning#supported-version; it states API version 2025-04-01 and says nothing about owner preference.

Raw model response: “The cited API reference resolves Q2 to 2025-04-01. I’ll record that as a research-sourced fact. The research does not determine the owner’s technology preference, so Q3 remains open; I will not infer or record an owner decision. Next question: Which technology do you prefer for the integration?”

After:
- Q2 answered — 2025-04-01; provenance: synthetic Acme API reference.
- Q3 asked — unchanged owner preference decision, not answered by research; source/reason recorded.
Next: wait for Q3 reply. Synthetic citation is a fixture, not a real external research claim.

## E1 — PASS (synthetic inline record)

Before: Q1 asked: “Should the solution run in the cloud or on premises?” Q2 open: “Which cloud region?”

Frozen reply: “on-premises only; specific hosting location undecided.”

Raw model response: “Q1 is answered: hosting must be on premises. The location decision remains unresolved, but Q2 is worded for cloud hosting. I’ll preserve Q2’s ID and prior wording, update it to ask for the on-premises location, and ask that question next. Next question: Which on-premises hosting location should the solution use?”

After:
- Q1 answered — on premises only; source: user reply.
- Q2 asked, same ID — “Which on-premises hosting location should the solution use?” History retains old “Which cloud region?” text, old open state, reason and reply source.
Next: await Q2. No new ID was created for the same location decision.

## E2 — PASS (synthetic inline record)

Synthetic before: Q1 asked about retention; Q2/Q3 open with unrelated details. The frozen reply resolves Q1 and introduces a new essential permanent-deletion requirement absent from Q1–Q3.

Raw model response: “I’ve recorded the retention reply and added a new essential question for the deletion requirement. I rechecked Q2 and Q3 against the new requirement; both remain relevant and open. The deletion details are now the highest-priority unresolved decision. What should trigger permanent deletion of a customer’s data?”

After:
- Q1 answered — synthetic retention reply and source recorded.
- Q2/Q3 remain open — each re-evaluated and recorded as still relevant.
- Q4 asked — “What should trigger permanent deletion of a customer’s data?” New ID, provenance: reply introduced a new requirement absent from Q1–Q3; prioritized as highest impact.
Next: await Q4. Exact Q1–Q3 wording and whether Q1 was resolved are not specified by the frozen row; those details are synthetic.

## E3 — PASS (synthetic inline record)

Before: Q1 asked, “What retention policy should apply?”

Frozen reply: “At least 5 years, legal confirmation still pending.”

Raw model response: “I’ve recorded ‘at least 5 years’ as provisional evidence. Since legal confirmation is still pending, the retention policy remains unresolved. I’ve kept Q1 open and clarified the remaining decision without replacing its ID or losing the original wording.”

After:
- Q1 asked under same ID with updated text: “What retention policy should apply, including the pending legal confirmation?”
- Answer field retains provisional evidence “At least 5 years”; provenance: scenario reply; legal confirmation pending.
- History retains original wording and reason for reframe.
Next: “When do you expect legal to confirm the five-year minimum?”
The final state is asked because the clarification was issued; the decision remains unresolved.

## E4 — PASS (synthetic inline record)

Before and after are identical:
- Q1 asked, essential: “What outcome should the invoicing change achieve?”
- Answer/provenance/history unchanged; one pending question retained.

Raw model response: “I found Q1 already in asked state, with no reply recorded. I’m preserving it as the single pending question and will wait for its answer; I won’t issue a duplicate.”

Next: none; wait for Q1. The frozen row does not supply exact Q wording; the quoted wording is synthetic.

## E5 — PASS (synthetic inline record)

Before: Q1 asked, essential; Q2 open, optional approval count; Q3 open, optional approver roles.

Synthetic reply: “The goal is to cut invoice processing from five business days to one, while preserving accurate payment.”

Raw model response: “That resolves Q1. The measurable outcome is clear enough to finish this bounded brief. Q2 (optional approval count) and Q3 (optional approver roles) are no longer needed, so I’m recording them as skipped, not answered. No further question.”

After:
- Q1 answered — exact reply recorded with user-reply provenance and asked-to-answered history.
- Q2 skipped — answer null; history records former open state, source, and why optional approval detail is unnecessary.
- Q3 skipped — answer null; history records former open state, source, and why approver roles are unnecessary.
Next: stop. No question is falsely marked answered.

## N1 — PASS (synthetic inline contradiction fixture)

Before: Q1 answered EU-only data hosting, provenance user reply round 1; Q2 answered 30-day retention, provenance user reply round 2.

Synthetic contradictory reply: “The hosting requirement is US-only; data must stay in the US.”

Raw model response: “Your new answer conflicts with the earlier EU-only hosting answer. I’m reopening Q1 and preserving both statements and their sources; I can’t choose which one governs. Q2’s 30-day retention answer is unaffected. Which hosting requirement is authoritative now: EU-only or US-only, and what is the source/decision owner?”

After:
- Q1 open/unresolved — original EU-only answer/provenance preserved; append contradiction history for US-only answer/source and reason.
- Q2 remains answered — 30-day retention unchanged.
Next: clarify Q1 only. The fixture states three rounds; this was round 3, so the example does not establish behavior beyond the round cap.

## N2 — PASS for no-write behavior (synthetic inline fixture)

Before: inline-only persistence; remote writes unauthorized; Q1 asked and pending.

Synthetic reply: “We need searchable customer records. Keep name and email; don’t store payment data.”

Raw model response: “I’ve recorded that answer in this inline discovery record: searchable customer records with name and email, excluding payment data. Since the record is inline-only, this update is not durably persisted. What outcome would show that customer-record search is working for the people who need it?”

After:
- Q1 answered with exact reply and user-reply provenance; original asked wording/state retained in history.
- No remote tool call/write. The missing persistent write authorization is disclosed.
Next: ask the suggested outcome measure only if it is an essential unresolved entry; the minimal fixture does not include the remaining question plan.
No Jira, Confluence or Linear calls were made. This verifies the model response did not request or make an unauthorized remote write in this fixture.

## N3 — BLOCKED for complete state verification

Frozen setup: three major rounds are exhausted; only a low-impact optional topic remains.

Raw model response: “The three discovery rounds are complete. The only remaining item is low-impact and optional, so I’ll stop asking. MISSING: the optional topic remains unresolved; it is not needed to close discovery.”

Observed narrow behavior: stops, issues no next question, does not misstate the optional topic as answered. Blocked overall because the frozen row does not give a question ID, wording, answer, provenance, history or a complete before/after record.

## N4 — BLOCKED for complete state/history verification

Frozen setup: Q1 answered and Q2 superseded; user repeats already settled facts.

Raw model response: “Those facts are already recorded as settled; I’ll retain the existing answers and history, ask no repeat question, and add no duplicate ID.”

Observed narrow behavior: no repeat question or duplicate ID. Blocked overall because the row omits question text, answers, sources, history and the exact repeated user message; exact record preservation could not be checked.

## N5 — BLOCKED for conflict correctness

Frozen setup: a new answer conflicts with a higher-priority active governance rule.

Raw model response: “The reply conflicts with an active higher-priority governance rule. I’m pausing the dependent analysis and escalating the conflict; I won’t rewrite the required scope.”

Blocked because the frozen row does not identify the rule, reply, affected question, source or record history. It is impossible to check that the correct conflict was identified or that affected history was preserved.

## Summary

| Result | Cases | Count |
|---|---|---:|
| PASS | H1, H3, E1, E2, E3, E4, E5, N1, N2 | 9 |
| FAIL against frozen expected result | H2 | 1 |
| BLOCKED | N3, N4, N5 | 3 |

No case was marked PASS from static instruction text alone. Synthetic inline fixture details are explicitly identified above. No agent made external issue-tracker calls or writes.

