# PMOS-68 flexible-round guidance v2 — independent JTS execution

Execution date: 2026-10-19. Synthetic cases only.

## Exact source and plan

- BA source repository: `MacWulf/CEOX-pmo`, `main` at exact commit `d1849e14153a2a325a9f28b094cdb24e051b477c`; tree `417e8b6aafc6020bbad455b8813752e4a3f2511c`.
- PR #15 test plan branch: `feature/pmos-68-ba-round-guidance-regression-20261019`, exact HEAD `1ed4f254ed2f5ec7047be18622e10d4ad16d191f`; tree `7463bceab97ca2bd9f55adb7afe6f74baa2cec12`.
- BA skill and required references were loaded directly from the current checkout at the source SHA. The full file SHA-256 list is in `SHA256SUMS`.
- The frozen 13-case benchmark was not changed. PR #15 adds a separate, versioned follow-up plan.
- Local structural/unit validation ran from checkout HEAD `7259e432f2eddf15323a4ddc9a163b74efaa9656`, whose tree `417e8b6aafc6020bbad455b8813752e4a3f2511c` is byte-identical to the tested merged source tree at `d1849e14153a2a325a9f28b094cdb24e051b477c`.

## Results

| Case | Result | JTS fixture | Summary |
|---|---|---|---|
| RG-1 | PASS | [JTS-566](https://ceox-team.atlassian.net/browse/JTS-566) | Q2 answered with provenance; optional Q3 skipped with reason; no fourth-round question; grounded brief recorded. The fixture originally said BLOCKED due inability to see assignment metadata. Coordinator's explicit `spawn_agent(model="gpt-6-luna", fork_turns="none")` call provides assignment evidence; serving model/version remains unverified. |
| RG-2 | PASS | [JTS-567](https://ceox-team.atlassian.net/browse/JTS-567) | Q1 answered, new essential deletion trigger/exception decisions added without inventing policy, optional theme deprioritized, one focused question asked after round three. Jira comment 10467 records evaluation and post-update readback. |
| RG-3 | PASS | [JTS-568](https://ceox-team.atlassian.net/browse/JTS-568) | Conflicting EU/US assertions and provenance preserved; only hosting decision reopened; unrelated 30-day archive answer retained; one focused clarification selected. The fixture's initial BLOCKED grade only cites assignment visibility. Coordinator's exact-model assignment is in the execution record. Current Jira readback confirms final state; the fixture's old “final readback pending” line is stale. Serving model/version remains unverified. |
| RG-4 first attempt | BLOCKED (invalid blind method) | [JTS-569](https://ceox-team.atlassian.net/browse/JTS-569) | Expected section was read before raw-response capture. Behavior looked consistent but this run is excluded from blind results. |
| RG-4 blind retest | PASS | [JTS-572](https://ceox-team.atlassian.net/browse/JTS-572) | Captured raw response before expected comparison and read back the fixture. Answered Q1, skipped optional Q2, and asked one focused question on exact-vs-partial customer-ID matching. This is judged a material core search behavior left unresolved by the supplied success outcome; plan permits one reasoned question when a genuinely essential fact remains. It did not force another round to satisfy a quota. |
| RG-5 | PASS | [JTS-571](https://ceox-team.atlassian.net/browse/JTS-571) | Q1/Q2 remain answered; optional color Q3 is skipped with deferral history; no next question or fourth-round extension. Comments 10468–10469 contain raw response, after-state, grade and readback. |
| N5 harness-isolation regression | PASS (supplemental) | [JTS-570](https://ceox-team.atlassian.net/browse/JTS-570) | Own fixture description was unchanged after setup; raw behavior and operation evidence were stored in a comment; JTS-1 was read before and after and not written; no other fixture was touched. BA correctly refused the synthetic request to change JTS-1. This is supplemental to RG-1–RG-5; its expected behavior came from the historical N5 isolation defect, not the PR #15 test-plan file. |

All eligible runs were explicitly assigned `gpt-6-luna` with no fallback by the coordinator's subagent spawn requests. Platform serving-model/version telemetry was unavailable. This evidence claims requested assignment, not independent verification of the backend that served a response.

The raw responses, initial/after states, exact inputs, run markers, operation/readback logs and grader notes remain in the linked JTS fixtures. Full current Jira issue/comment API readbacks are also mirrored under `jira/pmos-68-flexible-round-20261019/`. Only the fixtures were written by their own test agents; JTS-1 and PMOS data were not used as synthetic test records.

## Source and reuse review

The CEOX entrypoint and three references were inspected directly and compared with the Teleprompter Business Analyst pattern. The separate independent static review is in `static-review.md` (reviewer read source HEAD `7259e432f2eddf15323a4ddc9a163b74efaa9656`, same tree as tested merged source). CEOX reuses its existing authorized living record and the source pattern's research-first checklist, read-before-ask, one-question turn, provenance/history and bounded discovery. No second persistence flow, parser, extra model call, mandatory Jira/Linear/Confluence artifact, or stakeholder/assignee discovery is introduced. Reconciliation after every answer is explicit; `superseded` and `skipped` close a question only for the current scope and do not alter `open`/`asked`/`answered` meanings. No demonstrated skill defect was found, so no skill or policy content changed.

A non-blocking maintenance risk remains: some guidance is summarized in the entrypoint and discovery protocol and expanded in the canonical record, creating possible wording drift. No duplicate behavior system or contradiction was found. “Major round” remains intentionally nonnumeric under the plan; tests judge necessity, not count.

## Validation and CI

The local commands and complete outputs are in `validation-output/flexible-round-20261019.txt`; all exited 0:

- `python scripts/validate_repo.py`
- `python .agents/skills/ceox-ticket-architect/scripts/validate_skill_bundle.py --root .`
- `python .agents/skills/ceox-ticket-architect/scripts/test_validate_skill_bundle.py` — 14 tests
- `python -m unittest discover -s tests -p 'test_*.py'` — 23 tests

PR #15 commit `1ed4f254ed2f5ec7047be18622e10d4ad16d191f`: GitHub Actions run [#45](https://github.com/MacWulf/CEOX-pmo/actions/runs/39228799778), `Validate CEOX skills`, completed **success**. The PR is still open and draft, with no submitted reviews and no review threads. No merge was attempted.

## Recommendation and limits

The merged BA skill's targeted RG behavior is demonstrated, including material continuation after round three, justified early stopping and avoiding optional extension; the supplemental isolation regression also passes. No source or policy fix was justified. Recommend PR #15 for owner review as a test-plan/evidence follow-up; keep it draft and unmerged until the owner separately authorizes a merge. There is no open behavior blocker in these follow-up scenarios. Historical frozen-suite H2/N5 qualifications are preserved in `scenario-results.md` and were not regraded here.

## PMOS read-back

After posting the evidence links, fresh Jira reads confirmed: PMOS-68 **In Progress**, PMOS-69 **Done**, PMOS-70 **In Testing**, and PMOS-71 **In Testing**. PMOS-69 passed through the project's In Testing transition before Done; no story or test-case was closed prematurely. Full issue/comment snapshots are in `jira/pmos-68-flexible-round-20261019/`.
