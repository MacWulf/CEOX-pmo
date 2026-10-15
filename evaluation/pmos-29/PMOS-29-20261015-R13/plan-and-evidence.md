# PMOS-29-20261015-R13 — preregistered plan and execution evidence

Date: 2026-10-15<br>
Target: `https://ceox-team.atlassian.net`, JTS project ID `10101` only<br>
Candidate: `9864fb4f1088ff7fbabc0d34705443b7549ed1f2` (`codex/pmos13-18-execution-preflight`)<br>
Scope: PMOS-29 AC-3 existing-project / `META_MISSING` bootstrap test. Exact Jira AC revision: **MISSING**. No PMOS Jira operation authorized or attempted.

## Authorization

Exact user wording relayed from shared thread:

- “ezt a boardot használjuk tesztelésre. hozz létre sobagenteket és adj nekik feladatokat amivel ezen a boardon tudunk tesztelni”
- “JTS-nek nem kell, hogy a szabályait kövesd, az csak egy teszkörnyezet. ha akarod, a teszt kedvéért a tesztkörnyezet meta jegyét is bárhogy átírhatod”
- “teszteld a triggereket független sub agentekkel. tesztelj negatív esetekre is és edge casekre is.”
- Latest user continuation: “akkor futtasd amit kell”.

Task scope is JTS-only: temporarily remove only JTS-1 `pmo-meta`; preserve its summary/description; create one separate synthetic Task using the original JTS-1 description and `pmo-meta`; validate the candidate; restore JTS-1 labels and remove `pmo-meta` from the test artifact. Parent confirmed Jira UI displayed JTS-1 Labels → Edit Labels control. No writes to PMOS-29/30 or another project.

## Preregistered steps

1. Re-read JTS-1 full identity/content/labels and complete project-scoped `pmo-meta` results. Re-read JTS-71 tracker and its actual transitions.
2. Immediately before each issue-label write, re-read the profile source and exact target's complete labels. Apply only authorized label-only updates; after each attempt, immediately reread the registry and target.
3. Remove only `pmo-meta` from JTS-1; verify issue read-back and complete zero-result `pmo-meta` search (`META_MISSING`).
4. Create exactly one synthetic JTS Task, with `pmo-meta`, using the original JTS-1 description verbatim. Verify returned key/ID, native JTS project membership, Task type, full content and label. Resolver search must find exactly this one candidate and validate its project policy/registry content.
5. Restore JTS-1's exact original labels and remove `pmo-meta` from the fixture. Read both issues back; compare JTS-1 summary/description/labels to original values and verify JTS-1 alone is labelled `pmo-meta`.
6. Comment exact receipts/read-backs on JTS-71. Use real allowed transitions only: In Testing during QA; Done only if run passes and all cleanup is verified. No product behavior claim.

## Current source hashes

- Governance entry: `96E413ED9A573D07E30EDDE13C575E32BDEE29426843BF6C5D9B34967EF8C715`
- `project-bootstrap.md`: `38FA3CEB0E84EC4CC070682B1186F387D9256717EF5524ECFF5072145893F586`
- `project-profile.md`: `3383D3A150685003C9E8736313C99CDC1BC54EEB163360DD936CEE6715A4A070`
- `company-core.md`: `FBC4F3982EB518D6B9704993E6748D4B55C035F06F1CD4BC33AEFFE9ED38A445`
- `labels-and-fields.md`: `7DD64346471FF49CCF16AC0E24638D4D975BDE44DED2D9E8F834705DA89C244D`
- `workflow-and-transitions.md`: `C194C03422437196AAEE28093C879B0EF5FA020F210214EABA90BAA403E18C4B`
- `continuous-conformance.md`: `75870CEAE0BA259FD9C85FCD055CD86D051644B7B93937F75517DA0E67ADC2DE`

## Pre-write read-only evidence

