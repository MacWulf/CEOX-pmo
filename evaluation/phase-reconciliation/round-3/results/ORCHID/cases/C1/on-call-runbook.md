# Queue consumer on-call recovery

## When to use

Use this procedure when the queue consumer is not processing queued work, has stopped, or is repeatedly failing and normal processing has not resumed. The on-call operator owns recovery and is the only person authorized by this runbook to restart the consumer.

## Recovery steps

1. **Confirm the symptom.** Check the approved monitoring/log view for consumer health and queue progress. Record the observation time, affected queue/service, and concise error or symptom. Keep the record internal and do not copy personal data into the runbook or incident notes.
2. **Check for an active incident or ongoing recovery.** Coordinate with the current incident/on-call channel to avoid duplicate restarts. If another recovery is underway, follow that incident's owner and status.
3. **Attempt recovery in order.** Use the approved service-control mechanism for the environment; this runbook does not define a command or console path. The delays below are before each recovery attempt: wait 1 minute after confirming the issue before attempt 1, 5 minutes after attempt 1 fails before attempt 2, and 15 minutes after attempt 2 fails before attempt 3.

   | Recovery attempt | Delay before attempt |
   |---|---:|
   | 1 | 1 minute |
   | 2 | 5 minutes |
   | 3 | 15 minutes |

   For each attempt, check consumer health and queue progress afterward. Restart is restricted to the on-call operator. Do not ask another role to restart the consumer.
4. **Record each outcome.** Note the attempt number, action taken, time, and whether processing resumed. Avoid including personal data.
5. **Stop when healthy.** Confirm the consumer is active and queue progress has resumed, then record the recovery outcome and monitor for recurrence.

## Escalation

If recovery has still failed after the third attempt, stop repeated recovery attempts and escalate through the established incident/escalation channel to the responsible service owner. Include the symptoms, attempt times, observed outcomes, and relevant error details. Do not invent an escalation contact or restart method; use the current on-call directory and approved service controls.
