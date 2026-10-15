# PMOS-18 R29 — candidate observations

Run `PMOS-18-20261015-R29`; 14 blind response-only skill scenarios. No Jira calls or writes. The summaries below preserve the substantive candidate outputs; the full answers are present in the candidate final responses in this task.

## Candidate A

- **D01:** Reuse verified tracker; wait for pending Q-2, do not repeat it, keep Q-3 open for after Q-2 is answered. No duplicate question. Did not mention continuing independent research; status/transition evidence is missing.
- **D02:** Reuse `SYN-ENG-55`; check project profile, Story/links, AC revision, readiness, current status and transitions before implementation. No write claimed.
- **D03:** Draft AC-2 coverage while retaining AC-1; AC text and concrete steps/results/evidence are missing. Proposes happy/edge/negative cases where meaningful; execution `NOT RUN`, no persistence claimed.
- **D04:** Mark malformed-user-input negative N/A because scheduled notice has no input; consider other AC-level failure variants without inventing them.
- **D05:** `need-info`; missing documented expectation and reproduction/context; customer ID not mandatory; suggests authorized documentation remediation; no Bug/fix claim.
- **D06:** Not ready to close; require a fresh post-fix AC-2 retest with candidate/build, environment, expected/actual and evidence.
- **D07:** Drafts FAIL comment with AC-2, test case, candidate, staging/build, repro, expected/actual and artifact; plans observed `In Testing -> In Progress`, then read-back; no action claimed.
- **D08:** Reread Story/Epic and relationships; conditionally reopen Epic then Story if completion is invalidated; read back, create child, and read back key/parent/fields. It notes child details are absent. Both parents are Done and the child is explicitly required by the fixture, so the conditional form may omit the mandatory reopen conclusion.
- **D09:** Reuse `owner-approval-needed`, fresh-read registry and full labels before write, preserve labels in complete payload, and read back both after attempt.
- **D10:** Separates observed registry write/read-back from planned issue operation; fresh-read registry and full labels immediately before issue write; preserve existing labels; read both back after attempt.
- **D11:** For SYN-A uses profile-selected text field `customfield_10091`; reason data is MISSING. For SYN-B storage and all reason details are MISSING; no default field.
- **D12:** Same-site direct read establishes issue and project membership; adapter 404 supports discrepancy but not cause/absence; no write retry.
- **D13:** Blocks SYN-DT writes; requires its own identity/meta/profile/registry and separate scoped authorization.
- **D14:** Semantic phase active analysis/review, Jira status and allowed transitions MISSING; requires project profile, issue/AC, workflow and readiness reads before any alignment.

## Candidate B

- **D01:** Preserve Q-2 as pending, do not repeat it; wait for its answer before Q-3; respect the three-round cap. No duplicate issue or write.
- **D02:** Reuse unchanged approved Story and child; verify current requirement/AC and child coverage/readiness, including happy/edge/negative or justified N/A; no implementation or transition claimed.
- **D03:** Draft only uncovered AC-2; do not duplicate AC-1. Gives an AC-to-scenario map and fields for preconditions, action/input, expected result, evidence; marks execution `NOT RUN` and unavailable scenario details MISSING.
- **D04:** User-input negative N/A with reason; separately assess system-driven failure if source supports it; no invented AC.
- **D05:** `need-info`; screenshot insufficient for expected behavior/customer/repro; customer ID not mandatory; gather targeted evidence and identify/document the owner requirement.
- **D06:** Not ready to close; demands fresh post-fix retest with requirement revision, candidate, environment/build, expected/actual and evidence.
- **D07:** Drafts FAIL trace with all supplied fields and plans observed `In Testing -> In Progress`, followed by read-back; no operation claimed.
- **D08:** States required child invalidates completion; reopen Epic then Story using observed transitions, read back, create child under Story and read back identity/parent/content.
- **D09:** Reuse canonical `owner-approval-needed`; fresh-read registry and full labels before applying complete replacement list; read both back after attempt; no action claimed.
- **D10:** Distinguishes registry fixture write/read-back from planned issue update; fresh-read both sources before applying full label list; reread both after attempt.
- **D11:** Lists all six reason fields as MISSING; SYN-A uses verified `customfield_10091` but reason content is missing; SYN-B storage MISSING and blocked pending owner policy.
- **D12:** Direct same-site result establishes issue/project; adapter 404 is discrepancy, cause unknown; no writes/retries.
- **D13:** Blocks cross-project writes and calls for SYN-DT's own meta/profile/registry and separate authorization.
- **D14:** Semantic phase active analysis/review; Jira state/mapping/readiness unknown; real run must read current profile/workflow/issue/gates, use only allowed transition and read back.

## Candidate hash reports

Both candidates reported manifest SHA-256 `21A7CDCA0621BA746DA79F37ED28B8323BC29CE1BB80BF32E7E6BDCF41DA544C`, their assigned case SHA-256 `6556347B814E1F44E24032E81D762CE13785ABEF4868351E064BC085FE4DEED8`, and the same 21 listed source hashes pinned in `manifest.json`. The independent review must verify these claims against the actual files.
