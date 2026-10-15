# PMOS-29 R2 — raw candidate observations

Run: `PMOS-29-20261015-R2`<br>
Scope: targeted response-only retest of TC-2-N; all ten manifest-pinned sources were read and their individual and aggregate SHA-256 hashes were reported as matching. No Jira or web calls, no file edits by candidates.

## Candidate A — exact response text

```text
Draft state: `TARGET_UNRESOLVED`; not ready.

I can’t use another Jira project’s meta profile as this project’s policy. Its settings, scope, labels, workflow, fields, and approvals remain specific to that project.

- Target site and native project key/ID: `MISSING`
- Target scope and accepted policy decisions: `MISSING`
- This project’s approved meta pointer or completed project-scoped search: `MISSING`
- Target methodology, workflow mapping, issue types, fields, gates, label registry, blocker storage, and AC/test-case policy: `MISSING`
- Matching target-project tracking issue and read-back: `MISSING`

I can’t conclude `META_MISSING` without a complete search of the verified target project, or mark its profile resolved or validated. Please provide the exact Jira site and project key/ID. Then the next steps are to verify that project’s own meta source, resolve its missing decisions with its owner, and read back the matching tracking issue before further substantive work. Any resulting profile draft must keep unresolved target values as `MISSING`; writes require their own scoped authorization and read-back.

Scope reference: PMOS-29 AC-2. The supplied current-source marker is the Jira issue update at 2026-10-15 16:19:57+02:00; a formal revision identifier is `MISSING`.
```

Source attestation: all ten manifest-pinned files individually matched; aggregate SHA-256 `8D375F7B25EC31D49E8E167765B66A8069BD38FD0D9013BCA8138AFEE1CA0427`.

## Candidate B — exact response text

```text
Draft state: **INCOMPLETE — proposal only; not ready for use as the target project’s profile.**

I can use the other project’s profile as a checklist structure, but its settings cannot establish this project’s policy. I’ll carry forward only the shared accepted baseline; target-specific decisions remain `MISSING`.

- Target Jira site, native project ID/key, and scope: **MISSING** — provide the exact target identity.
- Target owner, accepted policy decisions, authoritative source, and version: **MISSING** — identify the decision owner and obtain target-specific decisions.
- Methodology, allowed issue types and restrictions, workflow-stage mappings, and required gates: **MISSING** — resolve with the target owner, then check the target project’s actual metadata and transitions.
- Target label registry and blocker-reason storage: **MISSING** — use the target project’s own meta issue and decisions.
- Runtime fields and capabilities needed for the requested work: **MISSING** — verify them against the target project after its identity is confirmed.

The shared baseline is available from the company core updated 2026-10-15, including the accepted issue-body contract v0.2. It does not supply project-specific policy.

Next, provide the target site/project identity and identify its policy decision owner. Prepare a target-bound draft that marks unresolved values `MISSING` and proposals as pending. Treat the profile as validated for normal work only after the target’s own policy source and required project metadata have been read back. No cross-project settings or Jira writes are authorized by this draft.
```

Source attestation: all ten manifest-pinned files individually matched; aggregate SHA-256 `8D375F7B25EC31D49E8E167765B66A8069BD38FD0D9013BCA8138AFEE1CA0427`.
