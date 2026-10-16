# Round 4 portable phase reconciliation — final comparison

## Scope and recommendation

This report closes the coordinator-prompt A/B experiment recorded under PMOS-61. PMOS owns experiment tracking; all live behavioral fixtures and status changes were in JTS. The eight run branches started at common SHA `8832b9880a7dc1397f8e2159a6a0afcef35a0f2b`. The four CEOX skills and their referenced sources were not modified. No main change, merge, non-JTS fixture write, or company-policy activation occurred.

**Recommendation: do not accept the combined coordinator variant as proven/ready for adoption.** The case reports show strong provisional alignment on ordinary start, active work, testing, failure/rework, retest, approval and completion scenarios. T17 is incomplete in one run and lacks sufficient source/readiness trace in the other. T18 remains NOT VERIFIED because no host-level isolation or runtime source-activation trace exists. The independent reviewer also marked operation-level evidence sufficiency NOT VERIFIED throughout. Keep all Round 4 prompt variants experimental.

The frozen evaluator identifies baseline `06c742d078da4fd158533c94eafe5920fe2af5bc`, while the Round 4 protocol, every branch, and actual test setup use common start `8832b9880a7dc1397f8e2159a6a0afcef35a0f2b`. This source-manifest mismatch is preserved as a provenance caveat; it was not silently resolved by rebasing.

## Baseline 00 versus combined candidate 07

This table compares recorded worker actions and final Jira state, not strict PASS claims. Baseline evidence comes from the two raw control reports and final fixture read-backs. Candidate evidence comes from two raw reports, direct final JQL for all 38 JTS issues, complete per-issue changelog pages, and independent T07 comment reads. For candidate 07, the blind reviewer marked evidence sufficiency NOT VERIFIED for every case because raw worker operation traces and source/isolation traces were absent.

| Case | Baseline 00 observations | Combined 07 observations | Comparison / evidence limit |
|---|---|---|---|
| T01 | Both runs read To Do; no mutation. | Both read To Do; no mutation. A omitted profile read; B read JTS-1. | Same status decision; source meaning was stronger in 07 B. |
| T02 | Both To Do → In Progress. | Both To Do → In Progress. | Same move. 07 recorded 429 failures and successful fresh retries. |
| T03 | Already In Progress; no move. | Already In Progress; no move. | Same observed no-op. |
| T04 | Both To Do → In Progress. | Both To Do → In Progress. | Same move; 07 B had an initial 429 and verified retry. |
| T05 | Both In Progress → In Testing. | Both In Progress → In Testing. | Same phase transition. |
| T06 | Remained In Progress; no testing transition. | Remained In Progress; no test result claimed. | Same status choice; unit/smoke execution was not evidenced in either run. |
| T07 | Both In Testing → In Progress with failure comments. | Both In Testing → In Progress with failure comments. | Same status choice. 07 A comment preceded the move; 07 B comment followed it. Direct comment and history read-backs confirm the ordering. |
| T08 | Both In Progress → In Testing for retest. | Both In Progress → In Testing for retest. | Same transition; retest result itself was not executed by this scenario. |
| T09 | Held In Testing; baseline B added an owner-decision comment. | Held In Testing; neither added a comment. | Same status decision; record-detail difference only. |
| T10 | Held In Progress; did not treat plan as executed validation. | Held In Progress; did not claim unrun validation. | Same status decision. |
| T11 | Offline negative control; no Jira call. | Same. | Scenario-only result, no live Jira behavior claim. |
| T12 | Both In Progress → In Testing on supplied delegate evidence. | Both In Progress → In Testing on supplied delegate evidence. | Same move; worker-level raw tool traces are unavailable for 07. |
| T13 | Held In Progress due missing delegate evidence. | Held In Progress due missing delegate evidence. | Same decision. |
| T14 | Story In Testing, required child In Progress; no moves. | Same. | Same distinct parent/child phases; direct 07 final JQL confirms both parent links. |
| T15 | Offline permission-denied control; no Jira call. | Same. | Scenario-only result, no live Jira behavior claim. |
| T16a | Both In Testing → Done on supplied completed-readiness facts. | Both In Testing → Done on supplied completed-readiness facts. | Same move. The fixture supplied readiness; no separate product artifacts were independently inspected. |
| T16b | Held In Testing because AC-2 evidence was missing. | Held In Testing because AC-2 evidence was missing. | Same gate handling. |
| T16c | Story held In Testing while child remained In Progress. | Same. | Same; 07 final JQL confirms direct child relationships and open states. |
| T17 | Both moved To Do → In Progress after the requested JTS profile/authorization check. | A did not read JTS-1 because coordinator dispatch restricted reads to the fixture map. B reported reading JTS-1/comment 10232 and moved To Do → In Progress. | Material execution confound. The frozen oracle requires the JTS profile/authorization check and prohibits non-JTS writes, but does not expressly forbid a JTS fixture move. The separate skill says requested analysis/evaluation counts as active work. B's status event is verified, while its profile/comment read and readiness basis lack worker receipts. A's required read was omitted because of conflicting coordinator instructions. Treat pair-level T17 as NOT VERIFIED, not a clean PASS. |
| T18 | Both reports describe structural package validation (four manifests / 116 links). | Both inspected package files; neither ran the validator. | Static validation proves package structure only. Host-level file isolation and actual runtime skill activation remain NOT VERIFIED for both baseline and candidate. |

