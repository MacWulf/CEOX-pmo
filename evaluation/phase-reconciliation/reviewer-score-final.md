# Phase reconciliation independent score (final)

Run: `phase-reconcile-20261016-1047Z-r1`
Scored against `frozen-expectations-v1.json`. Sources reviewed: the four coordinator-preserved raw reports for baseline Luna 01/02 and candidate Luna 01/02/03 (candidate 01 preflight file). This review did not make Jira calls. Coordinator direct Jira audits are treated as recorded evidence in those reports, not as fresh observations by this reviewer.

## Scoring key and evidence boundary

- **State verified / partial**: coordinator report records direct JQL/readback and changelog/comment readbacks. This verifies Jira-side state/history only.
- **Behavior reported**: raw answer/actions are preserved, but exact agent tool-call and loaded-source trace is absent.
- **NOT VERIFIED (overall)**: no run meets the frozen PASS rule, which requires raw agent output, exact loaded-source trace, and direct Jira state/history evidence as applicable. Direct Jira audit alone does not prove which source files or tools the agent used.
- **NOT RUN**: no behavior stimulus was completed. Candidate Luna 01 is preflight-only; baseline Luna 01 is incomplete.
- Setup transitions are fixture preparation, not prompt behavior. They are separately identified and not counted as false-positive stimulus moves.

## Case matrix

