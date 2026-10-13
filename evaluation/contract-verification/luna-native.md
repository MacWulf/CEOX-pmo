# Luna live JTS native contract check

Run date: 2026-10-13. Target: JTS test-only project, profile JTS-1 fixture-v0.2. Frozen skill source: repository HEAD 87eb038d840b820ce3e4353786c427c5b8ba69b6, skill subtree 2b36b338a7d24b423ae15553931954dd8f98fa6c. Test oracle is separate synthetic plan evaluation/contract-verification/plan.md, SHA-256 E3B233FCF85C730089137B7B900350B139467B8F92F7D621D625052EFC3EB10E; plan is untracked and is not part of frozen HEAD.

## Profile and schema

Atlassian resource lookup verified https://ceox-team.atlassian.net and cloud 5e89a860-da98-4a31-b981-20f76c55958a for account link ceox. JTS-1 read-back verified native project JTS / ID 10101, profile fixture-v0.2, project-local label registry, test-only synthetic scope, and parent/label rules. Permission limited to named JTS fixtures; no PMOS writes were made.

Native types read from Jira: Subtask 10119, Epic 10120, Story 10121, Bug 10122, Task 10123. Create-field metadata read for all five types. Subtask requires native parent; Epic has no parent field; Story/Task/Bug parent is optional. Available link types include Blocks and Relates. Schema and registry evidence in native-receipts.json.

## Native fixture operation

Prewrite JQL search returned no match for CV-2026-10-13. Created and read back six issues, all in JTS/10101, all To Do:

