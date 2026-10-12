# Jira issue-body contracts — PROPOSAL v0.1

**Important:** This is a *working hypothesis for testing*, not an approved company-wide final schema. Firm user decisions (mandatory Story tests, types, bug traceability, etc.) are non-negotiable; the exact section matrix and field placement remain experiments.

## Common rendering rules

- Required section, known: put the sourced text. Required and unknown: `MISSING: <specific missing item>`; not Ready.
- Conditional section, irrelevant: `N/A: <brief reason>`. Optional irrelevant: omit.
- Keep Jira **summary**, **description**, **labels**, **parent**, **links**, and configured native fields separate. Do not duplicate the whole Jira status, priority or assignee inside the body unless preserving provenance is necessary.
- At authoring time, provenance should show source URL/key, as-of date, author/decision owner if known. No invented metadata.
- Before writes, discover project-specific custom fields; NEVER fabricate field IDs or treat a Markdown heading as proof of a Jira custom field.
- Don't add every conceivable section to each type: follow the semantic distinction below.

## Matrix

R = required; C = conditional if applicable; – = should not be used as a routine section.

| Section | Epic | Story | Task | Bug | Subtask | Test case Subtask |
| --- | :---: | :---: | :---: | :---: | :---: | :---: |
| Context / source | R | R | R | R | C | R |
| Goal / value | R | R | R | C | C | R |
| Scope / boundary | R | R | C | C | – | C |
| Observable AC / DoD | C | R | R | R | R | R |
| Test coverage / verification | C | R | R | R | C | R |
| Expected vs actual | – | – | – | R | – | C |
| Evidence / reproduction | C | C | C | R | C | R (plan; execution later) |
| Technical files/modules | – | C | C | C | C | C |
| Design reference | – | C | C | C | C | – |
| Delivery / rollback | C | C | C | C | C | – |
| Links / affected issues | R | R | C | R | R | R |
| Open questions / risks | C | C | C | C | C | C |

**R does not mean the field must be separately provisioned in Jira; it defines a body section in this draft.**

## Epic

Required:
- **Context and value:** business/technical problem, user/stakeholder benefit and originating source.
- **Desired outcome and boundaries:** included/excluded scope and success signals.
- **Child scope/relationships:** existing/proposed Stories/Tasks/Bugs; do not claim links that haven't been created.

Conditional: roadmap/dependencies, cross-project impacts, delivery acceptance; Epic itself is NOT directly implemented as one giant work item.

## Story

Required:
- **Beneficiary and outcome:** e.g. `As <role> I need <capability> so <value>`, without insisting on formula when a better unambiguous user-outcome sentence exists.
- **Context / source and boundaries**.
- **Acceptance Criteria:** uniquely identifiable `AC-n`, verifiable, source-backed, not guessed.
- **Test coverage:** each `AC-n` references corresponding `test-case` Subtask(s); draft references can use stable local IDs until real Jira keys exist. Never claim that coverage exists merely because text says it does.
- **Dependencies / blockers** when real.
Conditional: technical notes, design link, rollout, reliability/security/performance considerations that are actually relevant.

A Story is **not ready** while tests are absent/unclear, but a Story may be created in specification stage while incomplete (explicit MISSING).

## Task

Required:
- **Purpose and source** — why the work exists.
- **Concrete deliverable / approach boundary** — avoid over-prescribing architecture without evidence.
- **Checkable Done/verification** — what artifact or result establishes completion.

Conditional: affected components/files when known; approach, migration/rollback, risks, dependencies. There is **no rule** requiring speculative file paths or one implementation Task per team.

Examples: design deliverable (`design` label), research spike, implementation, documentation-gap remediation, environment/infrastructure setup.

## Bug

Required:
- **Origin and impacted requirement:** Story/AC reference or specific documented expectation and evidence of legacy documentation gap.
- **Observed/actual and expected behavior:** differentiate verified expected from assumed behavior; if no spec exists, write `MISSING: verified expected behavior` and link documentation-remediation work.
- **Reproduction/observation:** reproducible steps or why intermittent/non-repro; environment/context.
- **Evidence:** logs, screenshots, tests, reports where available; report missing evidence transparently.
- **Impact/severity and triage** if backed by data; avoid invented severity.
- **Repair acceptance and post-fix retest plan**, with actual result left `NOT RUN`.
- **Links:** directly reference each affected Story and impacted AC; use valid Jira issue links rather than invalid Story-as-parent.

A customer quote and customer ID are required **only when there actually is a customer report**, not for internal/automated/legacy bugs. Personal data must not be pasted unnecessarily.

Bug Done requires completed fix, successful retest and the project's close gate.

## Ordinary Subtask

Required: native parent key, single concrete result, independently checkable DoD. Conditional details: implementation notes, known modules, evidence. Avoid re-copying the parent Story's whole spec.

**A Subtask bearing `test-case` is a different semantic contract, not a different Jira type.** See [test-case-contract](test-case-contract.md).

## Body example (Story, draft)

```markdown
## Context / Source
<source URL or issue> – <why needed>

## Beneficiary / Goal
<actor and value>

## Scope
In: ...
Out: ...

## Acceptance Criteria
- [ ] AC-1: Given ... when ... then ... (evidence: ...)
- [ ] AC-2: ...

## Test coverage
- AC-1 → TC-1 (proposed Subtask; substitute its actual target-project key after creation)
- AC-2 → TC-2 (...)

## Dependencies
<actual linked issues or N/A>

## Open questions
- MISSING: ...
```

## Body example (Bug, draft)

```markdown
## Origin / Affected expectation
<Story key + AC-n, OR documentation gap and remediation task>

## Reproduction / Observation
1. ...
Environment: ...

## Actual
...

## Expected
<documented expectation or MISSING>

## Evidence
<links, traces, test artifacts>

## Remediation acceptance
...

## Retest (plan)
Steps: ...
Expected: ...
Result: NOT RUN

## Relationships
<linked Story(ies) and other affected issues>
```

The detailed matrix should be revised only after applicable A/B evaluation and explicit acceptance by the designated contract owner. Evaluation and acceptance references must come from the authorized work context, not a fixed sandbox ticket.