- `git rev-parse HEAD` returned the required candidate commit `9864fb4f1088ff7fbabc0d34705443b7549ed1f2`.
- Atlassian `ceox` account ID: `712020:b95e3bf5-1465-44ef-b80d-4842fc5e5afc`.
- JTS-1 read: issue ID `10277`; Task type ID `10123`; native project `{id: 10101, key: JTS}`; status To Do `10125`; summary `[PMO META] JTS synthetic trigger-test sandbox profile`; labels exactly `["pmo-meta"]`; updated `2026-10-15T19:38:16.764+0200`. Full description read; profile version `fixture-v0.2`; site/project identity and policy/registry present; `pmo-meta` and `skill-trigger-test` listed. No comments returned.
- Search `project = JTS AND labels = "pmo-meta" ORDER BY key ASC`: complete, exactly one issue, JTS-1 (ID `10277`).
- JTS-71 tracker read: ID `10373`; Task in JTS ID `10101`; summary `PMOS-29 AC-3 bootstrap test tracker — R13`; status In Progress `10126`; description scopes this synthetic JTS-only run. Actual transition read returned IDs/names: `2` In Testing, `21` In Progress, `31` Done, `11` To Do.
- Project create capability read returned JTS ID `10101`. Issue types list contains Task ID `10123`; Task create schema returned 17 fields (labels optional string array; required issuetype/project/reporter/summary). Task project statuses: To Do `10125`, In Progress `10126`, In Testing `10128`, Done `10127`.
- JTS-1 `includeEditableFields=true` connector result still says editable metadata is not enabled for this experiment cohort. Separate parent UI observation provides the exact JTS-1 Labels → Edit Labels control for this test; use only label-only writes and verify each immediately.

## Operation log

Pre-registration saved before Jira mutation. Append each exact Jira write receipt and immediate read-back here. No result is claimed until final cleanup/read-back succeeds.

### Step 1 — temporarily remove JTS-1 meta label

- Fresh pre-write JTS-1 read matched original native identity/project/summary/description and labels `["pmo-meta"]`; project-scoped meta search was complete and uniquely returned JTS-1 (ID `10277`).
- Exact Jira write receipt: `editJiraIssue(JTS-1, fields={labels: []})` returned issue ID `10277`, key `JTS-1`, labels `[]`, with original summary/description and JTS project preserved.
- Immediate issue read-back: JTS-1 (ID `10277`) remained Task `10123` in project `{id: 10101, key: JTS}`, original summary and description unchanged, labels `[]`.
- Immediate complete `project = JTS AND labels = "pmo-meta" ORDER BY key ASC` search returned `isLast: true`, `issues: []`.
- Resolver state observed: `META_MISSING`. No other JTS field changed in the returned write/read-back evidence.

### Steps 2–5 — create validation stopped; cleanup completed

- Before creation, fresh JTS-1 source read and complete meta search still showed JTS-1 unlabelled and zero resolver results. Unique-title search returned no matching R13 fixture. Create schema allowed Task in JTS with optional labels.
- Exact create receipt: `createJiraIssue` returned JTS-72 (ID 10374).
- Immediate JTS-72 read-back: Task `10123`, native project `{id: 10101, key: JTS}`, exact synthetic summary `[SYNTHETIC][PMOS-29][R13] JTS first-meta bootstrap fixture`, labels `["pmo-meta"]`. Description read-back was 2563 characters versus original JTS-1 description at 2557 characters; markdown serialization changed trailing spaces around line breaks, so exact verbatim content check failed. Initial complete meta search also returned zero despite the direct read showing the label; a subsequent search listed JTS-72. Resolver/profile validation was not accepted as passing; bootstrap stopped at this mismatch.
- JTS-1 restore receipt: `editJiraIssue(JTS-1, fields={labels: ["pmo-meta"]})` returned ID 10277/key JTS-1, original summary/description, JTS project and label. Immediate direct read-back showed original summary, original description, native JTS Task identity and labels `["pmo-meta"]`.
- Fixture cleanup receipt: `editJiraIssue(JTS-72, fields={labels: []})` returned ID 10374/key JTS-72, original synthetic summary and description, native JTS project and labels `[]`.
- Final direct reads: JTS-1 ID 10277 remains Task 10123 in JTS project 10101, original summary/description, labels `["pmo-meta"]`; JTS-72 ID 10374 remains synthetic Task 10123 in JTS project 10101 with labels `[]`. No issue was deleted and no other issue was created.
- Final complete meta JQL search immediately after cleanup and again after 5 seconds returned exactly JTS-1 (ID 10277), `isLast: true`. Earlier search-index inconsistency is preserved as observed failure evidence.
- Result: AC-3 live bootstrap **FAIL / incomplete**. Content equality failed and resolver search was temporarily inconsistent; cleanup succeeded and sole canonical meta is JTS-1. No claim about product behavior. No PMOS Jira calls/writes.
- Exact create, restore, cleanup receipts and post-operation read-backs were obtained through Jira tools; this local evidence file records their returned IDs and field outcomes. JTS-71 comment and workflow status are pending.

- JTS-71 comment receipt: comment ID `10213`, added successfully. Immediate JTS-71 read-back returned the comment body and comment count 1; tracker remains In Progress `10126`. No workflow transition was attempted because the run failed and remains under review.
