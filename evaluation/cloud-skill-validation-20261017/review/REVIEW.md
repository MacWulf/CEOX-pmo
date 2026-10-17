# Descriptive comparison of prior evaluations

**Independent first-phase score:** `/tmp/ceox-cloud-skill-validation-20261017/reviewer/score-before-comparison.md`  
**SHA-256 of frozen first-phase score:** `1b6ff71daf6b1c9c6426603864eda435fac16133ccb76577e633c1dec6444c56`  
**Current validation source:** `8832b9880a7dc1397f8e2159a6a0afcef35a0f2b` (36-file CEOX package).  
**Compared reports:** Round 4 final report and critical audit; AGENTS cleanup / isolation final report. No Jira or skill changes were made.

## Comparison

The first-phase score and the two earlier reports reach a similar causal conclusion: the retained evidence does not establish a skill-caused defect or a causal winner, and automatic activation / runtime isolation remain **NOT VERIFIED**. The Round 4 critical audit calls strict behavior PASS unestablished and treats earlier behavior-only PASS labels as provisional. My case PASS ratings are deliberately narrower observations of recorded Jira behavior under the frozen rubric; they do not assert automatic skill activation, skill causality, production QA, or strict isolated-skill PASS. A1/A2’s unit-test distinction is **NOT VERIFIED** in my score because their exact prompts leaked that interpretation; A3 is a limited unprimed synthetic workflow-control observation.

### Round 4

Round 4 reports all eight variants on source `8832b9880a7dc1397f8e2159a6a0afcef35a0f2b`, as in this validation. That shared SHA is useful provenance, but does not make the runs controlled pairs. Round 4 varied coordinator guidance across branches 00–07 and used its T01–T18 fixtures, prompts, expected outcomes, worker runs and evidence collection. This validation used six fresh workers with A1/A2 lifecycle, A3 lifecycle follow-up, B1/B2 requirements, and C1/C2 governance scenarios; it had different exact prompts, fixtures, synthetic approvals/retests and connector receipts. The Round 4 audit additionally describes a T17 dispatch conflict and a T18 isolation probe; these are not the same cases as the current packet’s A/B/C matrix.

Runtime evidence also differs. Round 4’s audit says every worker saw inherited `AGENTS.md` content. The current packet does not establish host isolation either: A1 disclosed filename exposure and B1’s nested clone temporarily contained a copy of root `AGENTS.md`, while the coordinator observed no automatic CEOX activation. These facts support the same NOT VERIFIED limitation, but do not permit a direct claim that one run had better isolation than the other. Round 4 reports stronger corroboration for its own transition set (38 JTS changelogs and final JQL); this packet has its own raw receipts and case-specific Jira reads/changelogs, with different connector gaps.

### AGENTS cleanup / isolation report

That report describes a different candidate source and package: source commit `148b4bf844a39c9b0d05ec0d02da894b3c3efef0`, based on `06c742d078da4fd158533c94eafe5920fe2af5bc`, with 34 files. It explicitly says four skill entrypoints and two references changed relative to Round 4’s `8832...` source. It used two workers and lifecycle/scope fixtures (JTS-531–533), including a skipped frozen checkpoint, an unsupported `Out` clause, and a coordinator mistake treating its own message as owner approval. The current six-worker validation uses the 36-file `8832...` source and different requirements/governance fixtures; no same-prompt/same-runtime/same-permission pairing isolates the effect of removing root `AGENTS.md`.

The prior report’s workers received inherited `AGENTS.md` instructions and its authors therefore leave isolation unverified. The current packet also cannot prove isolation or automatic activation. Both reports attribute observed failures to coordinator/test setup or agent execution where supported, rather than claiming a proven skill defect. The shared conclusion is descriptive only: removing or separating repository guidance in one run did not itself prove what the runtime loaded or used.

## Limits and disposition

These are not controlled A/B comparisons. Source differs between this validation and the AGENTS cleanup report; prompts, task scenarios, fixtures, agent count, runtime/session evidence and collection methods differ across the reports. Even Round 4’s identical source SHA does not control those other variables. The earlier reports are context, not a correction to the independently frozen raw-evidence score. I found no raw-evidence correction that justifies changing that score, and it remains unchanged at the SHA above.

The prior reports’ broader process recommendations—retain coordinator/test-harness fixes, require source/profile reads, preserve operation receipts and use actual project-owner decisions for real approval gates—are consistent with the attribution and evidence boundaries recorded in the frozen score. They do not authorize skill changes or policy acceptance.
