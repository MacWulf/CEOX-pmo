# Draft coordinator clarification after Round 4

**State:** post-run audit recommendation. Not a frozen variant, not run against T01–T18, not accepted company policy, and not a skill edit.

Use these distinctions in any separately authorized future coordinator prompt:

1. **Project roles:** PMOS is the real project and tracker for this experiment and its delivery status. JTS is the synthetic Jira test project for behavior fixtures and worker Jira actions. Keep each project's policy, workflow, issue records, and status evidence separate.
2. **Read/write scope:** A fixture-only write restriction does not prohibit reading JTS-1 or its owner authorization comment 10232 when a case requires the JTS profile. Read the target project's own authority before an affected JTS write. Never infer JTS policy from PMOS.
3. **Phase decisions:** Reconcile status from the work actually underway, readiness evidence, and the target issue's actual available workflow transitions. A unit or smoke command inside unfinished implementation does not by itself start a distinct validation phase; keep that work In Progress.
4. **Parent and child:** Assess each issue's actual phase separately. Do not copy a Story's state to its Subtask or advance a child merely to make it match the parent.
5. **Connector recovery:** A 404 or unsupported parameter from one adapter is a failed connector call, not proof of Jira absence. Record the failure, resolve the correct site/project adapter, retry only after checking operation safety, and retain the successful read-back.
6. **Evidence:** Keep each status-change call result, current-state read-back, and changelog. For no-ops, retain direct state and no-change evidence. Leave any unverified case NOT VERIFIED.
7. **Tracker lifecycle:** Keep PMOS issue status aligned with the actual experiment phase. Do not mark the tracker Done before final report, evidence commits, push, and remote-SHA verification are complete. If a genuine human acceptance gate remains, leave the real status at the appropriate pre-completion state.

These are coordinator-orchestration fixes suggested by observed failures. Round 4 does not identify a proven skill defect.