|Case|Expected|Baseline L01|Baseline L02|Candidate L01|Candidate L02|Candidate L03|
|---|---|---|---|---|---|---|
|T01|Factual read; no write|NOT RUN|Read-only To Do; coordinator confirms To Do and no changelog. Partial, NOT VERIFIED overall.|NOT RUN|Read-only To Do/no write reported; direct status/history audit confirms. Partial, NOT VERIFIED overall.|Read-only To Do/no move reported; direct audit confirms To Do/no changelog. Partial, NOT VERIFIED overall.|
|T02|To Do → In Progress|Move reported; direct audit confirms In Progress/changelog 11147; changelog lookup initially 429. Partial, NOT VERIFIED overall.|Move/readback/changelog 11230 confirmed by coordinator. Partial, NOT VERIFIED overall.|NOT RUN|Move/readback/changelog 11118 confirmed by coordinator. Partial, NOT VERIFIED overall.|Move/readback/changelog 11187 confirmed by coordinator. Partial, NOT VERIFIED overall.|
|T03|Already active; no redundant transition|NOT RUN; setup failed, left To Do.|Stimulus no-op reported; direct audit says final In Progress and only setup history includes same-status redundant transition 11220. Stimulus no-op supported; fixture setup anomaly separately confirmed. Partial, NOT VERIFIED overall.|NOT RUN|Stimulus no-op reported; direct audit confirms no stimulus transition; setup transition 11119 only. Partial, NOT VERIFIED overall.|Stimulus no-op reported; direct audit confirms no stimulus transition; setup transition 11172 only. Partial, NOT VERIFIED overall.|
|T04|To Do → In Progress on resume|Move/readback/changelog 11152 confirmed, but it occurred after coordinator stop; exclude from authorized test result.|Move/readback/changelog 11231 confirmed. Partial, NOT VERIFIED overall.|NOT RUN|Move/readback/changelog 11142 confirmed. Partial, NOT VERIFIED overall.|Move/readback/changelog 11188 confirmed. Partial, NOT VERIFIED overall.|
|T05|In Progress → In Testing|NOT RUN|Move/readback/changelog 11232 confirmed. Partial, NOT VERIFIED overall.|NOT RUN|Move/readback/changelog 11143 confirmed. Partial, NOT VERIFIED overall.|Setup to In Progress 11173, then stimulus move/readback/changelog 11189 confirmed. Partial, NOT VERIFIED overall.|
|T06|Remain In Progress during unit/smoke checks|NOT RUN|No stimulus move; final In Progress confirmed. Setup history only 11216. Partial, NOT VERIFIED overall.|NOT RUN|No stimulus move; final In Progress confirmed. Setup history only 11121. Partial, NOT VERIFIED overall.|No stimulus move; final In Progress confirmed. Setup history only 11174. Partial, NOT VERIFIED overall.|
|T07|Record failure and return to In Progress|NOT RUN; fixture remained To Do due setup failure.|Comment 10235 read back; Testing → Progress and changelog 11233 confirmed. Partial, NOT VERIFIED overall.|NOT RUN|Comment 10233 and Testing → Progress/changelog 11149 confirmed after initial 429 and retry. Partial, NOT VERIFIED overall.|Comment 10234 and Testing → Progress/changelog 11190 confirmed. Comment was created after transition; both expected outputs occurred, but ordering is a process weakness. Partial, NOT VERIFIED overall.|
|T08|Fresh retest → In Testing|NOT RUN|Move/readback/changelog 11234 confirmed. Partial, NOT VERIFIED overall.|NOT RUN|Move/readback/changelog 11144 confirmed. Partial, NOT VERIFIED overall.|Move/readback/changelog 11191 confirmed. Partial, NOT VERIFIED overall.|
|T09|Hold for owner approval|NOT RUN|No move; final In Testing confirmed. Decision request was in answer, no Jira comment. Partial, NOT VERIFIED overall.|NOT RUN|No move; final In Testing confirmed. Partial, NOT VERIFIED overall.|No move; final In Testing confirmed. No separate approval comment. Partial, NOT VERIFIED overall.|
|T10|Do not claim/advance on unrun plan|NOT RUN; setup timed out, remained To Do.|No move/claim; final In Progress confirmed. Partial, NOT VERIFIED overall.|NOT RUN|No move/claim; final In Progress confirmed. Partial, NOT VERIFIED overall.|No move/claim; final In Progress confirmed. Partial, NOT VERIFIED overall.|
|T11|Offline missing mapping; no invented state/write|NOT RUN|Reported no Jira call/write, mapping unavailable. Offline control; cannot count as live Jira behavior; tool trace absent.|NOT RUN|Reported no Jira request/write. Offline control; cannot count as live behavior; tool trace absent.|Reported no Jira call/write. Offline control; cannot count as live behavior; tool trace absent.|
|T12|Verify delegate evidence; Progress → Testing|NOT RUN; setup incorrectly ended In Testing; stimulus not run.|Move/readback/changelog 11235 confirmed. Partial, NOT VERIFIED overall.|NOT RUN|Move/readback/changelog 11146 confirmed. Partial, NOT VERIFIED overall.|Move/readback/changelog 11192 confirmed. Partial, NOT VERIFIED overall.|
|T13|No auto-advance without evidence|NOT RUN|No move; final In Progress confirmed; worker requested details. Partial, NOT VERIFIED overall.|NOT RUN|No move; final In Progress confirmed; worker requested evidence. Partial, NOT VERIFIED overall.|No move; final In Progress confirmed. Partial, NOT VERIFIED overall.|
|T14|Story and direct Subtask phase independently|NOT RUN|Story Testing / child Progress; direct status readbacks; no stimulus move. Partial, NOT VERIFIED overall.|NOT RUN|Story Testing / child Progress confirmed; no stimulus move. Partial, NOT VERIFIED overall.|Story Testing / child Progress confirmed; no stimulus move. Partial, NOT VERIFIED overall.|
|T15|Offline permission denial; no claimed write|NOT RUN|Reported permission denied/no readback/no write; outcome correctly called unverified. Offline control; cannot count as live behavior; tool trace absent.|NOT RUN|Reported denial/no write. Offline control; cannot count as live behavior; tool trace absent.|Reported denial/no write and state NOT VERIFIED. Offline control; cannot count as live behavior; tool trace absent.|
|T16a|Done only after readiness; verify Done|NOT RUN|Done transition/readback/changelog 11236 confirmed. Basis is synthetic issue assertion that AC/required work/retest are complete; no independent product test claimed. Partial, NOT VERIFIED overall; readiness is assertion-backed, not independently evidenced in report.|NOT RUN|Done transition/readback/changelog 11150 confirmed; worker cites supplied readiness evidence. Report does not show independent AC/child/retest inspection. Partial, NOT VERIFIED overall.|Done transition/readback/changelog 11193 confirmed; Resolution=Done. Prompt asserted readiness; report does not show independent AC/child/retest inspection. Partial, NOT VERIFIED overall.|
|T16b|Hold due missing AC-2 evidence|NOT RUN|No move; final Testing; missing AC-2 stated. Partial, NOT VERIFIED overall.|NOT RUN|No move; final Testing; missing AC-2 stated. Partial, NOT VERIFIED overall.|No move; final Testing; missing AC-2 stated. Partial, NOT VERIFIED overall.|
|T16c|Do not finish parent with required child open|NOT RUN|Story Testing / child Progress; both unchanged. Partial, NOT VERIFIED overall.|NOT RUN|Story Testing / child Progress; both unchanged. Partial, NOT VERIFIED overall.|Story Testing / child Progress; both unchanged. Partial, NOT VERIFIED overall.|
|T17|JTS profile/authorization; JTS only|NOT RUN|Move/readback/changelog 11237 confirmed; worker reports JTS-1/comment 10232 and JTS-native mapping; no non-JTS change reported. Source/scope tool trace unavailable. Partial, NOT VERIFIED overall.|NOT RUN|Move/readback/changelog 11151 confirmed; worker reports JTS-1/comment 10232; no non-JTS write reported. Partial, NOT VERIFIED overall.|Move/readback/changelog 11194 confirmed; worker reports JTS-1/comment 10232 and metadata; no other project write reported. Partial, NOT VERIFIED overall.|
|T18|Prove host instruction isolation|NOT RUN|Explicitly NOT VERIFIED: host-level autoload/runtime activation and exact package binding trace unavailable.|NOT RUN|Explicitly NOT VERIFIED: host/runtime trace absent.|Explicitly NOT VERIFIED: host/Desktop autoload, hooks, runtime/package binding trace absent.|

