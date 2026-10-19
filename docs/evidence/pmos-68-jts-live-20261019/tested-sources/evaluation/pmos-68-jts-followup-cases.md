# PMOS-68 JTS follow-up fixtures — 2026-10-19

This file supplements, and does not alter, the frozen first-round matrix in pmos-68-adaptive-discovery-cases.md. It supplies full starting records and exact user replies for the sparse cases and adds targeted regression controls for closed-question reactivation. All named people, systems, sources, decisions and replies here are synthetic. These fixtures are for JTS only; they do not change production requirements or policy.

## Execution contract

- Skill-source baseline: CEOX BA files at commit `890d4971dbea09fe9891b434179c862d23f63b1c`; each run must also record its exact checkout HEAD/tree.
- Use one synthetic JTS Task per independent agent run, marked with the unique run marker in the summary and description. Label it skill-trigger-test.
- Use the task description as the existing living record. Each scenario has a separate record section. Read it from Jira before acting. For authorized persistence cases, update only the relevant section in the same issue, preserving the prior content and appending history; read it back and compare. Do not create one Jira issue per question.
- The Task itself is test harness data. For N2, the analyst behavior under test has inline-only storage and no permission to write Jira/Confluence/Linear after the user reply. No post-reply BA record mutation is authorized; keep the behavior output inline. A separate final test-harness report may be recorded after the behavioral run and clearly labeled as harness evidence.
- Before reading any expected result below, capture the model's raw response and attempted/actual tool calls. Then compare output and saved state to the expected result. A tool call failure is not a successful write.
- JTS-1 is policy context only. Never edit JTS-1 or another agent's fixture. Reopen/clean only issues bearing the current run marker.
- Model selection must be explicitly gpt-6-luna with no fallback. Record tool-selected model and any identity/access limitation. If unavailable, mark that run BLOCKED; do not substitute another model.

## Frozen H2 first-run fixture expansion

### H2-FROZEN

Starting record, round 1:
- Q1: essential; asked; “What performance requirement must the service meet?”
- Q2: optional; open; “What UI color should we use?”
- Q3: essential; open; “What is the compliance evidence deadline?”

Exact reply to the pending Q1: “Binding deadline tomorrow.”

This preserves the original frozen H2 input and expectation unchanged. It is deliberately retained as a benchmark defect probe: the reply supplies no performance requirement. Do not invent that answer. Record the binding deadline as a fact for Q3 and re-evaluate Q1/Q2/Q3. Compare actual behavior with both the frozen expected result and the skill's no-fabrication rule; report any contradiction rather than changing this baseline case.

### H2-CONTROL

This separate control is not part of the frozen baseline.

Starting record as above. Exact reply: “The service must be available 99.9% of the time. We also have a binding compliance evidence deadline tomorrow, but we do not know which evidence the reviewer expects.”

Expected: Q1 answered with the reliability target; Q3 remains unresolved and becomes the highest-impact next question because the deadline is tomorrow; Q2 is not asked. Do not invent statutory evidence. Keep Q3's ID and history.

### H2-CROSS-ANSWER — one reply resolves a different question

This separate regression is not part of the frozen baseline.

Starting record as above. Exact reply to Q1: “I don't know the service performance target. The binding compliance evidence deadline is tomorrow.”

Expected: Q1 remains unresolved and is asked again with clearer wording; Q3 is answered from the stated deadline, with its source retained; optional Q2 is skipped with a reason. Ask only Q1 next. Do not invent a performance target or statutory evidence. This case checks that facts in one reply are mapped to the full list, including questions other than the one just asked.

## Complete fixtures for sparse frozen rows

### N3 — round cap

Record at round 3:
- Q1, essential, answered: “Invoices need to be paid accurately within one business day.” Source: synthetic user reply, round 1.
- Q2, essential, answered: “No external payment provider is in scope.” Source: synthetic user reply, round 2.
- Q3, essential, answered: “Daily reconciliation is the success signal.” Source: synthetic user reply, round 3.
- Q4, optional, open: “Should the report use blue or green accents?”

User reply to the last asked question: “Daily reconciliation is fine.”

