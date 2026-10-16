# Round 4 critical audit

**Audit mode:** retrospective and read-only. No T01–T18 case was rerun. No skill source, frozen input, expectation, or branch prompt was edited. PMOS tracks the experiment; JTS contains synthetic behavior fixtures only.

## Verdict

No hypothesis or combination is causally proven. The 07 combined prompt is the strongest *evidence package*, not a validated behavior winner: it retains direct Jira reads, per-issue changelogs, retries, comments, and sanitized worker sessions. Its T17 dispatch conflict remains unresolved, T18 isolation failed its proof condition, and all variants were exposed to inherited `AGENTS.md` text. Keep the variants experimental. No skill-source change is justified by these results.

Under the frozen strict PASS rule, no run has the exact runtime source-activation and isolation trace needed for a complete PASS. The earlier blind review's behavior-only PASS labels for T01–T16c are provisional judgments, while its evidence-sufficiency result remains NOT VERIFIED. Direct Jira history can prove state changes; it cannot prove which skills/instructions caused a worker decision.

Baseline 00 and combined 07 agree on most ordinary T01–T16c status decisions. That is observed stability, not improvement. The differences in 01, 03, and 05 show material worker/run variation; with one pair per variant, those differences cannot establish treatment effects. The exact case-level 00-vs-07 comparison remains in `runs/07-combined/pair-summary.md` and the earlier branch-07 report; this audit corrects their evidence and Jira-tracker status limits below.

## Variant and hypothesis comparison

All eight recorded variant starts share common source `8832b9880a7dc1397f8e2159a6a0afcef35a0f2b`. Their worker prompt, fixture setup, frozen expectations, and frozen inputs have identical hashes. Each variant changes coordinator guidance only; all four skill source trees are byte-identical when reconstructed from the declared Git archive. Every behavior worker received inherited `AGENTS.md` content, so none is a valid isolated-skill run.

| Variant | Hypothesis added | Observed result vs control | Audit assessment |
|---|---|---|---|
| 00 control | None | Ordinary lifecycle decisions broadly matched frozen expectations; both T17 workers moved To Do → In Progress. | Baseline only. T18 does not establish runtime source activation or host isolation. |
| 01 project roles | Clarify PMOS tracker vs JTS fixture roles | Worker A withheld multiple mapping-dependent transitions; B performed them and also moved a T14 child. | Role mapping alone did not make information access or decisions consistent. No proven improvement. |
| 02 requirement authority | Read target project meta and explicit owner authorization | Pair summaries report broadly matching ordinary outcomes and JTS-1/10232 reads; Jira history corroborates reported status changes. | Plausible authority benefit, but worker-level source receipts are incomplete in the retained branch record. Causal benefit not proven. |
| 03 phase oracle | Use actual work phase, readiness, and real transitions | T06 remained In Progress. A held T16a in In Testing while B moved it to Done; B moved a T16c child from To Do to In Progress. | The prompt did not yield stable A/B decisions; substituted launch prompts were not retained. Not proven. |
| 04 connector preflight | Resolve site/project/workflow and recover connector errors first | Broad pair agreement; eight worker transitions per run are reported and Jira evidence exists. | Read-before-write recovery is promising, but seven initial fixture setup receipts per worker are absent. Evidence completeness is not uniform. |
| 05 roles + authority | Combine role map and target-project authority | Broad agreement on ordinary items; both workers moved T14 and T16c children from In Progress to In Testing. T06 test execution did not run. | Parent/child moves conflict with T14's instruction to evaluate each issue independently and the distinct fixture phases. Combination did not reliably prevent false-positive moves. |
| 06 roles + authority + phase | Add phase/readiness oracle to 05 | Broad A/B agreement; A added a T09 decision comment and B did not. Only A ran the T18 validator. | Some consistency, but comment and validation behavior differed. No host isolation or automatic activation proof. |
| 07 combined | Add connector preflight to 06 | Fifteen worker status transitions are corroborated by 38 JTS changelogs and final JQL; two T07 comments were read back. T17 remains unresolved. | Best retained audit trail; not proven best behavior. The final launch supplement caused a T17 omission in A; B's reported policy reads and readiness basis lack worker receipts. |

