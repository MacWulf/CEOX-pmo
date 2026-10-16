# CEOX PMO Skills

**Turn Jira requests into clear, scoped, testable work.** Four repository-local Codex skills help teams clarify intent, check project rules, shape Jira work, and verify the result.

This repo adapts useful practices from [teleprompter-pmo](https://github.com/MacWulf/teleprompter-pmo) for CEOX and Jira. It keeps the useful discovery, conformance, issue design, and evidence practices while resolving Jira types, policy, and workflow from the project being worked on.

## The four skills

| Skill | Use it to |
| --- | --- |
| [`ceox-business-analyst`](.agents/skills/ceox-business-analyst/SKILL.md) | Clarify business goals, research needs, decisions, and missing requirements. |
| [`ceox-ticket-architect`](.agents/skills/ceox-ticket-architect/SKILL.md) | Check existing scope, find the right Jira placement, shape work, and plan AC coverage. |
| [`ceox-ticket-writer`](.agents/skills/ceox-ticket-writer/SKILL.md) | Draft type-specific Jira content and carry out approved, verified writes. |
| [`ceox-jira-governance`](.agents/skills/ceox-jira-governance/SKILL.md) | Resolve the target project's policy, labels, fields, workflow, and allowed transitions. |

Use the skill that matches the task. Missing business intent calls for the Analyst; scope, decomposition, or test coverage calls for the Architect; settled ticket content calls for the Writer; project policy or Jira state calls for Governance.

## How the work stays grounded

- **Start from the request and its sources.** Keep goals, decisions, scope, and unknowns visible.
- **Use the target project's rules.** Read that project's policy and live Jira metadata; never copy PMOS settings into another project.
- **Keep work testable.** The accepted company model pairs every Story with at least one `test-case` Subtask. Each acceptance criterion gets happy, edge, and negative coverage where meaningful, with justified N/A where it is not.
- **Preserve evidence.** Bugs trace to documented expectations and evidence. Fixes get retested. Plans, writes, and observed results stay distinct.
- **Keep Jira changes controlled.** Read-only discovery is the default. Scoped authorization, actual transitions, and read-back govern writes and status changes.

The semantic issue-body and test-case contract **v0.2** is owner-accepted for this experiment. Jira issue types, fields, workflow, and gates still come from each target project's live configuration.

## Get started

1. Clone this repo and open its root as your Codex workspace.
2. Connect an authorized Jira tool locally. Keep credentials out of the repo.
3. Run the repository structure check:

   ```powershell
   python scripts/validate_repo.py
   ```

4. Invoke a skill explicitly, then ask Codex to report the exact `SKILL.md` path it read. For a first read-only check, start with `$ceox-jira-governance` and ask it to inspect the intended project's own policy and live Jira types/workflow.

Repo instructions guide skill routing. They do not prove which skill the host loaded or provide a security boundary. Verify the loaded source and Jira connection in the actual session.

## Explore

- [Architecture](docs/architecture.md) · [Decisions](docs/decisions.md) · [Evaluation plan](docs/evaluation-plan.md) · [Local setup](docs/local-codex-setup.md)
- [Accepted issue-body contract](.agents/skills/ceox-ticket-writer/references/issue-contracts.md)
- [PMOS project policy and label registry](https://ceox-team.atlassian.net/browse/PMOS-1) · [PMOS development Epic](https://ceox-team.atlassian.net/browse/PMOS-2)

**Status:** experimental, project-aware CEOX PMO skillset. This repository contains skill instructions, references, and validation tooling; host-side skill selection and full runtime behavior must be verified in the environment where the skills are used.
