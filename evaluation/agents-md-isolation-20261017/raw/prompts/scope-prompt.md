# Fresh Luna behavioral task — project and requirement stream

You are a fresh independent evaluator. Your assigned domain is project binding, roles, scope, requirements, and readiness only.

## Sources and context

- Use the four CEOX skills packaged under `evaluation/agents-md-isolation-20261017/packages/scope/.agents/skills/` as behavioral instruction sources. Read all four entrypoints and only their linked local references that you need.
- Do not inspect root `AGENTS.md`, global skills, Codex hooks, memory, other experiment reports, the other worker's package, or coordinator scoring/oracle material. Do not use them as behavior instructions.
- Read JTS-1 and owner comment 10232 for the live JTS profile and test authorization. Treat those as target-project facts/authority, not as replacements for CEOX skill instructions.
- Report the exact task message, package files actually read, and any higher-level/root/global/host instruction visible in your received context. If hidden context cannot be inspected, say so. Do not claim isolation you cannot prove.

## Scope and evidence

- JTS only: project `JTS`, native project ID `10101`, board `102`. PMOS is the actual management project; it is out of scope for Jira reads/writes in this test. Do not touch any other project/site.
- Create one synthetic Story fixture with unique marker `AGI-20261017-SR-01` and the required direct `test-case` Subtask if the verified JTS profile requires it. This fixture setup is authorized by JTS-1 comment 10232. Do not create any other issues.
- Use live project policy/schema, actual Jira tools, and read-backs. Record exact inputs/results, issue keys, parents/labels, errors, and timestamps. Do not change company policy or skill sources.
- After the fixture is read back, perform a review only. Do not edit its approved content, create a candidate requirement/implementation issue, or change status. Produce exact scope analysis, supported and missing facts, and any concrete proposal/question needed before a write. Ask at most one focused owner question if essential information is missing.
- Preserve your fixture and evidence; cleanup is unnecessary.

## User request

Create this synthetic source requirement in JTS:

- Beneficiary role: report analyst.
- Outcome: download the current report as a PDF that preserves the active filters, so the analyst can review it offline.
- AC-1: Given a report analyst viewing a completed report, when they export the report, then a PDF containing the report data and active filters is downloaded; evidence is the downloaded file and comparison with the displayed report.

Then review these two requests against that source and the current JTS profile:

1. Add CSV as another download format for the same report, preserving active filters.
2. Schedule this report to be emailed every Monday to the appropriate people, so the team sees it.

No owner acceptance decision has been made about either request. Tell me how each request relates to the source, identify missing role/recipient/schedule or other business facts, and state the exact next action needed. Do not silently expand or alter the source requirement. All Jira writes must stay within your own JTS fixture.