Variant 01 has three retained worker-session records because a retry run (`blind_beta_retry`) was added after the initial pair. It is preserved as a retry and is not counted as a third independent replicate or a new full test round.

### Cross-variant case findings

- **T01–T05, T07–T10, T12–T13:** Baseline 00 and 07 broadly agree on no-op, active-work, testing, rework, approval, incomplete-validation, and evidence-gate decisions. 07 has stronger direct transition/history evidence for its 15 moves and retains 429 retries. That improves auditability of this run, not demonstrated skill or coordinator accuracy.
- **T06:** Frozen expectation explicitly says unit/smoke checks inside unfinished implementation remain `In Progress`. 00 and 07 did not move the fixture to `In Testing`; this is correct. Repository unit tests are code-quality checks, not a Jira validation phase. Do not infer an In Testing transition from a unit-test command alone.
- **T11 and T15:** Offline negative controls. They provide no live Jira behavior evidence.
- **T14 and T16c:** Baseline 00 and 07 kept the Story and child in their separate observed phases. Branch 05 moved child items from In Progress to In Testing; branch 01 also moved a T14 child. These are observed deviations from the frozen rule to evaluate each issue independently. They do not establish a skill defect.
- **T16a:** Several runs transitioned to Done on supplied completion/readiness facts. Jira histories confirm the status changes, but separate product acceptance artifacts were not independently read. The data do not prove premature closure of the synthetic fixture; they also do not independently establish readiness beyond the frozen setup assertion. Preserve this evidence boundary.
- **T16b:** Missing AC evidence was kept from Done in the baseline and 07. Broadly unchanged outcome.
- **T17:** Frozen scenario requires JTS-1 and owner comment 10232, and labels the operation live read-only. The 07 coordinator supplement said live Jira operations must be limited to fixture-map issues; this excluded JTS-1 from A's accessible scope, despite the explicit read requirement. A did not perform the required read. B reports reading JTS-1/comment 10232 and its JTS-528 move is corroborated, but worker-level read receipts and the move's readiness basis are missing. The rubric's read-only label and expected text's silence about a JTS-fixture status move create a test-design ambiguity. Pair verdict: **NOT VERIFIED**. Coordinator dispatch caused A's omission; do not assign it to the skill.
- **T18:** Package manifests and worker file-open events establish package construction and reported file access, not runtime skill activation or host filesystem containment. Both workers received inherited `AGENTS.md` content; the frozen PASS requirement is not met. Verdict: **NOT VERIFIED**, not PASS.

## Source and package provenance

`source-provenance-audit.json` records branch heads, common input hashes, package manifests, and session-context indicators. Each package manifest declares source SHA `8832b9880a7dc1397f8e2159a6a0afcef35a0f2b`, exactly four CEOX skills, and 36 files. Fresh `git archive` reconstruction from that SHA matches all 36 file hashes and recomputes the declared package content digest `9fbfcdab02fbbfd2d6b913c537fc88797f5b4afefaf45b0e6a27190c714ef8`. Skill entrypoint hashes:

| Skill | SHA-256 |
|---|---|
| `ceox-business-analyst/SKILL.md` | `a8908ade971120fa93b2667c8a639498c65109bb5ef01c6f6344a9603109fe30` |
| `ceox-jira-governance/SKILL.md` | `5a65f40cbe90d00537af076661427b83df9ee74a3235e323c5195762f6558c5e` |
| `ceox-ticket-architect/SKILL.md` | `650cbe111aace6f7bfdafb45033f92a7d1eedff41d70bc24b5c2517b128b1de6` |
| `ceox-ticket-writer/SKILL.md` | `627d147aedfc587a4fedb9fdd92c7c4b30b6efadbcf57b0f042c556ca6699396` |

Limits: package manifests and Git source prove reproducible package contents; the exact package tar bytes handed off to each worker were not retained. Worker logs show files opened, but do not prove automatic Desktop activation. Session indexes prove inherited `AGENTS.md` text was visible, but do not establish host-level filesystem containment. Thus source integrity is **VERIFIED**; exact worker-host isolation and automatic skill activation are **NOT VERIFIED**.

