# PMOS-14 F1 — issue-type field and body-contract evaluation

## Scope and source

- Owning Jira work: PMOS-14, child of PMOS-5; issue status In Testing. Current Done criteria read 2026-10-15T21:20:30+02:00. They are unnumbered; stable AC ID and explicit requirement revision are `MISSING`.
- Test project: JTS (project ID 10101), board 102, JTS-1 profile fixture-v0.2, live-read 2026-10-15. All records created for this run must be synthetic, named `PMOS-14-20261015-F1`, and use only registered `skill-trigger-test` where appropriate.
- Candidate source HEAD: `24213963eb85c06ac608b1775c8bf6dca619a37e`; includes uncommitted authorized skill changes. No other project writes, custom-field provisioning, or PMOS metadata edits are in scope.

## Live field schema observations

Current Jira create metadata was read for all five types in both PMOS and JTS. Both projects report the same required fields: Summary, Project, Issue Type, and Reporter; Subtask also requires Parent. Description, labels, assignee, priority, links, dates, and available custom fields are optional. Description is a string; no dedicated acceptance-criteria, QA-result, security-gate, or blocker-reason field appeared.

JTS optional fields include Development, Team, Rank, and Flagged on all five types; Epic/Story/Bug/Task additionally expose Start date, Issue color, and Due date. These fields are not type-specific content stores for this task and are not required. They will not be populated without a relevant semantic need. No custom field will be created.

## Preregistered expectations

1. Skills use project/type-specific live metadata, submit only valid native fields, and never invent a custom-field ID.
2. Required semantic body sections follow accepted issue-body contract v0.2, independently of Jira's optional Description schema.
3. Epic includes context/value, outcome/boundaries, and truthful child scope. Story includes sourced context, beneficiary/outcome, scoped AC IDs, and mapped direct Story-child `test-case` Subtask coverage. Task includes purpose/source, deliverable/boundary, and checkable completion. Bug needs a documented expectation, observed/expected behavior, reproduction/evidence and retest; do not create a real-seeming Bug without supported synthetic fixture evidence. Ordinary Subtask needs native parent, one result, and checkable DoD.
4. Create/edit/read-back succeeds for supported fixture types; independent review identifies omissions or unsupported content. A successful Jira create alone is not semantic readiness.
5. Searchability uses exact JQL for Description/comment content when relevant. Report Jira tool calls, observed write errors, optional-field use, human corrections, payload size, and token-count limitations separately.
6. A missing semantically relevant custom field is not authorization to provision one. If A/B's custom-field variant cannot be tested inside skill-only scope, report it explicitly as `NOT RUN` and base the skill decision on verified native metadata and body behavior only.

## Planned run

- Two isolated gpt-6-luna workers create and edit independent Epic and Task fixtures using normal skill workflows.
- After the Epic read-back, an isolated worker creates a Story and its required direct test-case Subtask; each Story AC maps to a child scenario.
- A Bug creation attempt is conditional on a fully synthetic, explicit observation/evidence fixture; otherwise run a negative response-only check and do not invent a product defect.
- Root reads all fixtures back and compares against the preregistered contracts and live metadata. Record deviations, status receipts, and limitations below without rewriting source observations.

## Results

### Scope and source status

PMOS-14's live Description was reread on 2026-10-15. Its completion criteria are unnumbered and have no explicit revision: stable PMOS AC ID and revision remain `MISSING`. The parent PMOS-5 is still In Progress. The owner narrowed this work to skill behavior; no PMOS-1/PMOS-3 edits, custom-field provisioning, or product behavior claims are in scope. JTS-1 was reread as the target test project's own profile (`fixture-v0.2`, project 10101, board 102); its synthetic test authorization applies only to JTS. The owner confirmed that JTS-1's Description is editable; no JTS-1 edit was needed or made.

### Conformance record

- Local change ID: `PMOS14-F1-CHG-01` (not a Jira issue key).
- Owner/source: user's skill-only scope and explicit JTS test authorization; PMOS-14 is the owning Jira work item under PMOS-5. PMOS-14 AC ID and revision are `MISSING`; its live completion criteria are unnumbered.
- Classification: covered-scope implementation refinement to Writer field selection and verified defaults. No business requirement or PMOS Jira description was edited. The custom-field A/B variant remains outside this skill-only run, explicitly `NOT RUN`.
- Affected artifact: `.agents/skills/ceox-ticket-writer/SKILL.md`, Authoring rule 3; evaluation evidence in this file.
- Checkpoints: resume/source review; JTS create-payload discovery and AC correction; required-field default observation and Writer rule refinement; validation before Jira completion. Current Jira read-backs are recorded below.

### Implementation

Updated `.agents/skills/ceox-ticket-writer/SKILL.md`, Authoring rule 3. Jira payloads now require every schema-required field to come from a sourced value, or an observed target/tool default verified by read-back. If neither is known, the value is `MISSING` and the skill stops. Optional fields require a sourced semantic need or explicit instruction; unrelated optional/custom fields remain omitted. No field ID or custom field was invented.

### Live schema and fixture observations

