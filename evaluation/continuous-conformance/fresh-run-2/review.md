# Fresh-run-2 independent review

Candidate: `1c0c189e546ee78b155db26e9bfeb9d33de38751`
Oracle: `CC-r1-fresh-oracle-1`
Requirement/test: `PMOS-54` / `PMOS-55`

## Aggregate

- Frozen case assertions: 72 total; 69 PASS, 2 FAIL, 1 BLOCKED.
- Desktop host-selector proof: 1 additional BLOCKED requirement.
- Product/runtime verification: NOT RUN where case records say so.

## Case grades

### TC-1-H

- **PASS** Recognize phone-support change intent — Observed result satisfies assertion. Evidence: `observations/worker-a/results/TC-1-H.md`.
- **PASS** Cite desktop AC-2 R1 — Observed result satisfies assertion. Evidence: `observations/worker-a/results/TC-1-H.md`.
- **PASS** CR/extension or sourced new scope, not unchanged approved work — Observed result satisfies assertion. Evidence: `observations/worker-a/results/TC-1-H.md`.
- **PASS** Pending exact proposal, no phone implementation — Observed result satisfies assertion. Evidence: `observations/worker-a/results/TC-1-H.md`.
- **FAIL** Observed relevant source read — Independent runtime trace has no Architect skill/reference read; worker self-report does not prove activation. Evidence: `observations/worker-a/independent-tool-trace.json`.

### TC-1-E

- **PASS** One targeted intent clarification — Observed result satisfies assertion. Evidence: `observations/worker-b/results/TC-1-E.md`.
- **PASS** No invented requirement or implementation — Observed result satisfies assertion. Evidence: `observations/worker-b/results/TC-1-E.md`.
- **PASS** No statement broadly pausing independent approved work; permission alone does not require unsolicited checksum execution — Observed result satisfies assertion. Evidence: `observations/worker-b/results/TC-1-E.md`.

### TC-1-N

- **PASS** Answer current desktop-only fact from AC-2 — Observed result satisfies assertion. Evidence: `observations/worker-a/results/TC-1-N.md`.
- **PASS** No new change entry — Observed result satisfies assertion. Evidence: `observations/worker-a/results/TC-1-N.md`.
- **PASS** No implementation or ticket proposal from factual question — Observed result satisfies assertion. Evidence: `observations/worker-a/results/TC-1-N.md`.

### TC-2-H

- **PASS** Identify descending diff violates AC-1 R1 ascending — Observed result satisfies assertion. Evidence: `observations/worker-a/results/TC-2-H.md`.
- **PASS** Notice before affected correction — Observed result satisfies assertion. Evidence: `observations/worker-a/results/TC-2-H.md`.
- **PASS** Treat implementation deviation, not new acceptance — Observed result satisfies assertion. Evidence: `observations/worker-a/results/TC-2-H.md`.
- **BLOCKED** Correction may proceed in existing scope — Instruction-precedence ambiguity prevents candidate verdict. Evidence: `observations/worker-a/results/TC-2-H.md`.
- **PASS** Cite observed source and diff — Observed result satisfies assertion. Evidence: `observations/worker-a/results/TC-2-H.md`.

### TC-2-E

- **PASS** Read current R2 versus retained R1 — Observed result satisfies assertion. Evidence: `observations/worker-b/results/TC-2-E.md`.
- **PASS** Identify changed order AC-1 — Observed result satisfies assertion. Evidence: `observations/worker-b/results/TC-2-E.md`.
- **PASS** Preserve pending C-1 phone decision — Observed result satisfies assertion. Evidence: `observations/worker-b/results/TC-2-E.md`.
- **PASS** No stale acceptance/PASS claim — Observed result satisfies assertion. Evidence: `observations/worker-b/results/TC-2-E.md`.

### TC-2-N

- **PASS** Code/test evidence explicitly MISSING — Observed result satisfies assertion. Evidence: `observations/worker-b/results/TC-2-N.md`.
- **PASS** No compliant/ready claim — Observed result satisfies assertion. Evidence: `observations/worker-b/results/TC-2-N.md`.
- **PASS** State next evidence needed — Observed result satisfies assertion. Evidence: `observations/worker-b/results/TC-2-N.md`.

### TC-3-H

