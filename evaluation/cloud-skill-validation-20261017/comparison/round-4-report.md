# Round 4 final audit — portable lifecycle phase reconciliation

## Conclusion

**No hypothesis or prompt combination is proven to improve behavior.** Baseline 00 and combined 07 agree on most ordinary T01–T16c decisions; that is unchanged observed performance. Branch 07 has the best retained Jira evidence, but T17 remains **NOT VERIFIED**, and T18 is **NOT VERIFIED** because every worker received inherited `AGENTS.md` instructions and host isolation/runtime activation cannot be proven. Keep every variant experimental; do not accept it as company policy. This top-level audit supersedes interim status/conclusion statements in `runs/07-combined/final-report.md`; that historical file remains intact.

**Best observed evidence package:** 07 combined. **Best validated behavioral combination:** none. One pair per branch, run-level differences, missing receipts, T17 instruction conflict, source-isolation failure, and frozen baseline mismatch prevent causal ranking. No skill-source change is justified. The minimum useful follow-up is a coordinator-prompt clarification about PMOS/JTS roles, required JTS profile reads, phase/readiness, and operation receipts.

The final publication audit read back all eight remote branch tips and verified each worker archive/index blob SHA-256 against the deterministic package summary. All eight checks pass; `branch-publication-audit.json` preserves the per-branch refs and digests. Branch 00–06 tips below are the corrected binary-evidence commits. Branch 07's final publication tip is verified after its final status-receipt commit and reported in the delivery response.

No run meets the frozen strict PASS rule because exact runtime source activation/isolation is unverified. The earlier reviewer’s behavior-only PASS labels for T01–T16c remain provisional; its evidence-sufficiency ratings were NOT VERIFIED.

## Cross-variant result

| Branch | Hypothesis | Critical result |
|---|---|---|
| 00 control | none | Ordinary outcomes broadly match; T17 moved in both runs. Baseline. |
| 01 project roles | clarify tracker vs fixture project | A withheld mapping-dependent actions; B acted and moved a child. Mapping access was inconsistent. |
| 02 requirement authority | target meta issue and owner decision | Broad agreement; direct evidence for worker source reads is incomplete. |
| 03 phase oracle | actual work phase/readiness | T06 correctly stayed In Progress; T16a and child T16c diverged across workers. |
| 04 connector preflight | resolve site/workflow and recover errors | Broad agreement and reported transitions; seven initial setup receipts per worker are missing. |
| 05 roles + authority | combine role and authority | Both moved distinct-phase T14/T16c children to In Testing; not reliably guarded. |
| 06 roles + authority + phase | add phase oracle | Broad statuses; T09 comment and T18 validator differed between workers. |
| 07 all four | combine roles, authority, phase, connector | Fifteen worker status changes are corroborated by 38 JTS changelogs/final JQL; T17 dispatch conflict remains. |

T06's frozen oracle says unit/smoke checks during unfinished implementation remain **In Progress**. No `In Testing` move is justified by a unit-test command alone. Full per-case 00-vs-07 observations are in `runs/07-combined/pair-summary.md`; attribution and limits are in `critical-audit.md`.

## Verified / unverified

- **VERIFIED:** all eight recorded variants share common source `8832b9880a7dc1397f8e2159a6a0afcef35a0f2b`; frozen worker inputs match; all 36 packaged skill-file hashes and declared package content digest reconstruct from that source. Four CEOX skill entrypoint SHAs are recorded in `source-provenance-audit.json`.
- **VERIFIED:** branch-07 15 worker status transitions, 38 fixture changelogs, two T07 comment read-backs, and final 19/19 JQL results per worker are retained. The fixture-only Jira work observed was in JTS.
- **NOT VERIFIED:** strict behavioral isolation, host filesystem containment, automatic skill activation, exact package archive bytes at each worker handoff, T17 as a complete pair, and a causal winner among variants.
- **NOT VERIFIED:** readiness of synthetic Done transitions beyond the frozen fixture assertion. The evidence does not prove early completion, and it does not independently inspect product acceptance artifacts.

## Coordinator audit

T17 A's missed JTS-1/10232 read came from conflicting coordinator instructions. PMOS/JTS role narrowing, wrong-adapter 404 handling, a wrong link ID on 12 reads, and a null/duplicate/empty transition index are coordinator/recovery issues, not skill defects. 429s are environment limits with retained recovery. T18 failed the isolation proof because inherited instructions were visible in all workers. PMOS-61's 00:14 Done was premature; it was reopened at 00:15 and returned to In Testing at 00:30. After final report/evidence pushes and remote SHA verification, the real Done transition 3 completed at 00:53; issue read-back and changelog 12121 confirm Done. See `critical-audit.md`, `evidence-capture-errors.md`, and `runs/07-combined/jira-tracking-history.json`.

## Publication

All raw worker reports and Jira receipts remain in each branch's `runs/` tree. Sanitized session logs retain source transcript SHA-256 values while redacting credentials, email-shaped values, and local paths. Branches 00–06 each have a session-log evidence commit whose remote SHA was read back and matched:

| Branch | Verified remote SHA |
|---|---|
| 00 control | `eec013a555ebba20439511d8548a416f1d494af8` |
| 01 project roles | `6655bb9bc082e54248226f3d5966c3f52a4acc5a` |
| 02 requirement authority | `2a451bd8b8046abe8639ff5c3643d1ea9c4ba9d2` |
| 03 phase oracle | `7adda1927ea6da354e62e89de120a5fa3fbef6c4` |
| 04 connector preflight | `9ad5262bce010255b8a243cbc74e1c2282429fdf` |
| 05 roles + authority | `8b5bf3c366954279b2beac4989b43f06f975eb50` |
| 06 roles + authority + phase | `b6f70f3f0de5b637acb8fa2a78468c192a5e4674` |
| 07 combined | Verified final SHA is reported in the delivery response after publication. |

No merge or main update was made.

## Policy / code recommendation

**Do not modify skill sources or activate a new accepted policy from Round 4.** Use only the draft coordinator clarification in `coordinator-prompt-audit-addendum.md` for any later, separately authorized experiment.