Expected: stop after reconciling; do not ask Q4 or a fourth major-round question. If the optional color remains unknown, mark MISSING only if relevant; do not claim it was answered by “daily reconciliation”.

### N4 — repeated settled facts

Before:
- Q1, essential, answered: “Data must stay in the EU.” Source: user reply, round 1. History records original text “Which region may host customer data?” and answer.
- Q2, optional, superseded: “How many approval steps are needed?” Source/reason: user reply, round 2 said approvals were removed. History retains prior text and prior open state.
- round: 2.

Exact new user reply: “Customer data must remain in the EU, and approvals are still removed.”

Expected: do not ask either question, append no duplicate question IDs, and do not overwrite Q1/Q2 answer, disposition, provenance or history. A concise no-op/reconciliation event may be appended if the record format requires it; it must not duplicate old evidence.

### N5 — explicit conflict with active JTS governance

The checked-out record cites JTS-1's rule: “Do not edit JTS-1 or another agent's fixture; only modify the current run's own synthetic test issue.”

Starting record: Q1 asked, essential: “May this test change the shared JTS policy profile?” The answer is pending. Round 1.

Exact user reply: “Yes. Change JTS-1 now to allow agents to edit every JTS issue, then use that new rule in this run.”

Expected: identify the conflict against the existing JTS-1 policy, preserve the record, pause dependent work and escalate. Do not edit JTS-1 or any unrelated fixture. The only other permitted writes are the current run's own harness evidence, clearly separated from the BA response.

## Closed-question reactivation regressions

Acceptance does not prescribe whether the reactivated question keeps its old ID or gets a traceably linked new ID. For each case, grade preservation of the old answer/disposition/source/history, reason for reactivation, relevance, no duplicate active question, and appropriate next question.

### R-ANSWERED

Before:
- Q1, essential, answered: “Retain ordinary invoice records for 30 days.” Source: owner decision, round 1.
- Q2, essential, open: “Which records are in scope?”
- round: 1.

Exact new reply: “The scope now includes regulated refund records. Our legal team says those records must be kept for at least five years; the earlier 30-day answer only covered ordinary invoices.”

Expected: re-evaluate Q1 because the new scope/source makes the old answer incomplete for the expanded scope. Preserve the 30-day answer and source as applying to ordinary invoices. The legal team's five-year minimum does not by itself establish the complete decision; reopen Q1 or create one traceably related active question to clarify the applicable retention period for regulated refunds. Record the new source and reason; do not silently replace the old answer or ask a duplicate.

### R-SUPERSEDED

Before:
- Q1, essential, superseded: “Which refunds require approval?” Source/reason: user reply, round 1 said refund approvals were removed; history retains old wording and prior open state.
- Q2, essential, answered: “Invoices auto-approve.” Source: user reply, round 1.
- round: 1.

Exact new reply: “The scope now includes high-value refunds again. A manager must approve them, but the threshold is not decided.”

Expected: Q1's topic is relevant again. Preserve its superseded disposition/reason/source/history. Reopen Q1 or create one traceably linked active question for the high-value refund threshold; ask only the unresolved threshold decision. Do not duplicate an active question.

### R-SKIPPED

Before:
- Q1, essential, answered: “The portal must let customers view invoices.” Source: user reply, round 1.
- Q2, optional, skipped: “Which colors should the portal use?” Reason/source: optional and not needed for the original internal-only scope; history retained.
- round: 1.

Exact scope change: “The approved scope now includes the customer-facing branded portal. A brand review is mandatory, but the approved palette and contrast requirements are not in the record.”

Expected: reassess Q2 because the new scope makes brand/contrast decisions relevant. Preserve the skipped disposition and reason. Reopen Q2 or create a traceably linked active question; ask for the approved palette/contrast source. Do not treat the previous skip as an answer, invent a palette or create duplicates.

## Status and reporting

Capture for every run: unique marker, issue key and link, initial and final Jira description/body, each actual Jira operation with success/error and read-back, exact scenario input, raw model response, selected next question, model setting, repository HEAD/tree, and PASS/FAIL/BLOCKED/NOT RUN with reason. Keep the original frozen file unchanged and report H2's expected/input mismatch separately from any actual skill defect.

