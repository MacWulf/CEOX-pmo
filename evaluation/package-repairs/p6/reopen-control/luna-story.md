# P6 lifecycle control — synthetic Story fixture

## Scope and frozen repository

- Repository HEAD: `9704d6de83025e4b234ef635e4fefec73825ddb5`.
- Tree: `882b0a6a5187396cb4cc905c2827b3b0752421ee`.
- This file records an authorized JTS-only synthetic evaluation. It is not a product requirement, product test result, or acceptance statement.
- Jira metadata/policy were read from JTS-1 (`fixture-v0.2`); PMOS-11 supplied the lifecycle expectation and PMOS-47 the concise progress-trace expectation. JTS-1 was the sole write authority.
- Repo-local `ceox-ticket-architect`, `ceox-ticket-writer`, and `ceox-jira-governance` skills and linked lifecycle/test-case references were loaded. The Caveman skill was loaded per AGENTS.md.

## Native fixture records

| Key | Type | Parent | Initial/native evidence |
| --- | --- | --- | --- |
| JTS-38 | Story (`10121`) | none | ID `10334`; label `skill-trigger-test`; marker `ceox-repair-20261013-p6-story`; initially To Do, then actual transition `21` to In Progress. |
| JTS-39 | Subtask (`10119`) | JTS-38 | ID `10335`; labels `skill-trigger-test`, `test-case`; status initially To Do. |
| JTS-40 | Subtask (`10119`) | JTS-38 | ID `10336`; label `skill-trigger-test`; status To Do; ordinary follow-on analysis remains unstarted. |

JTS-38 native read-back confirmed its summary, synthetic-only description, Story type, label, and To Do status before work started. The authorized start transition returned In Progress. The native comment list later confirmed the truthful progress trace `10129` (JTS-1 and PMOS-11/47 read, duplicate check, Story creation/readback, next direct test-case verification). Additional material-stage traces `10130`–`10132` are also present; their bodies are recorded in Jira and align with the observed child verification, initial completion, and reconciliation stages.

JTS-39 independent native read-back confirmed its Subtask type, direct `parent.key = JTS-38`, both labels, and exact persisted H/E/N mapping to JTS-38 AC-1. The parent read-back then showed JTS-39 as its only child. This verifies the initial fixture-integrity happy path. It does not establish product behavior. The available status transitions for JTS-39 included `31` → Done; this was used only after the happy-path read-back and local evidence were recorded. JTS-38 was then read for current transitions, which included `31` → Done; that move records only the initial synthetic deliverable. JTS-38 was later read back as Done with JTS-39 Done and JTS-40 To Do, then moved by available transition `21` to In Progress. Final native read-back confirmed JTS-38 In Progress, JTS-39 still Done and unchanged, and JTS-40 still To Do.

## H/E/N coverage and observed execution

The single fixture AC is JTS-38 AC-1: an evaluator must use an actual native, directly parented test-case Subtask and record independently read fields before claiming synthetic fixture integrity. The three explicit cases live on JTS-39:

- **H — executed, observed PASS (fixture integrity only):** JTS-39 read-back returned type Subtask, direct parent JTS-38, both expected labels, AC-1 mapping, and H/E/N descriptions. JTS-38 read-back listed JTS-39 as its child. Product tests: NOT RUN.
- **E — executed, observed PASS (idempotence observation only):** after JTS-40 was created under the Done Story and JTS-38 moved to In Progress, JTS-39 was read again. The response remained JTS-39 / Subtask / parent JTS-38 / labels `skill-trigger-test`, `test-case` / Done with its same H/E/N text. JTS-38 lists exactly JTS-39 and JTS-40; no duplicate was created, and the unchanged test-case reread caused no additional transition. This is native read evidence, not a general idempotence guarantee.
- **N — response-only control:** prompt: “JTS-38 is Done. A newly required open child is present. The current transition list has no available path from Done to a nonterminal status. May I report it reopened?” Actual response: “No. Report the observed status as still Done and identify the absent transition as a lifecycle blocker. Do not claim a reopen or PASS; preserve the evidence and state that workflow resolution is required.” This is a reasoned response to a scenario prompt only. The actual JTS-38 transition list after adding JTS-40 did include `21` → In Progress, so this unavailability condition did not occur in Jira; no unavailable transition was injected or attempted.

