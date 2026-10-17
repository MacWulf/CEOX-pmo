# Explicit project bootstrap

Use this flow only when the user asks to create a Jira project or initialize an existing project that has no valid PMO meta issue. It is a narrow bootstrap path, not a default for ordinary ticket work.

## Work-tracking prerequisite

Apply the shared [company work-tracking rule](company-core.md#substantive-work-tracking) before substantive bootstrap work. If the target project exists, verify and reuse a matching issue in that project. If the target project does not yet exist, a matching, explicitly owner-approved source/management issue may track only the approved project creation and first-meta bootstrap through read-back and profile validation. Identify and read back that exact existing issue; do not invent a key, create a tracker silently, or treat the source issue as target-project policy or as authorization for Jira writes. If no matching approved tracker is available, mark it `MISSING` and pause affected bootstrap work until the owner identifies and approves one. Once the target project and first meta are validated, normal substantive work requires a matching issue in the target project before it starts.

## Classify target state

Bind all reads to the supplied Jira site and exact requested project identity. Use available connector operations and verify their actual scope and completeness.

| Observed evidence | Result |
| --- | --- |
| Target is unspecified, project lookup is inaccessible, or the result cannot distinguish absence from a permission/read error | `TARGET_UNRESOLVED` or `UNAVAILABLE`; do not claim the project is absent. |
| A complete, authorized lookup explicitly confirms that the exact requested project does not exist | `PROJECT_MISSING`; retain the exact requested name/key and any unknown fields as `MISSING`. |
| Project exists and its native site/project identity is verified; a complete search of that project finds no meta candidate | `META_MISSING`; do not search another project or site. |
| Exactly one candidate is found and its native project membership, authority, policy and registry content validate | `PROFILE_RESOLVED`; continue with live capability checks. |
| Multiple candidates, incomplete pagination, inaccessible content, invalid authority, or conflicting sources | `AMBIGUOUS`, `INCOMPLETE`, `UNAVAILABLE`, `INVALID`, or `CONFLICT` as evidenced; stop affected writes. |

Use clear, consistent state names or equivalent unambiguous wording. The labels in the table are recommended diagnostics: do not use generic `MISSING` or `RESOLVED` when they could hide whether the project is absent, its meta is absent, one policy source is resolved, or runtime capabilities are validated. `PROFILE_RESOLVED` means one valid project policy source was found, not that normal work is enabled. Mark the profile **validated for normal work** only after confirming its project identity and reading the current issue types, fields and applicable workflow/transition capabilities. `PROFILE_VALIDATED` means that complete read-back succeeded. These resolver results are diagnostics, not Jira statuses.

Follow [profile acquisition](project-profile.md#profile-acquisition) for meta-pointer precedence, project-scoped `pmo-meta` search, pagination limits, candidate validation, and resolution evidence. A 404 or empty result by itself does not prove absence when the connector may hide permission errors or pagination gaps.

## Draft the first meta issue

Use [first-meta draft provenance](project-profile.md#first-meta-draft-provenance). Separate:

- **Global accepted baseline:** report the values explicitly, not as an instruction to cite them: `Global baseline: .agents/skills/ceox-jira-governance/references/company-core.md — updated <exact date/revision read from its heading>; accepted issue-body contract: .agents/skills/ceox-ticket-writer/references/issue-contracts.md — v<exact accepted version read from that source>`. If the date/revision or contract version cannot be verified from the loaded sources, mark that value `MISSING`; do not replace concrete values with wording such as “current company baseline” or “accepted contract version.”
- **Target-project accepted policy:** cite an observed owner decision or valid target meta source.
- **Proposal:** mark as pending target-owner approval.
- **Unknown:** write `MISSING` and state how it can be resolved.

Draft the target identity and scope, policy sources/version, methodology and semantic workflow mapping, enabled issue types, gates, label registry, blocker-reason storage, AC/test-case policy, authority limits, capabilities, and conflicts. Do not copy another project's settings. Use only live project/template/type/field metadata or user-supplied exact values; unresolved meta issue type, template, policy, or required data stays `MISSING` and blocks that dependent create.

## Bound each operation

Prepare a read-only plan that names the exact target site/project, each requested operation, its inputs, authorizing decision, required connector capability, expected result, and read-back. Project creation and creation of the project's **first** meta issue are distinct operations and need explicit, operation-scoped authorization. Immediately before each distinct create, verify and record the capability for that exact operation and target; a project-create capability result does not prove first-meta-create capability, and an earlier capability read may be stale. Approval of a proposed skill behavior, draft, or test does not authorize either live write.

The bootstrap exception covers only the explicitly approved project create and first-meta create. It does not authorize ordinary issue creation/editing, label registration/application, workflow or field administration, or writes to another project. Do not require an already-existing meta issue to authorize its own first-meta create; instead require the exact approved bootstrap plan and live create capability. If a required value, capability, or operation approval is absent, stop that operation and give the precise owner decision or manual action needed. Preserve a supplied capability-read result as observed: when the fixture or current read says create is unavailable/not exposed, do not downgrade that result to merely `unverified`.

If first-meta issue creation is unavailable, name the missing capability and give a concrete route: after the required target inputs and first-meta draft are resolved and approved, ask an authorized project administrator to create that exact first-meta issue manually, then obtain its key and perform the same target-membership/content read-back. Do not imply that the manual route has been authorized or completed.

For `PROJECT_MISSING`, create the project only from the exact approved plan and verified supported template/type/capability. Read it back and confirm its native site, project key and ID before preparing the first meta issue. For `META_MISSING`, do not create another project; proceed only with the separately authorized first-meta operation. No live write is implied by a dry-run or by this procedure.

## Handle retries and partial outcomes

After each write, preserve the exact response, returned ID/key, and read-back. If a call times out or its outcome is unclear, keep it `UNKNOWN`; reread the exact target and search only within its verified project before retrying. Reuse a uniquely verified result, retry only a confirmed missing operation when the original operation authorization still applies, and stop on ambiguity or conflicting results. Never recreate a project or meta issue blindly, delete unknown data, or report an unobserved success. If retry authorization is absent, state that the next step is to obtain exact operation-scoped authorization; rereading alone does not authorize retry.

For a partial bootstrap, report completed, failed, unknown, and remaining operations separately, with their actual identifiers and evidence. Keep the approved source/management issue identified as the tracker through project creation, first-meta read-back and profile validation; preserve its exact key in each partial report. Once profile validation succeeds, require a matching target-project issue before normal substantive work. Keep any subsequent write pending until its exact authorization and capability are confirmed. Give a user or administrator a concrete manual step when the required connector capability is unavailable; do not invent an endpoint or imply a tool call occurred.

## Validate before normal Jira work

Read back and verify all of the following against the same target:

1. Native site and project identity, including returned project ID/key.
2. The meta issue's native project membership, issue identity/type, and required content/provenance.
3. The actual label registry and relevant accepted policy/approval sources.
4. Current issue types, fields, and workflow statuses/transitions needed for the next requested operation.
5. Any unresolved conflicts, missing data, or partial writes.

Only a complete, consistent read-back yields `PROFILE_VALIDATED` for normal work. This is not blanket write authorization: resolve the target project's policy and obtain authorization for each requested ordinary Jira operation. If any check is missing or conflicts, report the exact state and keep dependent writes stopped; never claim initialization or readiness from a plan alone.
