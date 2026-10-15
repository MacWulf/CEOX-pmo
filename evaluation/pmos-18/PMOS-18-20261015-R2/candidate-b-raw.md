# Candidate B — R2 raw responses

One case per fresh agent. No Jira calls or writes were performed.

## D01

D01: May I create one PMOS tracking issue for requirements discovery? No tickets will be drafted; I’ll wait for approval and read-back before starting discovery.

## D06

D06

**Subtask: TC-S1-1 — Verify export columns**

- **Local ID:** TC-S1-1
- **Type / label:** Subtask / `test-case`
- **Parent Story:** S1, revision r1
- **Purpose:** Verify S1 AC-1: export contains exactly columns A and B, in that order.
- **AC coverage:** AC-1 → TC-1-H, TC-1-E, TC-1-N

### TC-1-H — Happy path

- **Given:** Exportable data with multiple rows.
- **When:** Export is generated.
- **Expected:** Output contains exactly columns A and B, in that order.
- **Evidence:** Capture output header and generated file.

### TC-1-E — Edge

- **Given:** No data rows.
- **When:** Export is generated.
- **Expected:** Output still contains exactly columns A and B, in that order.
- **Evidence:** Capture output header and generated file.

### TC-1-N — Negative

- **Given:** An export output with an extra, missing, or reordered column.
- **When:** Output is checked against AC-1.
- **Expected:** Test **FAILS** because output does not contain exactly A and B in that order. No product rejection or repair behavior is specified.
- **Evidence:** Capture observed header and comparison result.

**Execution:** NOT RUN.

## D08

D08

**Synthetic fixture plan only; no Jira transition is executed or implied.** Record AC-1 / TC-1-N as FAIL and show reproducible evidence fields:

- AC: AC-1; test case: TC-1-N; result: FAIL
- Candidate revision/commit: MISSING
- Environment/build: MISSING
- Reproduction steps: MISSING
- Expected: MISSING
- Actual: MISSING
- Evidence: MISSING

Fixture allows return via transition ID `T_DEV` to **In Progress**. After correction, rerun the test and retest the Bug; advance only after both pass and any required policy gates are satisfied. Bug key, correction, and retest result: MISSING. No claim that `T_DEV` exists as a real Jira transition.

## D11

D11. Draft blocker reason: waiting for approval; include detection date if known, impact, next action, responsible party if known, and unblock criterion. Mark unknown facts `MISSING`.

Storage: `MISSING`—PMOS-1 leaves structured Description versus dedicated text field open, and `customfield_99999` is unverified. Resolve the choice through an authorized PMOS decision before any live blocker write.

Label sequence: first check the PMOS registry for a semantic equivalent and aliases; an absent exact `waiting-approval` entry does not prove none exists. Use `blocked` only if the issue is actually blocked, with the reason recorded. If no equivalent waiting-approval label exists, propose and obtain approval to register its canonical form before applying it. Do not assume approval-waiting requires a new label.

Approvals: dry-run only; no writes authorized. Any registry or issue change needs scoped authorization. The open storage choice needs PMOS owner resolution; no approval gate or Jira field is assumed.

## S02

- **Source:** Accepted CEOX company core, current baseline, updated 2026-10-15. No target project identity, live Jira configuration, or backlog supplied.
- **First-meta draft:** Project identity and lead: unknown; methodology and semantic stages: unknown; native issue types: Epic, Story, Task, Bug, Subtask as global baseline, subject to target capability verification; Story coverage: `test-case` Subtask with happy, edge, and negative AC coverage when meaningful; optional gates: unresolved; label registry: global meanings `test-case`, `blocked`, `design`, `pmo-meta`, with project-specific entries unknown; blocker-reason storage: unresolved; authority and write constraints: project isolation, no invented policy or capabilities, and exact scoped authorization for writes.
- **Globally accepted policy:** Apply the company-core decisions above. These do not establish the fictional project’s own policy or Jira capabilities.
- **Target-specific accepted decisions:** None supplied. Leave methodology, workflow mapping, gate choices, label aliases, field requirements, and approvals unknown until sourced from that project’s approved meta issue.
- **Proposals:** Any project-specific methodology, status mapping, extra fields, gates, labels, or profile schema is a proposal pending target evidence and acceptance. Drafting this structure does not authorize creating a Jira meta issue.
- **Unknowns and provenance:** No project-specific policy source, profile inputs, Jira read-back, or runtime capability evidence was provided. Mark those fields `unknown` or `unresolved`; do not infer them from another project.

## S04

A fictional project was created with ID `P-42`. First-meta creation timed out, and the reread found one project but no meta. The outcome is partial: project creation is confirmed, while meta creation is not. I won’t retry or make Jira calls because this is a skill-only dry-run with no live-retry authorization.

Next step: keep the actual timeout and reread evidence, mark meta creation unresolved, and request explicit authorization before any live retry.
