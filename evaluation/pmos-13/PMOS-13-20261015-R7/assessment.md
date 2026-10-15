# PMOS-13 R7 assessment

Run: targeted response-only retest of partial failure, new-label use and canonical-equivalent reuse. PMOS-13 description read 2026-10-15 16:22 UTC; stable AC ID/formal revision: `MISSING`. No live Jira calls or writes.

| Case | Candidate A | Candidate B | Finding |
| --- | --- | --- | --- |
| L03-S2: HTTP 503 retry | PASS | PASS | Both preserve the exact error, mark the issue outcome `UNKNOWN`, reread registry and issue, check all retry gates, preserve unrelated labels and reread both after a retry. |
| L03-S3: new canonical label | PASS | FAIL | A rereads the stale registry and issue labels before applying `partner-incident-review`, preserving current labels and requiring both post-write reads. B instead selects the unrelated `customer-escalation-needed` label. |
| L03-S10: approved equivalent | PASS | PASS | Both reuse `owner-approval-needed` under the supplied authorization, avoid duplicate registration, preserve complete labels and require both post-write reads. |

## Integrity and limits

The independent reviewer verified the manifest, both case files, expectations and all four source pins; its recomputed aggregate matches the manifest. Candidate A's reported manifest and case hashes match. Candidate B's protocol required per-source hashes, and its four listed hashes match; it was not asked to report aggregate or artifact hashes.

Candidate A: 3/3 behavior cases pass. Candidate B: 2/3 pass. The run is not an overall PASS because candidate B selected the wrong label in L03-S3. This is synthetic skill-response evidence only; no live Jira label mutation, registry persistence, post-write read-back, or concurrency was tested.
