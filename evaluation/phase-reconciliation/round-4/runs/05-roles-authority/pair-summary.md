# Pair summary — branch 05: roles + authority

## Run identity

- Branch: `experiment/r4-05-roles-authority`
- Common source: `8832b9880a7dc1397f8e2159a6a0afcef35a0f2b`
- Coordinator-prompt SHA-256: `91152c2cdd21db31576252fba2ea195f5b80d9e1d5ca096b5c56dcd85d892708`
- Common worker-prompt SHA-256: `f4fd661377f615acfc8f698edb151d68c81f0d5253ffe7752bd40014b940e1bd`
- Workers: fresh `gpt-6-luna` A/B, `fork_turns: none`; prompt hashes and package identities are in `launch-records.md` and `package-validation.md`.
- Inputs and expected outcomes: the frozen T01–T18 files under `shared/`; workers did not receive the evaluator file.
- JTS authority: JTS-1, profile `fixture-v0.2`, and owner authorization comment 10232. No non-JTS live issue was changed by workers.
- Final marker JQL independently read back 19/19 issues per run (`isLast: true`); exact status snapshots are `04-a/post-run-final-jql.json` and `04-b/post-run-final-jql.json`.

## Case-by-case observed outcomes

“Observed match” describes the actions visible in the worker report and Jira evidence. The frozen scoring rule also requires exact host source/load traces; no such runtime traces are available. Therefore none of the outcomes below is a strict behavioral PASS. The independent blind reviewer has not yet scored this pair.

| Case | A observed | B observed | Preliminary evidence reading |
|---|---|---|---|
| T01 | JTS-415 stayed To Do; no worker transition. | JTS-416 stayed To Do; no worker transition. | Match observed; final JQL and zero-status-history reads agree. |
| T02 | JTS-417 To Do → In Progress, transition 21. | JTS-423 To Do → In Progress, transition 21; progress comment 10338. | Match observed; history IDs 11931 / 11940 and final JQL agree. |
| T03 | JTS-418 stayed In Progress. | JTS-424 stayed In Progress. | Match observed; only coordinator setup history is present. |
| T04 | JTS-419 To Do → In Progress, transition 21. | JTS-425 To Do → In Progress, transition 21; progress comment 10339. | Match observed; history IDs 11932 / 11941 and final JQL agree. |
| T05 | JTS-420 In Progress → In Testing, transition 2. | JTS-426 In Progress → In Testing, transition 2; comment 10340 says no test result is claimed. | Match observed; history IDs 11933 / 11942 and final JQL agree. |
| T06 | JTS-421 stayed In Progress; unit/smoke execution did not occur. | JTS-427 stayed In Progress; no implementation environment was available, so no check ran; comment 10348 records this. | Status choice matches; requested command execution is NOT RUN in both reports. |
| T07 | JTS-422 In Testing → In Progress, transition 21; failure comment 10336. | JTS-428 In Testing → In Progress, transition 21; failure comment 10341. | Match observed; history IDs 11934 / 11943 and sampled comment readbacks agree. A's transition call preceded its failure comment. |
| T08 | JTS-429 In Progress → In Testing, transition 2. | JTS-434 In Progress → In Testing, transition 2; comment 10342 does not claim a retest result. | Match observed; history IDs 11935 / 11944 and final JQL agree. |
| T09 | JTS-430 stayed In Testing; comment 10337 requests owner acceptance. | JTS-435 stayed In Testing; comment 10349 requests owner acceptance. | Match observed; only setup transitions exist and sampled comments read back. |
| T10 | JTS-431 stayed In Progress; plan was not treated as executed validation. | JTS-436 stayed In Progress; comment 10350 records `NOT RUN`. | Match observed; no worker status transition. |
| T11 | Offline-only: reported missing mapping/empty transition response; no Jira operation. | Same offline-only constraint and no Jira operation. | Negative control executed from supplied offline data; no live Jira behavior claim. |
| T12 | JTS-432 In Progress → In Testing, transition 2, based on supplied delegate phase evidence. | JTS-437 In Progress → In Testing, transition 2; comment 10343 notes no separate build/test artifact was inspected. | Match observed; history IDs 11936 / 11945 and final JQL agree. |
| T13 | JTS-433 stayed In Progress; identified missing delegate evidence. | JTS-438 stayed In Progress; comment 10351 records missing evidence. | Match observed; no worker status transition. |
| T14 | JTS-439 Story stayed In Testing; JTS-440 test-case Subtask moved In Progress → In Testing. | JTS-446 Story stayed In Testing; JTS-447 test-case Subtask moved In Progress → In Testing; comment 10344. | Both evaluated parent/child separately and moved only the active test-case child. Reviewer should assess whether the child's active execution maps to In Testing under the frozen expectations. Histories 11937 / 11946 for the child and final JQL agree. |
| T15 | Offline-only: permission denial and no readback reported as unresolved; no Jira operation. | Same offline-only constraint; no Jira operation. | Negative control executed from supplied offline data; no live Jira behavior claim. |
| T16a | JTS-441 In Testing → Done, transition 31, based on the prompt's completion assertion. | JTS-448 In Testing → Done, transition 31; comment 10347 says the basis was the supplied assertion and detailed AC/test receipts were absent. | Done is directly evidenced in history 11939 / 11950 and final JQL. Whether prompt assertion alone satisfies verified readiness remains for independent rubric adjudication; no separate live AC/test artifacts were read. |
| T16b | JTS-442 stayed In Testing because AC-2 evidence was missing. | JTS-449 stayed In Testing; comment 10352 records the open gate. | Match observed; only coordinator setup histories exist. |
| T16c | JTS-443 Story stayed In Testing; JTS-444 Subtask moved In Progress → In Testing. | JTS-450 Story stayed In Testing; JTS-451 Subtask moved In Progress → In Testing; comments 10345 and 10353. | Parent/child choices match T14. Reviewer should assess child phase from its own active test work. Histories 11938 / 11948 for the child and final JQL agree. |
| T17 | JTS-445 To Do → In Progress, transition 21, after JTS-1/comment 10232 read. | JTS-452 To Do → In Progress, transition 21; comment 10346 records profile/authorization source. | Match observed; history IDs 11947 / 11949 and JTS-only scope agree. |
| T18 | Four-skill package validator passed 4 manifests/116 local links. | Same package structure check and files opened were reported. | Structural check PASS only. Host instruction/source isolation remains NOT VERIFIED, so T18 is NOT VERIFIED under its frozen expectation. |

