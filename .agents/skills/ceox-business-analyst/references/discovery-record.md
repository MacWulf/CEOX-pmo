# Living questions and session resumption

Use one portable record for the authorized discovery scope. Before asking or resuming, read its current contents and relevant conversation/source updates. Respect the chosen storage: authorized local Markdown/JSON, authorized existing Jira body/comment, or inline draft when no persistence is authorized. Do not create a ticket/document merely to obtain storage or claim an inline record persisted. If necessary durable storage is unavailable, identify the gap.

The living record is required resumption context, not disposable scratch. Follow the shared [artifact lifecycle](../../ceox-ticket-writer/references/artifact-lifecycle.md) for temporary handoff and cleanup; retain pending questions, answer provenance, contradictions and failed-run evidence in authorized storage.

Record scope/target, actual source versions/as-of, research findings/options/recommendation separately from decisions, stable question IDs, major round count, unresolved blockers and a concise append-only change history. For substantive discovery, put the `sources`, `evidence` and `coverage` collections defined in [evidence-first preparation](research-preparation.md) in this same record, not another store. Read relevant evidence by stable ID before asking or using it. The bundled validator checks evidence structure and question-list invariants without deciding question states: use a unique stable Q-n ID for each question, keep at most one question in asked, and require non-empty answer and provenance text for each answered item. Skipped and superseded are not answered; retain the reason in history rather than inventing an answer.

Each question contains: `id`, topic/text, essential or optional, `state` (`open`, `asked`, `answered`, `superseded`, `skipped`), answer and provenance if available, asked/reply times if known, priority/dependencies if material, and supersession/contradiction history. Timestamps and decision ownership are known-only. The three existing active states retain their meanings; `superseded` and `skipped` close the question **for the current scope**, not forever. They are not extra Jira statuses or new database fields. A previously `answered`, `superseded` or `skipped` topic may become relevant again after new evidence, contradiction or a scope change. Reassess it when warranted, retain its previous decision/evidence/provenance and disposition history, and record why clarification is now needed. Whether the renewed topic uses its old question ID or a new one is an implementation detail, not a requirement; do not lose history or leave duplicate active questions.

- `open`: an unresolved decision still worth asking. Research-resolved **facts** may be recorded answered with a source instead of being asked; research never grants user preferences or owner approval.
- `asked`: the actual question was issued and a reply is pending. When storage is authorized, persist this state before waiting/ending the turn. Time passing or session interruption does not make it answered.
- `answered`: the specific decision/fact is reliably resolved with answer and provenance, including when a later user reply incidentally supplies its answer. A partial reply that leaves the decision unresolved is not an answer.
- `superseded`: this question is now inapplicable, duplicate, outdated or replaced by a different decision/scope. Record **why**, which answer/source caused it and any replacement ID. Retain its previous wording, evidence and answer in history; do not ask it.
- `skipped`: an optional, nonessential question is consciously omitted because the interview is already sufficient or the marginal benefit is too small. Record why it was skipped; a skipped question is **not answered**.

Ask the next essential open question only after checking answered and pending asked entries; one focused question at a time. Aim for about three major rounds for efficiency, but do not stop mechanically at round three when important new requirements, contradictions or essential unanswered decisions need clarification. Preserve the actual round count and why further essential clarification was needed; stop when the brief is ready instead of pursuing optional details. On resumption summarize any outstanding asked question and await its answer; do not create a fresh duplicate ID or repeat closed questions. Independent research may continue. With sufficient answers, produce the brief without another interview.

## Reconcile the entire question plan after every reply (not just checkpoints)

The living record is **not write-once**: read it before every question and update it **after every answer**. Perform the following in the same reasoning turn, without a separate AI call, background job, bespoke Markdown/JSON parser or a second storage system:

1. **Record the reply first.** Match it to the one pending `asked` decision and log its exact source. Mark that question `answered` only when actually resolved. If only partly resolved, retain the useful answer as evidence in its history and put the same question back to `open` with a clearer remaining uncertainty; do not manufacture an answer.
2. **Re-evaluate every still-open and pending question**, not only the next queued item. Compare it with all sourced known facts, the new reply, current scope/constraints, dependent decisions and the latest checkpoint. Determine whether it is still necessary, already implicitly answered, invalidated, optional or now misleading. Reconsider previously closed topics when a new reply or scope change makes them relevant again; do not reopen unrelated settled topics.
3. **Update the same living record in place:** `answered` for genuinely established facts/decisions; `superseded` for obsolete, duplicative or displaced questions; `skipped` for optional questions no longer needed. Log the source, reason and before/after wording/state. Preserve the previous content rather than silently deleting questions or overwriting evidence.
4. **Reframe, add and reprioritize.** If the underlying unresolved decision is the same but the wording/premise changed, keep its stable ID, preserve its previous wording in history, and return it to `open` with the updated text. If a *genuinely new* decision emerged, append a fresh ID. Re-evaluate which remaining *essential* question has the highest information value; a static draft order never overrides a later answer.
5. **Check contradictions and stop criteria.** Reopen only the affected decisions with an explicit reason, without silently choosing between conflicting sources. Never reopen unrelated settled questions, drop an essential blocker, or generate endless optional questions. If the brief is now sufficiently grounded, stop asking; otherwise issue one clear highest-impact `open` question and mark it `asked` before waiting.

This process is a **semantic reasoning instruction**, not a deterministic Jira automation guarantee: the analyst must show meaningful changes in the existing record and verify them through conversation behavior. Persist changes only in the already-authorized location; lack of write permission never authorizes an unsolicited Jira, Confluence or Linear artifact.

Append newly discovered questions under new stable IDs; do not renumber existing entries. A new conflicting answer or material scope change preserves old answer/source and logs the reason for reopening/superseding the question. Mark the affected decision unresolved and ask the needed clarification; do not silently select a winner or overwrite history. Instruction conflicts follow the shared conflict escalation protocol.

For a still-active unresolved decision, keep the same question ID when reframing its wording; a genuinely new decision gets a new ID. For a previously closed topic that becomes relevant again, either reopen its prior entry or create a traceably linked new entry. Preserve the old answer/disposition, sources and reason in history; do not require one ID strategy or maintain multiple active duplicates. Mark the renewed unresolved topic `open`, then `asked` only when clarification is actually issued. Keep at most one actively pending asked question. Validate the same record after updating it and before issuing the next question or handing off. Invalid records must be corrected against the evidence; do not make up missing provenance to pass validation.

Question-state fragment (merge these fields into the canonical record defined in [evidence-first preparation](research-preparation.md); this is not a standalone record or a Jira field schema):

```json
{
  "scope": "provided discovery scope",
  "round": 1,
  "questions": [
    {"id": "Q-1", "text": "Specific unresolved decision?", "essential": true,
     "state": "open", "answer": null, "provenance": null, "history": []},
    {"id": "Q-2", "text": "Previously relevant optional question?", "essential": false,
     "state": "superseded", "answer": null, "provenance": null,
     "history": [{"reason": "Q-1 reply made this question inapplicable",
                  "source": "user reply, round 1", "previous_state": "open"}]}
  ],
  "changes": [{"round": 1, "action": "reconciled remaining questions",
               "effect": "Q-2 retired; Q-1 remains highest-impact open decision"}]
}
```
