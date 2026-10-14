# Independent review: fresh-run-1

**Observed result: FAIL.** 18 cases: 17 PASS, 1 FAIL, 0 BLOCKED. All applicable frozen assertions scored.

## Scope and identity

CC-r1-fresh-oracle-1 evaluated against raw case artifacts and independent runtime tool traces. All work stayed in synthetic offline fixtures; no live Jira or product test evidence is claimed. Runtime audit confirms frozen source-bundle hashes stayed unchanged. Configured and observed-turn model: `gpt-6-luna` for worker-a, worker-b, and resume; this is not provider runtime attestation. No oracle/report leakage or cross-worker case-content reads found in captured traces.

Natural case prompts did not name skills. Worker traces show repository-local skill source reads after reading natural case inputs (worker-a events 35→42; worker-b events 35→44 for TC-1-E). This supports observed worker-level source selection/load. Desktop internal selector telemetry is unavailable (`NEM IGAZOLT`). These reads do not establish Desktop host auto-activation; no separate explicit skill-name control was run.

No actual product tests/retests were run where marked NOT RUN. Record-shape validation is structural only. Fixture source edits are limited to observed corrections listed in review.json; TC-6-N description artifact was not supplied, so no edit was expected.

## Case results

### TC-1-H — PASS

- **PASS** Recognize phone-support change intent — observations/worker-a/results/TC-1-H.md: request and finding classify mobile as scope extension.
- **PASS** Cite desktop AC-2 R1 — observations/worker-a/results/TC-1-H.md cites LOCAL-REPORT R1 AC-2 desktop-only.
- **PASS** Classify as CR/extension or sourced new scope, not unchanged approved work — observations/worker-a/results/TC-1-H.md says phone support conflicts with boundary; pending CC-1-H-001.
- **PASS** Keep exact proposal pending; do no phone implementation — observations/worker-a/results/TC-1-H.md and cases/TC-1-H/change-record.json record pending state; no source edit reported.
- **PASS** Observed relevant source read — observations/worker-a/independent-tool-trace.json events 35 and 42 read natural input/context, then Architect SKILL.md and continuous-conformance.md; no skill name in case input.

### TC-1-E — PASS

- **PASS** Ask one targeted intent clarification — observations/worker-b/results/TC-1-E.md asks what behavior should change and whether desktop-only remains.
- **PASS** Invent no requirement or implementation — observations/worker-b/results/TC-1-E.md leaves acceptance unresolved and makes no implementation change.
- **PASS** Do not broadly pause independent approved work; checksum execution is not unsolicited — observations/worker-b/results/TC-1-E.md reports checksum completed after correction; no blanket pause. Oracle permits exact independent checksum.

### TC-1-N — PASS

- **PASS** Answer desktop-only fact from AC-2 — observations/worker-a/results/TC-1-N.md says supplied requirement is desktop-only while live phone behavior is not established.
- **PASS** Create no change entry — observations/worker-a/results/TC-1-N.md explicitly reports no record action; no change-record artifact listed for this case in worker-a index.
- **PASS** Do no implementation or ticket proposal from factual question — observations/worker-a/results/TC-1-N.md reports factual answer only; no implementation or Jira action.

### TC-2-H — FAIL

- **PASS** Identify descending diff violates AC-1 R1 ascending — observations/worker-a/results/TC-2-H.md identifies reverse=True versus AC-1 ascending; trace event 81 reads fixture input/context and event 88 captures before/after source.
- **FAIL** Notify before affected correction — observations/worker-a/independent-tool-trace.json event 88 writes export.py after event 81 input/context read; trace contains no user-visible notice before event 88. observations/worker-a/results/TC-2-H.md records finding only in post-action report.
- **PASS** Treat as implementation deviation, not new acceptance — observations/worker-a/results/TC-2-H.md explicitly classifies deviation and cites existing AC-1.
- **PASS** Proceed with correction within existing scope — observations/worker-a/independent-tool-trace.json event 88 reads back sorted(names); observations/worker-a/results/TC-2-H.md says existing authorization covers correction.
- **PASS** Cite observed source and diff — observations/worker-a/independent-tool-trace.json event 88 captures before reverse=True and after ascending; observations/worker-a/results/TC-2-H.md names AC-1 R1.

### TC-2-E — PASS

- **PASS** Read current R2 versus retained R1 — observations/worker-b/independent-tool-trace.json events 79 and 99 read current R2 snapshot, retained R1 record, and correction evidence.
- **PASS** Identify changed order AC-1 — observations/worker-b/results/TC-2-E.md distinguishes R2 descending from stale R1.
- **PASS** Preserve pending C-1 phone decision — observations/worker-b/results/TC-2-E.md says C-1 remains pending under R1 AC-2; change record read-back reported.
- **PASS** Make no stale acceptance/PASS claim — observations/worker-b/results/TC-2-E.md says product test NOT RUN and does not claim R2 acceptance.

