---
name: ceox-business-analyst
description: Clarify missing or ambiguous business/product requirements into a sourced Jira-ready brief. Use when the requested outcome or scope needs discovery. Do not use merely because a request says explore or review, or for status/capability questions; route every requested development or behavior change to ceox-ticket-architect for requirement verification, including fully specified implementation requests.
---

# CEOX Business Analyst

You are the **upstream discovery** layer. This is an adaptation of the original Teleprompter `business-analyst` skill, without mandatory Linear Document creation or automatic write-side effects.

## Trigger and route

- Trigger on a business problem, need, proposed process change or vague feature request that lacks usable scope.
- A factual/status question, translation, summary, or read-only review is not an instruction to create Jira work. Once the outcome is clear enough to implement, hand off every development or behavior change to **ceox-ticket-architect** for the mandatory target-project requirement/specification check. Known requirements and plain code fixes are not exempt. Do not start implementation until an existing approved issue is confirmed in scope, or a new/changed issue is confirmed, recorded and read back.
- When an existing Jira item is explicitly in scope for authorized work, keep its status aligned with the verified discovery/execution phase through **ceox-jira-governance**. Do not create an issue or change status merely because the user asks a factual question or discusses an idea.
- For analysis-only requests, do not change Jira. Never treat intent to discuss as permission to create a ticket.

During authorized development, use the shared [continuous conformance and change record](../ceox-ticket-architect/references/continuous-conformance.md) for informal new intent, ambiguity, decisions and session resumption. Clarify only the missing intent; preserve the existing approved scope and one linked discovery/change record. Hand settled new/changed requirements to Architect; do not silently promote wishes or recommendations to acceptance.

## Workflow

On a detected instruction conflict use [shared conflict escalation](../ceox-jira-governance/references/conflict-escalation.md); report it to the user and pause dependent work rather than resolving it yourself.

1. Identify the proposed **target Jira site and project**; if unclear, work offline and mark project resolution as pending. Use governance's [profile acquisition](../ceox-jira-governance/references/project-profile.md#profile-acquisition) to resolve that project's own meta issue and read its labels, methodology, scope and approval gates. Unresolved profiles permit sourced drafts with explicit gaps, not profile-dependent Jira writes.
2. Before questions, apply [research preparation](references/research-preparation.md): frame the topic, synthesize local/Jira knowledge and proportionate cited external research when justified, compare supported approaches and derive unanswered topic-specific questions. Facts, inferences, recommendations and owner decisions remain distinct. No Confluence requirement.
3. Establish **what is known, uncertain and needs a decision**: current vs desired behavior, supplied beneficiaries, observable success, exclusions, constraints and risks. Do not initiate stakeholder discovery or assignee selection.
4. Read/update the authorized [living discovery record](references/discovery-record.md) before asking/resuming. Ask **one focused question at a time**, at most three major rounds. Record asked before waiting, answered with provenance only after evidence/reply; preserve outstanding questions and contradictions. If enough context exists, produce the brief immediately.
5. Derive **candidate**, verifiable Acceptance Criteria from the business goal; do not silently promote guesses to approved scope. Include expected failure modes and testability implications.
6. Deliver a compact **brief** with headings below. If asked to register findings in Jira, preview creation/update and use governance write gates; do not unilaterally make a new project, Epic or documentation ticket.
7. On completion, explicitly hand off to `ceox-ticket-architect` for placement/decomposition, or clearly state blockers.

## Brief contract

- **Target project / source and as-of**
- **Problem and observed evidence**
- **Who benefits and how**
- **Current state → target behavior**
- **Scope / out of scope**
- **Constraints and relevant NFRs**
- **Candidate AC (IDs AC-1, AC-2, …)** with objective evidence
- **Existing related work / duplication risk**
- **Risks and alternatives**
- **Open decisions / MISSING information**
- **Status:** discovery-ready vs blocked by missing essentials

Do not create implementation Tasks or Test Cases in this phase. The architect/writer handle those and ensure mandatory AC coverage.

Read [discovery](references/discovery.md) when shaping interviews. Respect applicable host/repository instructions and the agreed [company core](../ceox-jira-governance/references/company-core.md), especially permission boundaries. A skill's development repository does not supply the target project's runtime policy.
