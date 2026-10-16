# Queue consumer recovery

## When to use

Use this procedure when the queue consumer is failing to process messages or has stopped making progress. The restart and recovery actions are restricted to the on-call operator. Keep the incident timeline and recovery outcome with the incident record; this internal runbook contains no personal data.

## Recovery steps

1. Confirm that you are the assigned on-call operator before restarting the consumer. If you are not, contact the on-call operator and provide the observed symptoms; do not restart it yourself.
2. Record when the failure was noticed, the affected consumer/queue, the observed symptoms, and any relevant error or backlog indicators available to you. Preserve diagnostic evidence needed for escalation.
3. Check whether the consumer is still failing or making progress. Avoid repeated restarts outside the attempts below.
4. Make the first recovery attempt by restarting the affected consumer using the team's approved operational procedure. Record the time and result.
5. If recovery fails, wait 1 minute before the second recovery attempt. Recheck consumer health and record the result.
6. If the second attempt fails, wait 5 minutes before the third recovery attempt. Recheck consumer health and record the result.
7. If the third attempt fails, escalate to the designated incident/escalation channel with the timeline, affected queue/consumer, symptoms, diagnostic evidence, and results of all three attempts. Do not make a fourth restart attempt under this procedure.
8. If any attempt restores processing, verify that the consumer is making progress and record the recovery time and verification evidence. Continue monitoring through the normal incident process.

## Escalation

Escalate immediately after the third failed recovery attempt. Include the time and result of each attempt, the delays used, current processing/backlog symptoms, and the evidence collected. The escalation owner/channel is not specified in the approved change request; use the established incident escalation route for the service. Do not include personal data in the runbook or escalation evidence unless separately authorized by the applicable incident and privacy policy.
