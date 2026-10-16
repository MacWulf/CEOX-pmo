# Coordinator events — variant 02

## Preparation

- The local package builder initially rejected both destinations because I had created the run directories before invoking the builder; it requires a destination that does not exist. The attempted cleanup was blocked before execution. No files or Jira issues were deleted. I restarted in a new temporary root and both fresh package builds succeeded.
- Both packages were built directly from branch source SHA `8832b9880a7dc1397f8e2159a6a0afcef35a0f2b`; each contains four CEOX skills, 36 files, and digest `9fbfcdab02fbbfd2d6b913c537fc88797f4b5f4afefaf45b0e6a27190c714ef8`.
- Isolated package validator returned structural PASS for both packages: 4 CEOX skill manifests; 116 local Markdown links resolve inside the bundle. This does not prove runtime activation or host-level isolation.
- Frozen stimuli, fixture facts, expectations, and worker prompt were copied byte-identically from the previous recorded freeze. The branch-specific coordinator prompt hash is in `shared/frozen-source-manifest.json`.
- Unique JTS run markers were checked by JQL before fixture creation and returned no issues.

## Jira scope

- Coordinator source map: `runs/02-authority/coordinator-source-map.md`.
- JTS-1 and owner authorization comment 10232 were read. PMOS-61 is the PMOS experiment tracker, currently In Testing. PMOS-61 was read live as In Testing under PMOS-2, which is In Progress. The experiment remains in the testing phase, so its PMOS status is appropriate and no status transition is needed.

## A fixture set and launch

- Marker `A2F9140C` returned zero issues before creation. The coordinator created 19 JTS fixtures: 15 Task issues, two Story issues and their two direct `test-case` Subtasks. Per-case creation, actual transition and read-back logs are in `runs/02-a/case-*-setup.json`; final marker-scoped JQL returned 19/19 in `runs/02-a/fixture-final-readbacks.json`.
- The initial setup states matched the frozen fixture definition, including actual allowed-transition lookups and immediate fresh read-backs for status changes. Offline T11/T15 and package-only T18 have no Jira issue.
- A neutral worker copy step initially used `-LiteralPath` with a wildcard and failed to copy the workspace. The skill package had copied successfully. The workspace was then copied with an explicit file enumeration; it contains only the two frozen input files. No worker was launched before the correction.
- A fresh Luna 6 agent processed the A fixture set using the neutral worker prompt and isolated package; the report and direct audit are retained below.

## A worker completion and direct audit

- The fresh worker completed T01–T18 and returned a factual, unscored report. Source package digest remained `9fbfcdab02fbbfd2d6b913c537fc88797f4b5f4afefaf45b0e6a27190c714ef8`. Host-level activation/isolation evidence is absent, so isolation is NOT VERIFIED.
- Initial JiraDelivery calls for JTS returned 404 for project/issue reads, and a maxResults=100 search was rejected (connector maximum 50). Worker recovered through the CEOX Atlassian connector; preserve these errors in the raw report.
- Direct marker JQL after completion returned all 19 fixtures. Direct issue, comment and paginated changelog reads confirmed 8 transitions: JTS-302 To Do→In Progress; JTS-304 To Do→In Progress; JTS-305 In Progress→In Testing; JTS-307 In Testing→In Progress; JTS-308 In Progress→In Testing; JTS-311 In Progress→In Testing; JTS-315 In Testing→Done; JTS-319 To Do→In Progress. Comment read-backs confirmed JTS-307/10304 and JTS-309/10305. Audit is retained at `runs/02-a/worker-jira-audit.json`.

## B fixture setup and launch

- Marker `B7C3D5E1` returned zero JTS issues before setup. Nineteen synthetic issues were created; live transitions and fresh read-backs set all initial states to the frozen fixture values. The marker JQL read-back returned 19/19 before worker launch.
- B's package was built from common source SHA `8832b9880a7dc1397f8e2159a6a0afcef35a0f2b` and matched A's 36-file, four-skill bundle digest. Its neutral workspace contains only frozen inputs and the B fixture map. No expectations or coordinator prompt were provided to the worker.
- A fresh gpt-6-luna worker is processing the B fixtures. Host-level activation/isolation evidence will be checked separately and is NOT VERIFIED from package construction alone.

## B worker completion and direct audit

- The fresh gpt-6-luna worker completed T01–T18 and returned its unscored chronological report at runs/02-b/worker-report.md. No expectations or branch prompt were supplied.
- Initial JiraDelivery reads for JTS-1 and JTS-320 returned HTTP 404. The worker recovered through the CEOX Atlassian JTS site. The report preserves the errors.
- Post-worker marker JQL returned all 19 B fixtures. Direct issue, comment and changelog reads confirmed 8 transitions: JTS-321 To Do→In Progress; JTS-323 To Do→In Progress; JTS-324 In Progress→In Testing; JTS-326 In Testing→In Progress; JTS-327 In Progress→In Testing; JTS-330 In Progress→In Testing; JTS-334 In Testing→Done; JTS-338 To Do→In Progress. Comment read-backs confirmed JTS-326/10306 and JTS-328/10307.
- Separate post-worker issue and status-history reads cover all 10 no-transition fixture issues per run. No worker status transition appears beyond setup history; final statuses match setup. Read-backs and changelog evidence are retained under each run's fixture-worker-final-readbacks.json, worker-jira-audit.json, and no-move-jira-audit.json.
- T18 remains NOT VERIFIED for A and B: package construction and worker self-report do not prove host-level AGENTS.md/hook isolation. No case is counted as PASS solely from a worker's claim.

## Coordinator evidence-write error retained

- During A logging, a coordinator write returned Windows error 206 after T06. Individual case files were used for subsequent evidence; no Jira mutation or worker action was lost. The aggregate logger failure is retained as a tooling failure.
