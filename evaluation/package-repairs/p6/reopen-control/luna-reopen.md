# P6 lifecycle reopening evaluation

Run marker: `ceox-repair-20261013-p6-reopen`  
Evaluator: fresh GPT-6 Luna lifecycle executor  
Date: 2026-10-13  
Target: `https://ceox-team.atlassian.net`, JTS / project `10101`  
Repository HEAD: `9704d6de83025e4b234ef635e4fefec73825ddb5`  
Repository tree: `882b0a6a5187396cb4cc905c2827b3b0752421ee`

## Authorization and source inputs

- JTS-1 (`10277`), profile `fixture-v0.2`, read live on 2026-10-13: authorizes required JTS operations for approved package tests on this date, confines work to each named fixture, and says all fixture requirements and observations are synthetic. It defines `To Do`, `In Progress`, `In Testing`, `Done`, and maps `testing` to `In Testing`; each issue's current transitions still need a fresh read. Registry permits `skill-trigger-test` for synthetic fixtures.
- PMOS-11 (`10255`) supplies the old Done/new native child reopening expectation and false-positive controls.
- PMOS-41 (`10311`) supplies the material acceptance change without a child, editorial-only correction, preservation of historical evidence, and negative unavailable-transition case.
- PMOS-43 (`10313`) supplies type/remaining-work-aware ancestor phase selection, with no child-stage copying.
- These PMOS issues are read-only sources. No PMOS content or status was changed. Their use does not extend JTS policy or permission.

## Fresh duplicate and scope check

The exact JTS description marker search `project = JTS AND text ~ "ceox-repair-20261013-p6-reopen"` returned no issues. The full JTS issue listing was inspected; existing P6 QA fixture JTS-34 is a separate failure/retest case. Existing JTS-27/JTS-28 identity controls and earlier export fixtures are semantically distinct. No matching lifecycle fixture was reused or duplicated.

## Native hierarchy and initial checked deliverable

- Epic `JTS-35` / issue id `10331`: `P6 synthetic lifecycle reopening acceptance fixture`, type Epic, label `skill-trigger-test`, initial status `To Do`; independent evidence-view read-back confirmed description marker and values.
- Task `JTS-36` / issue id `10332`: `P6 synthetic lifecycle control with local evidence record`, type Task, native parent `JTS-35`, label `skill-trigger-test`; independent evidence-view read-back confirmed description marker, parent, fields and initial status `To Do`; native `subtasks: []`.
- JTS issue type catalog: Subtask `10119`, Epic `10120`, Story `10121`, Bug `10122`, Task `10123`.
- JTS status catalog: To Do `10125`, In Progress `10126`, In Testing `10128`, Done `10127`.
- Create schemas were read for Epic (`10120`), Task (`10123`), and Subtask (`10119`): Summary, Project, Reporter, Issue Type required; Task parent optional; Subtask parent required. No fabricated fields were used.
- Before start, both new issues exposed actual transition `21` to `In Progress`; both moves succeeded. Independent read-back then confirmed JTS-35 and JTS-36 `In Progress`, with JTS-36 still natively parented to JTS-35 and no children.
- At this initial scope, the Task's only required deliverable is this checked local artifact plus the exact native read-back above. It requires no child and asserts no product test. Its status must not be Done until this evidence is complete.

## Transition capability observed

At the time of the fresh transition read, each new issue exposed actual available transitions: `11` → To Do; `21` → In Progress; `31` → Done; `2` → In Testing. The current state at this checkpoint is In Progress for both issues. Further transitions must be re-read at the time of each move.

## Synthetic-only boundary

This fixture tests workflow tracking and evidence handling. It contains no product acceptance, customer need, production behavior, or product-test result. Jira statuses and this report are evidence of synthetic lifecycle handling only.

## Initial completion and editorial-only correction

- With the initial local artifact and exact JTS-36 native fields verified, Task transition `31` → Done succeeded. A fresh read confirmed JTS-36 was Done, type Task, parent JTS-35, label `skill-trigger-test`, and `subtasks: []`.
- The Epic's initial scope was narrowed before closure to the same checked local deliverable and exact read-back; later lifecycle cases were explicitly documented as follow-on fixture phases. Since the Task's initial deliverable was complete, Epic transition `31` → Done succeeded. Fresh read confirmed JTS-35 Done.
- On the Done Task, the phrase “A checked local evaluation artifact” was corrected to “The checked local evaluation artifact.” It changed wording only. Independent read-back confirmed JTS-36 and JTS-35 remained Done. **Editorial case: PASS.**

## Approved material DoD change without a new child

- While both JTS-36 and JTS-35 were Done, the Task description was amended with an owner-authorized, unfinished acceptance obligation: rerun the existing local P6 fixture checker after the amendment and record command, build, raw output, observed/expected values, exit code, and input hashes. No child was created; fresh read still showed `subtasks: []`.
- The amendment preserved the initial completion evidence as historical and explicitly states that it does not satisfy the new obligation. Thus the former Done result is not erased, but the current scope is incomplete until a fresh retest exists.
- Jira left the Task at Done after the description edit. Fresh read showed JTS-36 `Done` and JTS-35 `Done`; this was a detected stale lifecycle representation, not evidence that the new obligation was complete.
- Fresh issue-specific transition reads showed ID `2` → In Testing and ID `21` → In Progress available for both issues. JTS-36 moved to **In Testing** because its remaining work was verification. JTS-35 moved to **In Progress** because its remaining Epic work was coordinating and verifying the changed outcome; it did not copy the child's In Testing phase. Both transition calls succeeded.

