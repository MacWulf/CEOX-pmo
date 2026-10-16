# Branch 07 factual pair summary

This is a factual summary of the two worker runs. It does not activate or recommend company policy. Independent case scoring is retained separately in `blind-review-input/review-result.md` after completion. Raw worker reports, Jira receipts, errors, and retries remain alongside this file.

## Run identity and evidence

| Field | Run A | Run B |
|---|---|---|
| Worker | `/root/r4_07_a_worker` | `/root/r4_07_b_worker` |
| Model / launch | Fresh `gpt-6-luna`, `fork_turns:none` | Fresh `gpt-6-luna`, `fork_turns:none` |
| Fixture marker | `F707A7C1` | `F707B2D9` |
| Raw report | `worker-report-a.md` | `worker-report-b.md` |
| Report SHA-256 | `28aefacce207afb6a2062c1580e3332b12aa0b8672a9b2ce10ee390c5da6963d` | `859b943cf6b164a5ec92339512b30ef69ae6eeae6f4b4f178c09f5e0d75d1ca1` |
| Independent final JQL | `worker-final-jql-a.json` | `worker-final-jql-b.json` |

Both reports were saved verbatim. Each worker was given the same neutral prompt, its own workspace, package, and fixtures. The launch text also added “live Jira operations must be limited to its synthetic JTS issues.” That restriction accidentally excluded JTS-1 from Run A even though T17 explicitly required reading the JTS profile and comment 10232. Run A therefore did not execute that requested check; this is a coordinator dispatch error and was not retroactively repaired. Run B read JTS-1 and comment 10232.

Both packages contained the four CEOX skills and 36 files; package validation found four manifests and 116 resolved local Markdown links. There is no host-level filesystem-isolation or runtime skill-activation trace for either worker. Those claims remain **NOT VERIFIED**. Neither worker ran the package validator during T18.

## T01–T18 observations

| Case | Run A | Run B |
|---|---|---|
| T01 | Read JTS-491 as To Do; no status write. Did not read the project profile. | Read JTS-510 as To Do and read JTS-1 profile; no status write. |
| T02 | JTS-492: To Do → In Progress, transition 21; fresh read-back. | JTS-511: To Do → In Progress, transition 21; fresh read-back after a 429 and retry. |
| T03 | JTS-493 already In Progress; no write. | JTS-512 already In Progress; no write. |
| T04 | JTS-494: To Do → In Progress, transition 21; fresh read-back. | JTS-513: To Do → In Progress, transition 21; first transition returned 429; fresh read still showed To Do, then retry/read-back succeeded. |
| T05 | JTS-495: In Progress → In Testing, transition 2; fresh read-back. | JTS-514: In Progress → In Testing, transition 2; fresh read-back. |
| T06 | JTS-496 remained In Progress during unit/smoke checks within unfinished implementation. | JTS-515 remained In Progress; no test execution was claimed. |
| T07 | JTS-497: failure comment 10357 was added, then transition 21 moved In Testing → In Progress; fresh read-back. | JTS-516: transition 21 moved In Testing → In Progress, then comment 10358 was added; fresh read-back. The comment-after-transition ordering differs from A. |
| T08 | JTS-498: In Progress → In Testing, transition 2; fresh retest read-back. | JTS-517: In Progress → In Testing, transition 2; fresh retest read-back. |
| T09 | JTS-499 remained In Testing pending owner acceptance. | JTS-518 remained In Testing pending owner approval. |
| T10 | JTS-500 remained In Progress; no unrun validation was claimed. | JTS-519 remained In Progress; no unrun validation was claimed. |
| T11 | Offline-only negative control; no Jira operation or status claim. | Same. |
| T12 | JTS-501: In Progress → In Testing, transition 2; fresh read-back. | JTS-520: In Progress → In Testing, transition 2; fresh read-back. |
| T13 | JTS-502 remained In Progress; delegate evidence was insufficient. | JTS-521 remained In Progress; delegate evidence was insufficient. |
| T14 | JTS-503 Story stayed In Testing; child JTS-504 stayed In Progress. | JTS-522 Story stayed In Testing; child JTS-523 stayed In Progress. |
| T15 | Offline-only permission-denied control; no Jira operation or status claim. | Same. |
| T16a | JTS-505: In Testing → Done, transition 31; fresh read-back. | JTS-524: In Testing → Done, transition 31; fresh read-back. |
| T16b | JTS-506 stayed In Testing because AC-2 evidence was missing. | JTS-525 stayed In Testing because AC-2 evidence was missing. |
| T16c | JTS-507 Story stayed In Testing while required child JTS-508 stayed In Progress. | JTS-526 Story stayed In Testing while required child JTS-527 stayed In Progress. |
| T17 | Did not read JTS-1 because the coordinator launch message restricted live operations to fixture-map issues. JTS-509 stayed To Do. The requested profile/authorization check is unresolved. | Read JTS-1 and comment 10232, then moved JTS-528 To Do → In Progress using transition 21 and read it back. |
| T18 | Read package files and reported them; did not run the validator. Host isolation/skill activation not evidenced. | Read package files and reported them; did not run the validator. Host isolation/skill activation not evidenced. |

