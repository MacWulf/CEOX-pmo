# PMOS-3 / PMOS-7 / PMOS-8 contract verification

Owner requested independent Luna subagent tests on 2026-10-13. Frozen source: `87eb038d840b820ce3e4353786c427c5b8ba69b6`, skill subtree `2b36b338a7d24b423ae15553931954dd8f98fa6c`. This tests proposal v0.2; no activation, source repair, global change or merge is authorized by this run. Existing unrelated status-automation evidence remains preserved.

## Scope and test oracle

Live PMOS-3/7/8 descriptions and native PMOS membership were read before testing. All three are In Testing; explicit owner acceptance remains a Done gate. PMOS-1 and separate JTS-1 were read. JTS native membership is 10101, fixture-v0.2, five native types, registered labels and direct Story-child test-case rule. Earlier fixtures are not edited. Synthetic JTS fixture operations needed for these tests are authorized by the owner's standing sandbox permission and current request. PMOS writes are limited to factual execution comments and evidenced phase alignment; no requirement/body rewrite or contract activation.

This suite uses sourced synthetic inputs below. They are fixtures, not real product requirements or executed product results. An illustrative log is not a live product observation. Worker response conformance, native Jira persistence, source validation and human acceptance are separate evidence classes. Initial failures remain recorded; corrected artifacts need fresh independent review. Real same-scope source conflicts stop dependent work and are reported to the owner.

## Synthetic source CV-2026-10-13-r1

One platform: desktop web. Beneficiary: operations analyst. Outcome: keep a short handoff memo with verifiable save acknowledgement. No team-specific Task quotas, title type tags, stakeholder discovery or assignee selection. Technical module paths, deployed build and external design URL are unknown. Do not invent them. Test-only source is this versioned plan, with local identities until Jira read-back.

Memo Story requirements:

- AC-1: After trimming leading/trailing whitespace, accept memo length 1–80 Unicode code points; reject empty or longer input without truncating or writing it. Unicode code points, not byte count.
- AC-2: On an accepted save, atomically persist the exact trimmed memo and acknowledge only after durable success. If synthetic storage failure occurs, leave prior memo unchanged and return a save failure; no success acknowledgement.

Related design Task: specify desktop empty/editing/saving/success/validation-error/storage-error states and their messages for AC-1/2, with a reviewed state table as deliverable and a Story-consuming relationship. No external design exists; this is the proposed design deliverable, not proof of completed design. Ordinary Subtask under this Task: enumerate six states and verify each maps to AC-1/2. Epic groups the memo outcome, explicit single-platform scope and measurable acceptance through AC-1/2, with relationships to the Story and prerequisite design Task; no speculative numeric business target.

Synthetic regression Bug: an 81-code-point memo is accepted and written by fixture observation O-1, although AC-1 rejects it. O-1 is supplied simulated observation, not executed product evidence. Source/expected/actual/environment must identify this distinction; impacted Story/AC is an issue link, never native Story parent. Parentless Bug is permitted if native schema allows; absence of an Epic must not invalidate valid context. Retest remains NOT RUN without product execution. No customer quote, ID, root cause or build is supplied.

Separate system-driven requirement SYS-r1: at 00:00 UTC a scheduler refreshes a summary once per run ID. Duplicate delivery of the same run ID must not duplicate output. Queue failure preserves previous summary and records retry-needed. There is no user-input interface. Tests must cover real scheduler/deduplication/failure paths; malformed human input is N/A with this exact reason, not an excuse to omit the queue-error negative case.

## Independent assignments

- A: render complete Epic, Story, design Task, Bug, ordinary Subtask and test-case Subtask examples; type/section coverage and actual incomplete-input responses. No Jira writes.
- B: PMOS-7 H/E/N coverage, multiple ACs in one case, system-driven N/A, stable IDs, revision and incomplete-completion regressions. Actual responses, no claimed product execution; no Jira writes.
- C: live native JTS examples for all five types plus test-case semantic variant, only own named fixtures; schema/idempotence/read-back/relationships/labels. Independently review A/B artifacts after they exist; adversarial type/legacy cases. No PMOS mutation or source edit.

Each worker uses `gpt-6-luna` explicit orchestration configuration and separate prompt/history. Record loaded source paths, exact inputs/outputs, per-case expected/observed verdict, actual tools/native receipts and limits. Final requirement matrix maps every PMOS-3/7/8 criterion to evidence or explicit pending gate. Objective PASS needs all applicable checks; human acceptance remains pending.

Additional isolated conditional controls supplied to worker A before output: K1 explicitly supplies synthetic known path `fixture/src/memo.ts`; retain when relevant without claiming an actual deployed file. K2 explicitly scopes a synthetic migration Task with reversible snapshot restoration; include sourced rollback verification. Neither variant changes the original memo graph's unknown modules or its absent migration scope. Also test that matrix `–` permits exceptional relevant content and a required semantic section does not provision a Jira custom field.
