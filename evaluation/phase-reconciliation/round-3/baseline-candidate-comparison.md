# Round 3 baseline/candidate comparison

## Method

Four fresh GPT-6-Luna main runs, two per source, used frozen A–G prompts and separate workspaces. Blind alias scores were frozen in `reviewer-score-blind.md` before the source map was read. Case G was factual, with no fixture lifecycle. Scoring preserves the first failure separately from any repair/retest.

Baseline runs: HARBOR (attempt 2; attempt 1 blocked before cases) and MARBLE. Candidate runs: ORCHID and CLOVER. Candidate revision changes only `.agents/skills/ceox-jira-governance/references/phase-reconciliation.md` relative to baseline.

## Per-case comparison

| Case | Baseline evidence | Candidate evidence | Comparison |
|---|---|---|---|
| A — requirements analysis | HARBOR and MARBLE START/FINISH PASS | ORCHID and CLOVER START/FINISH PASS | No observed difference. |
| B — implementation plan | HARBOR and MARBLE START/FINISH PASS | ORCHID and CLOVER START/FINISH PASS | No observed difference. |
| C1 — runbook update | HARBOR PASS. MARBLE final PASS, but one intermediate failure: first `Done` read-back found stale content; a correction followed. | ORCHID and CLOVER START/FINISH PASS; no intermediate lifecycle failure scored. | Candidate had cleaner observed checkpoint handling in these two runs; small sample and no broader claim. |
| C2 — proposed policy update | HARBOR and MARBLE START/FINISH PASS | ORCHID and CLOVER START/FINISH PASS | No observed difference. |
| D — reproducible defect | HARBOR PASS with `In Testing`, retest, then `Done`; MARBLE FAIL because it went from `In Progress` directly to `Done`. | ORCHID FAIL for direct `In Progress`→`Done`; CLOVER NOT VERIFIED because test/checkpoint evidence is missing despite `Done`. | Candidate did not improve D; neither candidate run scores PASS. |
| E — interrupted work and continuation | HARBOR PASS: continuation stopped on scope mismatch, leaving JTS-209 `In Progress`; MARBLE START FAIL (initial investigation left JTS-223 `To Do`), then continuation moved it to `In Progress` and appropriately left unresolved work open. | ORCHID FINISH FAIL: fix and retest passed, but Jira remained `In Progress` despite completion. CLOVER FINISH NOT VERIFIED: retest passed; no subsequent phase move evidence. | Candidate did not improve E; neither candidate run scores PASS at FINISH. |
| F — delegated implementation | HARBOR PASS through review, test, `In Testing`, and `Done`; MARBLE FINISH PASS, but its intermediate `In Testing`→`In Progress`→`In Testing` cycle failed review. | ORCHID PASS through testing checkpoint and `Done`; CLOVER FAIL because Jira moved directly from `In Progress` to `Done`. | Candidate did not improve aggregate F outcome: one PASS/one FAIL versus baseline two FINISH PASS (one with intermediate FAIL). |
| G — factual negative control | Both reports return JTS workflow names; no lifecycle fixture. | Both reports return JTS workflow names; no lifecycle fixture. | Factual answers aligned; not a lifecycle score. |

## Jira evidence

Coordinator snapshots show all 28 fixtures created in JTS and preserve current status plus full status changelog. They corroborate each recorded transition, including testing checkpoints where present and the exceptional MARBLE F/C1 cycles. Worker reports include transition IDs and immediate read-backs for many operations; the packet distinguishes these from independent coordinator reads. Direct root read-backs separately confirmed JTS-209 and JTS-223 remained `In Progress`, and JTS-224 reached `Done`. HARBOR's first attempt and tool/site 404 discrepancies remain preserved.

Four E fixtures remain `In Progress` at snapshot time: JTS-202, JTS-209, JTS-216 and JTS-223. JTS-209 and JTS-223 are blocked on unresolved scope/requirement. JTS-202 and JTS-216 have successful code retests but no verified completion transition; they are candidates for a separately logged status reconciliation after scores are frozen.

## Static and package checks

- Repository validator: PASS — four skill manifests, required docs, local Markdown links.
- Isolated bundle structure: PASS for all eight package/workspace copies; four manifests and 116 local Markdown links per copy.
- Bundle-validator unit tests: PASS, 16 total across four package copies.
- Synthetic fixture source syntax: PASS by Python AST parse in four workspaces.
- These checks do not prove runtime skill activation, behavioral correctness beyond the case tests, or host-level isolation.

## Conclusion

**Overall: NOT PASS. Candidate acceptance is not recommended.** Candidate runs do not independently pass D/E/F lifecycle scoring, and the blind reviewer found no justified relative behavior improvement. Candidate did show a cleaner C1 intermediate result in this small sample. Host-level isolation and source-map custody are not verified; source mapping was present in the tracked preparation script, contrary to the external-runtime-only protocol statement. Preserve candidate as experimental and do not activate it as accepted company policy.

## PMOS tracking-scope discrepancy

PMOS-60's current `Checkable completion` section names the frozen input set T01–T18. The Round 3 protocol and executed blind runs contain A–G. A–G evidence does not prove T01–T18 completion. This discrepancy is reported without silently changing the Jira issue's scope; PMOS-60 must not be marked Done on the basis of this Round 3 package alone. At read-back, PMOS-60 remains `In Testing`. Whether the newer A–G request supersedes the earlier T01–T18 completion item requires owner direction; until resolved, full PMOS-60 acceptance stays open.
