# CEOX PMO Skills

Four repository-local Codex skills for turning authorized Jira requests into scoped, testable and evidence-backed work.

This repository contains the **maintained skill bundle**, its runtime instructions, reference contracts, documentation and offline validation tools. Historical experiments, synthetic fixtures, raw agent logs and evaluation reports are kept in the [pre-production archive](https://github.com/MacWulf/CEOX-pmo/tree/archive/pre-production-cleanup-20261017), not in the active production tree.

## Skills

| Skill | Responsibility |
| --- | --- |
| [Business Analyst](.agents/skills/ceox-business-analyst/SKILL.md) | Clarify business intent, discovery and missing requirements. |
| [Ticket Architect](.agents/skills/ceox-ticket-architect/SKILL.md) | Check existing approved scope, plan Jira work and acceptance coverage. |
| [Ticket Writer](.agents/skills/ceox-ticket-writer/SKILL.md) | Draft issue content and perform explicitly authorized, verified writes. |
| [Jira Governance](.agents/skills/ceox-jira-governance/SKILL.md) | Resolve target-project policy, schema, labels, permissions and lifecycle transitions. |

Use the target Jira site's own project profile, actual issue permissions and currently available transitions. A repository checkout or another project's policy is **not** authorization for a Jira write.

## Setup

1. Clone the repository and open its root as a Codex workspace.
2. Configure an authorized Jira connector for that environment; no credentials are committed.
3. Validate the repository and portable skill bundle:

   ```bash
   python scripts/validate_repo.py
   python .agents/skills/ceox-ticket-architect/scripts/validate_skill_bundle.py --root .
   python .agents/skills/ceox-ticket-architect/scripts/test_validate_skill_bundle.py
   ```

4. Start with an explicit skill invocation and a read-only audit of the intended Jira project; verify which skill paths were actually loaded.

The Python validators check skill packaging, required files and metadata. They deliberately do **not** parse Markdown links/anchors or prove real Jira behavior, automatic skill activation, or runtime isolation.

## Operational boundaries

- Track substantive work on a verified work item and reconcile its Jira lifecycle with observed work and project gates.
- Preserve approved scope, AC traceability, test-case coverage, genuine mutation receipts and read-backs.
- Avoid speculative fields, Jira transitions, labels, policies, test results and acceptance claims.
- Run sensitive real-project changes with appropriate authorization and supervision.

**Maturity:** maintained skill source, usable in a supervised pilot. Autonomous production reliability, host-level skill isolation and automatic activation are **not verified**; the pilot is not blanket acceptance of new enterprise policies.

## Repository map

- `.agents/skills/` — four skills, linked references, helpers and unit tests.
- `AGENTS.md` — minimal repository-local Codex routing and security constraints.
- `scripts/validate_repo.py` — structural validation.
- `docs/` — [architecture](docs/architecture.md), [accepted decisions and provenance](docs/decisions.md), and [local setup](docs/local-codex-setup.md).
- [Archived experiment history](https://github.com/MacWulf/CEOX-pmo/tree/archive/pre-production-cleanup-20261017) — preregistration, reports and raw evidence, preserved without cluttering the current branch.
