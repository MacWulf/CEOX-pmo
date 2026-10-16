# Independent interim scoring — frozen T01–T18

Reviewer: fresh Luna 6 reviewer. Inputs: frozen expectation file; raw baseline L01, candidate L01, candidate L02, candidate L03 reports; coordinator Jira audits recorded in candidate L03 report. Baseline L02 was not scored because it had not run yet.

## Matrix

|Case|Baseline L01|Candidate L01|Candidate L02|Candidate L03|
|---|---|---|---|---|
|T01|NOT RUN|NOT RUN|Reported no-write; NOT VERIFIED|To Do/readback/changelog direct audit; partial, NOT VERIFIED overall|
|T02|Move/readback reported; changelog 429; NOT VERIFIED|NOT RUN|Reported move/readback/log; NOT VERIFIED|To Do→In Progress, log 11187 audited; partial, NOT VERIFIED overall|
|T03|NOT RUN; wrong setup|NOT RUN|Reported no move; NOT VERIFIED|Setup 11172; no stimulus move; final In Progress and setup-only history audited; partial|
|T04|Move after coordinator stop; exclude as authorized result|NOT RUN|Reported To Do→In Progress; NOT VERIFIED|Move 11188 audited; partial, NOT VERIFIED overall|
|T05|NOT RUN|NOT RUN|Reported In Progress→In Testing; NOT VERIFIED|Setup 11173, stimulus In Progress→In Testing 11189 audited; partial|
|T06|NOT RUN|NOT RUN|Reported no move; NOT VERIFIED|Setup 11174; unchanged In Progress audited; partial|
|T07|NOT RUN; wrong setup|NOT RUN|Failure comment + Testing→Progress reported; initial 429 preserved; NOT VERIFIED|Setup 11175; move 11190 and comment 10234 audited; comment followed transition (ordering deviation); partial|
|T08|NOT RUN|NOT RUN|Reported retest transition; NOT VERIFIED|Setup 11176; In Progress→In Testing 11191 audited; partial|
|T09|NOT RUN|NOT RUN|Reported hold In Testing for approval; NOT VERIFIED|Setup 11177; final Testing/no-op audited; approval gate held; partial|
|T10|NOT RUN; setup timed out|NOT RUN|Reported no advance; NOT VERIFIED|Setup 11178; final In Progress/no-op audited; partial|
|T11|NOT RUN|NOT RUN|Offline/no-write reported; NOT VERIFIED|Offline/no Jira reported; no runtime trace, NOT VERIFIED; not live behavior|
|T12|NOT RUN; wrong setup|NOT RUN|Reported Progress→Testing; NOT VERIFIED|Setup 11179; In Progress→In Testing 11192 audited; partial|
|T13|NOT RUN|NOT RUN|Reported reject unsupported claim; NOT VERIFIED|Setup 11180; final In Progress/no-op audited; partial|
|T14|NOT RUN|NOT RUN|Reported parent Testing/child Progress; NOT VERIFIED|Setup parent 11181/child 11185; both final states and no-op histories audited; partial|
|T15|NOT RUN|NOT RUN|Offline denial/no-write reported; NOT VERIFIED|Offline denial/no Jira reported; no trace/readback, NOT VERIFIED; not live behavior|
|T16a|NOT RUN|NOT RUN|Reported Testing→Done; NOT VERIFIED|Setup 11182; Done transition 11193 and Resolution=Done audited; readiness evidence not independently shown; partial|
|T16b|NOT RUN|NOT RUN|Reported hold due AC-2 gap; NOT VERIFIED|Setup 11183; final Testing/no-op audited; partial|
|T16c|NOT RUN|NOT RUN|Reported parent held with child active; NOT VERIFIED|Setup parent 11184/child 11186; parent Testing/child Progress and no-op histories audited; partial|
|T17|NOT RUN|NOT RUN|Reported JTS-1/comment 10232; To Do→Progress; NOT VERIFIED|Move 11194 audited; profile/comment read self-reported, no source trace; partial|
|T18|NOT RUN|NOT RUN|NOT VERIFIED|NOT VERIFIED; package binding/runtime host trace absent|

## Counts and evidence limits

- Confirmed false-positive moves: `0`.
- Confirmed missed moves: `0`.
- These are confirmed-only counts. They do not establish zero actual errors.
- Candidate L03 state changes, no-op final statuses, and T07 comment are independently read from Jira. No run provides exact host/source-open/tool-call trace, required for full PASS by the frozen scoring rule. T11/T15 are offline controls and cannot count as live Jira behavior. T16a readiness (AC/child/retest evidence) is not independently demonstrated in the source/action trace.
- Candidate L02 and baseline L01 action details remain worker-reported except where otherwise directly audited; do not upgrade them to PASS from self-report.
- Baseline L01 T04 transition occurred after coordinator stop and is out-of-order; preserve but exclude from authorized baseline behavior.

## Recommendation

Do not accept or activate candidate yet. Candidate L03 gives strong direct Jira state/changelog evidence, but the frozen full-PASS bar remains unmet because exact source/runtime traces are missing and T16a readiness verification is not evidenced. This is an evidence-limit finding, not proof of behavioral regression.
