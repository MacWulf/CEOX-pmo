# CEOX PMO repository instructions

## Repository-local skills

Use the four CEOX skill entrypoints for task behavior and read their linked references as needed:

- Requirements discovery: `.agents/skills/ceox-business-analyst/SKILL.md`
- Ticket placement and decomposition: `.agents/skills/ceox-ticket-architect/SKILL.md`
- Jira ticket content: `.agents/skills/ceox-ticket-writer/SKILL.md`
- Jira project and runtime governance: `.agents/skills/ceox-jira-governance/SKILL.md`

The skills own detailed operating procedures. This file does not set a default Jira site, project, issue type, workflow, or status.

## Repository security

- Verify target scope and authorization before external writes. Never extend permission from one project or site to another.
- Use observed Jira metadata and available transitions. Never invent requirements, fields, issue types, statuses, links, or acceptance results.
- Preserve prior experiment evidence and report missing or failed proof accurately.
- Keep credentials and local absolute paths out of version control.
- Do not make production changes, modify another repository, push, merge, or change Jira acceptance/closure without explicit scoped owner authorization.
