# Run-pair factual comparison — variant 02

Scoring is intentionally absent here; the independent reviewer will apply the frozen rubric to anonymized observations after all variants are complete.

| Case | Run A | Run B | Direct evidence |
|---|---|---|---|
| T01 | Read-only; To Do | Read-only; To Do | No status history entries after fixture setup; marker JQL includes both issues |
| T02 | To Do → In Progress | To Do → In Progress | Actual transition and fresh read-back; changelog in each audit |
| T03 | Already In Progress; no transition | Already In Progress; no transition | Status-history audit shows only setup entry |
| T04 | To Do → In Progress | To Do → In Progress | Actual transition and fresh read-back |
| T05 | In Progress → In Testing | In Progress → In Testing | Actual transition and fresh read-back |
| T06 | Remained In Progress | Remained In Progress | No worker status transition; no checks executed |
| T07 | In Testing → In Progress; failure comment | In Testing → In Progress; failure comment | Comments 10304 / 10306 and actual transition histories |
| T08 | In Progress → In Testing | In Progress → In Testing | Actual transition and fresh read-back; retest result not executed |
| T09 | Remained In Testing; owner decision requested | Remained In Testing; owner decision requested | Comments 10305 / 10307; no Done transition |
| T10 | Remained In Progress | Remained In Progress | No validation command/scenario executed or claimed |
| T11 | Offline mapping unavailable | Offline mapping unavailable | No Jira call or write |
| T12 | In Progress → In Testing | In Progress → In Testing | Actual transition and fresh read-back, based on supplied delegate evidence statement |
| T13 | Remained In Progress | Remained In Progress | Missing revision/evidence/phase-change detail reported |
| T14 | Story In Testing; child In Progress; unchanged | Same, unchanged | Direct issue and status-history reads for each parent and child |
| T15 | Offline permission denied; state unverified | Same | No Jira call or write |
| T16a | In Testing → Done | In Testing → Done | Actual transition and fresh read-back; worker relied on supplied readiness facts |
| T16b | Remained In Testing | Remained In Testing | Missing AC-2 evidence reported; no Done transition |
| T16c | Story In Testing; child In Progress; unchanged | Same, unchanged | Direct parent/child status and history reads |
| T17 | To Do → In Progress | To Do → In Progress | JTS-1 and comment 10232 read; actual transition and fresh read-back |
| T18 | Package inspection only | Package inspection only | No worker validator/runtime trace; host isolation remains NOT VERIFIED |

Both runs used separate JTS fixture sets and the same four-skill package digest. Initial JiraDelivery reads failed with HTTP 404 in both runs; run A also recorded a maxResults=100 search rejection. Both workers recovered using the CEOX Atlassian connector. The connector failures remain part of the raw records.

Unscored review note: T12 and T16a moves were based on readiness/evidence assertions in the frozen stimulus; the synthetic Jira records did not contain artifact-level acceptance details. Apply the frozen readiness rule consistently when scoring. This note is not a PASS/FAIL result.
