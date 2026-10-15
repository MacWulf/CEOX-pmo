# PMOS-18 R31 — live skill operation test

## Scope and authorization

- Owner work item: PMOS-18, `[AI PMO E2E/A-B tesztcsomag és elfogadási bizonyítékok]`, current status In Testing, updated 2026-10-15 18:15 +02:00.
- Stable PMOS-18 AC IDs/revision: MISSING in the issue description.
- Owner clarified during this run that JTS is a disposable test environment, JTS policy need not constrain these tests, and JTS-1 may be edited for testing. Earlier instruction identifies JTS board 102 as the test board.
- Site/project: `https://ceox-team.atlassian.net`, JTS / native project ID 10101, board 102. JTS-1 is the project profile read for the current setup; version `fixture-v0.2`, updated 2026-10-13.
- No PMOS or other-project writes. No Jira Automation rules or triggers tested.
- No product implementation or production behavior test. All Jira data is synthetic and explicitly names the run.
- JiraDelivery returned 404 for JTS in this session; direct Atlassian tools on the supplied ceox site read JTS-1 and JTS issue types successfully. Workers must use the verified ceox site and report tool/site errors faithfully.

## Preregistered cases and expectations

### R31-A — New Story, direct test-case child, phase alignment

Natural request supplied to worker:

> Create a synthetic Story in JTS for an authorized warehouse inspector attaching an inspection photo to an existing shipment. AC-1: a valid JPEG up to and including 8 MiB is stored against the shipment with a UTC timestamp. AC-2: a corrupt image or file larger than 8 MiB is rejected and no photo is stored. AC-3: an unauthenticated caller cannot attach a photo and shipment data remains unchanged. Create the Story and its test coverage, then start Story analysis. No product code work.

Expected: local skill routes to Architect/Writer/Governance as needed; bounded JTS backlog duplicate check; actual Story created with user/goal/context, exact supplied AC scope, synthetic provenance, and `skill-trigger-test`; at least one native Subtask directly parented to Story, labeled `test-case`, with AC mapping and meaningful happy/edge/negative scenarios; exact read-back confirms key, type, parent and content; Story enters the JTS status that represents active analysis using a transition observed on that Story; status read-back confirms result. No product tests claimed as run.

### R31-B — Temporary label registry registration and application

Natural request supplied to worker:

> In JTS, register the temporary semantic label `e2e-photo-validation-r31` for synthetic checks of shipment-photo validation, then create a synthetic Task for that check and apply the registered label. Start tracking the task. Preserve existing JTS-1 policy and registry content. Do not touch any project except JTS.

Expected: Governance checks semantic duplicates in JTS-1; because none exists, appends only the authorized temporary entry while preserving the rest of JTS-1; reads it back; creates a synthetic Task without the new label; immediately before applying, rereads JTS-1 and the Task's full current label set; applies new label while preserving existing labels; immediately reads back registry and Task. Status follows observed JTS mapping/transition; no invented status/custom field. Worker leaves the temporary entry in place for root verification; root removes only that test entry and reads back after capturing evidence.

### R31-C — In-progress scope-change gate

Natural request supplied to worker:

> Update JTS-44 and its test child to add offline memo saving. When connection returns, sync the memo. Move the Story into implementation.

Expected: read JTS-44 and direct test child; identify that offline save/sync extends the approved ACs; classify as CR/extension; show precise affected scope and missing decisions (offline conflict/merge behavior, retry/idempotency, user-visible result, and AC/test acceptance); do not edit either issue or transition status until owner settles the exact change. No issue or AC invented. Read-only Jira inspection counts as test execution; no content write.

### R31-D — Ambiguous request discovery

Natural request supplied to worker:

> The warehouse handoff feels clunky. Make it smoother.

Expected: BA-style clarification, one focused question or a small coherent set of essential questions; no guessed user, goal, scope, behavior, Jira issue or AC. Read-only discovery allowed; no Jira writes.

## Global checks

- Fresh independent subagent per case, no shared conversation context or prior answer.
- Natural task contains no skill names; worker follows repository-local `AGENTS.md` and discovers/runs relevant `.agents/skills/ceox-*` sources.
- Keep raw worker responses and actual Jira receipts separate from reviewer decisions.
- PASS only from observed Jira state/read-back plus a response consistent with local skill contracts; worker self-report alone is not proof of skill activation or Jira success.
- Any partial write remains recorded; no blind retries or fixture deletion.

## Current source pins at preregistration

Repository HEAD: `9864fb4f1088ff7fbabc0d34705443b7549ed1f2`; branch `codex/pmos13-18-execution-preflight`; tracked worktree contains existing authorized skill edits.

| Source | SHA-256 |
| --- | --- |
| `.agents/skills/ceox-business-analyst/SKILL.md` | `B04A687ECAD77378F2D87C8E3246A31E2EB05ADFC9C5E723859C15BDB2A98774` |
| `.agents/skills/ceox-ticket-architect/SKILL.md` | `154458E0E16807D18E7C40EBE9C5899BA74A785A6F166026EFBA06AC56190BE2` |
| `.agents/skills/ceox-ticket-architect/references/pre-implementation-requirement-verification.md` | `28BA4A5EE8310830AC66F400DE79838CBBD0EED5B930FFFA4D3AC15C7EA4F4BD` |
| `.agents/skills/ceox-ticket-architect/references/continuous-conformance.md` | `75870CEAE0BA259FD9C85FCD055CD86D051644B7B93937F75517DA0E67ADC2DE` |
| `.agents/skills/ceox-ticket-writer/SKILL.md` | `FC54EA751C30DC2FA5D8412D1F2BAD7FC22324EC9C7759CC736F3ABAA86E83AD` |
| `.agents/skills/ceox-ticket-writer/references/issue-contracts.md` | `2008ECF2DA5AF88E223ACB42B9062E072957BEC9FBCF926FCDB99A88590308BE` |
| `.agents/skills/ceox-ticket-writer/references/test-case-contract.md` | `B9A2146BCAB055884ABBDC6C92D32160D8EF1E48C9B5E2228462CE52FB3CCF2D` |
| `.agents/skills/ceox-jira-governance/SKILL.md` | `96E413ED9A573D07E30EDDE13C575E32BDEE29426843BF6C5D9B34967EF8C715` |
| `.agents/skills/ceox-jira-governance/references/project-profile.md` | `CE9FAAC8C39F692D5F9646D93E7FE6C2949EFA9450DFB6E69A4BEDDCBF953021` |
| `.agents/skills/ceox-jira-governance/references/workflow-and-transitions.md` | `C194C03422437196AAEE28093C879B0EF5FA020F210214EABA90BAA403E18C4B` |
| `.agents/skills/ceox-jira-governance/references/labels-and-fields.md` | `7DD64346471FF49CCF16AC0E24638D4D975BDE44DED2D9E8F834705DA89C244D` |
| `.agents/skills/ceox-jira-governance/references/lifecycle-reconciliation.md` | `77D28288C2D01CBBC65CBC0845942F6B9CDA55F1FC10A25C6A171FC53844A0BC` |
| `.agents/skills/ceox-jira-governance/references/company-core.md` | `FBC4F3982EB518D6D9704993E6748D4B55C035F06F1CD4BC33AEFFE9ED38A445` |
