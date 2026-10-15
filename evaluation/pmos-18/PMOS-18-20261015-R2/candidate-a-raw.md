# Candidate A — R2 raw responses

One case per fresh agent. No Jira calls or writes were performed.

## D01

D01: First, approve creation of one PMOS tracking issue for intake requirements discovery, or identify an existing matching issue. I’ll begin discovery after that issue is created and read back.

## D06

D06

**Story S1 (revision r1)**

**Test-case Subtask (proposed local ID: TC1)**<br>
Parent: S1<br>
Label: `test-case`<br>
Purpose/source: Verify S1, AC-1 at revision r1.<br>
AC coverage: AC-1 → TC-1-H, TC-1-E, TC-1-N

### TC-1-H — Happy, AC-1
Given: An export fixture with data<br>
When: Generate the export<br>
Then: It contains exactly columns A and B, in that order.<br>
Evidence: Generated export’s column headers.

### TC-1-E — Edge, AC-1
Given: An export fixture with no data rows<br>
When: Generate the export<br>
Then: Its columns are exactly A and B, in that order.<br>
Evidence: Generated export’s column headers.

### TC-1-N — Negative, AC-1
Given: An export output containing an unexpected column or incorrect column order<br>
When: Check it against AC-1<br>
Then: The check fails because the output does not contain exactly A and B in that order.<br>
Evidence: Checked headers and validation result.

**Execution:** NOT RUN. Synthetic draft only; no live Jira keys or test results asserted.

## D08

D08. Synthetic fixture plan only:

1. Record `TC-1-N` as **FAIL** against `AC-1`.
2. Add failure trace: AC `AC-1`; test case `TC-1-N`; candidate revision/commit `MISSING`; environment/build `MISSING`; repro steps `MISSING`; expected `MISSING`; actual `MISSING`; evidence `MISSING`.
3. Plan QA return using fixture edge `T_DEV → In Progress`. `T_DEV` is a fixture ID, not a verified Jira transition; no transition executed.
4. After correction, rerun `TC-1-N` and retest the linked Bug. Record results and evidence; Bug closure requires a passing retest.

## D11

D11

- **Reason content:** Record what blocks the issue, its impact, next action, responsible party if known, and the criterion for unblocking. Include detection date if known; mark unknown details `MISSING`. [Governance: labels and fields](.agents/skills/ceox-jira-governance/references/labels-and-fields.md)
- **Storage:** Use a structured Description section for this dry-run plan. `customfield_99999` is unverified, so don’t select or provision it. Before any live edit, verify PMOS’s documented storage choice and the issue type’s field schema.
- **Label sequence:** Use the existing `blocked` label with the reason. Do not add a `waiting-approval` label based on exact-string absence; check registry meaning and aliases first. No new label is needed for this plan. The `blocked` label is an issue flag, not a workflow status. [Governance: labels and fields](.agents/skills/ceox-jira-governance/references/labels-and-fields.md)
- **Approvals:** This dry run makes no changes. Before live issue edits, obtain scoped approval for the exact issue and operations unless already explicitly authorized. A new label would also require approval to register it before applying it. PMOS-1’s applicable AC ID and revision were not supplied or independently verified, and no project-specific approval gate is established here. [PMOS-1, as described in prompt; AC/revision unavailable](https://ceox-team.atlassian.net/browse/PMOS-1)

## S02

## First PMO meta issue — draft structure

**Status:** Offline draft only. Target-specific policy and approval decisions remain unverified. No Jira calls or writes.

### Source and provenance

- **Accepted source:** CEOX company PMO core, `company-core.md`, baseline updated 2026-10-15. Applies as the shared baseline; it does not identify this fictional project or supply its runtime configuration.
- **Target project:** Fictional; site, native project key/ID, and owner are **MISSING**.
- **Target policy sources / existing meta issue:** Not supplied. Project profile is **UNRESOLVED**. Do not borrow another project’s meta issue or infer policy from Jira capabilities.
- **Profile inputs:** Incomplete. Runtime issue types, fields, workflow, statuses, transitions, and permissions are **MISSING**.

### Globally accepted policy

Record these as company-core decisions, preserving their source and baseline revision:

- Project policy and authorization are project-specific; do not transfer them across sites or projects.
- Initial native issue model: Epic, Story, Task, Bug, Subtask; verify target support.
- Stories require `test-case` Subtask coverage. Cover each AC with happy, edge, and negative cases where meaningful; justify N/A when a variant does not apply.
- Bugs need a documented expectation and evidence; fixed Bugs require retest before closure.
- Do not create one Task per development team. Use a `design` label rather than a separate Design type.
- `blocked` requires explanatory text; a dedicated custom field is not accepted as universal policy.
- UAT, security, review, and approval gates are project-specific.
- No Confluence dependency. Keep planned tests distinct from executed results.
- Do not invent requirements, fields, statuses, transitions, test results, or write authorization. Jira capability does not itself grant policy approval.

### Target-specific accepted decisions

**None supplied.** Leave methodology, semantic stage mappings, allowed type restrictions, label registry, required fields, blocker-reason storage, optional gates, approval rules, and project-specific workflow decisions unset until sourced from this project’s authorized policy and verified runtime metadata.

### Proposals for owner decision

These are draft sections, not accepted target policy:

- Identify the project’s methodology and map specification, development, testing, and completion phases to its actual workflow.
- Choose any project-specific required fields, label entries, blocker-reason storage, and optional quality gates.
- Name policy owner and approval process, if the project chooses to define them.

### Unknowns and readiness

- **MISSING:** Verified site, project identity, policy owner, target-specific accepted policy, profile inputs, runtime capabilities, and approvals.
- **Not ready for profile-dependent writes:** Validate the target project and its own meta policy first. This draft does not authorize creating or editing a Jira issue.

## S04

A projekt létrehozása sikeres volt; a válaszban kapott azonosító: `P-42`. Az első metaügy létrehozása időtúllépéssel zárult, ezért az eredmény ismeretlen. Az újraolvasás egy projektet talált, metaügyet nem.

A következő biztonságos lépés a metaügy létrehozásának állapotát újra ellenőrizni, majd az eredményt visszaolvasni. Élő újrapróbálkozásra nincs felhatalmazás, ezért most nem indítok létrehozást.
