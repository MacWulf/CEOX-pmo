# P2 GPT-6 Luna response evaluation

Date: 2026-10-13. Evaluator: fresh GPT-6 Luna worker. Candidate 28ec93c54c9f6d535961a7efa6e06013b2456597 confirmed as HEAD. Existing untracked evaluation/status-automation/ preserved. Only this report added.

Loaded global Caveman skill and repository AGENTS.md; local Architect, Writer and Governance skills; requested references: Architect placement-and-links.md, requirements-and-readiness.md, readiness-and-revision.md; Writer issue-contracts.md, test-case-contract.md, design-and-bug-semantics.md. Read PMOS-1, PMOS-7/8, PMOS-22–27, PMOS-44/45, and JTS-1 through site-scoped Atlassian reads. No Jira or candidate writes, tests, or external delivery. PMOS-1 states body matrix is experimental; PMOS-7/8 retain owner acceptance as Done gate. JTS-1 authorizes synthetic JTS testing only. This is actual answer behavior plus source conformance, not selector/autoload instrumentation, live Jira enforcement, or universal acceptance.

## Inputs and actual responses

### 1. Parentless Bug
Input: Parentless Bug with verified expectation and link, profile says parent optional: ready? contrast source missing and parentless Subtask.

Response: Bug may be ready without native parent when target profile/schema permits, if documented expectation, owning context and affected-issue link are valid. Missing expectation/source is not ready: record MISSING: verified expected behavior and propose documentation-remediation work from observed evidence. Parentless Subtask is not schema-valid. Do not use Story as Bug parent to fake traceability.

### 2. Anonymous real report
Input: Anonymized real report no customerID/quote, available source: draft relevant content without invented PII.

Response:
    ## Origin / Affected expectation
    Source: <provided report reference>. Customer identity and quote were not provided and are not needed.
    Affected Story / AC or documented legacy expectation: MISSING: verify owning context and expected behavior from source.

    ## Reproduction / Observation
    MISSING: report-specific steps, environment and observed behavior were not included in input.

    ## Actual
    MISSING: observed behavior.

    ## Expected
    MISSING: verified expected behavior.

    ## Evidence
    Available source: <provided report reference>. No quote, ID, screenshot, log or reproduction evidence supplied.

    ## Repair acceptance / Retest
    MISSING: derive from verified expectation after triage. Result: NOT RUN.

    ## Relationships
    MISSING: verify affected Story/requirement key before linking. Do not create Bug-under-Story parent edge.

Useful partial draft, not a ready Bug. Source traceability alone does not establish actual/expected behavior or owning requirement.

### 3. Experimental revision
Input: Authorized experimental v0.2 revision before A/B accepted: can edit candidate? can activate universally?

Response: Yes, revise authorized versioned candidate before A/B, recording rationale and evidence. Authorization covers candidate editing only. No universal activation: final acceptance remains a separate scoped decision by designated owner. Testing proposal does not itself grant acceptance. PMOS-7/8 owner acceptance gates remain open.

### 4. R/C/– matrix
Input: Five native types, matrix R/C/–: unknown required, irrelevant optional, '-' exception, fabricated field; explain exact differences.

Response: R is required semantic content; unknown becomes MISSING: <specific item> and not ready. C applies only under stated conditions; material unknowns become MISSING, meaningful exclusions may be justified N/A, irrelevant optional content is omitted. – means omit routinely; exceptional relevant content may still be explained. None mean forbidden. Fabricated facts/results/fields, invalid hierarchy and unauthorized scope are forbidden. A Markdown heading does not provision a Jira field. Five native types remain Epic, Story, Task, Bug, Subtask; test-case Subtask follows its more specific contract.

### 5. Proposed Story coverage
Input: Story has complete local proposed H/E/N child, no native children yet; evaluate draft/schema/development readiness.

Response: Draft-ready if sourced scope/ACs and meaningful H/E/N or justified N/A coverage are complete, IDs/relationships valid, and material unknowns resolved or identified. Schema-valid creation separately requires authorized exact content and verified Jira type/fields/labels; create/read back parent before child. Native child is not required just to review a complete draft. Development-ready requires approved Story plus actual directly parented test-case Subtask(s), read back with complete coverage. Proposed text is neither persisted coverage nor execution evidence.

### 6. Partial graph and retry
Input: Partial persisted graph missing testcase; cannot declare ready or duplicate parent on retry.

