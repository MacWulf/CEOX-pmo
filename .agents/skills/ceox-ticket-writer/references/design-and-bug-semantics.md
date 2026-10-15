# Design work and Bug triage content

Apply these semantics to the five native issue types under the accepted [semantic contract v0.2](issue-contracts.md). They do not provision fields, labels or statuses.

## Design-labelled work

For a `design`-labelled native Task or other valid work item, capture served capability/requirement, design intent, sourced reference or `MISSING`, known relevant states/variants, checkable design acceptance conditions, and intended consuming work. A reference alone is not acceptance evidence. Unknown material variants are `MISSING`; irrelevant variants may be justified N/A. Do not assume tablet/portrait/landscape variants, stakeholder discovery, assignee selection or title type tags.

For nontrivial UI behavior, inspect existing approved design before proposing more work. If adequate design is missing, report the dependency/gap and propose a scoped design deliverable through Architect. Existing sufficient design or trivial changes do not require gratuitous design tickets. Never invent a Figma link, dedicated Design type, label registration or ticket write; use verified registry and scoped authorization.

## Bug triage

Choose a semantic triage outcome with evidence, not an invented Jira state/label:

| Outcome | Evidence and next step |
| --- | --- |
| repro-ready | Documented expectation, reproducible actual divergence, environment/evidence; scoped repair and retest can be planned. |
| need-info | Material evidence/expectation missing; name precise gap and targeted question/observation plan. |
| duplicate | Verified matching issue/expectation and behavior; cite actual key, propose reuse/link rather than duplicate creation. |
| rejected | Sourced reason report is outside agreed expectation or disproved; do not imply closure approval or fabricate contrary evidence. |
| non-repro | Attempt/environment recorded, divergence not reproduced; retain original observation and bounded follow-up/retest plan, not a claim no defect exists. |

Functional divergence: steps, expected/actual and affected requirement. Visual divergence: expected design/reference and available screenshot/state/viewport. Crash: available error/stack/log and trigger/environment. Regression: evidenced last-known-good and first-known-bad build/context if known. Missing screenshot/trace/build stays unknown; ask only when material. Mixed shapes may need multiple evidence hints. Root cause, severity and fix notes are conditional on sourced evidence, not confident guesses.

Core Bug expectation/owning-context/evidence and post-fix retest remain required. Missing legacy expectation gets an authorized documentation-gap proposal; parentless Bug is allowed when target policy/schema permits and traceability is valid. Do not make customer quotes/IDs mandatory. A triage outcome alone cannot satisfy the project's Bug closure criteria.
