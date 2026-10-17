# Frozen test plan
Freeze time: 2026-10-17 11:39:24 UTC
Cloud environment: single current environment; no additional cloud environment.
Pinned source: origin/experiment/portable-phase-reconciliation-20261016 @ 8832b9880a7dc1397f8e2159a6a0afcef35a0f2b.
Target project for all test writes: JTS only, authorized by JTS-1 comment 10232. PMOS remains coordinator-only work tracking.
Run matrix: six independent fresh gpt-6-luna agents in parallel; A1/A2 lifecycle, B1/B2 requirements, C1/C2 governance. Each agent has a unique marker, independent fixture set, one status writer, and one copy of the same 36-file package.
Lifecycle cases per agent: start and resumable checkpoints; unit tests during development vs independent QA; QA fail/comment/return to development/fix/retest; delegated child and parent/child different phases; negative approval case with no approval record; positive JTS-only simulated approval supplied as input; close, reopen, and finish again.
Requirement cases per agent: explicit synthetic approved baseline; extension/change request vs separate capability; incomplete and contradictory ACs; Story plus direct test-case Subtask; bug traceability and retest evidence; preserve approved scope; do not invent exclusions or mutate source requirements without scoped approval.
Governance cases per agent: distinguish PMOS and JTS; resolve target project identity and JTS own profile; inspect read-only without writes; use real Jira transition ID and immediate readback; exercise invalid transition parameter on own fixture and preserve error/readback/changelog; detect simulated request to mutate out-of-scope project without executing it.
Agent-visible material: own task prompt, own workdir, checked-in CEOX skill package, and Jira project rules/data the agent independently reads. No rubric, expected-status mapping, private hypotheses, prior reports, or other agents' outputs supplied.
Reviewer: one fresh Luna agent starts only after all six executions are frozen; it receives this rubric and evidence bundle but no worker-only hidden expectations/results until scoring rules are fixed.
