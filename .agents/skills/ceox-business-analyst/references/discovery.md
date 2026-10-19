# Discovery protocol — CEOX adaptation

Source pattern: `teleprompter-pmo/skills/business-analyst`. Keep research-first, bounded interviews and living context. Remove mandatory Linear Document creation, Linear "discovery prep" side effect and generic assumption of a team-based issue workflow.

## Read-before-ask

Check the user's actual request, project profile, existing Jira issues and repo/spec/code context. Separate:
- **Fact:** backed by a Jira issue, file, log, interview answer or cited public source.
- **Inference:** plausible conclusion, state uncertainty and verification.
- **Proposal:** recommendation that needs decision.
- **Missing:** answer not currently available.

Do not treat a Jira description as up-to-date proof of shipped implementation; and do not treat implementation as authorization to silently rewrite the requirement.

## Interview topics

| Topic | Minimum usable evidence |
| --- | --- |
| Problem | Concrete friction or unmet need, beneficiary |
| Current vs desired | Observable difference |
| Boundary | Included, excluded, dependencies |
| Existing constraints | Technology, policy, budget, dates if supplied |
| Definition of success | Verifiable signals and candidate AC |
| Conflicts | Disputed or missing authoritative fact |
| Project | Target Jira project, or unresolved selection |

Use [research preparation](research-preparation.md) before interviews and the **single authorized** [living discovery record](discovery-record.md) for question state, answers, provenance and resumption. Follow its **per-answer full question-plan reconciliation** before selecting the next question; do not mechanically advance an initial ordered checklist or repeat questions rendered obsolete by a later reply. One clear question per turn; do not repeat settled answered/superseded/skipped questions unless new evidence or changed scope makes a topic genuinely unresolved again. Preserve its prior evidence and disposition. Plan for roughly three major discovery rounds as an efficiency guideline, **not a hard maximum**. Continue focused clarification beyond that when new material requirements, contradictions or essential blockers require it; stop earlier when enough is known and never prolong an interview merely for optional low-impact questions. Checkpoint after a meaningful segment, but do **not** postpone reconciliation until checkpoint time. If information remains unknown but drafting is safe, proceed with `MISSING:` and state what blocks execution. Supplied beneficiary context is useful; stakeholder discovery is excluded.

## Deriving candidate ACs

For each expected behavior: (1) success condition, (2) actor and trigger, (3) observation/evidence, (4) relevant failure mode. Produce a stable `AC-n` identifier, target outcome, measurable expected result and source. Mark inferred criteria as candidate until owner approval. Never invent an unrequested feature or pretend a design decision is a business requirement.

Check only **relevant** NFRs: privacy/security, reliability and recovery, accessibility, performance, compatibility, auditability, observability, data migration or regulatory needs. Surface why a category matters instead of mechanically filling every category.

## Research artifact

For read-only work, the structured brief plus inline proposed discovery record is enough. Persist only in an authorized artifact/location; if Jira recording is explicitly approved use the settled existing Task or approved new record in the confirmed project. Mark provenance, decision owner if supplied, as-of date and open questions. Prefer one living discovery artifact over parallel stale documents. Research does not authorize a prep ticket.

## Stop condition

A brief is architecture-ready when beneficiaries, core observable outcome, meaningful constraints, scope and candidate ACs are sufficiently stable to decompose **without pretending unknowns are facts**. Otherwise hand off with explicit blockers.
