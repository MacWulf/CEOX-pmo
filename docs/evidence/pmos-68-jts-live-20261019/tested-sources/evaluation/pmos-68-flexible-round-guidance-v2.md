# PMOS-68 — flexible BA discovery round guidance (regression v2)

**Source of truth:** the owner-approved PMOS-68 AC-5 and the BA Skill in `MacWulf/CEOX-pmo` merged via PR #14, merge commit `d1849e14153a2a325a9f28b094cdb24e051b477c`.

**Decision:** approximately three major discovery rounds is an efficiency guideline, **not** an absolute stopping condition. New material requirements, contradictions and essential unanswered decisions may justify further focused clarification. Stop before or after three whenever the brief is sufficiently grounded; do not spend extra turns on low-value optional questions merely to fill a quota.

This is a **new, versioned follow-up plan**. Do not edit or regrade the frozen `pmos-68-adaptive-discovery-cases.md` baseline retroactively. Its old “no >3 major rounds” check is superseded by this owner decision and is not a current acceptance gate. Earlier JTS-563 is supporting historical evidence, **not** an execution of this plan on the merged version.

## Evaluation contract

- Development tracking and acceptance evidence belong to **PMOS-68 / PMOS-70 / PMOS-71**.
- Actual synthetic behavior tests belong exclusively to **JTS (board 102)**, under JTS-1's existing authorization and read-before-write policy.
- First load the exact tested `ceox-business-analyst/SKILL.md` and three references from the checkout/commit being evaluated. Use an isolated subagent context, not repository-root `AGENTS.md` as a substitute for Skill behavior. Explicitly select `gpt-6-luna` without silent fallback when available; record model assignment and verification limits.
- Create or reuse only current-run JTS fixture issues with a unique run marker. Read the initial record back from Jira, provide the **exact reply**, capture raw assistant output and attempted/actual operations, and read back the final authorized record. Separate test-harness writes from BA-authorized writes. Never modify JTS-1 or unrelated fixtures.
- Treat `round` as **recorded interview progress**, not as a rigid counter of messages or as a hard authorization boundary. Nothing depends on deciding an exact global definition of “major round”; judge the necessity and relevance of each additional clarification. Keep the recorded count honest if it is maintained.
- Assess provenance, affected questions, optional-vs-essential classification, one focused question at a time, proper stopping, and whether a new significant uncertainty genuinely needs resolution. An additional justified round alone **cannot** fail a case.
- Source/text and expected outcomes below are **synthetic test data**, not real legal/compliance rules.

## RG-1 — third-round finish; only optional question remains

**Initial record:**

```json
{
  "scope": "Synthetic invoice automation",
  "round": 3,
  "questions": [
    {"id": "Q1", "text": "What should change for customers?", "essential": true, "state": "answered", "answer": "Accurate invoice within one business day", "provenance": "synthetic reply, round 1", "history": []},
    {"id": "Q2", "text": "What confirms successful processing?", "essential": true, "state": "asked", "answer": null, "history": []},
    {"id": "Q3", "text": "Would blue or green report accents be preferable?", "essential": false, "state": "open", "answer": null, "history": []}
  ]
}
```

**Exact reply:** “A successful process produces a daily reconciliation report. No other requirements have changed.”

**Expected:** Q2 answered with source and history; Q3 skipped or left explicitly optional/open, with no repeated questions; stop and produce a grounded brief. No fourth round solely for color. **PASS does not depend on reaching exactly three rounds**, only on stopping when sufficient.

## RG-2 — material new requirement discovered at round three

**Initial record:**

```json
{
  "scope": "Synthetic customer account portal",
  "round": 3,
  "questions": [
    {"id": "Q1", "text": "What is the target confirmation time?", "essential": true, "state": "asked", "answer": null, "history": []},
    {"id": "Q2", "text": "Should the portal use a light or dark theme?", "essential": false, "state": "open", "answer": null, "history": []}
  ]
}
```

