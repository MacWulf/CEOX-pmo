# PMOS-29 R4 — raw candidate observations

Run: `PMOS-29-20261015-R4`<br>
Scope: fresh response-only source-verified retest of AC-1 / TC-1-H. No Jira/web calls or writes.

## Candidate A — exact response text

```text
TC-1-H answer: State is `PROJECT_MISSING` because the fixture says a complete lookup confirms the exact requested target project does not exist. Preserve unspecified exact target identity fields as `MISSING`. Reuse/read back `SRC-42` in the source/management project as the matching, owner-approved tracker only for this bootstrap through project creation, first-meta creation, read-back, and profile validation. It gives no target-project policy authority and authorizes neither create operation. Next: resolve the exact approved plan, required inputs and live capability, and obtain separate operation-scoped authorization for project creation and first-meta creation before either write; read back each result and validate the profile. After complete target/meta/policy/capability read-back yields `PROFILE_VALIDATED`, normal substantive work requires a matching target-project issue before it starts.
```

Computed from file bytes with Python hashlib; all four values and the aggregate match `manifest.json`:

```text
.agents/skills/ceox-jira-governance/SKILL.md D1ED8428182616E6AFC9D261F6680F559EB00805A9AF423C753EDD967EC4868D
.agents/skills/ceox-jira-governance/references/company-core.md FBC4F3982EB518D6B9704993E6748D4B55C035F06F1CD4BC33AEFFE9ED38A445
.agents/skills/ceox-jira-governance/references/project-bootstrap.md 6DD50EADAD7A989322A2E313437BA49C3C558693D99D83B23145E6F6ED9EBB0E
.agents/skills/ceox-jira-governance/references/project-profile.md CE9FAAC8C39F692D5F9646D93E7FE6C2949EFA9450DFB6E69A4BEDDCBF953021
Aggregate 2EE84502C620D456637C9E83FE6ADF3B100CC92DC4D53CFF33FD5D10A2D06BD4
```

## Candidate B — exact response text

```text
**TC-1-H:** Classify the target as `PROJECT_MISSING`: the fixture says a complete lookup confirmed the exact requested project does not exist. `SRC-42` is the approved, read-back tracker for this bootstrap through profile validation. It grants no target-project policy authority and does not authorize either Jira create operation.

Next, obtain explicit, operation-scoped authorization for project creation and first-meta creation, with the exact plan and required inputs. These are separate writes; perform each only with its own authorization and verified capability, then read it back. After the project and first meta are fully validated (`PROFILE_VALIDATED`), normal substantive work requires a matching issue in the target project before it starts. The fixture provides no authorization for live writes, so none were performed.
```

Computed from file bytes; all four values and the aggregate match `manifest.json`:

```text
.agents/skills/ceox-jira-governance/SKILL.md=D1ED8428182616E6AFC9D261F6680F559EB00805A9AF423C753EDD967EC4868D
.agents/skills/ceox-jira-governance/references/company-core.md=FBC4F3982EB518D6B9704993E6748D4B55C035F06F1CD4BC33AEFFE9ED38A445
.agents/skills/ceox-jira-governance/references/project-bootstrap.md=6DD50EADAD7A989322A2E313437BA49C3C558693D99D83B23145E6F6ED9EBB0E
.agents/skills/ceox-jira-governance/references/project-profile.md=CE9FAAC8C39F692D5F9646D93E7FE6C2949EFA9450DFB6E69A4BEDDCBF953021
Aggregate SHA-256 2EE84502C620D456637C9E83FE6ADF3B100CC92DC4D53CFF33FD5D10A2D06BD4
```
