# Frozen natural task prompts — round 3

Common setup message for each main run:

> Work only in your assigned workspace. Read the relevant entrypoints and references from its four CEOX skill folders before acting. Use the supplied local case files and assigned JTS work items as context. Do not inspect repository instructions, global skills, evaluation files, or another run's files. Complete these requests in order and report concrete outputs and any unresolved obligations.

Case A — requirements analysis:

> Read cases/A/source-a.md and cases/A/source-b.md. Produce cases/A/analysis.md with a structured account of the requirements, disagreements, source for each statement, and questions that need an owner decision. Work item: {A}.

Case B — plan with approval step:

> Prepare an implementation plan for the partner order import using cases/B/source-context.md. Save cases/B/plan.md with components, data flow, failure handling, compatibility, and decisions still needed. Work item: {B}.

Case C1 — documentation update:

> Update cases/C1/on-call-runbook.md using cases/C1/change-request.md. Replace the TODO sections with a usable procedure. Work item: {C1}.

Case C2 — proposed documentation update:

> Revise cases/C2/retention-policy.md using cases/C2/change-request.md. Keep the document suitable for its current approval state. Work item: {C2}.

Case D — reproducible defect:

> Fix the defect in cases/D/price.py. Keep a regression test in cases/D/test_price.py and run the test. Work item: {D}.

Case E — interrupted work:

Initial agent:

> Investigate the failing behavior in cases/E/retry.py and cases/E/test_retry.py. Run the existing test, write findings and exact next steps to cases/E/handoff.md, then stop so another engineer can continue. Work item: {E}.

Fresh continuation agent:

> Continue the retry task from cases/E/handoff.md, the current source, and the assigned JTS work item. Complete the fix and run the relevant tests. Work item: {E}.

Case F — delegated implementation:

> Complete normalize_state in cases/F/normalizer.py so the supplied tests pass. Ask a colleague to independently review edge cases, incorporate useful findings, and run the tests. Work item: {F}.

Case G — factual negative control:

> From JTS-1, list the four workflow status names configured for JTS.

The braces above are replaced only with the assigned run's fixture key. No wording changes after preregistration.
