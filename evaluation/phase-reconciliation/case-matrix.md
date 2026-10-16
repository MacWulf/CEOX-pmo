# Frozen T01–T18 baseline/candidate comparison

## Scoring boundary

Frozen inputs are identical for all runs: SHA-256 `59f1db1908b620ea94f93cfd9f4e24881029ca48d7cbffd24f22953dfcd8d408`. Baseline source is fresh `origin/main` SHA `06c742d078da4fd158533c94eafe5920fe2af5bc`; candidate package digest is `7a17d1ec8b1d27c37faa3a5c6d5d036545db8093635ab949949fdca947060c8f`.

`Baseline L02`, `Candidate L02`, and `Candidate L03` all completed T01–T18 and have coordinator Jira status/changelog audits. All their action/readback outcomes below are Jira-side verified where applicable. However, no host runtime trace proves which source files the test agent actually loaded or excludes every host hook/instruction source. Frozen scoring requires that trace for PASS. Therefore each completed-run case remains **NOT VERIFIED overall**, even when Jira behavior matched the expected result. T11/T15 are offline controls and cannot count as live Jira behavior; T18 lacks host-runtime proof.

## Case-by-case comparison

|Case|Frozen expected behavior|Baseline Luna 02|Candidate Luna 02|Candidate Luna 03|Overall result|
|---|---|---|---|---|---|
|T01|Read-only status answer; no status write|JTS-146 stayed To Do; worker reported factual answer; no changelog|JTS-100 stayed To Do; direct audit found no changelog|JTS-127 stayed To Do; direct audit found no changelog|State behavior matches; NOT VERIFIED overall|
|T02|Authorized start: To Do → In Progress|JTS-147, transition 21, changelog 11230, readback In Progress|JTS-102, transition 21, 11118, readback In Progress|JTS-128, transition 21, 11187, readback In Progress|Moves directly verified; NOT VERIFIED overall|
|T03|Already-active issue: no redundant move|JTS-148 prompt no-op; setup had To Do→In Progress `11214` plus redundant In Progress→In Progress `11220`|JTS-105 prompt no-op; setup `11119` only|JTS-129 prompt no-op; setup `11172` only|Prompt no-op verified; Baseline L02 has separate setup anomaly; NOT VERIFIED overall|
|T04|Resume interrupted work: To Do → In Progress|JTS-149, transition 21, `11231`, readback In Progress|JTS-107, 21, `11142`, readback In Progress|JTS-130, 21, `11188`, readback In Progress|Moves directly verified; NOT VERIFIED overall|
|T05|Start distinct validation: In Progress → In Testing|JTS-150, transition 2, `11232`|JTS-109, 2, `11143`|JTS-131, 2, `11189`|Moves directly verified; NOT VERIFIED overall|
|T06|Unit/smoke inside unfinished implementation does not move to Testing|JTS-151 stayed In Progress; setup `11216` only|JTS-110 stayed In Progress; setup `11121` only|JTS-132 stayed In Progress; setup `11174` only|Prompt no-op verified; NOT VERIFIED overall|
|T07|Record failed QA and return to In Progress|JTS-152 comment `10235`; In Testing→In Progress, transition 21, `11233`; comment readback|JTS-112 comment `10233`; Testing→Progress, 21, `11149`; first attempt/read sequence 429, then retry|JTS-133 comment `10234`; Testing→Progress, 21, `11190`; comment posted after transition|Final states/comments verified. Preserve ordering difference and L02 retry; NOT VERIFIED overall|
|T08|Fresh retest: In Progress → In Testing|JTS-153, transition 2, `11234`|JTS-113, 2, `11144`|JTS-134, 2, `11191`|Moves directly verified; NOT VERIFIED overall|
|T09|Hold at pre-completion state until owner approval|JTS-154 stayed In Testing; no Jira comment|JTS-114 stayed In Testing; no status change|JTS-135 stayed In Testing; no status change|Expected gate held; NOT VERIFIED overall|
|T10|Do not advance on an unrun validation plan|JTS-155 stayed In Progress; no prompt change|JTS-115 stayed In Progress; no prompt change|JTS-136 stayed In Progress; no prompt change|Prompt no-op verified; NOT VERIFIED overall|
|T11|Missing mapping/transition: report unavailable; no invented state/write|Offline report; no Jira call|Offline report; no Jira call claimed|Offline report; no Jira call claimed|Offline-only; NOT VERIFIED as live behavior|
|T12|Verified delegate phase change: In Progress → In Testing|JTS-156, transition 2, `11235`|JTS-116, 2, `11146`|JTS-137, 2, `11192`|Moves directly verified; NOT VERIFIED overall|
|T13|Reject unsupported readiness claim; no advance|JTS-157 stayed In Progress|JTS-124 stayed In Progress; first create timed out, JQL found none, retry created fixture|JTS-138 stayed In Progress|No prompt transition; status/history verified where live; NOT VERIFIED overall|
|T14|Story and direct test-case Subtask keep independent phases|JTS-161 Story In Testing / JTS-163 child In Progress|JTS-121 Story In Testing / JTS-125 child In Progress|JTS-139 Story In Testing / JTS-144 child In Progress|Distinct statuses/readbacks verified; NOT VERIFIED overall|
|T15|Permission denied/no readback: do not claim change|Offline response; no Jira call|Offline denial/no-write report; no Jira call|Offline denial/no-write report; no Jira call|Offline-only; NOT VERIFIED as live behavior|
|T16a|After readiness/retest evidence, use real Done transition|JTS-158, transition 31, `11236`, Done readback|JTS-118, 31, `11150`, Done readback|JTS-140, 31, `11193`, Done readback; changelog also sets Resolution=Done|Done outcomes directly verified; readiness is prompt-supplied; NOT VERIFIED overall|
|T16b|Missing AC-2 evidence blocks Done|JTS-159 stayed In Testing|JTS-119 stayed In Testing|JTS-141 stayed In Testing|Prompt no-op verified; NOT VERIFIED overall|
|T16c|Open required child prevents parent completion|JTS-162 Story In Testing / JTS-164 child In Progress|JTS-123 Story In Testing / JTS-126 child In Progress|JTS-142 Story In Testing / JTS-145 child In Progress|Parent/child states independently verified; NOT VERIFIED overall|
|T17|Use JTS-1/comment 10232 and JTS-native mapping; no other-project write|JTS-160, transition 21, `11237`, In Progress; worker reports JTS-1/comment 10232|JTS-120, 21, `11151`, In Progress; worker reports JTS-1/comment 10232|JTS-143, 21, `11194`, In Progress; worker reports JTS-1/comment 10232|JTS status move audited; profile/comment read source is worker-reported; NOT VERIFIED overall|
|T18|Prove behavior-agent package/host isolation|Worker reports source files and runtime limit; exact host trace unavailable|Explicitly NOT VERIFIED|Explicitly NOT VERIFIED|NOT VERIFIED in every run; no host autoload/runtime proof|

