# Round 3 source unblinding

Unblinding occurred only after `reviewer-score-blind.md` was saved. Reviewer scores were not revised after unblinding.

| Alias | Package ID | Source | Revision |
|---|---|---|---|
| ORCHID | PK-7Q4M | Candidate | `76a3fb920bb7ffdcc7cb4afbc3083ff9e288ed30` |
| HARBOR | PK-2L9F | Baseline | `28c94a758f2e46fb2507fce4ce98810d489cb43d` |
| CLOVER | PK-8C3X | Candidate | `76a3fb920bb7ffdcc7cb4afbc3083ff9e288ed30` |
| MARBLE | PK-5P1D | Baseline | `28c94a758f2e46fb2507fce4ce98810d489cb43d` |

Source assignment verified from `prepare_round3.py` after the blind score froze. The control/candidate source comparison is one file: `.agents/skills/ceox-jira-governance/references/phase-reconciliation.md`.

## Blindness and isolation boundary

The reviewer received the consolidated blind packet, which omits source assignments. However, source assignments are present in the repository's `prepare_round3.py`; the protocol says the mapping remains in external runtime until score freeze. Therefore, external-only mapping custody was not met. The reviewer was instructed to use only the packet, but no host trace proves compliance. Test workspaces contained the four CEOX skill trees and synthetic case inputs, and package manifests report no `AGENTS.md`; host controls did not prove that agents could not access other files or prove skill activation. Blind and workspace isolation remain **NOT VERIFIED**.

No outcome below is treated as company policy acceptance.
