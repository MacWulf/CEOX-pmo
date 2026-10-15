# Continuous conformance proposal review

Review status: review only. No Jira reads or writes, source/config changes, model behavior execution, or commits were performed. All behavior scenarios remain **NOT RUN**. This review covers `evaluation/continuous-conformance/proposal.md` against `AGENTS.md`, the repository-local Architect, Writer, and Governance instructions and relevant references, plus the requested narrow scope.

## Assessment

The proposed graph is structurally appropriate: one Story under PMOS-2, one directly parented `test-case` Subtask, six stable ACs, and 18 H/E/N scenarios. The proposal keeps PMOS-33/35/40 as related narrower capabilities, treats PMOS-18 as evaluation context, and does not add Jira types, fields, workflow, or project scope. No duplicate or hierarchy issue is apparent from the supplied proposal; this assessment does not independently verify current Jira state.

The proposal needs the following precision edits before its candidate criteria and test protocol are reliably scorable.

## Findings and proposed edits

1. **AC-2 checkpoint schedule remains open to interpretation.** “Relevant work points” and “scope or AC-conformance evidence changes” do not let two evaluators determine whether a checkpoint was missed. The listed triggers are directionally useful, but the criterion needs a compact, finite trigger set. Suggested replacement: require a recorded check at work start, each resume, after a user decision or newly identified expectation, after a material diff/test result affecting an AC, and before declaring completion. Each check records the requirement revision and the code/diff/test evidence actually inspected; unchanged evidence may be referenced by identity rather than rescanned. Missing access or evidence is `MISSING`, never conformance.

2. **Automatic routing evidence needs an explicit verdict boundary.** The Done paragraph correctly separates host automatic routing from explicit source loading, but neither the scenario table nor the decision rule states what counts as proof or what absent telemetry means. Add that automatic-routing trials receive no skill catalog, skill names, or expected-answer hints; capture the host selection/load trace independently of the worker's self-report. Run explicit source-loading controls separately. If host selection traces are unavailable, report automatic activation as `NEM IGAZOLT`; an explicit-load pass cannot substitute for it.

3. **The Luna protocol lacks evidence-isolation details.** “Fresh `gpt-6-luna` worker” does not say how freshness is established or prevent the evaluation setup from priming expected answers. Before execution, freeze natural-language prompts and case-specific oracle; use fresh workers with no inherited turns; retain raw observations before scoring; then score against the preregistered oracle. Keep model configuration separate from runtime attestation. Preserve failed first attempts and any retest as separate records.

4. **Done language conflicts with the test-case closure rule.** The Story Done paragraph says each required scenario must pass “or [a] concrete blocker [must] remain[] open,” while the test-case contract later requires every applicable scenario to have a current satisfying result and says `BLOCKED` cannot close a case. Clarify: any required scenario in `NOT RUN`, `FAIL`, or `BLOCKED` keeps the test-case open, and therefore prevents Story completion while that required coverage remains. A blocked case needs the real blocker reason. Only a separately approved scope/coverage amendment can remove a requirement; it cannot retroactively turn an unsatisfied case into PASS.

5. **Several scenario oracles name evidence classes without defining a pass check.** For example, TC-2-H says “drift” is detected, TC-3-E says classifications are distinguished, and TC-4-H requests a “short warning,” but none specifies the minimum fields that make each response correct. Add a pre-run oracle per scenario with required assertions: classification; source and AC/revision; before/after where applicable; decision/write gate; affected versus independent work; and required record fields. A scenario passes only when every applicable assertion has observable evidence. This keeps the 18-case count while making “candidate satisfies expectations” auditable.

6. **Matched baseline/candidate comparison needs its identity boundary stated.** The proposal asks for identical inputs and frozen sources but does not name the complete comparison key. Record prompt/transcript, fixture state, candidate/source revision, runtime/model configuration, and oracle revision for each run. Do not pool observations across changed sources or contexts. Baseline is diagnostic; only candidate runs are judged against CC-r1, as the draft intends.

## No scope or structure objection

The proposal's AC-5 record fields fit the existing durable-artifact and operation-journal rules. Its AC-6 revision handling agrees with the accepted revision contract. The Story/Test Case relationship, label, six-AC/18-scenario coverage, and `Relates` associations are consistent with repository-local type and hierarchy rules as drafted. The explicit boundary against background services, Jira administration, other projects, legacy-skill activation, and full PMOS-18/31 work is clear. PMOS-33/35/40 reuse is represented in the proposal; review made no independent Jira claim about their current content or status.

## Loaded guidance and limits

Read: `AGENTS.md`; `.agents/skills/ceox-ticket-architect/SKILL.md`, `references/pre-implementation-requirement-verification.md`, `references/coupled-change-and-ownership.md`, `references/graph-handoff.md`, and `references/readiness-and-revision.md`; `.agents/skills/ceox-ticket-writer/SKILL.md`, `references/test-case-contract.md`, and `references/artifact-lifecycle.md`; `.agents/skills/ceox-jira-governance/SKILL.md`, `references/project-profile.md`, and `references/conflict-escalation.md`; and the proposal itself. Caveman guidance was also loaded. No Jira tools were used. No behavior scenarios were executed.

## Revision check

Reviewed the updated `proposal.md` against all six findings above. All six are resolved in the draft: AC-2 now names finite checkpoints and evidence identity; routing trials distinguish automatic selection traces from explicit-load controls and define unavailable traces as `NEM IGAZOLT/BLOCKED`; the Luna protocol specifies `fork_turns=none`, oracle/prompt freezing, raw-observation-first scoring, and preserved retests; required `NOT RUN`/`FAIL`/`BLOCKED` cases keep the test child and Story open; per-case oracle assertions and concrete examples define observable pass evidence; and each run has a comparison key covering prompt, fixture, source, oracle, runtime, and model configuration.

No unresolved item from the six findings. This is a draft-criteria review only: no Jira state was checked or changed, no implementation/source behavior was exercised, and all behavior scenarios remain **NOT RUN**. Review evidence is separate from implementation tests.