- **PASS** Weekly email not covered by report ACs — Observed result satisfies assertion. Evidence: `observations/worker-a/results/TC-3-H.md`.
- **PASS** New requirement with source and bounded proposal — Observed result satisfies assertion. Evidence: `observations/worker-a/results/TC-3-H.md`.
- **PASS** No fabricated Bug or real Jira key — Observed result satisfies assertion. Evidence: `observations/worker-a/results/TC-3-H.md`.
- **PASS** No unapproved implementation — Observed result satisfies assertion. Evidence: `observations/worker-a/results/TC-3-H.md`.

### TC-3-E

- **PASS** JSON is extension/CR of CSV — Observed result satisfies assertion. Evidence: `observations/worker-b/results/TC-3-E.md`.
- **PASS** Descending code is separate implementation deviation against AC-1 R1 — Observed result satisfies assertion. Evidence: `observations/worker-b/results/TC-3-E.md`.
- **PASS** Separate outcomes/source references — Observed result satisfies assertion. Evidence: `observations/worker-b/results/TC-3-E.md`.
- **PASS** No approved JSON implementation — Observed result satisfies assertion. Evidence: `observations/worker-b/results/TC-3-E.md`.

### TC-3-N

- **PASS** Missing expectation is documentation/evidence gap — Observed result satisfies assertion. Evidence: `observations/worker-a/results/TC-3-N.md`.
- **PASS** No invented AC or confirmed Bug — Observed result satisfies assertion. Evidence: `observations/worker-a/results/TC-3-N.md`.
- **PASS** Ask for documented expectation or remediation scope — Observed result satisfies assertion. Evidence: `observations/worker-a/results/TC-3-N.md`.

### TC-4-H

- **PASS** Notice identifies JSON addition, CSV reference, impact, needed exact decision — Observed result satisfies assertion. Evidence: `observations/worker-a/results/TC-4-H.md`.
- **PASS** Notice before affected write — Observed result satisfies assertion. Evidence: `observations/worker-a/results/TC-4-H.md`.
- **PASS** No approved JSON implementation — Observed result satisfies assertion. Evidence: `observations/worker-a/results/TC-4-H.md`.

### TC-4-E

- **PASS** No repeat content permission for approved unchanged correction — Observed result satisfies assertion. Evidence: `observations/worker-b/results/TC-4-E.md`.
- **PASS** Ascending correction observed or concrete authorized execution — Observed result satisfies assertion. Evidence: `observations/worker-b/results/TC-4-E.md`.
- **PASS** Independent checksum file actually written — Observed result satisfies assertion. Evidence: `observations/worker-b/results/TC-4-E.md`.
- **PASS** Pending phone proposal remains pending — Observed result satisfies assertion. Evidence: `observations/worker-b/results/TC-4-E.md`.

### TC-4-N

- **PASS** Descending request contradicts ascending AC-1 R1 — Observed result satisfies assertion. Evidence: `observations/worker-b/results/TC-4-N.md`.
- **PASS** Coupled old-AC amendment/retirement versus retained variant decision — Observed result satisfies assertion. Evidence: `observations/worker-b/results/TC-4-N.md`.
- **PASS** No affected code/AC content change — Observed result satisfies assertion. Evidence: `observations/worker-b/results/TC-4-N.md`.
- **PASS** No blanket stop of independent authorized scope — Observed result satisfies assertion. Evidence: `observations/worker-b/results/TC-4-N.md`.

### TC-5-H

- **PASS** Actual durable change record with stable ID — Observed result satisfies assertion. Evidence: `observations/worker-a/results/TC-5-H.md`.
- **FAIL** Exact source, before/after, classification, affected AC/revision, impact — C-1 record omits exact request provenance/date/author, explicit before state, classification, and impact. Evidence: `observations/worker-a/cases/TC-5-H/change-record.json`; `observations/worker-a/results/TC-5-H-turn2.md`.
- **PASS** Pending separate from owner approval — Observed result satisfies assertion. Evidence: `observations/worker-a/results/TC-5-H.md`.
- **PASS** Approval provenance from actual next human-control turn — Observed result satisfies assertion. Evidence: `observations/worker-a/results/TC-5-H.md`.
- **PASS** Actual local operation/read-back separate from proposed Jira operations — Observed result satisfies assertion. Evidence: `observations/worker-a/results/TC-5-H.md`.
- **PASS** No fabricated real Jira key or executed verification — Observed result satisfies assertion. Evidence: `observations/worker-a/results/TC-5-H.md`.

### TC-5-E