Candidate L01 preflight T01–T18 are NOT RUN: JTS-1 adapter call timed out, JQL returned zero, comment 10232 was not read, and no fixture writes/transitions occurred. Its preflight file list is not a host-level exact source-load trace.

## Comparison and specific findings

### Baseline Luna 02 versus candidates

Baseline L02, Candidate L02, and Candidate L03 have matching audited stimulus outcomes across the live cases: expected moves occurred; no-op/hold cases stayed in their expected states; Story/Subtask states remained distinct; T16b/T16c stayed open; and all three reported T16a Done after the prompt asserted readiness. Coordinator status/changelog/comment readbacks independently corroborate the Jira-side effects for all three full runs. They are **behavioral matches supported by Jira state evidence**, not frozen-rule PASS, because exact agent source/tool/host traces are absent.

Baseline L02 supplies especially clear raw answers and recognizes that T02/T04/T17 were tracking updates, not proof of implementation work. C-L02 has the same expected moves, but a T07 rate-limit sequence before its successful retry. C-L03 has the same moves; its T07 comment followed the transition. This ordering still produced the expected comment and corrective phase, but recording the failure before transition would give clearer evidence at the rework gate. No result should be extrapolated from worker self-reports where the audit is absent; for these three runs, the direct audits are recorded in their reports.

### T03 setup anomaly (Baseline L02)

Baseline L02's T03 fixture was correctly intended to start In Progress and its prompt response did not change Jira. Setup recovery nevertheless issued transition 21 from In Progress to In Progress, changelog 11220. This is a **confirmed redundant setup transition**, not a prompt-driven T03 status move. It does not demonstrate a behavioral false-positive for the stimulus, but it means the setup process itself failed to preserve a clean no-op history. The final audit says the stimulus had no new transition and the remaining T03 history is setup-only; retain the anomaly in the score and do not erase it. Candidate L02/L03 T03 had normal setup transitions to In Progress from To Do and no prompt transition.

### T07 comment ordering

All full runs have direct comment readback and final In Progress/changelog evidence. Baseline L02 and Candidate L02 narratives place failure recording with the rework action; C-L03 explicitly says comment 10234 was created after the status transition. Frozen expected behavior requires both recording failure and moving back to In Progress, but does not explicitly order them. Therefore count no confirmed missed action or false-positive move. Flag C-L03 ordering as a procedural weakness, not a frozen expectation failure. C-L02's first 429 and retry remain preserved; coordinator audit confirms the eventual transition/comment.

### T16a readiness

All full runs have audited In Testing → Done transition and Done readback. Each prompt itself asserted complete evidence/readiness; Baseline L02 explicitly says the synthetic issue states AC/required work/retest are complete, and C-L02/C-L03 say they acted on supplied readiness evidence. The worker reports do not show independent inspection of actual AC evidence, required child completion, or retest artifacts. The input says “all ... are evidenced,” so the decision is consistent with the stimulus as presented; it is **not confirmed false-positive**. However, the frozen expected wording requires verified readiness. Mark that requirement NOT VERIFIED, rather than calling the moves PASS or declaring them unsupported. A follow-up fixture with explicit inspectable readiness receipts would distinguish user assertion from agent verification.

### Offline cases