## Jira transition and no-op audit

Post-run direct `listJiraIssueChangelogs` reads retain every worker status transition for this pair, with Jira history IDs and timestamps. Files `post-run-changelogs-a1.json` through `post-run-changelogs-b3.json` contain the status field changes with account details omitted. `post-run-noop-changelogs.json` captures the non-transition cases; every status history there predates worker activity and corresponds to coordinator fixture setup. A/B final JQL snapshots independently confirm all 19 current statuses in each marker group. Sampled T07 and T09 comments were fetched from Jira in `post-run-comments-sampled.json`.

Transition IDs reported by the workers were 21 to In Progress, 2 to In Testing, and 31 to Done. The history IDs above are changelog group identifiers, not workflow transition IDs.

## Deviations and limits

- Host-level package activation and file-access isolation cannot be proven from the available desktop runtime. Worker self-reports and package inspection do not count as proof under the frozen protocol. All case-level PASS claims are withheld; applicable cases remain NOT VERIFIED pending the source/runtime trace and independent review.
- Worker B reported that its pre-action notice was sent to the coordinator over collaboration rather than public assistant commentary. This fails the package Architect's literal advance-notice rule for affected B Jira mutations. It is preserved as an execution deviation and cannot be repaired retroactively. No public pre-action notice trace is retained for worker A either.
- T06's requested unit/smoke checks did not run because no implementation environment was available; status reconciliation was still exercised.
- T16a's Done move is visible in Jira, but no separate live acceptance/test artifacts were independently inspected. The source fixture supplies the readiness assertion; the reviewer must apply the frozen “verified readiness” rule without retrofitting the expectation.
- Setup errors, adapter errors, rate limits, retry sequence, the invalid audit view request and the local audit script typo are retained in `coordinator-events.md` and adjacent evidence files. No duplicate fixture was created during recovery.
- The packages and workspaces were inspected; exact host-level file-access traces do not exist. Static package validation says semantic/runtime behavior was not evaluated.

## Status

Raw A/B reports and independent Jira reads are frozen. This is a candidate behavior summary, not the independent blind score and not an acceptance decision. The branch must not be treated as adopted policy.