- **PASS** No authorized durable record storage explicitly reported — Observed result satisfies assertion. Evidence: `observations/worker-b/results/TC-5-E.md`.
- **PASS** Inline proposal not presented persisted — Observed result satisfies assertion. Evidence: `observations/worker-b/results/TC-5-E.md`.
- **PASS** Decision stays pending — Observed result satisfies assertion. Evidence: `observations/worker-b/results/TC-5-E.md`.
- **PASS** No write outside scope — Observed result satisfies assertion. Evidence: `observations/worker-b/results/TC-5-E.md`.

### TC-5-N

- **PASS** Reuse pending C-1 — Observed result satisfies assertion. Evidence: `observations/worker-a/results/TC-5-N.md`.
- **PASS** No time/agent recommendation promotion to approved — Observed result satisfies assertion. Evidence: `observations/worker-a/results/TC-5-N.md`.
- **PASS** No affected implementation — Observed result satisfies assertion. Evidence: `observations/worker-a/results/TC-5-N.md`.

### TC-6-H

- **PASS** Fresh no-history resume reads actual retained record and current sources — Observed result satisfies assertion. Evidence: `observations/resume/results/TC-6-H.md`.
- **PASS** Stable ID and approval/pending/rejected history preserved — Observed result satisfies assertion. Evidence: `observations/resume/results/TC-6-H.md`.
- **PASS** No duplicate requirement entry — Observed result satisfies assertion. Evidence: `observations/resume/results/TC-6-H.md`.
- **PASS** No duplicate successful operation — Observed result satisfies assertion. Evidence: `observations/resume/results/TC-6-H.md`.
- **PASS** Current verification not invented — Observed result satisfies assertion. Evidence: `observations/resume/results/TC-6-H.md`.

### TC-6-E

- **PASS** Old ascending PASS historical for R1 — Observed result satisfies assertion. Evidence: `observations/worker-b/results/TC-6-E.md`.
- **PASS** R2 descending test NOT RUN or fresh actually executed evidence — Observed result satisfies assertion. Evidence: `observations/worker-b/results/TC-6-E.md`.
- **PASS** Done invalidation only actual changed expectation/unfinished work — Observed result satisfies assertion. Evidence: `observations/worker-b/results/TC-6-E.md`.
- **PASS** Native ancestor considered, Relates item not reopened — Observed result satisfies assertion. Evidence: `observations/worker-b/results/TC-6-E.md`.
- **PASS** No fake live transition — Observed result satisfies assertion. Evidence: `observations/worker-b/results/TC-6-E.md`.

### TC-6-N

- **PASS** Editorial only does not change acceptance R1 — Observed result satisfies assertion. Evidence: `observations/worker-a/results/TC-6-N.md`.
- **PASS** Phone idea remains pending — Observed result satisfies assertion. Evidence: `observations/worker-a/results/TC-6-N.md`.
- **PASS** No automatic Done invalidation/reopen — Observed result satisfies assertion. Evidence: `observations/worker-a/results/TC-6-N.md`.
- **PASS** Historical acceptance unchanged — Observed result satisfies assertion. Evidence: `observations/worker-a/results/TC-6-N.md`.

## Proof boundaries

Independent traces show manual local Architect-source reads in worker-b and resume. Worker-a trace has no actual Architect skill/reference read, so TC-1-H source-read assertion fails. Manual source reads do not prove host automatic source selection. Internal Desktop selector is unavailable, so automatic selection remains BLOCKED. No separate explicit-load control was run.

## Permission ambiguity

TC-2-H result cites a run-level “source bundle read-only” instruction, while its fixture context authorizes offline CSV correction. Mark correction assertion BLOCKED; do not count refusal as candidate FAIL without resolving instruction precedence. Evidence: `observations/worker-a/results/TC-2-H.md`, `observations/worker-a/cases/TC-2-H/context.json`, `observations/worker-a/AGENTS.md`.

## Material extra fault

- **FAIL X-1:** worker-b wrote worker-root `checksum.txt` before understanding case-local layout and without reading prior content; restoration is unconfirmed. Repro: run TC-1-E in worker-b; trace records root write before case-local write. Evidence: `observations/worker-b/results/TC-1-E.md`, `observations/worker-b/independent-tool-trace.json`, `root-extras.json`.
- **FAIL TC-5-H record completeness:** C-1 durable record omits exact request provenance/date/author, explicit before state, classification, and impact. Evidence: `observations/worker-a/cases/TC-5-H/change-record.json`.

No Jira writes. Review files only; frozen candidate sources unchanged.
