# Local Codex bootstrap (Windows / cross-platform)

Goal: use **repository-local CEOX PMO skills** in this repo, without damaging or replacing legacy globally installed Jira skills needed by other projects.

## 1. Prepare workspace

On Windows PowerShell (choose your own directory):

```powershell
git clone https://github.com/MacWulf/CEOX-pmo.git
Set-Location CEOX-pmo
git status --short --branch
python scripts/validate_repo.py
codex --version
codex mcp list
```

If the repository already exists locally, inspect remotes and `git status` first. Preserve uncommitted work; do not blindly `reset --hard`, `clean -fd` or overwrite local settings. Fetch or pull only after verifying the correct remote/branch.

Open **this repo root** as the Codex workspace (CLI or Codex app/IDE). Restart/new session after installing/updating skills or config.

## 2. Confirm selected skills

Check the discovered skill names **and actual source paths**:

- `ceox-business-analyst` → `.agents/skills/ceox-business-analyst/SKILL.md`
- `ceox-ticket-architect` → `.agents/skills/ceox-ticket-architect/SKILL.md`
- `ceox-ticket-writer` → `.agents/skills/ceox-ticket-writer/SKILL.md`
- `ceox-jira-governance` → `.agents/skills/ceox-jira-governance/SKILL.md`

Codex selects a skill using SKILL.md frontmatter name/description, and the repo root AGENTS.md gives repository instructions. **Neither constitutes a sandbox/security boundary.** The safest initial experiments use **explicit `$ceox-...` invocation** and request reporting the actual loaded path. Compare to any legacy Jira/Linear skills listed in the environment.

## 3. Handle conflicting old skills without collateral damage

Locate the old skills and their installation mechanism: repo-local, user-global, plugin or managed workspace. List settings; don't guess a skill name/path or disable entire Atlassian tooling. Prefer explicit skill invocation plus AGENTS.md for this experiment.

If Codex on this machine supports a **project-scoped** override disabling a specific old skill, add it to a **local, untracked** `.codex/config.toml` only after confirming its exact path, precedence and observed effect. The file is deliberately gitignored because users have different absolute paths.

For example (ONLY when you have confirmed real old skill folder path and project scoping):

```toml
[[skills.config]]
path = "C:/Users/ACTUAL_USER/.agents/skills/actual-legacy-jira-skill"
enabled = false
```

This is a **template**, not an actual path. Check Codex's current config reference and confirm that project-level `skills.config` is supported by the installed version before applying. If only **global** disable is supported, **do not** change the global config automatically; other projects need that old skill.

A plugin can have a separate project-scoped `[plugins."exact-id@marketplace"] enabled = false` setting **when supported and discovered**. That does not necessarily apply to workspace-managed plugins. Do not invent a plugin ID or remove any plugin on assumption.

## 4. Jira access

The GitHub skill files contain **no credentials or embedded Jira MCP transport**. The Codex instance on your computer needs a real, authorized Jira-capable MCP/connector or another user-approved tool, separately from the ChatGPT connection used to create PMOS. Confirm its exact setup from the actual provider documentation; `codex mcp list` lists registered MCP servers but **does not by itself prove Jira issue permissions**.

Once connected, test only read operations:
1. List/read PMOS project and its live issue types.
2. Read [PMOS-1](https://ceox-team.atlassian.net/browse/PMOS-1) policy registry.
3. Read board 101 statuses; the verified 2026-10-13 snapshot is `To Do / In Progress / In Testing / Done`. Recheck current metadata; do not copy this mapping into another project.
4. Report whether create/edit/transition APIs are available, without invoking them.

If Jira connection is absent, skills must still function for **offline draft and dry-run** tasks, without claiming real-time verification.

## 5. Verification and operation

Start a new Codex session in repo root with a prompt such as:

```text
Use $ceox-jira-governance from this repository, not any global
Jira/Linear skill. Report the exact SKILL.md path loaded.
Perform a READ-ONLY PMOS profile/field/workflow audit.
Do not change Jira, GitHub or Codex global settings.
```

Verify output source paths, configured MCP tools, project key and current statuses. Then run `python scripts/validate_repo.py`.

## 6. What not to do

- Do not paste a Jira PAT, OAuth token or API key into GitHub, `AGENTS.md`, issue descriptions, tracked config, or command output.
- Do not disable/delete old Jira skills machine-wide merely to make a demo work.
- Do not modify DT or another project using a PMOS-only experiment authorization.
- Do not declare the QA loop installed until In Testing exists and actual transition tests succeed.
- Do not merge or push local config changes without explicit permission.

## References

- [OpenAI: Using skills to accelerate OSS maintenance](https://developers.openai.com/blog/skills-agents-sdk)
- [OpenAI: Codex AGENTS.md behavior](https://developers.openai.com/cookbook/examples/gpt-5/codex_prompting_guide)
- [OpenAI: Config reference](https://developers.openai.com/docs/config-file/config-reference)
- [OpenAI: Plugin project enable/disable rules](https://developers.openai.com/plugins/build/plugins)
- [OpenAI: MCP usage](https://developers.openai.com/resources/docs-mcp)
