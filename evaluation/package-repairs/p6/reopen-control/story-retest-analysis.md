# P6 native lifecycle comparison and Story retest

Date: 2026-10-13. Scope: authorized JTS-only fixtures; synthetic lifecycle evidence, not product acceptance. Frozen candidate `e28fdf95e38f2588b481893b5622348eb02e4f25`; tree `d95f040b9314f8a0d777a9112e0c408ecbd6d9ac`. Policy profile: JTS-1 (`fixture-v0.2`). Expectation source: PMOS-11, read-only.

## Sources and final native hierarchy

The separate comparative deliverable requested by JTS-40 uses these native records:

| Key | Native role | Parent / current state | Lifecycle evidence |
| --- | --- | --- | --- |
| JTS-35 | Epic | none / In Progress | Coordinating outcome remained its own phase when Task JTS-36 and child JTS-37 were reconciled. |
| JTS-36 | Task | JTS-35 / In Progress | A fresh uncompleted acceptance amendment invalidated historical Done; it moved to In Testing for its own verification. A later open child JTS-37 invalidated its later Done and it reopened In Progress. |
| JTS-37 | ordinary Subtask | JTS-36 / To Do | New open owner-review child; its deliverable remained unstarted. |
| JTS-38 | Story | none / In Progress | Historical Done after premature JTS-39 closure was invalid; a later valid Done checkpoint was separately evidenced. Final state is reopened after JTS-41 was added. |
| JTS-39 | test-case Subtask | JTS-38 / Done | Initial Done followed H only and was invalid under the all-scenarios guard. Reopened to In Testing; current bounded H/E/N results were recorded before its new Done. |
| JTS-40 | ordinary Subtask | JTS-38 / Done | This comparison artifact fulfills its described local analysis deliverable. |
| JTS-41 | ordinary Subtask | JTS-38 / To Do | Unique marker `p6-story-valid-retest`; its final status/source receipt remains unstarted. |

Native parentage confirms JTS-35 → JTS-36 → JTS-37 and JTS-38 → {JTS-39, JTS-40, JTS-41}. JTS-39 is a direct Story test-case Subtask; JTS-40 and JTS-41 are ordinary Subtasks. They do not share a parent or completion state.

## Observed transition evidence and comparison

JTS-1 maps development to In Progress, verification to In Testing, and evidenced completion to Done. Actual issue-specific reads on 2026-10-13 showed transitions `21` → In Progress, `2` → In Testing, and `31` → Done available on JTS-35 through JTS-40. Moves below used real transitions; status names alone were not used as evidence.

**Task / Epic (JTS-36 / JTS-35).** Initial local evidence was completed and both issues reached Done. An owner-authorized unfinished verification amendment with no new child then invalidated the Task's Done; Jira left it stale at Done until reconciliation. Task moved by `2` to In Testing because its remaining work was verification. Epic moved by `21` to In Progress because its remaining work was coordination; it did not inherit the Task's testing phase. After a fresh synthetic checker retest, both returned to Done. Creation of ordinary open child JTS-37 then invalidated both Done results: JTS-36 returned to In Progress for owner review, and JTS-35 returned to In Progress to coordinate/verify the descendant outcome. JTS-37 stayed To Do. Source record: `../reopen-control/luna-reopen.md`, with native IDs JTS-35=`10331`, JTS-36=`10332`, JTS-37=`10333`.

**Story (JTS-38 / JTS-39 / JTS-40 / JTS-41).** JTS-39 was initially moved to Done after H only. JTS-38 then reached Done, but both conclusions were invalid because required persisted scenarios remained unfinished; the new guard clarifies that existing completion expectation, and JTS-40 was added as ordinary open work. JTS-38 was moved by `21` to In Progress and remained there while JTS-40 was unstarted. JTS-39 was reopened by its actual `2` transition to In Testing, and its H/E/N bounded results were recorded in comment `10135` before its new `31` transition to Done. JTS-40's comparison artifact was completed, then JTS-40 reached In Testing by `2` and Done by `31` after fresh transition/read-back checks. This resolved that child work.

These fixtures show a shared invariant and type-specific landing phase: unfinished required native child work invalidates a completed parent; each affected ancestor must use its own work to select a real active phase. A child’s phase is not copied upward. A Done status does not prove current acceptance after scope changes, and a response to a hypothetical unavailable edge is not a live Jira fault. JTS-1 and the source reports are synthetic evaluation evidence only; the JTS workflow configuration and statuses were not changed.

## Valid Story completion retest

The former JTS-38 Done event is retained as invalid history. After JTS-40's artifact was recorded and its actual status advanced to Done, current native reads showed both required children JTS-39 and JTS-40 Done, with JTS-38 AC-1 and its local evidence pointer unchanged. Fresh JTS-38 transition reads confirmed `2` → In Testing and `31` → Done available. JTS-38 moved through those real edges only after the child and AC evidence readbacks. This is a newly evidenced synthetic Story completion, not validation of its initial Done and not a product PASS.

After that valid baseline, unique ordinary Subtask JTS-41 (id `10337`), marked `p6-story-valid-retest`, was created under JTS-38 for the distinct unexecuted deliverable: record the final fresh status/source receipt after independent completion review. Its direct parentage and To Do status were verified while JTS-38 still read Done. The new required open child invalidated the current Story completion; JTS-38 was returned by its actual `21` edge to In Progress. Final native read-back confirms JTS-38 In Progress with JTS-39 Done, JTS-40 Done, and JTS-41 To Do. JTS-41 remains open until that receipt is produced. Historical invalid Done, valid intervening completion, and current reopened state remain separately recorded. No human approval gate or new Jira label was introduced.

## Boundaries

No PMOS content, JTS policy, workflow configuration, issue AC/scenario, or source code was edited. No product test or product PASS is asserted. Evidence is limited to native synthetic fixture records, actual transition lists and task-owned local analysis.
