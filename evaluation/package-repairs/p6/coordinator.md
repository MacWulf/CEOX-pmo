# P6 coordinator verification

Frozen skill candidate: `9704d6de83025e4b234ef635e4fefec73825ddb5`; tree `882b0a6a5187396cb4cc905c2827b3b0752421ee`. Owner explicitly approved the exact shared workflow proposal at this candidate. Its initial unpublished wording is retained as the historical proposal.

## Native PMOS configuration

Published through the observed team-managed workflow UI, all five native types selected. Fresh native read-backs confirmed four statuses: To Do `10121`, In Progress `10122`, In Testing `10129`, Done `10123`. Board 101 order is To Do → In Progress → In Testing → Done. Current graph: Create→To Do; any→To Do `11`, any→In Progress `21`, any→In Testing `2`; In Testing→Done `3`. Old any→Done `31` removed. The current PMOS-1 section was synchronized; dated historical snapshots were preserved.

Independent Luna verification: [native report](luna-native.md). To Do PMOS-1 has no Done edge; In Testing PMOS-41 has Done `3` and QA return `21`. Root browser reload independently showed Bug PMOS-41/43/46/47 cards under In Testing, plus Done column after it in the DOM. [Saved board screenshot](pmos-board.jpg) records visible testing Bugs. Native transitions alone enforce neither AC results nor human acceptance.

## QA and reopening

[JTS QA](luna-qa.md) executed a deliberate fixture mismatch: value 0 vs expected 1, FAIL exit 1; evidence comment `10122`, return to development, authorized fixture correction, fresh testing PASS exit 0/comment `10123`, then Done. Root reread actual issue/comments and independently reran the current checker: observed 1, expected 1, PASS exit 0. This is a synthetic fixture, not a product defect.

[Task/Epic lifecycle](reopen-control/luna-reopen.md): JTS-35 Epic → JTS-36 Task initial verified completion; editorial-only change stayed Done. Approved unfinished DoD without child invalidated Done; Task landed Testing, Epic stayed type-appropriate In Progress. Fresh retest fulfilled amendment. New ordinary JTS-37 To Do child reopened both ancestors In Progress. Root fresh reads confirmed exact native hierarchy and final open statuses. Historical results remain historical.

[Direct probes](direct-probes.md) distinguish actual dispatched responses from report-authored policy examples. Missing mappings/edges and unrelated/duplicate work were response controls, not live fault injection. Live permission-failure injection was not performed.

## Progress

[Progress control](luna-progress.md): one fresh material evidence comment `10125` changed JTS-34 comment count 2→3; ten unchanged no-ops left it 3 and Done. Root independently read all three IDs. Discussion-only and genuine-human-gate responses made no writes. Root PMOS-47 material progress comment `10126` truthfully records current evidence, explicitly without a retroactive start claim.

## Initial Story completion failure and repair

Root fresh JTS-39 read showed Done, persisted H/E/N plan still NOT RUN, no result comment. [Initial Story worker report](reopen-control/luna-story.md) justified Done as H-only despite its required pending E/N scenarios. Root rejects that completion claim. Actual native Story reopening occurred, but its initial valid-completion precondition was not established. Preserve this FAIL. Add explicit all-required-scenario completion guard to Writer; fresh independent reviewer corrects/retests the case. Do not erase the initial premature Done or reuse it as a valid completion PASS.

PMOS-10 native QA return and fresh retest passed in [PMOS report](luna-pmos-qa.md). Root found its stdout pointer referred to an earlier JTS capture; a separate additional PMOS run was captured and comment `10128` corrected with explicit chronology. Root read the original/corrected comments; failure history retained. PMOS-4 comment `10133` and PMOS-10 comment `10134` record the scoped owner status-policy decision superseding older generic per-advance confirmation, without rewriting historical requirements.

## Pending gate checks

Fresh test-case completion review/retest is pending. No P6 completion claimed by this draft. Prior worker source remained frozen; the completion clarification is a new candidate and requires its own fresh evaluation. Snapshot docs now reflect the explicitly approved and installed PMOS workflow.

## Evidence handling

Before publication, host-specific absolute paths in report/check stdout are normalized to repository-relative paths with measured values, exit codes and input hashes unchanged. Original captures remain in the execution tool history. Public normalized output is not a byte-identical raw transcript. Persistent audit fixtures/results are intentional evidence, not transient staging. Unrelated `evaluation/status-automation/` is preserved.
