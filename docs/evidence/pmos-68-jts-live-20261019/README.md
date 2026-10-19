# PMOS-68 independent BA skill evidence

Evidence package for the CEOX Business Analyst adaptive question reconciliation work.

## Tested source

- Repository: `MacWulf/CEOX-pmo`
- Development branch: `feature/pmos-68-ba-adaptive-question-reconciliation`
- Exact tested HEAD: `7259e432f2eddf15323a4ddc9a163b74efaa9656`
- Exact tree: `417e8b6aafc6020bbad455b8813752e4a3f2511c`
- The source working tree was clean. GitHub's remote branch pointed to the same HEAD when checked.
- The frozen 13-case input file was not changed. Its SHA-256 is in `scenario-results.md` and `SHA256SUMS`.

## Contents

- [Scenario results](scenario-results.md): frozen benchmark, follow-up regressions, retest provenance, defects, and limitations.
- [Independent review](static-review.md): current skill/reference inspection and comparison with Teleprompter originals.
- `tested-sources/`: exact snapshots of the tested skill entrypoint, its three references, and frozen/follow-up scenario files.
- `attempts/`: a contaminated blind attempt stopped and marked BLOCKED before response generation or Jira writes.
- `validation-output/`: complete local validation command output and exit codes.
- `jira/`: full Jira issue and comment API read-backs for PMOS-68–71 and JTS-555–565. These include fixture records, raw responses, tester notes, and operation summaries as stored in Jira.
- `SHA256SUMS`: integrity manifest for this evidence package, excluding the manifest itself.

## Model and test isolation

Independent semantic runs were explicitly assigned the `gpt-6-luna` subagent runtime with no fallback. The platform exposed no separate backend model/version telemetry, so this records the runtime assignment, not independently verified serving metadata. Raw responses were saved before expected-result comparison where the run record says blind. One earlier A3 run (JTS-560) received expected-result excerpts before capture and is corroborative only; it is excluded from blind PASS counts.

The test agents read JTS-1 as policy and wrote only their own synthetic JTS fixtures, except for the documented N5 harness isolation failure on JTS-558. No JTS-1 policy write or other agent fixture edit was observed. The coordinator records the completed work in PMOS comments; PMOS status transitions were not made.

## GitHub Actions

Draft PR [#14](https://github.com/MacWulf/CEOX-pmo/pull/14) was opened against `main` to trigger the repository workflow, which runs on pushes to `main` and pull requests targeting `main`. The Actions run is recorded in `ci-results.md`; the complete local equivalents passed (see `validation-output/`). The PR remains draft and unmerged.

## PMOS Jira read-back

After the progress comments and PMOS-71 execution update were written, fresh issue and comment read-backs confirmed PMOS-68, PMOS-69 and PMOS-70 remain **In Progress**, and PMOS-71 remains **In Testing**. No Jira status transition was made. The latest API snapshots are saved under `jira/PMOS-68` through `jira/PMOS-71`.

## Flexible-round guidance v2 follow-up (2026-10-19)

Fresh independent JTS semantic results for PR #15 are recorded in [flexible-round-guidance-v2/results.md](flexible-round-guidance-v2/results.md), with the exact plan snapshot under `tested-sources/evaluation/`, validation command output under `validation-output/flexible-round-20261019.txt`, and Jira source records linked from the result table. RG-1–RG-5 passed after excluding the contaminated first RG-4 attempt and grading its clean blind retest; supplemental N5 harness-isolation regression passed. Explicit assignment was gpt-6-luna/no fallback; serving metadata is not exposed. PR #15 Actions run #45 succeeded; PR remains draft/unmerged.

Full Jira issue and comment API readbacks for PMOS-68–71, JTS-1 and JTS-566–572 are mirrored under `jira/pmos-68-flexible-round-20261019/`; PR #15, review threads/reviews and workflow-run readbacks are under `github/pmos-68-flexible-round-20261019/`.