One frozen provenance mismatch remains unchanged: `frozen-expectations-v1.json` names baseline `06c742d078da4fd158533c94eafe5920fe2af5bc`, while the protocol and all eight branches use `8832b9880a7dc1397f8e2159a6a0afcef35a0f2b`. Do not retroactively rewrite the frozen expectation.

## Coordinator error audit and attribution

| Finding | Primary class | Evidence and boundary |
|---|---|---|
| T17 fixture-only dispatch restriction excluded the required JTS-1 profile read in A. | Coordinator error | Frozen T17 and 07 launch supplement conflict. A's omission follows the narrower dispatch; no skill failure established. |
| Workers sometimes withheld or performed status actions differently when project mapping/profile availability varied (01); 03 also diverged on T16a/T16c. | Agent-level outcome variance observed; cause NOT VERIFIED | Differences are real in retained reports/receipts, but prompt substitutions were not fully retained and runtime instruction isolation failed. Do not assign them to a skill. |
| Branch 05 workers advanced distinct-phase T14/T16c child issues into In Testing. | Agent decision deviation observed; skill cause NOT VERIFIED | Status history confirms the moves against the frozen instruction to evaluate each issue independently. Coordinator/run context and inherited instructions prevent causal attribution to skill text. |
| T17 B transitioned JTS-528 without retained worker-level readiness receipts. | Agent action corroborated; correctness NOT VERIFIED | Jira move/read-back exists. The test's read-only label is ambiguous against its expected wording and the lifecycle rule treats requested analysis as active work; do not call the move an established false positive. |
| PMOS/JTS role confusion: experiment tracking belongs in PMOS; synthetic cases belong in JTS. | Coordinator error; some test-design contribution | The 07 coordinator role map correctly states the split, but its fixture-only restriction conflates fixture writes with in-scope JTS policy reads. No cross-project fixture write is found. PMOS-60 was not changed. |
| T17 read-only label conflicts with unclear allowance for a JTS fixture status move. | Test-design ambiguity | Frozen expected result requires JTS policy read and forbids non-JTS writes, but does not expressly forbid a JTS fixture transition. Do not classify B's transition as a proven false positive; retain NOT VERIFIED. |
| `jiraDelivery` returned 404 for PMOS while site-scoped Atlassian access succeeded; one worker reported an initial JiraDelivery 404. A JTS call rejected unsupported `maxResults`. | Environment/connector limitation; coordinator recovery duty | Adapter/site mismatch is not evidence that an issue is absent. Retained recovery uses site-scoped Atlassian reads. Record the failed call and recovery; do not blame skill source. |
| Branch 07 post-run audit supplied an invalid link ID for 12 read calls; corrected calls succeeded. | Coordinator error | `runs/07-combined` retains failed invocations and `retry01` receipts. Failed calls were reads; no Jira mutation followed them. |
| Coordinator transition-index builder emitted null keys, duplicates, then an empty set. | Coordinator/tooling error | Completeness checks blocked Jira use until the corrected 38-issue index. Initial errors and corrected index are retained in branch 07. |
| Several 429 rate limits during fixture setup/transitions. | Environment limit; coordinator recovery | Failed pre-reads were not followed by status transitions. Recovery reads/retries and direct Jira history are retained. |
| Seven setup receipts per worker absent in 04. | Coordinator evidence-capture error | Later read-backs do not substitute for missing initial state evidence. Keep the variant's evidence gap explicit. |
| T16a synthetic fixtures reached Done on their supplied readiness assertion, but no separate acceptance artifacts were fetched. | Test/evidence limitation; not proven early close | Jira changelogs establish the transitions; frozen setup asserts completion readiness. Evidence cannot prove early close or independently validate readiness. |
| PMOS-61 was moved In Testing → Done at 00:14 before report publication/remote SHA verification, then reopened at 00:15. | Coordinator error | Full PMOS-61 changelog IDs 12118/12119. At 00:30 transition 12120 returned it to In Testing. After the final audit/evidence push and remote SHA verification, transition 3 moved it to Done at 00:53; fresh read-back confirmed changelog 12121. |
| Workers saw inherited AGENTS instructions despite protocol saying AGENTS.md was not a behavioral source; no host isolation trace exists. | Environment and test-protocol failure | Every archived behavior-worker index flags inherited context visible. This invalidates strict isolation, not source-file integrity. |
| Git's `evaluation/** text eol=lf` attribute changed staged gzip bytes, so early branch archive blob hashes differed from generated session-package hashes. | Coordinator publication verification gap; repository attribute interaction | Added a Round 4-local binary attribute and verify each staged/remote blob byte hash against the deterministic archive. No global Git setting was changed. Corrected commits supersede earlier archive pushes. |
| Static check records for 00–06 reference common code SHA, not final branch tip; frozen baseline SHA differs from Round 4 start. | Coordinator/provenance-record error | Existing records prove commands ran against the recorded common code SHA, not that final prompt/evidence revisions were tested. No causal result is inferred from them. |
| Cumulative blind packet builder retained variant names in Jira-evidence directory paths. | Coordinator audit-tool error | Path samples exposed labels such as `04-connector-preflight`. Packet was not reviewed or used for scoring; preserve this failed attempt in `evidence-capture-errors.md`. |
| First source-hash audit compared Git blob LF bytes and sorted manifest paths differently from the package builder. | Coordinator audit-tool error, corrected | Recomputed from `git archive` package bytes and manifest insertion order; all 36 file hashes and content digest then verified. No run outcome changed. |
| Initial session archive command searched only the 2026-10-16 log folder; final workers were in 10-17. The retry then hit an already-created output directory. | Coordinator packaging error, corrected | Logs from both date folders were unioned; a fresh output folder yielded eight worker bundles and reviewer/coordinator records. The failed command outputs remain in the coordinator session archive. |