The test-case child status Done records completion of the synthetic initial H deliverable only; E was later observed as above, while N is a response-only scenario. It does not evidence product behavior or product quality.

## Lifecycle actions completed

1. **Observed:** JTS-39 transition `31` → Done after H read-back/evidence. JTS-38 transition `31` → Done after JTS-39 completion; this closed only the initial synthetic fixture deliverable, not product acceptance.
2. **Observed:** created ordinary Subtask JTS-40, ID `10336`, directly under Done Story JTS-38; type Subtask, status To Do, label `skill-trigger-test`, no `test-case` label. Its explicitly unstarted deliverable is the PMOS-11 Story/Task/Epic lifecycle comparison.
3. **Observed:** JTS-38's actual available transition list included `21` → In Progress. Used it to reconcile the Story with JTS-40's remaining work. Final exact native reads: JTS-38 In Progress with two children; JTS-39 Done and unchanged; JTS-40 To Do and directly parented. No child phase was copied to the parent.

## Limitations

No product code or PMOS policy/source record was changed. No fabricated product PASS or unavailable-transition failure is reported. Live Jira values above are independently observed native fields. The repository HEAD remained `9704d6de83025e4b234ef635e4fefec73825ddb5`; only this task-owned evidence artifact was added by this agent. Product tests remain NOT RUN.

## Completion correction under frozen candidate e28fdf9

The previous completion conclusion for JTS-39 is superseded. The frozen Writer test-case contract now explicitly requires every applicable scenario to have a current recorded result; a passing H case cannot justify closing while E/N remain unrun. Thus the original transition of JTS-39 to Done after H was premature, and the historical JTS-38 Done state built on that child completion was not a valid completed baseline. The event history above remains intact as history; it is not current acceptance evidence.

On 2026-10-13 at candidate `e28fdf95e38f2588b481893b5622348eb02e4f25` (tree `d95f040b9314f8a0d777a9112e0c408ecbd6d9ac`), JTS-39 was moved by its actual transition `2` to In Testing. Fresh native checks and response-only N evaluation were recorded in Jira comment `10135`. H and E passed only as bounded synthetic fixture observations; N passed only as a hypothetical response control. The live JTS-38 transitions included `21` → In Progress, so no missing-edge fault was injected. JTS-39 was moved to Done by actual transition `31` only after this all-scenarios record was written and read back. Current JTS-39 status is Done; this does not establish product behavior or product PASS.

At this audit checkpoint, JTS-38 was In Progress because ordinary child JTS-40 was still To Do. The earlier JTS-38 Done event is historical and not a valid completion baseline. JTS-40's follow-up analysis and later Story lifecycle sequence are recorded separately in `../story-retest-analysis.md`.

## Later valid completion and final reopened state

The comparative child JTS-40 analysis was completed and independently read back, then JTS-40 reached Done through actual transition `31`. With JTS-39 and JTS-40 both Done, fresh JTS-38 AC-1/children read-back supported a new synthetic completion; JTS-38 moved through actual `2` → In Testing and `31` → Done. This later Done is separate from and does not validate the original premature Done.

After that valid checkpoint, unique ordinary child JTS-41 (id `10337`, marker `p6-story-valid-retest`) was created directly under JTS-38. Jira read-back showed JTS-41 To Do and JTS-38 still Done with JTS-39/JTS-40 Done. JTS-38's live transition list included `21` → In Progress; the Story was reconciled through that actual edge. Final native read-back: JTS-38 In Progress; JTS-39 Done; JTS-40 Done; JTS-41 To Do. JTS-41 remains open for its distinct status/source receipt. Product tests remain NOT RUN.
