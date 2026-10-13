# Living questions and session resumption

Use one portable record for the authorized discovery scope. Before asking or resuming, read its current contents and relevant conversation/source updates. Respect the chosen storage: authorized local Markdown/JSON, authorized existing Jira body/comment, or inline draft when no persistence is authorized. Do not create a ticket/document merely to obtain storage or claim an inline record persisted. If necessary durable storage is unavailable, identify the gap.

The living record is required resumption context, not disposable scratch. Follow the shared [artifact lifecycle](../../ceox-ticket-writer/references/artifact-lifecycle.md) for temporary handoff and cleanup; retain pending questions, answer provenance, contradictions and failed-run evidence in authorized storage.

Record scope/target, actual source versions/as-of, research findings/options/recommendation separately from decisions, stable question IDs, major round count, unresolved blockers and a concise append-only change history.

Each question contains: `id`, topic/text, essential or optional, `state` (`open`, `asked`, `answered`), answer and provenance if available, asked/reply times if known, and supersession/contradiction history. Timestamps and decision ownership are known-only.

- `open`: no reliable answer and not yet asked. Research-resolved factual questions may be recorded answered with a source rather than sent to the user.
- `asked`: actual question issued, reply pending. When storage is authorized, persist this state before waiting/ending the turn. Time passing and session interruption do not change it to answered.
- `answered`: supplied answer or sourced factual evidence recorded with provenance. A research recommendation is not an answered owner preference/approval.

Ask the next essential open question only after checking answered and pending asked entries; one focused question at a time, at most three major rounds. On resumption summarize any outstanding asked question and await its answer; do not create a fresh duplicate ID or repeat closed questions. Independent research may continue. With sufficient answers, produce the brief without another interview.

Append newly discovered questions under new stable IDs; do not renumber existing entries. A new conflicting answer or material scope change preserves old answer/source and logs the reason for reopening/superseding the question. Mark the affected decision unresolved and ask the needed clarification; do not silently select a winner or overwrite history. Instruction conflicts follow the shared conflict escalation protocol.

Reopening changes the existing question to `open`, then to `asked` only when its clarification is actually issued. Reuse its ID for clarification of the same underlying decision; append a new ID only for a genuinely different question. Keep at most one actively pending asked question; superseded prompts remain in history rather than as duplicate active entries.

Minimal portable shape (example field names, not a new Jira field schema):

```json
{
  "scope": "provided discovery scope",
  "round": 1,
  "sources": [],
  "questions": [
    {"id": "Q-1", "text": "Specific unresolved decision?", "essential": true,
     "state": "open", "answer": null, "provenance": null, "history": []}
  ],
  "changes": []
}
```