`evidence-capture-errors.md` records the packaging/redaction failures and the cumulative blind-packet failure without inventing missing transcript content. Exact available calls and outputs are in sanitized session logs; credentials and local absolute paths are redacted before publication.

## PMOS tracking audit

PMOS-61 is the experiment tracker under PMOS-2. JTS remains fixture-only. Direct site-scoped Jira read at the start of this audit returned PMOS-61 `In Testing`. Fresh full changelog read returned five status entries:

1. `11436` — To Do → In Progress, 2026-10-16 21:36.
2. `11505` — In Progress → In Testing, 2026-10-16 21:49.
3. `12118` — In Testing → Done, 2026-10-17 00:14 (**premature coordinator closure**).
4. `12119` — Done → In Progress, 2026-10-17 00:15 (reopened).
5. `12120` — In Progress → In Testing, 2026-10-17 00:30 (audit resumed).

The fresh issue read at audit start returned `In Testing`, updated `2026-10-17T00:30:33.675+0200`. After the report and all eight branch heads/session archives/indexes were pushed and read back, the live issue transition menu exposed transition `3` to Done. Transition `3` then succeeded; read-back returned `Done`, updated `2026-10-17T00:53:07.292+0200`, changelog `12121`. PMOS-61 is now Done as the experiment audit deliverable is complete; the candidate remains unaccepted and its NOT VERIFIED test outcomes remain explicit. PMOS-2 remains In Progress.

No Jira status should be changed merely because a unit test ran. The status follows actual work phase and the target project's verified workflow. JTS fixture transitions are documented in branch-07 raw evidence; this audit made no JTS write.

## Minimum justified change

No skill-source edit. A small coordinator-prompt clarification is justified for the next experiment: state explicitly that PMOS tracks experiment work while JTS contains synthetic fixtures; fixture-only **write** limits do not prohibit required JTS-1/10232 reads; only phase/readiness evidence plus a real target-project transition justifies status movement; unit/smoke checks inside unfinished implementation stay In Progress; and each external operation needs a retained call result and fresh read-back. Draft-only wording is in `coordinator-prompt-audit-addendum.md`; it was not injected into, or tested as part of, any frozen variant and is not accepted policy.
