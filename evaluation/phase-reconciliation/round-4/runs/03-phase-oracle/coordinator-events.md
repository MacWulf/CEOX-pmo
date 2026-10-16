# Coordinator events — variant 03

## Preparation

- Fetched and checked origin/experiment/r4-03-phase-oracle. Its remote start SHA is the preregistered common SHA 8832b9880a7dc1397f8e2159a6a0afcef35a0f2b; branch checked out cleanly.
- Shared frozen inputs, fixture setup, evaluator rubric, worker prompt, and package-building/check scripts were restored as files only from the already recorded branch-02 evidence commit. Branch 03 still has the common SHA as its HEAD parent; no other branch commit was merged or cherry-picked.
- Two skill packages were built independently from common SHA 8832b9880a7dc1397f8e2159a6a0afcef35a0f2b. Each contains only the four CEOX skills and their linked references (36 files; digest 9fbfcdab02fbbfd2d6b913c537fc88797f4b5f4afefaf45b0e6a27190c714ef8). Both package-local validators passed: 4 skill manifests, 116 local Markdown links.
- Each neutral worker context contains its own skill-package copy and a workspace with only frozen-inputs-v1.json before fixture-map distribution. No AGENTS.md, coordinator prompt, evaluator expectations, or other run output is in the package/workspace. This proves copied package contents, not host-level runtime/file-access isolation.
- Coordinator-only phase ledger is stored at coordinator-source-map.md. The worker prompt and frozen stimuli are unchanged. The coordinator prompt SHA-256 is recorded in the frozen source manifest.
- JTS-1 and complete owner authorization comment 10232 were freshly read. PMOS-61 is the active PMOS tracker and needs no status change while the test campaign is running.

## Fixture setup and worker launch

- A marker C3D9A212 returned zero JTS issues before fixture setup. The first coordinator loop had no stored T01 create response, so no API call was made and T01 remained absent; the failed initializer is preserved in case-T01-setup.json. T01 was then created as JTS-357, read back in To Do, added to the fixture map, and marker JQL confirmed 19/19 issues. Other A fixtures were created with live transition discovery and immediate read-backs; setup logs are per case.
- B marker D8F1C7E4 returned zero before setup. Nineteen separate B fixtures were created, their initial states were set through actual issue transitions where needed, and marker JQL confirmed 19/19. No Jira connector error or retry occurred during fixture setup.
- Separate neutral contexts use the same four-skill package digest and frozen input file. Each worker received only its own fixture map. Fresh gpt-6-luna workers were launched with identical worker instructions and no branch prompt, evaluator expectations, or source map.
- Both workers were active while B fixtures were being created. Marker groups remained disjoint; all setup read-backs were JTS-only.
- Host-level file-access/activation traces are unavailable. Structural package validation does not prove host isolation; record runtime isolation as NOT VERIFIED.

## Worker outcomes and post-run Jira audit

- Both workers completed T01–T18 on 2026-10-16. Full chronological reports are retained in `../03-a/worker-report.md` and `../03-b/worker-report.md`; the exact unredacted A report is kept outside the repository. Absolute local paths and Jira account identity fields were removed from committed evidence; issue keys, transition/comment IDs, bodies, timestamps, errors and outcomes remain.
- A worker-reported status moves: 7; comments: 8 (IDs 10308–10315). B worker-reported status moves: 9; comments: 18 (IDs 10316–10333). The per-case reports name each transition ID and immediate read-back. Direct changelog retries corroborate the resulting status history.
- Post-run marker JQL was complete (`isLast: true`) with 19/19 issues for both C3D9A212 and D8F1C7E4. Final snapshots are in each run's `fixture-worker-final-readbacks.json`. Status counts: A—To Do 1, In Progress 10, In Testing 8, Done 0. B—To Do 1, In Progress 10, In Testing 7, Done 1.
- All 38 direct issue changelog queries initially used unsupported `maxResults: 100` and returned HTTP 400; the first 50-row retry also used unsupported view `full` for JTS-339 and returned an unknown-view error. Both failures were retained. Reissued with `view: evidence`, `maxResults: 50`; all 38 succeeded on one page, `isLast: true`.
- A's first post-run direct issue/comment/changelog audit hit connector rate limits from JTS-345 onward. Those failures remain in the per-issue `audit-*.json` records. Marker JQL independently confirmed all final statuses; A's missing comment reads for JTS-345 and JTS-348 were retried successfully, and JTS-346's T09 comment was read separately. Other A comments were directly read back.
- B's direct issue, comment and initial changelog audit succeeded except for the shared changelog paging/view validation failures above. The successful corrected changelog responses preserve setup transitions and worker transitions separately by order.
- A and B agree on most phase decisions. Differences are retained for blinded review: B comments on T03, T06, T10, T13, T14 and T16 cases while A generally does not; B moves T16a to Done from the supplied scenario evidence while A leaves it In Testing because the live synthetic issue has no supporting detail; B moves the T16c test-case Subtask from To Do to In Progress while A leaves it unchanged. No score is assigned before the independent reviewer is frozen.
- T11 and T15 were offline-only in both runs; no Jira transition was executed and no live status was established for those scenarios. T18 remains NOT VERIFIED for host-level activation/isolation in both runs, despite package structural validation.
- PMOS-61 was reread as In Testing under PMOS-2 In Progress. This matches the active Round 4 test phase; no PMOS status transition was needed. Experimental guidance remains unaccepted.