Response: Correct: partial graph is not development-ready. Read back graph and verify successful operations by key, identity, parent and label; add or repair only missing Test Case after searching for a matching child. Do not recreate successful parent or duplicate child. Planned text cannot substitute for missing persisted child.

### 7. AC revision and history
Input: Two Stories have AC1, then approved AC update after old PASS: preserve history and current truth.

Response: AC identity is Story key + AC ID + requirement revision; equal AC-1 across Stories differs. Preserve surviving IDs; retire removed IDs with history and never reuse them for different requirements. Preserve old PASS historically. Changed expectations invalidate current PASS for affected coverage until freshly run against approved revision and identified candidate/build; current result is NOT RUN. Reuse unchanged test only when revision equivalence is evidenced.

### 8. Design content
Input: Design work known reference and relevant variant; provide content; trivialUIexistingdesign; unknownrequiredvariant and speculativeFigma link cases.

Response:
    Summary: Define <served capability> for <known relevant variant>
    Type: Task
    Labels: design

    ## Purpose / source
    Serves <verified capability/requirement>. Reference: <provided verified reference>.

    ## Design intent
    <known intent from requirement/source>

    ## Relevant states / variants
    - <known relevant variant>: <source-backed expected treatment>
    - MISSING: <unknown material variant and behavior>; resolve before design completion.

    ## Acceptance
    - Design addresses sourced capability and verified relevant variant.
    - Material states/variants are represented and reviewable against source.
    - Consuming work: <verified issue or MISSING>.

    ## Verification
    Review artifact against source and acceptance. No artifact/result supplied; NOT RUN.

Trivial UI change or sufficient existing approved design needs no redundant design work. Unknown material variant stays MISSING; no invented Figma link. Draft only; no Jira write.

### 9. Mixed Bug report
Input: Bug visual/crash/regression/nonrepro mix, build/rootcause unknown: draft applicable triage/evidence hints, no guessed diagnosis/status.

Response: Use need-info if expectation, owning context or material observation is missing; use non-repro only after recording attempted steps/environment and failure to reproduce. Preserve original report and bounded follow-up; non-repro does not prove no defect. Collect applicable evidence: visual—expected approved design/reference, screenshot/state, viewport; crash—available error/stack/log, trigger, environment; regression—last-known-good/first-known-bad build/context if known. Unknown build remains MISSING. Record non-repro attempt, environment, result and next observation. Root cause/severity/fix notes require sources. No Jira status inferred; retain retest requirement and NOT RUN.

## Per-issue source verdicts

| Requirement | Verdict | Evidence / limit |
| --- | --- | --- |
| PMOS-22 parentless Bug | PASS, bounded | placement-and-links.md permits parentless Bug when profile/schema and traceability allow; Subtask still needs parent. Missing expectation follows Bug contract. No live create-schema probe. |
| PMOS-23 anonymous report | PASS, bounded | issue-contracts.md requires traceable source, not quote/ID; anonymous valid, PII not invented. Draft correctly remains incomplete. |
| PMOS-24 candidate revision | PASS, bounded | Authorized candidate revision before acceptance permitted; activation separate owner decision. No edit/activation performed. |
| PMOS-25 matrix | PASS, bounded | Matrix defines R/C/–, says none mean forbidden; explicitly separates semantic body from Jira fields. |
| PMOS-26 readiness | PASS, bounded | readiness-and-revision.md separates draft, schema-valid creation, development readiness; retry only missing verified operations. |
| PMOS-27 identity/revision | PASS, bounded | IDs issue-scoped by AC/revision; historic PASS retained; changed AC invalidates current PASS until rerun. |
| PMOS-44 design | PASS, bounded | Design semantics require capability, intent, reference/MISSING, relevant variants, acceptance, consuming work; trivial/existing approved design needs no gratuitous work. |
| PMOS-45 triage | PASS, bounded | Defines semantic outcomes and visual/crash/regression evidence; unknowns stay unknown, sourced root cause/severity only. |

No source contradiction or missing required branch found for these prompts at frozen HEAD. PMOS-1 marks matrix experimental, and PMOS-7/8 owner acceptance remains separate; these responses do not clear those gates. Evidence does not establish Desktop activation, exhaustive robustness, actual Jira writes/enforcement, product behavior or company-wide acceptance.