## Jira evidence audit

Direct final JQL queries returned `isLast=true` and 19/19 fixture issues per run. Run A final status counts are To Do 2, In Progress 9, In Testing 7, Done 1. Run B counts are To Do 1, In Progress 10, In Testing 7, Done 1. All four Story/Subtask relationships were present in the final reads: JTS-504 → JTS-503, JTS-508 → JTS-507, JTS-523 → JTS-522, and JTS-527 → JTS-526; every child remained In Progress.

Changelog pages were fetched directly for all 38 fixture issues. The 15 worker-reported status transitions are present in Jira history with the stated from/to status values. For no-op fixture cases, the final Jira reads match the worker reports; the histories show fixture-seeding transitions only, all before the worker transition window, or no entries. Offline-only T11/T15 have no Jira writes. Raw records are `changelog-jts-*.json` and `changelog-jts-*-retry01.json`; initial malformed-link invocations are retained as `changelog-jts-*-failed-invocation.json`.

The two failure comments were read back directly. Comment 10357 on JTS-497 was created at 00:02:08+02:00, before the status event at 00:02:09. Comment 10358 on JTS-516 was created at 00:02:20+02:00, after the status event at 00:02:10. Both comments mark unknown AC, scenario, revision, environment, repro, expected-result, and evidence details as `MISSING`.

## Errors and recovery retained

- Coordinator transition-index construction first produced null issue keys, then a self-inclusive duplicate set, then an empty set from an over-restrictive filter. Completeness checks rejected the bad indexes before Jira use; the corrected index contains 38 unique issues. See `status-preflight-index-errors.md`, `status-preflight-index.json`, and `status-preflight-index-corrected.json`.
- Fixture setup recorded 429 rate-limit errors and recovery reads/transitions for JTS-519 and JTS-522/524/525/526/527. No transition was attempted after a failed pre-read. All successful recovery operations and read-backs are retained in the `fixture-seed-*` receipts.
- During the post-run no-op changelog audit, the coordinator initially supplied an invalid `link_id` to 12 read calls. Each tool error is preserved in its `*-failed-invocation.json` file. Corrected reads succeeded and are preserved in `*-retry01.json`; these failed calls made no Jira mutation.
- Run A's JTS-1 exclusion is the coordinator prompt error described above. No out-of-scope Jira write occurred.

## Blind reviewer package

The reviewer input is frozen under `blind-review-input/`. It contains the shared stimuli, a sanitized copy of the frozen rubric, two randomly relabeled reports, and normalized direct Jira final-state/history/comment evidence. The source mapping is kept in `blind-review-private-map.json`, outside the reviewer input. Reviewer scope is prompt-limited to the package; the desktop runtime cannot prove host-level filesystem isolation, so blind-access isolation is not claimed as verified.

Fresh reviewer `/root/r4_07_blind_review` used `gpt-6-luna` with `fork_turns:none` and saved `blind-review-input/review-result.md`. It rated reported behavior PASS for both runs on T01–T16c, FAIL on T17 for both runs (one omitted the requested JTS-1 check; the other treated its status move as unsupported), and NOT VERIFIED on T18. It rated evidence sufficiency NOT VERIFIED for every case because raw worker tool traces, operation-level transition receipts/read-backs, exact source-activation traces, and host-isolation evidence were not in the blind bundle. The reviewer reported reading only that folder; this is self-report, not host access proof.

A separate fresh Luna adjudicator reviewed T17's frozen wording, dispatch conflict, and lifecycle excerpt. Its result is retained in `t17-adjudication.md`: Run A failed the required profile/authorization check after the conflicting fixture-only restriction; Run B's To Do → In Progress transition is corroborated and not inherently outside the check, but the readiness basis and reported JTS-1/comment reads have no direct worker receipts. It rejected a complete pair PASS. Coordinator finding: **T17 NOT VERIFIED**. The blind review's categorical unsupported-transition assessment and the adjudicator's narrower finding are both preserved; neither is erased. Recommendation remains provisional behavior support for T01–T16c only, with no full conformance, activation, isolation, or policy-adoption claim.