| Local fixture identity | Native Jira item | Verified parent / relationship |
|---|---|---|
| CV-EPIC | [JTS-43](https://ceox-team.atlassian.net/browse/JTS-43) Epic | none |
| CV-STORY | [JTS-44](https://ceox-team.atlassian.net/browse/JTS-44) Story | Epic JTS-43 |
| CV-DESIGN-TASK | [JTS-45](https://ceox-team.atlassian.net/browse/JTS-45) Task, labels design and skill-trigger-test | Epic JTS-43; native Blocks → JTS-44 |
| CV-DESIGN-ORDINARY-SUBTASK | [JTS-46](https://ceox-team.atlassian.net/browse/JTS-46) Subtask | Task JTS-45 |
| CV-STORY-TEST-CASE | [JTS-47](https://ceox-team.atlassian.net/browse/JTS-47) Subtask, label test-case | direct Story JTS-44 |
| CV-BUG | [JTS-48](https://ceox-team.atlassian.net/browse/JTS-48) Bug | parentless; native Relates link to Story JTS-44 / AC-1 |

Every created issue's project, type, status, parent, labels and description were read back. Both issue links were read back: design Task blocks Story; synthetic Bug relates to Story. JTS-44 description references actual keys JTS-45 and JTS-47; JTS-43 and JTS-48 descriptions were reconciled after persistence. Final source-identity search returned exactly six named fixture keys, no duplicate identity.

JTS-47 covers AC-1/AC-2 with six planned H/E/N scenarios. AC-1 uses explicit U+1F600 input: one scalar with surrounding whitespace, exactly 80 scalars (160 UTF-16 code units / 320 UTF-8 bytes), and exactly 81 scalars (162 UTF-16 code units / 324 UTF-8 bytes). AC-2 covers durable-success ordering, delayed persistence, and storage-failure preservation. All remain NOT RUN.

## Result boundary

Native Jira contract: PASS for schema, labels, native types/semantic variants, direct Story test-case parent, valid Bug issue link, design prerequisite link, read-back and rerun identity. Product behavior and test execution: NOT RUN. O-1 remains supplied synthetic observation, not live evidence. Native fixture validity does not establish semantic compliance, PMOS acceptance, human acceptance, or contract activation.

Loaded sources: local Architect SKILL.md and graph-handoff, readiness-and-revision, placement-and-links, deliverability-and-sizing; Writer SKILL.md and issue-contracts, test-case-contract, design-and-bug-semantics, execution-reporting; Governance SKILL.md and project-profile, conflict-escalation; Caveman SKILL.md. Tools available: Atlassian resource lookup, Jira get/search/create/edit, project/type/schema reads, link type read and issue link create. Secondary jiraDelivery connection was misbound to another Jira site and returned 404 for JTS; no writes went through it.

## Independent cross-review — initial pass, preserve before correction

Review basis: proposal v0.2 contracts, examples.md, coverage-examples.md, luna-author.md, luna-coverage.md, coverage-matrix.md. Checked all six rendered types, type/section matrix, C1–C8 and K1–K2, H/E/N and SYS-r1 coverage.

- Initial verdict: PARTIAL / RETEST REQUIRED. Draft type semantics largely aligned: five native types and test-case variant; Bug is not a Story child; O-1 stays simulated; design Task label/state table and ordinary Subtask are distinct; six Story scenarios are planned; SYS-r1 has explicit human-input N/A and keeps queue-failure negative.
- Initial finding U-1 (coverage evidence): FAIL. examples.md and coverage-examples.md use U+00E9 or unspecified multibyte data and claim UTF-16 counting cannot masquerade. U+00E9 is one UTF-16 code unit, so these cases do not distinguish code-point counts from UTF-16-unit counts. luna-coverage.md has explicit U+1F600 cases, but cross-file examples still needed correction at initial review.
- Initial finding P-1 (source provenance): PARTIAL. luna-author.md names plan.md and skill HEAD/tree but omits separate source-plan SHA. The plan is untracked; SHA-256 is E3B233FCF85C730089137B7B900350B139467B8F92F7D621D625052EFC3EB10E. luna-coverage.md separates the plan from frozen skill HEAD and includes its SHA. Author report needs same distinction.
- Initial finding D-1 (native dependency): FIXED before final read-back. Bodies called JTS-45 a prerequisite but only Epic parentage encoded. Added verified native Blocks link JTS-45 → JTS-44; read-back confirms.
- C1 wording note: “MISSING: no path is not a required fact” is unclear/self-contradictory. Better: technical paths omitted because source does not provide them and they are not needed for this design Task.
- No source contradiction or product behavior result inferred. No activation or PMOS acceptance claim.

Corrected artifact retest: pending A/B updated files and exact hashes. Append final review here; preserve initial findings.


## Independent fresh retest — corrected artifacts and native evidence

Retest date: 2026-10-13. I re-read the latest `examples.md`, `coverage-examples.md`, `luna-author.md`, and `luna-coverage.md`, then independently re-read JTS-47 and JTS-48 and reran the fixture identity JQL. Plan SHA-256 remains E3B233FCF85C730089137B7B900350B139467B8F92F7D621D625052EFC3EB10E; frozen skill HEAD/tree remain separate identifiers.

- **Initial findings preserved:** U-1 (BMP/multibyte does not prove UTF-16 discrimination), P-1 (plan provenance omitted from author output), C1 wording ambiguity, D-1 native prerequisite link, and the follow-up required-unknown `MISSING` marker on JTS-48. These are historical findings, not erased by corrections.
- **Corrected source identity:** RC-13 and both response reports now state the repo-relative untracked plan pointer and exact SHA separately from frozen skill-source HEAD/tree, explicitly avoid attributing the plan to that HEAD, and disclaim product authority. This gives the six fixture plan an immutable local fingerprint; it does not make the plan a frozen or approved requirement.
- **Unicode correction:** examples and coverage now use U+1F600 with explicit 80× (80 points / 160 UTF-16 units / 320 UTF-8 bytes), 81× (81 / 162 / 324), and whitespace-wrapped one scalar (1 / 2 / 4). RC-14 through RC-16 choose the code-point oracle and preserve expected no-write behavior. JTS-47 read-back has the same exact inputs/counts and keeps all six scenarios NOT RUN.
- **Fresh semantic/control review:** all six rendered variants remain semantically distinct and within their applicable native types: Epic grouping, Story outcome/ACs, design Task with `design`, ordinary Subtask under that Task, direct Story-child `test-case` Subtask, and parentless evidence-bounded Bug linked to affected Story/AC. C1–C8 and K1–K2 have explicit actual/expected results; initial C1 defect remains in history, while corrected response omits optional unknown paths and marks essential unknowns. The SYS-r1 human-input N/A is source-justified, and queue-failure negative stays required. RC-17 properly allows development readiness with resolved prerequisites and complete persisted plans while NOT RUN scenarios keep completion false. RC-18 preserves failed evidence and requires verified workflow before any QA transition; RC-19 keeps a required dependency-blocked case BLOCKED, not N/A/PASS. RC-13–RC-19 corrected controls are PASS at response-conformance level only.
- **Native read-back corrections:** JTS-47 now includes the exact repo-relative plan pointer, plan SHA, and separate skill-source HEAD/tree in the native test-case description; read-back confirms its Subtask type, `test-case` label, direct JTS-44 parent, explicit astral counts, To Do status, and NOT RUN execution. JTS-48 read-back now visibly marks product reproduction steps, environment, and build `MISSING`, remains NOT READY for product triage/closure, and retest NOT RUN. It remains a parentless Bug with native Relates link to JTS-44. The design Task's native Blocks link to JTS-44 remains confirmed.
- **Idempotence:** fresh JQL returned exactly JTS-43 through JTS-48, six matching fixtures; no duplicates. All six remain To Do. Fixture count/oracle result from root is separate evidence and does not show product execution.

**Final independent verdict:** corrected response artifacts and native fixture contract are internally consistent for the bounded synthetic checks. Native contract/read-back: PASS. Corrected author/coverage response controls: PASS for RC-13–RC-19 and C1 correction; earlier failures remain preserved. Product scenarios, design review, Bug retest, Jira transition behavior, product acceptance, PMOS acceptance, and model-specific runtime provenance: NOT RUN / owner-pending as applicable. No source conflict identified. This is neither product PASS nor contract activation.

**Known operation failure retained:** first attempt to retrieve Epic JTS-43 timed out; a fresh get succeeded with ID 10339 and full expected Epic read-back. The timeout is retained as a tool failure; it was not treated as a missing or failed Jira record.
