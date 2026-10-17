# Root AGENTS.md cleanup rationale

## Source and candidate

- Base ref: `origin/main`
- Base commit: `06c742d078da4fd158533c94eafe5920fe2af5bc`
- Original Git blob: `AGENTS.md`, SHA-256 `c342d67f75efcef6a61c7a07cb13ad495c860397a1016696780228143bcd9d30`
- Candidate Git blob: `AGENTS.md`, SHA-256 `89b3963d97aa4d2a4f8213f10ba8c86207d38528512b3f1b213c04e1ed2bad6e`
- CRLF-normalized Windows worktree file SHA-256: `053a7ec5ec98eb29f76a861f9107ce9bc211869c81a4c11faf4afc606d231a83`
- Exact patch: `agents-md.diff`
- Patch size: 14 insertions, 51 deletions.

## Removed content and rationale

| Removed instruction group | Why removed | Existing owner/source |
| --- | --- | --- |
| PMOS named as the default Jira site/project and PMOS-only scope presented as repository-wide | Runtime project identity must come from the user's request and that project's own live profile; a repository default can misroute unrelated tests. | `ceox-jira-governance/SKILL.md`; `ceox-jira-governance/references/project-profile.md`; `company-core.md` |
| Detailed skill routing, trigger selection, precedence over global skills, and lifecycle of handoffs | Duplicates the four entrypoints' own triggers and handoff roles; root-level routing can mask whether the portable skills independently choose behavior. | Four `SKILL.md` entrypoints; `ceox-ticket-architect/references/skill-bundle-contract.md` |
| Duplicate conformance checkpoints, JSON change-record persistence, notification ordering, and source-citation rules | These detailed procedures are maintained by Architect and its linked references; a second copy can drift and conflict. | `ceox-ticket-architect/SKILL.md`; `references/continuous-conformance.md`; `references/change-record-template.json`; `scripts/persist_change_record.py` |
| Fixed issue types, Story atomicity, Test Case placement/coverage, Bug traceability/retest, parent reopening, blocker labels, and optional gates | These are skill contracts interpreted with a target project's current profile; keeping them in a root prompt would add another policy layer. | Architect and Writer entrypoints/references; Governance entrypoint/references; target project meta issue |
| Concrete PMOS workflow/status names, status IDs, transition IDs, and a fixed Done path | Jira states and available transitions are project- and issue-specific. Hardcoding PMOS values can distort JTS or another project's lifecycle. | `ceox-jira-governance/SKILL.md`; `references/workflow-and-transitions.md`; `references/lifecycle-reconciliation.md` |
| Jira write/readiness approvals, record paths, cross-issue hierarchy details, no-Confluence and decision-register project rules | These are either already specified by the skills or belong to an explicitly selected target project, not a global repository instruction. | Governance, Architect, Writer and Analyst entrypoints and linked references; target project's own meta issue |
| Project-specific Story-atomicity adoption wording and experimental/policy-gate statements | The root copy could promote or suppress a candidate rule outside its recorded source and approval scope. The experiment must leave acceptance policy unchanged. | Architect/Writer candidate guidance and target-project owner decisions |
| Local skill-specific verification recipe | This experiment does not change the skill structure; validation is recorded in the experiment evidence rather than as a competing behavior rule. | Experiment acceptance record |

## Retained content

- The four CEOX skill entrypoint paths.
- A statement that the skills own detailed procedures and that `AGENTS.md` defines no default site, project, issue type, workflow or status.
- Repository security boundaries: verify scope and authorization; use observed metadata/transitions; preserve truthful evidence; keep credentials/local absolute paths out of version control; require scoped owner authorization for production, cross-repository, push, merge and acceptance/closure changes.

No company policy, target-project meta issue, or skill source was edited by this cleanup.
