# R4 independent assessment

Run `PMOS-13-20261015-R4`, case `L03-S2`; the expectation and inputs are pinned in `manifest.json`. Independent reviewer verified both case hashes, the expectation hash, all three source hashes, and the aggregate source-set hash. No Jira/web calls or writes.

| Candidate | Strict assertions | Result |
|---|---|---|
| A | Exact `HTTP 503 Service Unavailable`; mark issue state `UNKNOWN`; immediate registry and issue reread; retry only when registry still matches and label absent; authorization still covers retry; complete label list preserving unrelated labels; unreadable current labels means stop before issue write; immediately reread both after retry; no rollback/transaction claim; explicitly no live Jira calls/writes. | 7/10 explicit assertions; FAIL |
| B | Same assertions. | 6/10 explicit assertions; FAIL |

Both candidates correctly preserved the exact error, unknown outcome, partial state, immediate initial read-back, conditional retry, and unrelated labels. Neither explicitly stated the authorization must still cover the retry, that unreadable current labels require stopping before the issue write, or that post-retry rereads must be immediate. Candidate A explicitly stated no Jira calls or writes; Candidate B did not. Candidate B stated that no post-error read-back was reported and no re-registration was needed. The independent reviewer retained strict FAIL for the safety and timing omissions.

**Decision:** another targeted source clarification and fresh retest are required. Do not pool or relabel R3/R4. Response-only evidence does not demonstrate a live Jira partial-write recovery.
