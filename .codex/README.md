# Local Codex configuration

Intentionally no tracked `config.toml`. This repository uses `AGENTS.md` and `.agents/skills/` for Codex skills.

If a legacy Jira skill or plugin must be disabled **for this trusted repository only**, first discover the actual skill/plugin identifier and verify support in the installed Codex version. Add local override in `.codex/config.toml` (gitignored). Never copy a sample absolute path verbatim.

Do not globally remove Jira tooling: the four `ceox-` skills still need authorized live Jira tools to execute writes. See [local setup](../docs/local-codex-setup.md).