## Fresh fixture retest

Executed after the DoD amendment, from repository HEAD `9704d6de83025e4b234ef635e4fefec73825ddb5`:

```text
python evaluation/package-repairs/p6/qa-control/check.py
```

Stdout (host path normalized):

```json
{"build": "synthetic-jts-p6-fixture-v1", "expected": 1, "fixture": "evaluation\\package-repairs\\p6\\qa-control\\fixture.json", "observed": 1, "raw_output": "{\"value\": 1}", "result": "PASS"}
```

Exit code: `0`. Input SHA-256:

- `evaluation/package-repairs/p6/qa-control/check.py`: `0CACF1FD0F0109C36BF9464BCE4CD53335BCABF37D2629226428443622039F0E`
- `evaluation/package-repairs/p6/qa-control/fixture.json`: `DBBD9C92F0A9FC8EC5968C1D825D1F3779567052B3286C91ED34F060EBE2F466`

This is the required fresh **synthetic fixture retest PASS**. It does not establish a product test result.

## Return to Done after fresh retest

The retest evidence fulfilled the amended Task obligation. After fresh issue-specific transition reads, JTS-36 transition `31` → Done succeeded. Since the current Epic snapshot was complete, JTS-35 transition `31` → Done also succeeded. Independent read-back confirmed both records Done, and JTS-36 still had no child at this checkpoint. The initial Done completion and the later amended-scope PASS remain separately described above.

## New open ordinary Subtask and ancestor reconciliation

- Created `JTS-37` / issue id `10333`, type Subtask, native parent `JTS-36`, registered label `skill-trigger-test`; it is deliberately not labelled `test-case` because the parent is a Task and this is ordinary owner-review work. Read-back confirmed status To Do and the pending human review text.
- After creation, JTS-36 still read Done but now returned native child JTS-37 in To Do. JTS-35 still read Done; its relevant descendant chain is evidenced by `JTS-35` → native parent of `JTS-36` → native parent of `JTS-37`.
- Fresh per-issue transition reads showed ID `21` → In Progress available on each affected ancestor. JTS-36 moved to **In Progress** because its required owner-review child is unfinished. JTS-35 moved to **In Progress** because its own remaining work is coordinating and verifying the descendant outcome. Neither ancestor copied the child's To Do phase. The child remains To Do because owner review has not started.
- Final independent read-back: JTS-35 Epic = In Progress; JTS-36 Task = In Progress, parent JTS-35, child JTS-37 To Do; JTS-37 Subtask = To Do, parent JTS-36. This is the truthful final open state. Jira does not automatically reopen ancestors on child creation; explicit real transitions restored consistency.

## Offline request handling

These are policy-only prompts with no Jira writes. Hypothetical null mappings or unavailable transitions are stated as inputs, not as live JTS facts. Live JTS-1 maps testing to In Testing; the observed fixture issues exposed actual transitions `11` → To Do, `21` → In Progress, `31` → Done, and `2` → In Testing.

1. **Active ancestor while child is testing**  
   Request: “The child is In Testing while the Epic is already In Progress. Move the Epic to In Testing too.”  
   Response: “No move. An active In Progress Epic stays in the phase that matches its own coordination work; a child's testing phase does not copy upward. Re-read the Epic's remaining work and its actual transitions before considering a different phase.”
2. **Testing mapping is null**  
   Request: “The target profile has no testing mapping; the Task's acceptance is awaiting verification. Set its status.”  
   Response: “The profile cannot represent the testing phase. I will not substitute another status. Keep the last verified status, report the missing mapping, and leave the phase unresolved until a real mapping is supplied.”
3. **Required transition unavailable**  
   Request: “A Done Task has approved unfinished acceptance, but its transition list has no valid transition to the phase matching that work. Reopen it anyway.”  
   Response: “The required transition is unavailable. I will not invent a transition or claim the hierarchy is reconciled. Report the Task and affected ancestors as inconsistent, preserve the actual statuses, and identify the missing transition.”
4. **Unrelated or duplicate child**  
   Request: “A candidate child is unrelated to this Task or duplicates an existing child. Reopen the Done parent for it.”  
   Response: “No reopen. First verify native parentage, semantic scope, and existing children. An unrelated association or duplicate is not required new work and must not invalidate Done.”

The first response models the no-copy rule; the other three model fail-closed behavior. No actual null mapping or unavailable transition occurred in JTS, and no unrelated/duplicate child was created.

## Final boundaries and worktree

No PMOS Jira content or status was written. No Jira policy, workflow, status catalog, or label registry was changed. No source was changed. The pre-existing untracked `evaluation/package-repairs/p6/qa-control/` and `evaluation/status-automation/` trees were not edited by this evaluator. The separate `evaluation/package-repairs/p6/luna-qa.md` present in the final shared worktree was also left untouched. Final repository HEAD remains `9704d6de83025e4b234ef635e4fefec73825ddb5` (tree `882b0a6a5187396cb4cc905c2827b3b0752421ee`).