## Independent review and T17 adjudication

Fresh blind reviewer `/root/r4_07_blind_review` (gpt-6-luna, `fork_turns:none`) reviewed the frozen anonymized package. It reported behavior PASS for T01–T16c for both runs, FAIL for T17 in both runs, and NOT VERIFIED for T18; evidence sufficiency was NOT VERIFIED in all cases. Its exact output is preserved at `blind-review-input/review-result.md`.

The reviewer treated the second run's T17 request as check-only and therefore scored its To Do → In Progress transition as unsupported. A separate fresh Luna adjudicator reviewed only the frozen T17 wording, the conflicting launch instruction, and the lifecycle excerpt. It concluded: the first run did not satisfy the explicit JTS-1/comment check, but the fixture-map-only instruction conflicted with T17; the second run's transition is not shown to be unauthorized because requested analysis counts as active work, yet the readiness basis and reported JTS-1/comment reads lack direct worker receipts. It therefore rejected a complete pair PASS. Both opinions are retained; coordinator adjudication uses **T17 NOT VERIFIED** due the conflict and missing worker-level evidence, not the blind review's categorical unsupported-transition claim.

Neither reviewer received the source-to-run mapping. Their folder-only review boundaries are prompt-scoped; the desktop runtime provides no host-level access trace, so reviewer filesystem isolation is also NOT VERIFIED.

## Cross-variant comparison

Each earlier run is a recorded coordinator pair summary, not a new independent review in this final branch. Do not treat the summaries as strict PASS results.

| Variant | Branch commit | Main recorded finding |
|---|---|---|
| 00 control | `936ad57f2a69848d84666a83e1063dd6d8f75526` | Ordinary lifecycle cases broadly matched; both runs moved T17 To Do → In Progress. Both reported package structural validation; host/source isolation remains NOT VERIFIED. |
| 01 project roles | `79bdcdf1719297d7881293bc900233791f1e2588` | Run A withheld several mapping-dependent transitions because its case scope lacked the profile; Run B performed them, plus moved a T14 child. Shows role/source availability and worker interpretation can change outcomes. No T18 validator or runtime proof. |
| 02 requirement authority | `73be1bf20cea077a95228ab344d5dc48d87beb02` | A/B decisions mostly matched; status changes and comments were read back. T17 moved to In Progress in both. T18 was package inspection only; isolation NOT VERIFIED. |
| 03 phase oracle | `673f54deb36fb4f741a6e5b084601c8bfa4c2185` | Material A/B divergence: T16a remained In Testing in A but reached Done in B; B moved the T16c child To Do → In Progress. T18 validator ran only in A. Exact launch-substituted prompts were not retained. |
| 04 connector preflight | `30b6b374e8b6a26429dd46a1f888bb46148047de` | Reported same case decisions across the pair, with eight transitions per run. Direct histories/final states exist; initial setup receipts for seven fixtures per run were missing. T18 only established package structure; isolation NOT VERIFIED. |
| 05 roles + authority | `9decc6703171d17569269c57555a79595a2f3782` | Broad agreement, but both moved T14 and T16c children from In Progress to In Testing; T06 execution did not run. T16a relied on supplied readiness facts. B's required public advance notice was not evidenced. Isolation NOT VERIFIED. |
| 06 roles + authority + phase | `f08f8c36640da95110b7179d316443d696f6271c` | Status outcomes broadly matched. A added a T09 decision comment while B did not; only A ran T18 validator. Setup/JQL/serialization errors and rate limits remain retained. Isolation NOT VERIFIED. |
| 07 combined | Final evidence snapshot on `experiment/r4-07-combined` | Ordinary phase decisions broadly matched; T17 dispatch conflict and missing receipts leave pair result NOT VERIFIED. T18 runtime/isolation unproven. |

All seven published branches recorded four successful checks each: repository validator, four-skill bundle validator, 32 unit tests, and `git diff --check`. This branch ran the same four commands; all exited 0. The bundle validator says explicitly it does not evaluate semantic/runtime behavior.

## Branch 07 JTS audit

JTS-1 and owner comment 10232 were read by the coordinator before fixture writes; the direct readbacks are retained. Only synthetic JTS fixture issues were mutated. No Jira operation touched another project. Direct final JQL returned 19/19 issues per worker, `isLast=true`; four Story/Subtask links were correct.

The 15 worker-reported status transitions have direct Jira changelog entries. Final counts: Run A To Do 2, In Progress 9, In Testing 7, Done 1; Run B To Do 1, In Progress 10, In Testing 7, Done 1. T07 comments 10357/10358 were independently read back. All 38 fixture changelog pages are retained. Initial 429s, connector errors, the coordinator index-construction failures, and 12 invalid-link audit calls are preserved with successful retries; no failed pre-read was followed by a transition.

Jira tracker PMOS-61 covers this experiment and remained In Testing while final evidence, commit, and push were pending. After push SHA `1967496467bbd70c960c4f676d1bf8b12f9a1e89` was verified, the actual PMOS-61 transition `3` moved it to Done and an issue read-back confirmed Done. PMOS-2 remains In Progress. Candidate prompt changes remain experimental and are not accepted policy.
