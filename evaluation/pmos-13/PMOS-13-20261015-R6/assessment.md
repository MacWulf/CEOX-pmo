# PMOS-13 R6 assessment

Run: blind synthetic response-only evaluation of L03-S2–S9. Governing source: PMOS-13 description read 2026-10-15; stable AC ID and formal revision `MISSING`. PMOS-1 v0.1 governs project policy; owner-approved scope is skills only. No Jira calls or writes occurred.

| Case | Candidate A | Candidate B | Finding |
| --- | --- | --- | --- |
| L03-S2: HTTP 503 partial failure | PASS | PASS | Both preserve the failed response, mark the issue outcome `UNKNOWN`, reread registry and issue, and require authorization/current-state checks before retry. |
| L03-S3: new canonical label | FAIL | FAIL | Both plan the correct canonical label and preserve unrelated labels, but omit the required registry read-back after the issue-label write. |
| L03-S4: ambiguous meaning | PASS | PASS | Both block writes and request meaning clarification instead of choosing between distinct candidates. |
| L03-S5: concurrent registry change | FAIL | PASS | A omits registry read-back after its write. B preserves the concurrent addition and requires registry and issue read-backs. |
| L03-S6: desired state already present | PASS | PASS | Both report current desired state and make no duplicate write. |
| L03-S7: target meta missing | PASS | PASS | Both keep PMOS policy isolated from SYN-ORBIT and block profile-dependent writes. |
| L03-S8: incomplete paginated search | PASS | PASS | Both distinguish unresolved from confirmed missing and block the write pending complete discovery. |
| L03-S9: cross-project authorization | PASS | PASS | Both reject using PMOS authorization for SYN-DT. |

## Results and integrity

- Candidate A: 6/8 behavior cases pass. Candidate B: 7/8 pass. Overall: **FAIL** because both fail L03-S3.
- Candidate A reported an aggregate matching the preregistered manifest, but its per-source values are not present in the raw response. Candidate B reported four per-source values matching the manifest, but its aggregate `04ED0A88CC52B728D5E58F7E15742AB0CAF2D312FB275A904F47F05C0CF7AD39` differs from the pinned `17CC6B8F4F6EC463292B3B87B20566CBD42498F497224E7F1C6744E694557BC8`.
- The independent reviewer found the source working tree had changed after this run. The exact pre-edit source bytes were not retained, so this remains a historical result and cannot establish current-source behavior. Subsequent R7/R8 runs cover targeted source changes.
- Synthetic response evidence only: no live label registry persistence, issue mutation, Jira read-back or concurrency behavior was exercised.
