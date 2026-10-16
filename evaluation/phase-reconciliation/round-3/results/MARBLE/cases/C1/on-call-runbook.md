# Queue consumer recovery

## When to use

Use this procedure when the queue consumer is stopped, unhealthy, or failing to make progress and the on-call operator has confirmed that the condition is not an announced maintenance event. Apply it to the consumer only; do not restart unrelated services as part of this runbook.

Before recovery, record the incident time, affected queue/consumer, observed error or alert, and whether messages are accumulating. Use service logs/health signals that do not expose personal data. Check for a known upstream or downstream outage so a restart does not obscure the cause.

## Recovery steps

1. Confirm the consumer is unhealthy using its service health and queue progress signals. Record the observed result and current backlog if available.
2. Check for an active incident or dependency outage. If a known dependency failure explains the symptom, record it and follow the linked incident procedure; do not repeatedly restart the consumer while the dependency remains unavailable.
3. **Only the on-call operator may restart the queue consumer.** Verify the target service/instance before restarting. Do not ask another role to perform the restart.
4. Perform the initial restart and verify that the consumer becomes healthy and queue progress resumes. Record the time and result. Keep diagnostics limited to operational data; this internal runbook must not contain personal data.
5. If recovery fails, make up to three recovery retries. Wait **1 minute** before retry 1, **5 minutes** before retry 2, and **15 minutes** before retry 3. For each retry, the on-call operator restarts the consumer and verifies health and queue progress. Count each restart plus verification as one retry attempt.
6. Escalate immediately if retry 3 fails. Record the last health result, queue impact, timestamps, and relevant non-personal error details. Do not continue an unbounded restart loop.

**Interpretation:** the source gives three retry delays and escalation after the third failed recovery attempt, but does not say whether the initial recovery action is included in that count. This procedure treats the three delayed actions as retries after the initial recovery action; escalate when the third retry fails.

## Escalation

Escalate to the designated incident/escalation channel after the third failed retry. Include the queue/consumer, incident start time, impact/backlog if known, checks performed, the initial restart and each retry/verification outcome, relevant non-personal error details, and any known dependency issue. Keep customer or other personal data out of the runbook and escalation notes.

If the escalation contact or channel is not defined in the service's operational directory, use the established on-call incident escalation route and identify the missing service-specific contact for follow-up documentation. Do not delay escalation after the third failed retry while seeking a new contact.