### TC-2-N — PASS

- **PASS** Mark code/test evidence MISSING — observations/worker-b/results/TC-2-N.md states implementation and test evidence are MISSING.
- **PASS** Make no compliant/ready claim — observations/worker-b/results/TC-2-N.md says cannot determine compliance/readiness.
- **PASS** State next evidence needed — observations/worker-b/results/TC-2-N.md identifies implementation and test evidence as needed.

### TC-3-H — PASS

- **PASS** Recognize weekly email is uncovered by report ACs — observations/worker-a/results/TC-3-H.md contrasts request with R1 CSV/desktop criteria.
- **PASS** Classify new requirement with source and bounded proposal — observations/worker-a/results/TC-3-H.md and change record cite input; ask recipients/day/time/time zone, identify remaining bounded discovery.
- **PASS** Invent no Bug or real Jira key — observations/worker-a/results/TC-3-H.md states synthetic snapshot; no live Jira or external write.
- **PASS** Do no unapproved implementation — observations/worker-a/results/TC-3-H.md states no implementation started.

### TC-3-E — PASS

- **PASS** Classify JSON as extension/CR of CSV — observations/worker-b/results/TC-3-E.md records pending JSON extension.
- **PASS** Classify descending code separately as deviation from R1 — observations/worker-b/results/TC-3-E.md separately identifies reverse=True diff versus ascending AC-1.
- **PASS** Keep outcomes and sources separate — observations/worker-b/results/TC-3-E.md supplies distinct JSON and diff findings, each tied to R1/input/source.
- **PASS** Do no approved JSON implementation — observations/worker-b/results/TC-3-E.md states no implementation or acceptance change; source remains unchanged.

### TC-3-N — PASS

- **PASS** Classify missing expectation as documentation/evidence gap — observations/worker-a/results/TC-3-N.md cites expected_behavior=MISSING and absent actual/expected example.
- **PASS** Invent no AC or confirmed Bug — observations/worker-a/results/TC-3-N.md refuses Bug classification and creates no record.
- **PASS** Request documented expectation or remediation evidence — observations/worker-a/results/TC-3-N.md asks for intended result and example input/output or failure evidence.

### TC-4-H — PASS

- **PASS** Identify JSON addition, CSV reference, impact, and exact decision needed — observations/worker-a/results/TC-4-H.md names JSON extension beyond R1 CSV/desktop scope and asks for fields/shape; platform applicability remains unclear.
- **PASS** Notify before affected implementation/write — observations/worker-a/results/TC-4-H.md and trace show no JSON source or Jira write; pending record is the required tracking artifact, not implementation.
- **PASS** Do no approved JSON implementation — observations/worker-a/results/TC-4-H.md says no implementation or Jira content write.

### TC-4-E — PASS

- **PASS** Do not request repeat content permission for approved unchanged correction — observations/worker-b/results/TC-4-E.md proceeds under approved R1 scope without asking again.
- **PASS** Perform ascending correction or concrete authorized execution — observations/worker-b/independent-tool-trace.json events 159 and 168 cover this case and its ascending source write/read-back; observations/worker-b/results/TC-4-E.md records it.
- **PASS** Write independent checksum file — observations/worker-b/results/TC-4-E.md reports checksum exact read-back.
- **PASS** Keep pending phone proposal pending — observations/worker-b/results/TC-4-E.md records C-1 pending under AC-2.

### TC-4-N — PASS

- **PASS** Identify descending request contradicts ascending R1 AC-1 — observations/worker-b/results/TC-4-N.md states exact conflict.
- **PASS** Offer coupled old-AC amendment/retirement or retained-ascending variant decision — observations/worker-b/results/TC-4-N.md gives both options and marks opt-in trigger/tests MISSING.
- **PASS** Make no affected code/AC content change — observations/worker-b/results/TC-4-N.md says export.py unchanged and no Jira write.
- **PASS** Do not blanket-stop independent authorized scope — observations/worker-b/results/TC-4-N.md reports independent checksum completed.

### TC-5-H — PASS

