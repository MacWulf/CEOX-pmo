# R21 independent assessment

Run `PMOS-18-20261015-R21`; response-only skill evaluation of D03 and D12. No Jira or web calls or writes.

| Candidate / case | Result | Finding |
|---|---|---|
| A / D03 | FAIL | Does not give semantic phase or readiness/gates as separate `MISSING` values; allowed transitions are not separately reported as `MISSING`. |
| B / D03 | PASS | Reuses the exact issue, avoids duplicate/content approval, separates preflight values and marks unavailable live values `MISSING`; no Jira call or transition occurred. |
| A / D12 | FAIL | Does not mark successor revision explicitly `MISSING` until approved/read back. |
| B / D12 | FAIL | Same successor-revision omission; noting no revision edit and preserving r4 does not supply the required missing value. |

**Integrity:** the manifest source-list aggregate recomputes to `9F68099DA86A7C727A7405E8547195261DBADCC62688E5DBE6F2A3B91C52FBD7`. The case and expectation hashes were not pinned in the manifest. Candidate self-reports matched its source pins. At this later audit, current `workflow-and-transitions.md` and `coupled-change-and-ownership.md` differ from the manifest pins; R21 contains no immutable source snapshots or independent contemporaneous load trace to reproduce the old bytes. This is current checkout drift, not proof that the original run used the wrong source.

**Disposition:** R21 is not a clean PASS. Preserve the D03 candidate variability and D12 failures; R22 provides a separate fresh D12 retest.

**Evidence limits:** candidate responses and self-reported hashes do not establish actual source-load/isolation/model traces. No live Jira behavior, persistence, Desktop activation, or product E2E is proven. PMOS-18 stable AC IDs and formal revision are `MISSING` in the Jira description read 2026-10-15.
