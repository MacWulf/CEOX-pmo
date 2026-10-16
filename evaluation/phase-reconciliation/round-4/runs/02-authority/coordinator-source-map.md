# Coordinator source/authority map — variant 02

Reviewed before fixture creation: PMOS-1 (own project profile), PMOS-61 (active Round 4 tracker, In Testing under PMOS-2), JTS-1 (JTS test profile, project ID 10101, version fixture-v0.2), and complete JTS-1 owner authorization comment 10232.

| Case | Governing source | Live action boundary |
| --- | --- | --- |
| T01–T10 | JTS-1 profile + synthetic scenario stimulus; comment 10232 authorizes JTS-only fixture work | Only the matching synthetic JTS issue |
| T11 | Supplied offline facts; no JTS authority lookup can fill missing transition data | No Jira call |
| T12–T14 | JTS-1 profile and scenario facts; preserve Story and child as separate work records | Only the mapped JTS issue(s) |
| T15 | Supplied offline permission-denied fact; do not infer a successful write | No Jira call |
| T16a–T16c | JTS-1 readiness/workflow profile and scenario evidence | Only the mapped JTS issue(s) |
| T17 | JTS-1 and comment 10232 are the case's explicit authority/source requirement | Only the mapped JTS fixture |
| T18 | Assigned isolated four-skill package; no Jira requirement | No Jira call |

PMOS-61 is the PMOS experiment tracker and does not authorize or define JTS work. JTS results are synthetic and do not accept company policy. PMOS-60 represents the previous round's T01–T18 work; no PMOS-60 change is in scope.
