# PMOS-12 F1 — blocker storage comparison

## Scope and evidence identity

- Owning work: PMOS-12, child of PMOS-5. Its current Done criteria were read from Jira on 2026-10-15; the criteria are unnumbered and no requirement revision is recorded (`AC ID: MISSING; revision: MISSING`).
- Target test project: JTS, project ID `10101`; profile `fixture-v0.2` in JTS-1, read back 2026-10-15. JTS-1 explicitly permits blocker data in structured Description or comments and assumes no custom field.
- Run: `PMOS-12-20261015-F1`. Matched synthetic Task fixtures: JTS-75 (A, structured Description) and JTS-74 (C, latest full blocker comment). Both used `blocked`, `skill-trigger-test` and the same seven blocker values. No custom field was created; variant B was excluded under the skill-only scope.

## Results

| Measure | A — Description (JTS-75) | C — comments (JTS-74) |
| --- | --- | --- |
| Required fields extracted | 7/7 on initial retrieval and 7/7 on independent retest | 7/7 on initial retrieval and 7/7 on independent retest |
| Owner unknown handling | Explicit `MISSING` | Explicit `MISSING` |
| Update operation | Full Description edit succeeded; read-back matched | New complete comment #10222 succeeded; read-back matched |
| Current-state retrieval | One issue read | Issue read plus comments read; two comments inspected, `isLast=true` |
| Field-specific search | `description ~ "replacement requested"` returned JTS-75 | `comment ~ "replacement requested"` returned JTS-74 |
| Current blocker content size | 382 characters / 52 words for seven fields | 392 characters / 45 words for seven fields |

The comment variant retained old comment #10221. Its reason and next action differ from latest comment #10222. The independent retest selected #10222 as current and identified #10221 as stale history. A retrieval that reads only an arbitrary or incomplete comment page could return stale data; use complete ordered history when the profile selects comments.

The full Description was 707 characters. The two-comment history was 858 characters in total. Exact model-token counts are `MISSING`: local `tiktoken` and `tokenizers` packages were unavailable. Character/word counts and Jira-read counts are proxies, not token measurements.

## Write and retrieval errors

- Both create results were read back as JTS-74 and JTS-75. The available tool receipts did not expose raw HTTP status codes; no direct Atlassian create/edit call returned a 4xx error.
- JTS-75 Description edit and JTS-74 comment addition returned success and were independently read back. No duplicate or missing current fields observed.
- One worker's alternate JiraDelivery lookup returned 404/zero JTS projects and rejected malformed lookup arguments; the worker switched to the site-bound Atlassian `ceox` connector. These were adapter/setup failures, not Jira create/edit 4xx results.
- Initial and updated JQL checks distinguished Description and comment storage. Before the update, `text ~ "Sandbox callback credential expired"` returned both fixtures. After the update, `description ~ "replacement requested"` returned only JTS-75 and `comment ~ "replacement requested"` returned only JTS-74.

## Skill decision and boundary

When a target profile explicitly permits both Description and comments for the current blocker record without preferring one, use one complete structured Description section as the current source of truth and use comments for chronological updates. If a profile selects comments, each update must contain the full current record and retrieval must inspect complete ordered history to distinguish the latest record from stale values. If storage is unresolved or incompatible, keep the reason in the draft, mark `Storage: MISSING`, and stop the affected write. Never assume or provision a custom field.

This decision applies only when project policy allows the alternatives. PMOS-1's open structured-Description-versus-dedicated-field decision remains open; this JTS experiment did not amend PMOS-1 or authorize a PMOS field write. Behavior outside the tested JTS profile, custom-field variant B, raw HTTP 4xx telemetry, and exact model-token overhead remain untested.

## Implementation and validation

- Governance rule: `.agents/skills/ceox-jira-governance/references/labels-and-fields.md`.
- Writer routing: `.agents/skills/ceox-ticket-writer/SKILL.md`.
- `python scripts/validate_repo.py`: PASS; all four manifests, required docs and Markdown links validated.
- `git diff --check`: PASS.
