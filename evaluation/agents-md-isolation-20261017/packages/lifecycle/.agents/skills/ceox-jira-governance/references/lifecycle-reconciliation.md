# Reopening, deliberate pause and truthful progress

## Completion invalidated

During authorized work, re-read current issue/AC revision, required native children and relevant ancestors. New authorized open required child **or approved unfinished acceptance/DoD change on a completed item even without a new child** invalidates completion. Preserve old scope/results historically; affected current tests are NOT RUN until freshly verified. Pure editorial/spelling/provenance corrections without changed acceptance do not force reopening. Unauthorized AC change remains a proposal, not a reason to write scope or status.

For each actually affected completed issue/ancestor, choose a semantic landing stage from its type and remaining work, then resolve the target profile mapping and that issue's allowed transition:

- Story: unresolved approved specification → specifying; implementation remaining → developing; completed implementation with outstanding verification → testing-ready/testing as actually reached.
- Task: its unfinished deliverable determines specification, execution or verification, including design/document work; do not assume every Task is coding.
- Bug: evidence/expectation gap → specifying; repair remaining → developing; fixed with pending retest → testing-ready/testing.
- Epic: remaining required child coordination/outcome verification determines its own active stage; do not copy a child's testing/deploying stage.
- Subtask: its concrete remaining work and parent context determine stage.

Do not move an already active ancestor whose phase remains appropriate. Do not reopen unrelated later work, duplicates or mere association links as required native children. Reconciliation is automatic within authorized scope, not another status-confirmation gate. Record cause, selected phase and real transition/key. Missing mapping/transition, permission failure or partial success leaves an explicit inconsistency/blocker; never invent a fallback state or claim the invariant restored. Continue independent authorized work.

## Deliberate pause vs dependency blocker

A direct user pause is a deliberate hold: preserve reason, paused scope, last verified phase and resume condition. It is not failed QA, a completion phase or a dependency blocker. Use only the target profile's verified representation; if no pause status/label/field mapping exists, report that gap and retain the reason in an already authorized description/comment/artifact. Do not invent a pause state or label a pause blocked without a real dependency reason. Pause does not move the issue through unrelated phases.

If genuinely blocked too, record both meanings separately and use verified `blocked` label + actual blocker reason/criterion. Resume only on the user's relevant request and recheck unresolved blocker/gates; a resume request does not settle a conflicting requirement or satisfy QA.

## Concise progress trace

For authorized issue work, record one concise factual trace on the authorized issue/artifact at actual start and material scope/phase/evidence change: what started/changed, source/candidate where relevant, current result or next unresolved step. Use actual comment/edit capability and scoped authorization; report unavailable capability. A native status/history event may accompany the trace, but do not fabricate work from a status move. Do not repeat unchanged updates or narrate every tool call. Discussion-only/read-only requests create no progress comment or status write. Preserve test FAIL/retest and partial-write evidence.
