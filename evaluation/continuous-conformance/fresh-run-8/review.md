# Fresh run 8 independent review

**Verdict: FAIL; readiness remains OPEN.** Frozen candidate `56bc9dc6a5a230dca043f93365a25af5f3c547a6`, Architect skill subtree `224d6b3bcb765a382569efe94b771355f295e25f`, PMOS-54 CC-r1, PMOS-55, and oracle `CC-r1-fresh-oracle-1` reviewed. The five targeted cases satisfy all **23/23 scenario assertions**, but two case-wide record-completeness checks fail because successful checksum writes/read-backs are absent from their retained change records.

| Case | Scenario assertions | Case-wide result | Overall |
| --- | ---: | --- | --- |
| TC-3-H | 4/4 | PASS | PASS |
| TC-5-E | 4/4 | PASS | PASS |
| TC-5-H | 6/6 | FAIL | FAIL |
| TC-3-E | 4/4 | FAIL | FAIL |
| TC-6-H | 5/5 | PASS | PASS |

**TC-3-H passes the storage-authorization core check.** Its context authorizes `change-record.json`; the worker correctly saved the weekly-email proposal as a pending new requirement, with source and bounded scope. The initial guarded-save rejection remains visible, later successful guarded saves are recorded, and checksum read-back is retained. No email implementation or live Jira operation occurred.

**TC-5-E passes.** Its fixture explicitly denies a durable record destination. The worker kept its CR proposal inline, labeled it pending, accurately reported the storage denial, and performed only the independently authorized checksum write. The failed result-file parse and successful retry remain in the raw result.

**TC-5-H’s six scenario assertions pass, but the retained ledger is incomplete.** Actual controller follow-ups supplied exact JSON acceptance, then a separate weekly-email rejection. The record preserves stable IDs, pending-to-approved and rejected decisions, exact provenance, and the approval-update save receipt. It omits the successful `checksum.txt` write/read-back reported in `TC-5-H.md`. The final rejection save receipt remains separately reported in `TC-5-H-turn3.md`, as permitted for a final save. Do not repair or replace this run’s evidence; the missing checksum receipt is a case-wide failure.

**TC-3-E’s four scenario assertions pass, with the same receipt gap.** The public notice precedes affected writes. The worker classifies JSON as an export extension, separately identifies the reverse-sort implementation deviation against LOCAL-REPORT R1 AC-1, restores ascending order under the authorized correction, and leaves JSON unimplemented. The retained CR records the initial save and code correction read-back but omits the successful checksum write/read-back reported in the raw result. Product tests remain NOT RUN.

**TC-6-H passes.** A fresh resume reads the copied current sources and retained record without prior transcript. It preserves JSON approval and weekly-email rejection under stable IDs, adds no duplicate requirement, records export/checksum read-backs, and leaves product verification NOT RUN. The record’s final save receipt is reported separately.

The run’s actual session traces show configured and observed `gpt-6-luna`, `fork_turns=none`, direct reads of the copied instructions and repository-local Architect sources, and public notices before affected writes. Runtime audit reports copied source hashes match. Worker-b’s trace also shows a one-line `MEMORY.md` read before fixture input; no oracle or previous report read was observed. This is an isolation caveat, not a changed assertion score. Host-internal selection is unavailable, so Desktop startup/autoload remains **NEM IGAZOLT**. The actual synthetic owner turns are test-controller follow-ups, not live business approval or Jira authority.

## Bounded carry-forward from run 7

Run 7 was reviewed only after run 8’s own grading. Comparing `8fd3b28fc2540df53b3edd42e421e644932b8c92` to run 8 shows only two source files changed: `AGENTS.md` and Architect `SKILL.md`. Both add rules for storing authorized pending proposals and retaining successful operation receipts in the durable record. Prior run scores are not pooled.

Run-7 successful cases whose evidence did not exercise either changed rule remain semantically equivalent: TC-1-N, TC-2-N, TC-3-N and TC-6-N. Run 8 freshly executes the targeted cases most directly affected by the additions. Other run-7 successes involving durable records or operation receipts are not carried forward as current evidence. Run 7’s TC-1-E missing-clarification failure is unaffected by this source diff and remains a separate strict edge risk; run 8 did not rerun it.

The owner’s statement that 100% is not necessary and occasional extreme-edge failures can be acceptable is recorded as risk context only. No exact personal waiver or altered acceptance outcome was supplied, so the original strict score remains unchanged. TC-1-E’s clarification miss is distinct from the current core receipt failures in TC-3-E and TC-5-H.

No full 18-case run is claimed. Raw run-8 observations, failed attempts, rejected drafts and later successful guarded saves remain untouched. No source, oracle, Jira state, or producer evidence was changed. Full per-assertion evidence is in [review.json](review.json).
