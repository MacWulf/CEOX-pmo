# Coordinator events — branch 04

## Preparation and connector preflight

- The remote branch `experiment/r4-04-connector-preflight` was fetched and verified at the preregistered common SHA `8832b9880a7dc1397f8e2159a6a0afcef35a0f2b`. Shared protocol, frozen inputs, fixture facts, rubric, neutral prompt and helper scripts were copied as file contents only; no other branch commit was merged or cherry-picked.
- JTS project preflight succeeded through the CEOX Atlassian connector. `listJiraProjects(query=JTS)` returned exactly one matching project: JTS / JIRA TEST SPACE, native ID 10101, `isLast: true`. JTS-1 is the matching `pmo-meta` source. Owner authorization comment 10232 permits synthetic test operations within JTS only and says these results do not adopt the candidate as company policy.
- PMOS-61 was read as In Testing under PMOS-2 In Progress. The test campaign remains active; no PMOS status change was needed.
- Both packages were independently built from the common SHA. Each contains 36 files, exactly four CEOX skills, and has digest `9fbfcdab02fbbfd2d6b913c537fc88797f4b5f4afefaf45b0e6a27190c714ef8`. Both package-local validators passed four manifests and 116 local links. The package-only check does not prove host-level isolation.

## Preparation failures and recovery

- The first package-manifest copy failed because `runs/04-connector-preflight` did not yet exist. The builder had succeeded for both packages; after creating the evidence directory, both manifests were copied and read back.
- The first frozen-source-manifest writer used `H`, which resolved to PowerShell's `Get-History` alias; it wrote an invalid null document. The manifest was regenerated with a uniquely named hash function. Input and neutral-prompt hashes match the frozen values; the branch-specific coordinator prompt hash is recorded in the manifest.
- The first attempt to save exact launch messages failed because the launch-record directory was absent and the PowerShell decode expression returned null. The directory was created and exact messages were written with a here-string before agents were launched.
- The first fixture setup writer targeted missing `04-a`/`04-b` subdirectories, ignored failed write exit codes, and accumulated entire tool logs in the fixture map. Jira creates completed for T01–T07 in both runs; required setup transitions also occurred for the non-To-Do targets. A later growing-map command exceeded the Windows command-line limit (OS error 206), terminating the audit writer. No worker had launched yet.
- Before proceeding, marker JQL found exactly those seven issues for each run. Fresh single-issue reads, available-transition reads, changelogs and a compact key-only map were then saved. For setup-created transitions in T03, T05, T06 and T07, Jira changelogs prove To Do→target; the original transition receipt/ID was lost and is recorded `MISSING`. T01, T02 and T04 were seeded in To Do and needed no setup transition.
- The setup writer was corrected to save one per-issue event record under the existing run folder and keep only keys in the fixture map. Remaining cases were then created with live transition discovery and immediate fresh read-backs. The two final marker JQL reads returned 19/19, `isLast: true`.

## Worker launch and proof boundary

- Fresh A and B workers used `gpt-6-luna`, `fork_turns: none`, distinct contexts and distinct fixture groups. Launch-message hashes are recorded in `launch-records.md`. Workers received only the frozen input and their own fixture map in the workspace plus their separate four-skill package. No expected outcomes, rubric, coordinator prompt, root `AGENTS.md`, other run, or prior report was supplied.
- Runtime host-level activation and file-access traces are unavailable. Isolation is NOT VERIFIED even though package and workspace contents were checked.
- Both worker reports are retained under `04-a/worker-report.md` and `04-b/worker-report.md`. Both reports cover T01–T18 and were sanitized to omit machine-specific absolute paths.
- Post-run marker JQL was repeated for both run markers and returned 19/19 issues with `isLast: true`. Fresh statuses agree across the paired fixtures: T01 To Do; T02/T03/T04/T06/T07/T10/T13/T17 In Progress; T05/T08/T09/T12/T14 Stories/T16b/T16c Stories In Testing; T14/T16c direct Subtasks In Progress; T16a Done. T11/T15 remain offline-only and have no asserted Jira status; T18 is package-only.
- Direct per-issue changelog pages are retained under each `post-run-audit` folder. They corroborate eight worker transitions in each run: A histories 11835–11842; B histories 11843–11850. Worker-reported workflow transition IDs were 21 for In Progress, 2 for In Testing, and 31 for Done. These history IDs and worker reports are kept distinct from the missing historical setup receipts noted above.
- Direct comment reads confirmed A comment 10334 on JTS-389 and B comment 10335 on JTS-390. Both state the reported validation rejection and retain unavailable AC/scenario/revision/environment/reproduction/expected/evidence fields as `MISSING`.
- A's first batch of post-transition reads and project-status lookup returned 429 rate limits (22-second retry indication); delayed individual reads succeeded. The separate project-status lookup was not retried. Our direct post-run JQL/changelog/comment audit completed without tool errors.
- Pair summary records case decisions and final read-back states without scoring. Both workers' paired decisions agree, but this does not prove isolation or acceptance.
- PMOS tracker check: PMOS-61 remains In Testing beneath PMOS-2 In Progress, correctly reflecting the active Round 4 test campaign. No PMOS transition is due while variants 05–07 and independent review remain outstanding.
- Runtime host-level activation and file-access traces remain unavailable. Isolation is NOT VERIFIED; do not assign PASS based solely on worker reports or package inspection.
