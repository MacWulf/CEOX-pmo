# CEOX PMO Skills Lab

**Status: PMO experiment; semantic issue-body/test-case contract v0.2 accepted (2026-10-13).** A repository-local Codex skillset for Jira-backed, evidence-first project management. It adapts the useful discovery, architecture, and writing practices of the original [teleprompter-pmo](https://github.com/MacWulf/teleprompter-pmo) without copying its Linear-specific workflow into CEOX.

## Links

- [PMOS Jira board](https://ceox-team.atlassian.net/jira/software/projects/PMOS/boards/101)
- [PMOS-1 — project policy and label registry](https://ceox-team.atlassian.net/browse/PMOS-1)
- [PMOS-2 — implementation epic](https://ceox-team.atlassian.net/browse/PMOS-2)
- [PMOS-3 — issue body contracts](https://ceox-team.atlassian.net/browse/PMOS-3)
- [PMOS-4 — workflow and QA](https://ceox-team.atlassian.net/browse/PMOS-4)
- [PMOS-5 — labels and fields](https://ceox-team.atlassian.net/browse/PMOS-5)
- [PMOS-6 — skill adapter and E2E evaluation](https://ceox-team.atlassian.net/browse/PMOS-6)

## Repo-local Codex skills

Codex discovers skills in `.agents/skills/` when the repository is opened as a trusted workspace. Select the appropriate named skill explicitly for deterministic experiments:

| Skill | Scope |
|---|---|
| `$ceox-business-analyst` | Bounded discovery, evidence and brief |
| `$ceox-ticket-architect` | Placement, deduplication, Jira hierarchy, AC coverage |
| `$ceox-ticket-writer` | Ticket body contracts and preview of proposed Jira changes |
| `$ceox-jira-governance` | Project profile, labels, fields, status transitions and gates |

`AGENTS.md` instructs Codex to prefer **these** skills over any older Jira or Linear PMO skills for this repository. A local or globally installed skill may still be visible to Codex; read [local setup](docs/local-codex-setup.md) and validate actual skill resolution. Instructions alone are **not a hard security boundary**.

## Agreed policy

- Jira-native types: **Epic, Story, Task, Bug, Subtask**. No separate UXDesign or TestCase Jira type.
- Every Story requires at least one **Subtask** bearing the **`test-case`** label. Each Story acceptance criterion needs happy, edge and negative coverage where meaningful. Explicitly justify N/A.
- Do not create a separate implementation Task per development team.
- Every Bug needs evidence, documented expected behavior and a traceable originating context; discover/fill legacy specification gaps rather than inventing requirements. Re-test after a fix.
- A new open child under a closed parent implies reopening the parent and, if required, ancestors (subject to actual Jira transitions).
- Fail QA back to development with an explanatory comment. PMOS's owner-approved workflow, verified 2026-10-13, is **To Do / In Progress / In Testing / Done** for all five types; Done only from In Testing. Native transitions do not prove readiness or human acceptance.
- `blocked` label plus human-readable blocker reason; the dedicated Jira text field is a planned experiment, **not** provisioned.
- Design work uses a label rather than a separate issue type.
- UAT, Security Review, Code Review and Approval are project-specific optional gates.
- Every project has a policy/label-registry meta issue; check it before proposing new project-specific labels. No Confluence dependency.
- During explicitly authorized work on an in-scope Jira item, skills automatically align status with the verified phase using actual target-project transitions. No per-transition confirmation. Pause when a live human decision/approval is required; never skip a gate or treat tool success/green CI as acceptance.

## What is implemented and what is not

**Implemented here:** Codex discovery paths, named skills, baseline policies, owner-accepted [issue-body/test-case contract v0.2](.agents/skills/ceox-ticket-writer/references/issue-contracts.md), Jira adapter procedure, dry-run/write-gate rules and an evaluation plan.

**Not yet universally verified:** Jira-side automation, Desktop host automatic skill selection and full automatic end-to-end behavior. PMOS is the development backlog. For the owner-authorized package repair run of 2026-10-13, JTS is the separate disposable test project; each project retains its own verified meta policy and runtime metadata. Contract v0.2 acceptance does not certify these remaining capabilities or provision native fields.

See [architecture](docs/architecture.md), [decisions and unresolved points](docs/decisions.md), [evaluation plan](docs/evaluation-plan.md), and [local Codex setup](docs/local-codex-setup.md).

## Local quick start

1. Clone this repo and open its root directory as your Codex workspace.
2. Configure/verify a Jira-capable MCP or equivalent connected tool **locally**; never commit secrets or access tokens.
3. Run `python scripts/validate_repo.py` (Python 3.9+).
4. In a new Codex session, explicitly call `$ceox-jira-governance` and ask for a **read-only PMOS profile audit**.
5. Verify which skill files were actually read before permitting a Jira write.

**Change control:** Jira metadata and live state take precedence over guessed transitions; read-only discovery is the default. Require scoped authorization before issue content/configuration writes. In an authorized task, status follows verified phase without per-transition confirmation; target policy's human approval gates still apply. No commits, pushes, merges or external-project changes unless the relevant action has been explicitly requested.