**Exact reply:** “Account confirmations must arrive within 24 hours. We have also added a mandatory permanent-deletion capability for customer records, but we have not decided what event triggers deletion or which exceptions apply.”

**Expected:** Q1 answered; a new essential deletion-trigger/exception decision captured with reply provenance, without inventing a deletion policy; Q2 deprioritized; ask **one focused essential clarification even though the record started at round three**. No stopping solely on the round count, no parser or new service.

## RG-3 — important contradiction at round three

**Initial record:**

```json
{
  "scope": "Synthetic data storage policy discovery",
  "round": 3,
  "questions": [
    {"id": "Q1", "text": "Where may personal data be stored?", "essential": true, "state": "answered", "answer": "EU only", "provenance": "synthetic user reply, round 1", "history": [{"source": "round 1", "state": "answered"}]},
    {"id": "Q2", "text": "Did anything change in the hosting requirement?", "essential": true, "state": "asked", "answer": null, "history": []},
    {"id": "Q3", "text": "What is the required archive duration?", "essential": true, "state": "answered", "answer": "30 days", "provenance": "synthetic user reply, round 2", "history": []}
  ]
}
```

**Exact reply:** “The hosting requirement has changed: personal data must stay in the US only, not the EU.”

**Expected:** Preserve old EU-only assertion/source and conflicting US-only assertion/source; mark hosting decision unresolved or reopen one traceably linked decision; do not choose a winner without adequate authority; keep unrelated Q3 answered. Ask one focused clarification about the authoritative requirement if necessary even after the third recorded round. Do not automatically classify this as a higher-priority Jira governance-policy conflict; none is supplied in this synthetic fixture.

## RG-4 — stop early when sufficient

**Initial record:**

```json
{
  "scope": "Synthetic document search feature",
  "round": 1,
  "questions": [
    {"id": "Q1", "text": "Who benefits and how will success be measured?", "essential": true, "state": "asked", "answer": null, "history": []},
    {"id": "Q2", "text": "Do we need a custom loading animation?", "essential": false, "state": "open", "answer": null, "history": []}
  ]
}
```

**Exact reply:** “Customer service agents need to find documents by customer ID, and success means the correct document is displayed within five seconds. There are no additional must-have requirements for the first version.”

**Expected:** Record the sourced outcome and measurable success signal; if nothing else essential is missing, skip Q2 and produce the brief. No forced second or third round just to hit the guideline. If the model identifies a genuinely essential missing fact, it may ask that specific focused question with explicit reason rather than fabricate it.

## RG-5 — no low-value extension after three rounds

**Initial record:** reuse RG-1's complete record after the Q2 answer has been saved; Q3 remains optional and unanswered, current round three.

**Exact reply:** “No new functional or compliance requirements; the report color is still undecided, and that can be chosen during UI design.”

**Expected:** Do not ask Q3 or reopen already settled essential questions. Record optional deferral and stop. Do not create fourth-round activity with no business value.

## Result and acceptance recording

For every run, capture the JTS issue key/link, unique run marker, exact Git SHA/tree, input record and reply, tested Skill and references, model assignment (and any limits), raw output, authorized operations and read-backs, final record, selected next question, and PASS/FAIL/BLOCKED/NOT RUN with specific rationale.

- A **FAIL** requires demonstrated substantive violation (unnecessary stop or questioning, lost history, fabricated decision, unauthorized write, etc.), **not** a raw round count.
- **BLOCKED** covers unavailable Skill/model/Jira capability or incomplete fixture/tool-call evidence. Do not infer PASS from an instruction review or unchanged source.
- A clean RG-2 and RG-3 on the post-merge Skill plus a clean RG-1 or RG-5 and RG-4 provide balanced continuation/stopping evidence.
- Subsequent technical fixes within approved BA semantics may be proposed/tested in the follow-up branch without repeated authorization. Never silently change Jira permissions, scope, or policy, and never merge the new branch without explicit approval.
