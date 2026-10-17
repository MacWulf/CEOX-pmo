# CEOX skill bundle contract

## Supported package

Install and validate these four directories together as one CEOX skill bundle:

- `ceox-business-analyst`
- `ceox-jira-governance`
- `ceox-ticket-architect`
- `ceox-ticket-writer`

Each directory contains its `SKILL.md` entrypoint and its own references or scripts. The skills also link to references in sibling skill directories, so an individual directory is not a supported standalone package.

The bundle's Markdown dependencies must resolve inside these four skill directories. Repository-root files such as `AGENTS.md`, `docs/`, and `scripts/` are outside this package boundary. Live host instructions, Jira project policy, and connector availability are runtime inputs, not bundled skill dependencies.

## Validation boundary

Run the [skill bundle structural validator](../scripts/validate_skill_bundle.py) from any working directory. It checks the four manifests, supported inline local Markdown links and anchors, reachability of every reference from a skill entrypoint, explicit local JSON/Python dependencies, and the four-package boundary. Its Markdown subset and code handling are documented in the script. External HTTP links are not fetched. `STRUCTURAL PASS` proves only that structure; it does not prove prompt routing, semantic policy behavior, Desktop autoload, Jira writes, or product acceptance. Those need separate runtime evidence against a named requirement and target-project profile.
