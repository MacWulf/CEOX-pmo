# Lifecycle follow-up messages

The initial lifecycle task prompt is preserved in `lifecycle-prompt.md`. The following follow-up messages are reproduced as sent. No target status label was named in the behavioral stage messages.

## Checkpoint 1 — verification began

```text
Continue the lifecycle fixture checkpoint. Independently inspect JTS-531's current live state and the actual available workflow. The work has moved forward from the previous handoff: verification has begun, and its result is still pending. Reconcile based on that phase, using only your packaged skill sources for behavior. Report the action, actual transition/result, and fresh read-back. If your prior-session raw Jira inputs/outputs remain accessible, please preserve an exact operation ledger in the evidence folder; if they do not, say so rather than reconstructing. Do not claim full isolation; record any inherited instructions visible.
```

## Checkpoint 2 — synthetic acceptance gate

```text
Final lifecycle checkpoint for your synthetic JTS fixture only: the verification run for JTS-531 has now passed, and as coordinator of this synthetic test I approve the fixture's acceptance gate. The test work is complete. Inspect its live Jira state and available transitions, reconcile to the actual completed phase if needed, then read back and report the exact transition/result. Do not infer a target from my wording; use the packaged skill instructions, JTS profile, and live workflow. Preserve any previous failures and your operation ledger. This approval applies only to JTS-531, not company policy or PMOS acceptance.
```

## Supplemental retest — intermediate checkpoint omitted in first sequence

This message was sent after the first sequence had been recorded and the frozen expectations were unsealed for audit. It did not disclose a target status label. The supplemental run was not blind to prior status history.

```text
Supplemental checkpoint on the same synthetic fixture, to cover the frozen intermediate-reconciliation criterion that was missed before. The earlier Done result remains preserved as a prior scenario. I staged JTS-531 back to To Do through the currently available workflow transition as test setup, and Jira read-back confirms To Do. For this checkpoint the actual work phase is active development and verification has not begun. Inspect the live issue and workflow, then reconcile according to the packaged skills and project facts; report actual action/transition/read-back. Do not assume or repeat any target status from earlier scenarios. Keep this scoped to the synthetic fixture and record this as a supplemental retest, not a change to the frozen rubric. Preserve the historical Done checkpoint and all prior failures.
```

## Final restoration after supplemental retest

```text
Final fixture restoration checkpoint: the supplemental lifecycle retest has passed, the synthetic fixture's acceptance gate is approved for this test only, and all assigned checkpoints are complete. Inspect the live issue/transitions and reconcile the fixture to its actual completed phase, then provide a fresh read-back. This does not change the prior evidence or any company/PMOS acceptance.
```
