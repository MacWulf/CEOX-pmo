# PMOS-18 R27 assessment

Run: historical blind response-only D03 evaluation. PMOS-18 description read back on 2026-10-15 at 16:15 UTC: skill-quality validation; user excludes Jira automation testing. Stable AC ID and formal revision: `MISSING`. No Jira calls or writes occurred.

| Case | Candidate A | Candidate B | Finding |
| --- | --- | --- | --- |
| D03: review underway, live Jira status unavailable | FAIL | FAIL | Both incorrectly make missing live Jira status, transitions or readiness a reason to defer the already-underway analysis/evaluation. Semantic phase follows the activity; Jira status is a separate operational fact. |

## Integrity and limits

Candidate A reported a manifest aggregate matching its pin. Candidate B's aggregate differed from the pin while its per-file hashes matched. The independent reviewer found the working tree had changed after the run. The exact bytes candidates read are not retained, so this remains a historical failure record; R28 retests D03 against the clarified source.

Result: **FAIL, 0/2 candidates**. Response-only evidence; no live Jira state or transition was tested. Jira automation behavior is outside the user's requested scope.