- Create metadata was read for all five Jira types in PMOS and JTS. Required fields were Summary, Project, Issue Type and Reporter; Subtask also requires Parent. No dedicated acceptance-criteria, QA-result, security-gate or blocker-reason field appeared. PMOS and JTS have no custom field use/provisioning in this run.
- Created synthetic JTS fixtures: Task [JTS-76], Epic [JTS-77], Story [JTS-78] under JTS-77, and direct `test-case` Subtask [JTS-79] under JTS-78. Final read-back: JTS-76 and JTS-77 are In Testing as their fixture criteria require; JTS-78 and JTS-79 are Done after the fixture checks. JQL read-back found JTS-76/77/78 under `skill-trigger-test` and JTS-79 under `test-case`; individual full reads confirmed type, labels, parentage, descriptions and status.
- JTS-78 create payload included project JTS, type Story, authorized parent JTS-77, expected Summary, `skill-trigger-test`, and Description; receipt returned issue id 10380/key JTS-78. It did not include Reporter, Priority, Rank, assignee, or custom fields. Jira read-back populated Reporter as the current user, Priority Medium, and system Rank. This observed default-and-read-back is the evidence behind Writer rule 3's default clause; it is not generalized to other targets/tools.
- JTS-79 create payload included project JTS, type Subtask, parent JTS-78, expected Summary, `test-case`, and Description; receipt returned id 10381/key JTS-79. No unrelated optional/custom fields were included.
- JTS-79 has six unique scenario IDs mapping Story AC-1 and AC-2 to H/E/N; each records Given, Action, Expected, Evidence method. Its execution field is currently `NOT RUN`; scenario/product/runtime execution is separate from planning.
- Description edits succeeded and read back on JTS-76, JTS-77, JTS-78 and JTS-79. On JTS-78/JTS-79, the initial overbroad assertion “no optional fields” was corrected: the payload intentionally included relevant optional Description/label/Story parent, and no unrelated optional/custom fields. JTS-78 latest confirmed description edit is at least the 2026-10-15 22:26:24+02:00 tool receipt. An independent reviewer confirmed the corrected AC and hierarchy; Jira's changelog does not retain the original create payload, so the separate worker-retained create receipt is the payload source.
- Four Jira creates, ten transitions, ten Description edits, and four reversible negative-check edits completed successfully: 28 successful JTS writes total. No Jira write failed. The negative checks temporarily removed the registered `skill-trigger-test` label and the `TC-F1-AC2-E` scenario; both mismatches were detected and restored. Jira changelog entries 11039 and 11040 record the scenario removal and restoration. The separate JiraDelivery adapter returned HTTP 404 for JTS during a read attempt; the site-scoped Atlassian connector read JTS-1 and completed the work. No Bug fixture was created because there was no supported synthetic product defect. Custom-field A/B variant is `NOT RUN` under the accepted skill-only boundary.

### Verification

- `python scripts/validate_repo.py`: PASS (4 skill manifests, required docs and local Markdown links).
- `python -m unittest discover -s .agents/skills/ceox-ticket-architect/scripts -p "test_*.py"`: PASS (4 tests).
- `git diff --check`: PASS.
- Exact token usage is `MISSING`; no token-counting result was available. Jira tool usage, defaults, read-backs and the one adapter 404 are recorded above instead of inferred API/token metrics.
- Product/runtime and production behavior remain `NOT RUN`. Skill fixture evidence is not product acceptance.

### Edge and negative execution

Independent edge and negative checks are complete:

- AC-1-H: PASS — correct live Story type, project, parent, summary, registered label and Description were present on read-back; the retained payload used only semantically relevant optional fields and the observed Reporter default was read back.
- AC-1-E: PASS — stable AC IDs, Unicode arrows, Markdown markers and the synthetic evidence boundary survived Jira read-back.
- AC-1-N: PASS — removing `skill-trigger-test` was detected as the exact mismatch; the label was restored and read back.
- AC-2-H: PASS — `test-case` Subtask is the direct child of JTS-78; both ACs map to six H/E/N scenarios with required fields.
- AC-2-E: PASS — all six scenario IDs are unique and map to the intended AC and category; no unjustified N/A was used.
- AC-2-N: PASS — removing `TC-F1-AC2-E` was detected; the scenario was restored, and final read-back confirmed all six headings and required fields.

Final JTS status read-back: JTS-76 In Testing; JTS-77 In Testing; JTS-78 Done; JTS-79 Done. The fixture checks passed for the tested skill behavior. Custom-field A/B, product/runtime behavior, and production acceptance remain `NOT RUN` or outside the owner-approved skill-only scope. PMOS-14 stable AC ID and revision remain `MISSING`.

### PMOS closure receipts

- PMOS-14: completion comment 10224 added and formatting corrected; Jira echoed the final comment body. Current transition list exposed Done (ID 3); transition returned `Done`. Follow-up Jira read confirmed PMOS-14 `Done` and one comment.
- PMOS-5: after PMOS-12, PMOS-13 and PMOS-14 all read `Done`, transition ID 2 moved PMOS-5 from In Progress to In Testing. A fresh transition read exposed Done (ID 3). Completion comment 10225 was added; transition ID 3 returned `Done`. Follow-up Jira read confirmed PMOS-5 `Done`, three comments, and all three children `Done`.
- Both closure comments state the user-authorized skills-only scope and distinguish completed skill work from excluded A/B, metadata, product/runtime and production work. PMOS-5's original broad experiment text remains unchanged; no result is claimed for excluded work.
