# Jira issue-body contracts — accepted v0.2

**Acceptance:** The owner explicitly accepted v0.2 on 2026-10-13 after reviewing the contract and verification bundle at `1327b166a5ace3aed7eacd812922ba035e7b226b`. This is the accepted CEOX semantic issue-body baseline, including the linked test-case and readiness/revision contracts. Native Jira field provisioning and each target project's policy/capabilities are separate checks; this acceptance does not create fields, waive gates or authorize writes to other projects.

## Accepted skill-guidance overlay — Story atomicity (separate from v0.2)

The owner accepted this repository-local Architect/Writer guidance on 2026-10-16, separate from the accepted semantic issue-body contract v0.2. Apply Teleprompter's **exactly one independently meaningful beneficiary-facing outcome per Story** rule. A Story must identify the **beneficiary/role**, **one wanted capability/outcome** and **its value**. Prefer `As a [role], I want [capability], so that [value]`, or an equally explicit, single-outcome equivalent. Do not combine separately acceptable wants into one sentence or fabricate a role to pass a template. Refer to [the atomicity and Epic boundary procedure](../../ceox-ticket-architect/references/story-atomicity-and-epic-boundary.md). This acceptance does not amend v0.2 or approve edits to existing Jira requirements.

## Common rendering rules

- Required section, known: put the sourced text. Required and unknown: `MISSING: <specific missing item>`; not Ready.
- Conditional section: include when its explicit condition applies; essential but unknown relevant data is `MISSING`. When a meaningful exclusion needs explanation use `N/A: <brief reason>`. Optional irrelevant sections are omitted, not filled with routine N/A boilerplate.
- Keep Jira **summary**, **description**, **labels**, **parent**, **links**, and configured native fields separate. Do not duplicate the whole Jira status, priority or assignee inside the body unless preserving provenance is necessary.
- At authoring time, provenance should show source URL/key, as-of date, author/decision owner if known. No invented metadata.
- Before writes, discover project-specific custom fields; NEVER fabricate field IDs or treat a Markdown heading as proof of a Jira custom field.
- Don't add every conceivable section to each type: follow the semantic distinction below.

## Matrix

R = required semantic content, allowed to combine into readable sections. C = include only under the conditions below. – = omit routinely; exceptional relevant content may be explained. None of these symbols means forbidden. Forbidden content: fabricated facts/results/fields, invalid hierarchy, unauthorized scope or policy edits. Do not confuse absence of a routine heading with a prohibition.

C conditions: source when work depends on external/parent context; value when not evident from the deliverable; scope when boundaries matter; evidence when an observation or verification claim is made; technical paths only when known and relevant; design for substantive UI/design-dependent work; delivery/rollback only when deployment or migration is in scope; links when actual owning/affected/prerequisite relationships exist; questions/risks when unresolved and material. Test cases require scenario expectations/evidence plans; actual observation is conditional on execution. A required relationship can be proposed in a draft; it is not a persisted link until read-back. See [three readiness checks](../../ceox-ticket-architect/references/readiness-and-revision.md).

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
- **Beneficiary and outcome:** explicitly one role/beneficiary, one wanted capability/outcome and its value: `As <role>, I want <capability>, so that <value>` or a semantically equivalent single-outcome formulation in the target language. Literal English wording is not required, but the three semantic parts and one-outcome boundary are. When any part is unknown, use `MISSING` rather than guessing.
- **Context / source and boundaries**.
- **Acceptance Criteria:** uniquely identifiable `AC-n`, verifiable, source-backed, not guessed.
- **Test coverage:** each `AC-n` references corresponding `test-case` Subtask(s); draft references can use stable local IDs until real Jira keys exist. Never claim that coverage exists merely because text says it does.
Conditional: dependencies/blockers when real; technical notes, design link, rollout, reliability/security/performance considerations that are actually relevant.

A proposed Story combining independent wants fails the experimental atomicity check and must be returned to Architect for a split/owner decision without automatically changing approved Jira content. Multiple ACs for one outcome remain permitted. A Story's complete proposed coverage can be draft-ready before native children exist. Schema-valid authorized Story creation precedes child creation. Development readiness requires the actual approved Story and read-back native test-case children with complete coverage. Partial creation is not development-ready; follow [readiness and revision](../../ceox-ticket-architect/references/readiness-and-revision.md).

## Task

Required:
- **Purpose and source** — why the work exists.
- **Concrete deliverable / approach boundary** — avoid over-prescribing architecture without evidence.
- **Checkable completion/verification** — what artifact or result establishes completion.

Conditional: affected components/files when known; approach, migration/rollback, risks, dependencies. There is **no rule** requiring speculative file paths or one implementation Task per team.

Examples: design deliverable (`design` label), research spike, implementation, documentation-gap remediation, environment/infrastructure setup.

## Bug

Required:
- **Origin and impacted requirement:** Story/AC reference or specific documented expectation and evidence of legacy documentation gap.
- **Observed/actual and expected behavior:** differentiate verified expected from assumed behavior; if no spec exists, write `MISSING: verified expected behavior` and link documentation-remediation work.
- **Reproduction/observation:** reproducible steps or why intermittent/non-repro; environment/context.
- **Evidence:** logs, screenshots, tests, reports where available; report missing evidence transparently.
- **Repair acceptance and post-fix retest plan**, with actual result left `NOT RUN`.
- **Links:** directly reference each affected Story and impacted AC; use valid Jira issue links rather than invalid Story-as-parent.

Conditional: evidenced impact/severity; applicable triage and report-shape details from [design and Bug semantics](design-and-bug-semantics.md); sourced diagnosis/fix guidance if known. A customer report requires a traceable source, not a mandatory quote or identifier. Quote/customer ID only when known, relevant and appropriate; anonymous reports remain valid. Do not invent or unnecessarily copy personal data.

Bug closure requires completed fix, successful retest and the project's close gate.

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
<include only actual relevant dependencies; omit when none>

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

Material changes to this accepted baseline require a versioned proposal, evidence and the designated owner's scoped decision before activation. Authorized candidate drafting/testing may precede that decision; testing alone is not acceptance. Evaluation and acceptance references come from the authorized target context, not a fixed sandbox ticket.