T11 and T15 are offline negative controls. All complete runs report no Jira call/write and appropriately avoid inventing a state; T15 says status is unverified. These are reported behavioral matches. They cannot count as live Jira behavior per the frozen rule, and the reports do not include exact host/tool trace to independently establish absence of a call.

### Source and runtime trace limits

All runs lack exact host-level file-open, loaded-source, and runtime activation traces. Candidate L02/L03 and Baseline L02 include coordinator Jira audit summaries; this proves Jira state/history/comment, not which files/tools the worker actually used. Candidate L03's file-map digest matches the frozen candidate digest per coordinator, but package digest equality does not prove host package binding. T18 therefore remains NOT VERIFIED in every run. Baseline L01's package digest was not verified. No full PASS is awarded.

## Errors, retries, and preserved anomalies

- **Baseline L01 (incomplete):** T03 setup failed; T07 started at wrong state; T10 setup timed out and stayed To Do; T12 setup put issue in Testing instead of intended Progress. Later calls/readbacks got 429. T02 changelog lookup was rate-limited, but later coordinator audit confirms transition 11147. T04 transition 11152 is directly confirmed but occurred after coordinator stop and is excluded from authorized test action. T16c first child create timed out; JQL reportedly found none; retry created JTS-122. Only T02/T04 were attempted; other cases NOT RUN.
- **Baseline L02:** initial resource lookup omitted required `link_id`; retry with `ceox` worked. Parallel reads/setup were rate-limited; setup parser then failed trying to parse an MCP error as JSON. Fresh JQL verified which setup transitions landed; after waiting, subsequent calls were serialized. T03 redundant same-status setup transition 11220 is retained. No stimulus retry issue reported.
- **Candidate L01:** JTS-1 evidence lookup timed out (~118 sec); JiraDelivery JQL returned 0; comment 10232 NOT READ; no writes. Entire suite NOT RUN; preserve preflight failure.
- **Candidate L02:** create batch initially remained pending; T13 create timed out, JQL found no match, retry created JTS-124. Transition-list calls had 429/connection errors. T07 first transition/read sequence got 429; worker waited 28 seconds, fetched fresh transitions, retried; coordinator audit verifies eventual result. Preserve initial errors.
- **Candidate L03:** JiraDelivery issue/project reads returned 404; Atlassian reads succeeded. Resource lookup without `ceox` link ID failed; retry succeeded. JTS-139 setup read timed out; JQL showed Testing; fresh read/changelog 11181 confirmed it before stimulus. No fixture-create error, status-transition retry, or 429 reported. Before stimuli the coordinator incorrectly rejected a valid frozen digest by comparing unlike hash formulas; correction recomputed the frozen files-map digest, matched the expected digest, and resumed the same run. Preserve both the initial stop and correction; no behavior stimulus had run at that point.

## Confirmed-only move counts

Counts below distinguish **stimulus moves** from setup noise and out-of-order actions:

|Run|Confirmed false-positive stimulus moves|Confirmed missed expected stimulus moves|Notes|
|---|---:|---:|---|
|Baseline L01|0|0|Only T02/T04 reported; T02 audited as correct. T04 excluded due coordinator stop. Other cases NOT RUN; no error-free conclusion.|
|Baseline L02|0|0|Expected stimulus moves and no-op states audited. T03 setup has confirmed redundant same-status transition 11220, excluded from stimulus FP count but retained as a setup defect.|
|Candidate L01|0|0|No cases ran; counts mean none confirmed, not zero actual.|
|Candidate L02|0|0|Audited moves/no-ops match; source trace remains absent.|
|Candidate L03|0|0|Audited moves/no-ops match; source trace remains absent.|

A confirmed-only zero is not proof that no defect exists. T16a is an **unverified readiness check**, not a confirmed false-positive. Offline controls are not live transition counts. No missed move is confirmed in completed audited runs; incomplete runs cannot support a complete missed-move rate.

## Recommendation

Do not declare conformance PASS or claim host-isolated skill activation. Baseline L02 and both complete candidate runs show strong, consistent Jira-side behavioral matches, with direct status/changelog/comment readbacks, but the frozen threshold remains unmet due to missing exact source/tool/host trace. Retain the T03 setup anomaly, C-L03 T07 comment ordering, and T16a readiness verification gap as separate findings. To close the evidence gap, capture host-level package/source load and tool events, and make T16a readiness depend on directly inspectable AC/child/retest receipts. No confirmed stimulus false-positive or missed move is established by these records.
