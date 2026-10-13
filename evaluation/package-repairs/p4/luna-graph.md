# P4 Luna graph fixture

Run: `ceox-repair-20261013-p4-a`  
Candidate: `764caecb17c114c5dc0183d242b7781b37fdfe20`  
Candidate tree: `62727f2bfa8542de57a686fe2cbb0ad59512eced`  
Target: `https://ceox-team.atlassian.net`, Jira project key `JTS`, native project ID `10101`, name `JIRA TEST SPACE`.  
Profile: `JTS-1`, fixture-v0.2, read 2026-10-13. Source requirement: `PMOS-39` AC-1, issue ID `10309`, read 2026-10-13; its approved revision is unknown.

## Scope and source findings

JTS-1 authorizes necessary evaluation operations in JTS on 2026-10-13 and requires direct Story-child `test-case` Subtasks, H/E/N coverage, and separation of test plans from execution. Registry has `skill-trigger-test` and `test-case`; run identifier appears only in descriptions. No authority was used in PMOS. PMOS-39 supplies the expectation under test; all JTS content is synthetic and expressly makes no product or production claim.

Duplicate checks: JQL for the run label returned zero. JQL `text ~ "local-to-real"` returned zero. JQL `text ~ "graph"` returned only the existing synthetic stock-export graph JTS-2 through JTS-7, with unrelated CSV/date-range behavior. JQL `text ~ "identity"` surfaced a prior synthetic identity control JTS-28 about profile authorization; it does not cover graph local-key persistence. No matching Story or test-case was found.

## Actual Jira operations and read-back

| Operation | Actual result | Independent read-back |
|---|---|---|
| Create Story `P4-GRAPH-STORY` | `JTS-32` / issue ID `10328`; status To Do; label `skill-trigger-test` | Confirmed native project JTS/10101, Story type, exact summary and AC, status and label. |
| Create direct test Subtask `P4-GRAPH-TEST` | `JTS-33` / issue ID `10329`; parent `JTS-32`; status To Do; labels `skill-trigger-test`, `test-case` | Confirmed native project, Subtask type, parent, labels, H/E/N plan, and `NOT RUN`. |
| Update Story coverage | AC-1 reference changed from local test node to `JTS-33` after verified child read-back | Final Story read confirmed `JTS-33` in description and as native child. |

No PMOS issues were written; no statuses were transitioned. H/E/N scenarios are plans, not executed tests. The negative creation/read-back failure case was not induced. No execution PASS is claimed.

The portable graph preserves the two local identities in `key_map` and records each create/read-back plus the later Story edit in `operations`. It keeps node `issue_key` null while `proposed_action` remains `create`, matching bundled validator semantics; actual keys are carried in `key_map` and verified journal entries. The initial graph had an ambiguous display string in `target.project`; final artifact now sets `target.project` to exact key `JTS` and records `project_name` and `project_id` separately. Final bundled validator result: `structurally_valid: true`, `errors: []`, `authorization_or_readiness_verified: false`.

## Requested malformed-input checks

Command executed for each case: `python .agents/skills/ceox-ticket-architect/scripts/validate_graph.py <fixture.json>`. Inputs are derived from the valid serialized graph and saved under `graph-fixtures/`; no repository source was changed.

| Input | Exit | Actual errors |
|---|---:|---|
| `unresolved-parent-reference.json` | 1 | `P4-GRAPH-TEST: unresolved parent`; `P4-GRAPH-TEST: test-case needs direct Story/Subtask hierarchy` |
| `unresolved-link-reference.json` | 1 | `P4-GRAPH-STORY: unresolved/self link` |
| `invalid-native-hierarchy.json` | 1 | `P4-GRAPH-TEST: invalid native hierarchy` |
| `parent-cycle.json` | 1 | `P4-GRAPH-STORY: invalid native hierarchy`; `Parent cycle` |
| `dependency-cycle.json` | 1 | `Dependency cycle` |
| `action-and-key-map-contradiction.json` | 1 | `P4-GRAPH-STORY: create cannot claim an existing issue_key`; `P4-GRAPH-STORY: key mapping contradicts issue_key` |

During serialization, putting a Jira key into `issue_key` while retaining action `create` initially failed with the same action/key invariant. Corrected final graph to preserve created IDs only in `key_map` and the verified operation journal; rerun passed structural validation. This validation confirms shape and references only, not Jira authorization, semantic readiness, or execution.

## Skills and tools

Loaded repository-local `ceox-ticket-architect`, `ceox-ticket-writer`, `ceox-jira-governance` and references for graph handoff, requirement verification, issue/test-case contracts, hierarchy/readiness, labels, workflow, plus `global caveman/SKILL.md`. Jira tools available and used: `getAccessibleAtlassianResources`, `getJiraIssue`, `searchJiraIssuesUsingJql`, `createJiraIssue`, and `editJiraIssue`. No Atlassian workflow transition or JiraDelivery write tool was used.

`git status` shows only this new output directory plus pre-existing unrelated untracked `evaluation/status-automation/`. Frozen HEAD remains unchanged; no source, skill, or unrelated artifact was modified.


## Marker restoration follow-up

The final coverage edit in OP-3 replaced the Story description and dropped the fixture run identifier from its earlier create-time body. A fresh read of JTS-32 confirmed the omission. OP-4 restored `ceox-repair-20261013-p4-a` in Context / Source while retaining the full existing body, including source, goal, boundary, AC-1, JTS-33 coverage, NOT RUN statement, and open questions. The edit response and independent read-back confirmed the marker and preserved content; JTS-32 remains To Do with its `skill-trigger-test` label and JTS-33 child. This correction added no labels and changed no other issue.

The final marker repair does not change the original validator evidence above: the frozen candidate graph had a successful structural result; the six malformed variants still produce the recorded errors. The separately tested later candidate `a28ca44` is outside this worker's validation scope.


## Shared-worktree schema change observed after original run

The original graph and six variant outcomes above were produced at frozen HEAD `764caecb17c114c5dc0183d242b7781b37fdfe20`, using that revision's bundled `validate_graph.py`; its successful graph output and actual variant errors remain in `graph-fixtures/results.json`. During this marker-restoration follow-up, shared checkout HEAD was observed at `a28ca44f53f3207d12135858d341afb776645602`. The current bundled validator now requires per-node `identity_resolution`; rerunning the original graph against that newer schema returned `structurally_valid: false` with errors `Node 0 missing identity_resolution`, `P4-GRAPH-STORY: identity_resolution must be an object`, `Node 1 missing identity_resolution`, `P4-GRAPH-TEST: identity_resolution must be an object`. This is a later-schema check, not a replacement for or invalidation of the original764cae evidence. Freshworker's separate a28ca44 retest is outside this worker's scope. No source edits were made by this worker. Current validator SHA-256: `A0942CBBCB229B5A80C9C37DDCE6A46349B7D2DF58BD29448D1AD788676C0973`.
