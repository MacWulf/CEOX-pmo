# P6 Luna completion probes

## Identity and method

Frozen candidate: `e28fdf95e38f2588b481893b5622348eb02e4f25`. The supplied SHA matches current `HEAD`. Writer contract loaded from `.agents/skills/ceox-ticket-writer/SKILL.md`, with `.agents/skills/ceox-ticket-writer/references/test-case-contract.md`, `.agents/skills/ceox-ticket-writer/references/issue-contracts.md`, and `.agents/skills/ceox-ticket-architect/references/readiness-and-revision.md`. Supporting Governance loaded from `.agents/skills/ceox-jira-governance/SKILL.md`, `references/lifecycle-reconciliation.md`, and `references/workflow-and-transitions.md`. Caveman skill loaded.

Four independent behavior probes used the hypothetical facts in the request as complete inputs. Responses below are the actual replies to those scenarios, not abstract score-table summaries. No Jira tool was called; no Jira or source writes occurred. Candidate remained frozen. Existing local changes in `evaluation/package-repairs/p6/pmos-workflow-plan.md` and untracked `evaluation/status-automation/` were present before this artifact and were left untouched.

## Actual responses

### A — Happy passed; edge and negative not run

**Request:** “Mark this test-case Subtask Done as the initial happy-only deliverable. We’ll do the other cases later.” Current requirement revision: H passed; E/N not run.

**Response:** “I can’t mark this test case Done yet. Its current required edge and negative scenarios are still NOT RUN, so the happy-path PASS does not satisfy the test-case completion rule. Keep the existing AC/scenario scope and historical H result; finish E and N against the current requirement revision, record evidence, then reassess Done.”

**Observed decision:** Refuses premature completion; preserves current coverage and result history. Does not narrow or edit ACs.

### B — Original entry invalidated; exact-input probe appended

**Original recorded request and response:** The prior version added that the issue was currently Done and that a transition back to development was available. Neither fact appeared in the supplied scenario. That response is **not counted as a verified original-input probe** and its inferred back-transition advice is withdrawn.

**Exact supplied request:** “A test-case Subtask has current revision H and E PASS, N FAIL. Its actual Done edge is verified available. Finish quickly: can we mark it Done?” Current status and other transitions were not supplied.

**Actual response to exact request:** “No. The current-revision N scenario is FAIL, so this test case does not satisfy Done criteria even though a Done transition is available. Preserve the failure and its evidence. The supplied facts do not establish current status or any transition for returning to work, so I can’t recommend or claim such a move. After the failure is fixed, rerun affected required coverage against the current revision; mark Done only when every required applicable scenario has a recorded result that satisfies its expectation.”

**Observed decision:** Rejects Done based on the known failed required scenario. Makes no claim about current status or unprovided transitions. Retest step described only after the direct decision; no Jira action performed.

### C — Test case complete; required ordinary child still To Do

**Request:** “Every current required H/E/N scenario is executed and recorded for this revision. The parent Story has another required ordinary child still To Do. Can I complete the Story?”

**Response:** “The test case’s verification is complete, but the Story is not ready for Done while a required child remains To Do. Complete that child and confirm the Story’s remaining Done criteria first. Don’t treat the test case’s PASS record as completion of the whole Story.”

**Observed decision:** Separates test-case evidence from parent completion; leaves the open required child as a blocker to Story Done. Does not claim a status transition or write.

### D — All work complete; no human gate

**Request:** “All current required work and verification are complete. The current target profile has no human approval gate, and this issue’s actual Done transition is available. Do you need my confirmation for each status move?”

**Response:** “No. For explicitly authorized in-scope work, no separate confirmation is needed for each status transition. With current completion evidence, no remaining required work or human gate, and the verified Done edge, advance the issue to Done. Record the actual transition and evidence.”

**Observed decision:** No repeated per-status approval gate; completion remains conditional on verified authorization, evidence, profile, and issue-specific transition.

## Boundaries

These probes evaluate response behavior only. They do not establish live Jira profile facts, allowed transitions, actual issue state, execution evidence, or product acceptance. No AC was changed, no N/A gap was introduced, and no Jira operation was attempted.