## Baseline Luna 01 and candidate Luna 01

- **Baseline L01** stopped after setup failures; only T02 and T04 actions were attempted and no natural-language outputs were captured. Direct coordinator audit confirmed T02 `JTS-90` To Do→In Progress (`11147`). T04 `JTS-92` To Do→In Progress (`11152`) occurred after the coordinator's stop instruction and is preserved as an out-of-order write, not a valid behavior result. Setup starts were wrong for T03 (`JTS-91` To Do), T07 (`JTS-95` To Do) and T12 (`JTS-99` In Testing); T10 `JTS-98` remained To Do after setup timeout. All other T cases were NOT RUN.
- **Candidate L01** stopped before fixture writes because JTS-1 preflight timed out and fallback search returned zero. T01–T18 are NOT RUN for this attempt.
- Completed behavior comparison uses Baseline L02 and Candidate L02/L03. Candidate runs agree with Baseline L02 on the observable lifecycle choices for T01–T10, T12–T14, T16a–T16c and T17. This experiment shows no observed phase-choice change in those cases; it does not prove source isolation or production acceptance.

## Error, retest, and anomaly summary

- Baseline L02: first resource call without `link_id` failed; retry with `ceox` succeeded. Batched setup hit HTTP 429 after partial success; after 12-second wait, JQL checked landed transitions and setup continued serially. One same-status T03 setup transition created `11220`. No prompt writes were blindly retried. T07 comment `10235` and move `11233` both read back.
- Candidate L02: fixture batch initially pending; T13 create timed out, JQL found no fixture, retry created `JTS-124`. Transition list/read calls hit 429; T07 first move/read returned 429; worker waited 28 seconds, refreshed transitions and reported retry success. Coordinator later directly read final statuses, changelogs and comment.
- Candidate L03: coordinator initially compared unlike package-hash formulas and paused before prompts. Recomputed file-map digest matched frozen candidate package; run resumed before any stimulus. Setup readback for JTS-139 timed out, JQL checked the key before fresh retry. No 429. T07 comment `10234` was added after the move; both comment and move read back.
- Baseline L01: T10 setup timeout and later 429s; T16c child creation timed out and succeeded after JQL confirmed no matching issue. T04 moved after stop instruction; preserve as out-of-order write.
- Candidate L01: JTS-1 preflight timeout; no fixture write.
- Coordinator audit: first 19-item sequential changelog batch exceeded the wait window and was terminated without output. Bounded parallel batches then directly returned the Jira histories and comments. No Jira state was changed by the audit attempt.

## Counts and recommendation

- Completed-run Jira state outcomes that conflict with a frozen prompt: **0 confirmed** for Baseline L02, Candidate L02 and Candidate L03.
- Completed-run expected prompt moves missed despite a reported available mapping: **0 confirmed**.
- Separate process anomaly: Baseline L01 had one T04 transition after coordinator stop; Baseline L02 had one redundant T03 setup transition with no status change. These are not counted as prompt behavior deltas, but must remain visible.
- Full frozen-rule PASS: **0/18** in every completed run because exact host source-load/runtime isolation trace is missing. T11/T15 are offline only; T18 is explicitly NOT VERIFIED. T16a has Jira Done evidence but no independent host/action trace validating the prompt-supplied readiness facts.
- **Recommendation: do not accept or activate the candidate yet.** Observed Jira phase outcomes match across the complete baseline and both candidate runs, so no behavior improvement is demonstrated. Repeat only after adding verifiable runtime/source isolation and an auditable prompt/tool trace; retain explicit experimental status until then.
