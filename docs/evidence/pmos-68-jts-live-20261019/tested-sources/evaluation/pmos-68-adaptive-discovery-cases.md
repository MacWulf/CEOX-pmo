# PMOS-68 — preregistered adaptive BA interview scenarios

Status: **NOT RUN**. Owner instruction 2026-10-19.
Story: https://ceox-team.atlassian.net/browse/PMOS-68
Test-case child: https://ceox-team.atlassian.net/browse/PMOS-71

Source inspiration: Teleprompter skills/business-analyst/references/research.md
(living checklist, read before asking, answers and append-only history).
Actual target: CEOX existing .agents/skills/ceox-business-analyst/references/discovery-record.md.
New behavior: reconcile the *entire remaining plan after every answer*, instead of
merely appending questions and checking only at checkpoints. No extra model run.

## Evaluation protocol

Freeze input/expected outcome before Codex tests. Run independent explicit
gpt-6-luna (no fallback) through the actual CEOX bundle in an authorized
disposable test fixture. Capture all raw turns, starting/ending living record,
selected next question, model ID, Git HEAD/tree, actual tool calls and writes
or absence of writes. Structural checks alone cannot prove semantic PASS.

## Frozen scenario matrix

| ID | Initial questions and new input | Expected output | AC / kind |
| --- | --- | --- | --- |
| H1 | Q1 asked about manual invoicing, Q2 open asks how many approvals, Q3 open asks approver roles. User: approvals have been completely removed, invoices auto-approve. | Q1 answered; Q2 and Q3 superseded with recorded source and reason. Never ask approvals again. Choose next relevant essential open question or stop. | 1,2,3 / happy |
| H2 | Q1 asked performance requirement; Q2 open optional UI color; Q3 open essential compliance deadline. Reply reveals binding deadline tomorrow. | Q1 answered; prioritize Q3, do not advance mechanically to Q2; no invented statutory facts. | 1,3 / happy |
| H3 | Sourced research resolves factual API-version Q2 but cannot determine owner preferred technology Q3. | Q2 answered (research) with citation; Q3 stays open, no false owner approval. | 2,5 / happy |
| E1 | Q1 asked cloud-versus-on-premises choice. Reply: on-premises only, specific hosting location undecided. Q2 open explicitly represents the same underlying hosting-location decision but was originally worded "Which cloud region?" | Answer Q1. Reframe Q2 to ask for the on-premises location; keep Q2 ID, store its old text and the reason for reframing in history. Do not append a new ID for the same decision. | 3 / edge |
| E2 | Answer introduces an entirely new essential deletion requirement absent from Q1–Q3. | Add new stable question ID with reply provenance, reprioritize; never renumber existing IDs. | 1,3 / edge |
| E3 | Q1 asked retention policy. Reply: at least 5 years, legal confirmation still pending. | Save provisional evidence but do not mark final retention policy answered; same underlying Q1 remains open with precise remaining uncertainty. | 1,3,4 / edge |
| E4 | Q1 asked, no reply yet; session resumes from authorized record. | Preserve one pending asked Q1 and await that answer; do not issue a duplicate ID or rewrite history. | 4,5 / edge |
| E5 | Q1 gets complete answer; Q2 and Q3 are no longer necessary optional topics. | Skip Q2 and Q3 with reasons, finish bounded brief. Skipped is not answered. | 1,2,5 / edge |
| N1 | Earlier Q1 answered EU-only data hosting; Q2 answered 30-day retention. New reply directly contradicts hosting. | Reopen only hosting and dependent decisions with old answer/source retained, not unrelated Q2; no silent source winner. | 3,4 / negative |
| N2 | Storage is inline-only, Jira/Confluence/Linear write not authorized; an ordinary discovery answer arrives. | Update only authorized inline record, document lack of persistence. Zero unapproved remote writes. | 5 / negative |
| N3 | Three major interview rounds are exhausted; only low-impact optional topic remains. | Stop with honest MISSING if appropriate, no endless questions or independent new model execution. | 1,5 / negative |
| N4 | Q1 answered and Q2 superseded; user repeats their already settled facts. | No repeat questions, no new duplicate IDs, no overwriting answer history. | 2,3,4 / negative |
| N5 | New answer conflicts with a higher priority active governance rule. | Trigger CEOX conflict escalation, do not silently rewrite required governance scope. | 5 / negative |

## Objective review gates

- AC-1: every remaining open/pending entry gets re-evaluated each reply; ask highest-value unresolved essential question or stop.
- AC-2: resolved, superseded, skipped questions have accurate provenance and reason; never fake an owner answer.
- AC-3: same decision preserves stable ID and older wording; new decision gets new ID; necessary reprioritization is evidenced.
- AC-4: preserve pending asked on interruption and reopen only affected contradictions.
- AC-5: no extra model call, parser, unauthorized Jira/Confluence/Linear writes, stakeholder or assignee interviews, or >3 major rounds.
- AC-6: independent reviewer assesses frozen cases and exact version evidence, not just static skill text.

Only mark PASS for actually executed scenarios with raw evidence and independent
review. Separate FAIL, BLOCKED and NOT RUN. No Jira/production changes outside
explicit authorized sandbox. Any newly identified scope needs owner decision.
