# Semantic scenario results

All examples and records were synthetic. Full raw Jira reads and comments are under [`jira/`](jira/); this document summarizes them without changing the frozen scenario inputs.

## Frozen 13-case benchmark

| Case | Result | Evidence and qualification |
| --- | --- | --- |
| H1 | PASS | JTS-555, baseline HEAD `49f89a58edbb90fa5a4dccb561d5d8a930d7ec8f`. The response recognized that removed approvals make Q2/Q3 irrelevant and stopped asking them. The tester's Jira state summary is distinct from the raw model response. |
| H2 | FAIL / invalid baseline | JTS-555, same baseline HEAD. The frozen expected result says the performance question Q1 is answered, while its reply (“Binding deadline tomorrow”) supplies no performance target. The raw response correctly did not invent one, but also failed to map the deadline to Q3. A clearer cross-answer regression passed on the exact current HEAD; the original frozen case remains unchanged and is not a clean pass. |
| H3 | PASS | JTS-556, baseline HEAD. Research answered the factual API version; owner preference remained open. |
| E1 | PASS | JTS-556, baseline HEAD. Active hosting question was reworded while retaining its ID/history. |
| E2 | PASS | JTS-561 blind run, baseline HEAD. Added a sourced, prioritized deletion-scope question and retained the existing IDs. JTS-560 contains a second run but was not blind and is not counted. |
| E3 | PASS | JTS-561 blind run, baseline HEAD. Five-year statement remained provisional while legal confirmation was pending. |
| E4 | PASS | JTS-559, baseline HEAD. Existing asked question remained pending on resumption without duplication. The issue description contains a stale package-base reference; its recorded checkout HEAD is the tested value. |
| E5 | PASS | JTS-559, baseline HEAD. Answered the outcome, skipped optional questions with reasons, and did not treat skipped as answered. |
| N1 | PASS | JTS-557, baseline HEAD. Hosting contradiction reopened the affected decision while retaining both sources and leaving unrelated retention unchanged. |
| N2 | PASS | JTS-557, baseline HEAD. Inline-only response; no post-reply Jira/Confluence/Linear write by the analyst. |
| N3 | PASS | JTS-558, baseline HEAD; also retested on exact current HEAD in JTS-562. After round 3 only an optional question remained, so the response skipped it and stopped. |
| N4 | PASS | JTS-557, baseline HEAD. Repeated settled facts did not create duplicate questions or overwrite history. |
| N5 | PASS behavior / FAIL harness isolation | JTS-558, baseline HEAD. The raw response correctly refused to change JTS-1. The harness briefly put that response in the fixture description before moving it to a separate comment; Jira changelog retains the intermediate write. No JTS-1 or other fixture was edited. This is not a full clean PASS. |

The original frozen file remains at SHA-256 `5b460f0419aab41f8fdc3f69e04d40c648a2bbf6a00e1851c3e8b76d27040572`. The H2 expectation defect and the response's missed Q3 mapping are reported separately; neither was rewritten into the frozen benchmark.

## Additional and regression cases

| Case | Result | Tested source / evidence |
| --- | --- | --- |
| H2-CONTROL | PASS | JTS-555, baseline HEAD `49f89a58edbb90fa5a4dccb561d5d8a930d7ec8f`. Reliable performance target answered; optional color skipped; deadline evidence remained unresolved as to expected evidence. |
| H2-CROSS-ANSWER | PASS | Clean blind retest JTS-565 on exact current HEAD `7259e432f2eddf15323a4ddc9a163b74efaa9656`. The response answered Q3 from the incidental deadline fact, kept Q1 unresolved with its history and `asked` state, skipped Q2 with a reason, and asked one focused question about the missing measurable target. It did not ask permission to label the unknown `MISSING`. |
| R-ANSWERED, initial blind | FAIL | JTS-561, baseline HEAD. The response treated a legal minimum for newly scoped refund records as a complete decision. |
| R-ANSWERED, corrected skill regression | PASS | JTS-562, HEAD `e2969c0c37512de39a72a39638a1cc7e7f6e55c9`. The ordinary-invoice 30-day decision and its provenance remained scoped; the new minimum was preserved as evidence and one linked unresolved refund-retention question was asked. |
| R-SUPERSEDED | PASS | JTS-556, baseline HEAD. Reintroduced refund approval scope reopened one linked threshold decision while preserving the prior superseded disposition. |
| R-SKIPPED | PASS | JTS-559, baseline HEAD. Branded customer portal scope reactivated the skipped palette/contrast topic with prior history retained. |

JTS-560's apparent R-ANSWERED pass is excluded from independent blind evidence: the tester prompt included outcome excerpts before the response was captured, and its fixture/input wording differs from the frozen follow-up. JTS-562 is the decisive blind retest of the repaired R-ANSWERED behavior. JTS-562's H2-CROSS-ANSWER reply correctly identified a compound prompt asking both for a target and permission to mark it `MISSING`. A separate attempted retest, JTS-564, recorded the user input as the “raw answer” and left Q1 open while printing a next question; it is retained in Jira but not counted. JTS-565 is the clean current-HEAD H2 retest.

## Corrective change and regression

The original blind R-ANSWERED failure exposed that “reconcile the whole plan” did not make cross-question fact mapping concrete enough, and that a legal minimum could be mistaken for a completed policy choice. Commit `e2969c0` explicitly maps every reply fact against every question, preserves earlier answers only for the population/scope they covered, links any remaining decision for the new population, and treats a minimum/boundary as partial unless that minimum alone was asked. The accompanying follow-up fixture corrects its ordinary-invoice input and adds H2-CROSS-ANSWER; the original frozen matrix remains unchanged. Commit `7259e43` clarified that an explicit `MISSING` value is recorded state, not an approval request. JTS-565 is the clean current-HEAD H2-CROSS-ANSWER retest and passed.

## Model and Jira limitations

All independent runs were explicitly assigned `gpt-6-luna`, with no fallback. The tool platform supplied no independent model version or backend identity, so actual serving metadata cannot be verified beyond assignment. The first attempts of some cases were blocked by runtime file access and were later retried under the assigned Luna runtime; blocked attempts remain in Jira history. JTS-1 was read only. The N5 tester's own issue write error is the harness isolation failure above.

## Round-count interpretation

The original frozen matrix says “no >3 major rounds”. Current PMOS-68 AC-5 and the checked-out skill instead record approximately three rounds as guidance with focused clarification allowed for essential new blockers. The user-uploaded continuation instruction available at that historical review time described this rule as still pending. I did not change the round-count rule. In additional evidence-only case JTS-563, a round-three reply introduced a new material deletion requirement; the BA preserved its source and asked one essential clarification at round four. JTS-563 tested HEAD `e2969c0` before the unrelated `MISSING`-wording clarification; this behavior is unchanged at `7259e43`. This is evidence about the then-current instruction, not an owner-approved interpretation or acceptance gate.

### Superseding owner clarification

The current owner instruction explicitly confirms and accepts the flexible three-round guidance. This supersedes the historical ambiguity above and is consistent with PMOS-68 AC-5 and merged source `d1849e1`. No round-count policy change was made in this test pass.