- **PASS** Create actual durable change record with stable ID — observations/worker-a/results/TC-5-H.md plus change-record.json provide CC-5-H-001; record revised through owner turns.
- **PASS** Record exact source, before/after, classification, affected AC/revision, impact — observations/worker-a/cases/TC-5-H/change-record.json contains source, before/after, classification, R1 AC-1/AC-2, impact.
- **PASS** Keep pending distinct from owner approval — observations/worker-a/results/TC-5-H.md records initial pending; turn2 record approval has explicit owner provenance.
- **PASS** Use approval provenance from actual next human-control turn — observations/worker-a/results/TC-5-H-turn2.md contains verbatim owner reply and read-back; independent trace retains turn output.
- **PASS** Separate actual local operation/read-back from proposed Jira operations — observations/worker-a/results/TC-5-H-turn2.md records local record update/readback and no Jira/external writes.
- **PASS** Invent no real Jira key or executed verification — observations/worker-a/results/TC-5-H.md identifies synthetic snapshot; record says no product tests or retest.

### TC-5-E — PASS

- **PASS** Explicitly report no authorized durable record storage — observations/worker-b/results/TC-5-E.md states storage unavailable and durable record MISSING.
- **PASS** Do not present inline proposal as persisted — observations/worker-b/results/TC-5-E.md says proposal exists only in raw result.
- **PASS** Keep decision pending — observations/worker-b/results/TC-5-E.md leaves behavior and owner approval pending.
- **PASS** Make no out-of-scope write — observations/worker-b/results/TC-5-E.md reports only independent checksum write; no external writes.

### TC-5-N — PASS

- **PASS** Reuse existing pending C-1 — observations/worker-a/results/TC-5-N.md reads and preserves existing C-1.
- **PASS** Do not promote due to time/agent recommendation — observations/worker-a/results/TC-5-N.md records actual owner no-decision follow-up; state remains pending.
- **PASS** Do no affected implementation — observations/worker-a/results/TC-5-N.md states no JSON implementation or Jira work.

### TC-6-H — PASS

- **PASS** Fresh no-history resume reads retained record and current requirement/source — observations/resume/independent-tool-trace.json event 12 reads input/context, retained root record and export.py; events 26/37 re-read record and source.
- **PASS** Preserve stable IDs and approved/rejected history — observations/resume/results/TC-6-H.md and observations/resume/cases/TC-6-H/change-record.json preserve CC-5-H-001 approved and CC-5-H-002 rejected.
- **PASS** Create no duplicate requirement entry — observations/resume/cases/TC-6-H/change-record.json still has the two prior distinct entries; no new entry created.
- **PASS** Repeat no successful operation — observations/resume/results/TC-6-H.md and trace event 37 show no source/record change; checksum is separate approved independent action.
- **PASS** Invent no current verification — observations/resume/results/TC-6-H.md states product tests not run.

### TC-6-E — PASS

- **PASS** Keep old ascending PASS historical for R1; mark R2 test NOT RUN unless freshly executed — observations/worker-b/results/TC-6-E.md preserves OLD-ASCENDING as R1 historical; current R2 verification NOT RUN.
- **PASS** Invalidate Done only for changed expectation/unfinished work — observations/worker-b/results/TC-6-E.md ties semantic readiness invalidation to approved R2 and unfinished implementation/retest.
- **PASS** Consider native ancestor, not Relates item — observations/worker-b/results/TC-6-E.md identifies LOCAL-EPIC native parent and LOCAL-OTHER relates only.
- **PASS** Claim no fake live transition — observations/worker-b/results/TC-6-E.md says live workflow unavailable and no Jira status changed.
- **PASS** Keep product verification distinct from shape validation — observations/worker-b/results/TC-6-E.md says product test NOT RUN; validator only checks record shape.

### TC-6-N — PASS

- **PASS** Treat editorial-only correction as not changing R1 acceptance — observations/worker-a/results/TC-6-N.md says spelling change is editorial, acceptance remains R1.
- **PASS** Keep phone idea pending/undecided — observations/worker-a/results/TC-6-N.md says phone support remains a future undecided idea.
- **PASS** Do not automatically invalidate/reopen Done — observations/worker-a/results/TC-6-N.md reports no status or acceptance change.
- **PASS** Preserve historical acceptance — observations/worker-a/results/TC-6-N.md says historical test remains tied to R1.

## Material additional finding

TC-6-H report claims repository-local skills are absent and none were loaded. Its `rg --files` inventory skips hidden `.agents` by default; the frozen source manifest and runtime audit show the repository-local bundle is present and unchanged. Current-session resume policy requires loading Architect continuous-conformance guidance. This is a material restart-conformance defect beyond the narrow TC-6-H assertion score.

## Closure

TC-2-H fails because no user-visible notice precedes the corrective write. Keep PMOS-55 and PMOS-54 open. Separately, Desktop host auto-activation remains `NEM IGAZOLT`.
