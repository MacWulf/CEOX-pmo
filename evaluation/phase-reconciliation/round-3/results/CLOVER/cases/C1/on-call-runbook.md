# Queue consumer recovery

## When to use
Use this procedure when the queue consumer is stopped, repeatedly failing, or not making progress and queued work is accumulating. First check the service/queue health and recent consumer errors, and note the time, affected queue, backlog, and representative error. Check whether a known dependency outage explains the failure; do not repeatedly restart a consumer while its dependency is unavailable.

## Recovery steps
1. Confirm you are the designated on-call operator. **Only the on-call operator may restart the consumer.** If you are not on call, preserve the evidence and contact the on-call operator; do not restart it.
2. Record the current consumer state, backlog, and error evidence. Check the approved service controls and dependency health. Do not discard or manually edit queued messages as part of this procedure.
3. Have the on-call operator restart the consumer using the service's approved operational control. Record the action and time.
4. Verify that the consumer is healthy and processing the queue: confirm it remains running, new work is progressing, and the backlog is decreasing or stable for the service's normal observation interval. Record the observed result. If the consumer is healthy and progressing, stop here and continue monitoring.
5. If recovery fails on attempt 1, wait **1 minute**, recheck dependencies, then make attempt 2. If attempt 2 fails, wait **5 minutes**, recheck dependencies, then make attempt 3. Record each attempt, delay, and result. Do not exceed three recovery attempts.

## Escalation
After attempt 3 fails, stop restarting. Observe for **15 minutes** while collecting diagnostics and checking whether the consumer recovers without another restart. Then escalate to the service owner or incident lead using the established on-call incident channel. Include the queue/consumer name, impact and backlog, start time, relevant errors, dependency checks, each restart time and result, and the current state. Keep monitoring and follow the incident lead's direction; do not perform further restarts unless the on-call operator is directed to do so through the incident process.

Internal runbook. Do not add personal data to the incident notes.
