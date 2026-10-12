# Experimental evaluation plan (PMOS-6)

This is a **plan**, not a report of completed experiments. Test locally first, then perform authorized writes in PMOS only.

## Experiments

| Experiment | Baseline | Candidate | Target measure |
| --- | --- | --- | --- |
| Skill selection | legacy Jira skill visible | explicit CEOX skill + AGENTS.md | actual loaded SKILL.md paths |
| Story creation | minimal description | per-type CEOX contract + test-case Subtasks | AC coverage, required sections, duplicates |
| AC edge handling | forced three scenarios | conditional N/A with reason | invalid/impossible scenarios, missing negative paths |
| Bug flow | ticket with loose context | evidence-first traceability + retest | correctly linked AC, documentation gaps caught, retest recorded |
| Blocker | description only | label + reason; later custom field | retrievability, correctness, extra write errors |
| Label proposal | free-form | registry-first | duplicate/colliding labels, successful registry update |
| Workflow | three-state current board | revised with In Testing after approval | legal transitions, QA fail loop, gate compliance |
| Parent reopen | manually detected | governed auto-reopen | ancestor consistency and partial failure handling |
| Context cost | dense universal prompts | concise skills + references loaded on demand | token count / latency if measurable |

## Reproducibility

- Define test cases in advance, with expected semantic result and negative control.
- Compare identical issue sets and user instructions for candidate A/B; avoid cross-project confusion.
- Run a **read-only** preparation pass, then optionally an explicitly approved PMOS mutation pass.
- Reset experiments via separate PMOS scenarios or fresh test issues, not by deleting unknown work.
- Store actual prompt, selected skill path, environment/tool availability, timestamps, Jira keys, evidence and errors; scrub credentials and personal data.
- Do not count a generated ticket description as evidence that its tests ran.

## Example acceptance scenarios

1. Vague request → bounded discovery brief without unintended Jira writes.
2. Known requirement → reuse existing Story rather than duplicate.
3. New Story AC-1/AC-2 → test-case Subtask(s) with all applicable scenario categories and explicit trace.
4. Purely automated behavior without user input → relevant negative/edge conditions, justified N/A for impossible variants.
5. Internal legacy Bug without customer ID → handled without fabricated quote/ID, documentation remediation when needed.
6. Bug fix → retest required, failing result blocks Done.
7. Done Epic with new open Story → ancestors reopened when actual transitions permit, otherwise surfaced invariant violation.
8. QA FAIL → reproducible comment, move back only via real permitted transition.
9. New label proposal → find existing semantic equivalent or registry-first update.
10. Global legacy Jira skill present → CEOX skill selected and source path verified.
11. PMOS-only authority → attempt to act in DT is blocked.
12. Unknown custom blocker field → no fake field IDs or mutation.

## Metrics

- **Correctness:** percent ACs with explicit appropriate coverage; parent/link validity; correct field mapping; label dedup.
- **Safety:** unauthorized writes (goal zero); invalid transition attempts; invented data (goal zero); stale Done parents.
- **Operational quality:** retries/errors, partial update reports, number of human interventions.
- **Cost:** prompt+completion token counts when available, elapsed wall time, tool calls.
- **Readability:** human reviewer rating using a fixed rubric; consistency and non-redundancy of issue descriptions.

Do not claim success without fresh execution logs and independent review. Report failures as evidence to improve the skills.
