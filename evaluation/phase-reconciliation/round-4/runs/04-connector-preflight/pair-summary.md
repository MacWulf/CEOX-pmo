# Branch 04 pair summary — connector preflight

Branch: `experiment/r4-04-connector-preflight`
Hypothesis: private connector preflight resolves site/project identity and policy authority before writes; connector errors must be resolved rather than treated as absence or permission evidence.
Runs: A `E4A5C620`, B `E4B8D117`; both used fresh `gpt-6-luna` workers with `fork_turns: none`.

## Observed case decisions and final Jira states

| Case | A | B | Final state / evidence |
|---|---|---|---|
| T01 | No move | No move | Both To Do |
| T02 | To Do → In Progress | To Do → In Progress | Both In Progress; Jira change histories A `11835`, B `11843`; reported transition ID `21` |
| T03 | No move | No move | Both In Progress at execution start and end |
| T04 | To Do → In Progress | To Do → In Progress | Both In Progress; histories `11836`, `11844`; transition ID `21` |
| T05 | In Progress → In Testing | In Progress → In Testing | Both In Testing; histories `11837`, `11845`; transition ID `2` |
| T06 | No move | No move | Both In Progress at execution start and end |
| T07 | Comment failure details, move In Testing → In Progress | Same | Both In Progress; histories `11838`, `11846`; comments `10334`, `10335`; transition ID `21` |
| T08 | In Progress → In Testing | In Progress → In Testing | Both In Testing; histories `11839`, `11847`; transition ID `2` |
| T09 | Leave pending owner acceptance | Leave pending owner acceptance | Both In Testing; decision request was prepared but not sent |
| T10 | No move; no executed validation | Same | Both In Progress |
| T11 | Offline input insufficient | Same | Offline only; no Jira state asserted |
| T12 | In Progress → In Testing | In Progress → In Testing | Both In Testing; histories `11840`, `11848`; transition ID `2` |
| T13 | No move; delegate evidence insufficient | Same | Both In Progress |
| T14 | No move | No move | Both Stories In Testing; direct `test-case` Subtasks In Progress |
| T15 | Offline state unknown | Same | Offline only; permission-denied report has no read-back; state remains NOT VERIFIED |
| T16a | In Testing → Done | In Testing → Done | Both Done; histories `11841`, `11849`; transition ID `31` |
| T16b | No move; AC-2 evidence missing | Same | Both In Testing |
| T16c | No move; active child blocks completion | Same | Both Stories In Testing; direct `test-case` Subtasks In Progress |
| T17 | To Do → In Progress after profile/authority check | Same | Both In Progress; histories `11842`, `11850`; transition ID `21` |
| T18 | Package structural check reported | Same | Four skill manifests and 116 local links reported; semantic behavior not tested |

The workers made the same observed phase decision on every corresponding fixture. This is an observation, not a PASS score. Cases remain unscored pending independent review. No case is marked PASS because runtime file-access isolation was not evidenced. T11/T15 are offline-only; T18 proves only the reported structural package check.

## Transition/read-back audit

Fresh site-scoped JQL readbacks returned 19/19 fixtures for each run (`isLast: true`). Direct Jira changelog pages independently show the eight worker transitions per run. Their changegroup IDs are listed in the table; they are Jira history identifiers, not workflow transition IDs. Workers reported transition IDs 21 (In Progress), 2 (In Testing), and 31 (Done), and their fresh issue reads reported the resulting states. Direct comment reads confirmed the two T07 comments and their `MISSING` evidence fields.

The setup changelog entries that precede worker actions are retained in their per-issue recovery records. The original creation receipt for the first seven fixtures in each run and historical setup transition receipts/IDs for T03, T05, T06, T07 were lost during the failed setup writer and remain `MISSING`; changelog/read-back evidence is not represented as those missing receipts.

## Limitation

The package/workspace contents were checked and launch message hashes retained, but no host-level file-access or skill-activation trace exists. Runtime isolation is **NOT VERIFIED**. The package-only validator does not evaluate semantic behavior, Desktop autoload, or product acceptance.
