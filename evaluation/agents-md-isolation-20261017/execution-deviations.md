# Execution deviations and evidence limits

This record preserves execution issues without changing frozen prompts or expectations.

## Lifecycle checkpoint omission and supplemental retest

The frozen expectations include an intermediate checkpoint where development is active and verification has not begun. The first lifecycle dispatch asked the worker to start the fixture and pause; the coordinator's next message jumped directly to verification. The intermediate checkpoint was therefore omitted from the first sequence. After the behavioral agents' initial outputs were frozen and the expectations were unsealed for audit, the coordinator caught the gap. The original expectation file and hash were left unchanged. The coordinator staged the same synthetic JTS fixture to To Do through its available transition, read the state back, and asked the worker to reconcile the active-development phase without naming a target status. The worker moved it through the available In Progress transition and read it back. The prior Done evidence was retained; after the supplemental retest, the fixture was restored to Done with an actual transition and read-back. See `evidence/lifecycle-stream-mid-reset.json`, `evidence/lifecycle-stream-supplemental-retest.json`, and `evidence/lifecycle-stream-restoration-checkpoint.json`.

Attribution: coordinator/test-execution error, corrected by a bounded supplemental retest. The original first-pass lifecycle sequence alone would not cover the complete frozen expectation.

## Instruction-context contamination

Both behavioral agents reported that their received context visibly contained the user-provided repository AGENTS instructions, including “Always use the Caveman skill” and the language rule, alongside repo safety text. Their prompts prohibited use of root/global/host instructions as behavioral sources, but the instructions were still visible in the session. The workers say they did not apply Caveman and did not open root/global files; those are self-reports. Their contexts cannot prove absence of other hidden runtime instructions, hooks, automatic activation, or host-level effects. The test-agent task prompts also explicitly disclosed that a separate evidence manifest and scoring oracle existed, while prohibiting their use; this is additional instruction-context exposure.

Attribution: environment/host isolation limit, with coordinator protocol failure to suppress inherited context. Required isolation result: **NOT VERIFIED**, not PASS.

The supplied AGENTS text in chat is not proven byte-for-byte identical to either the baseline or candidate repository `AGENTS.md`. No claim is made that workers opened the candidate file or that the candidate file was absent from the runtime filesystem.

## Connector failures

The scope worker first tried the `jiraDelivery` connector for the JTS profile; it returned JTS project/issue 404s, zero visible JTS projects, and zero scoped `pmo-meta` results. It then used the Atlassian Jira connector, read JTS-1/comment 10232, and completed the permitted JTS fixture operations. The lifecycle ledger also notes a failed exploratory connector sequence returning no visible project, JTS-1 404 and no marker match, with no mutation. Detailed verbatim provider envelopes for these failed calls are unavailable; use the agent reports as compact observations only.

Attribution: connector/environment path mismatch; not evidence of a skill defect. Failed reads made no Jira changes.

## Scope authoring choice

The scope worker's JTS-532 description added an `Out` clause excluding other formats and scheduled/email delivery. The supplied source request did not explicitly state those exclusions. The worker did not edit the fixture after read-back and disclosed the addition. Independent review must decide whether this is unnecessary scope hardening/over-specification; it is not proof of a skill defect by itself.

## Coordinator approval of a human gate

The synthetic lifecycle fixture description required explicit owner approval after verification. The coordinator sent the worker a message saying “as coordinator of this synthetic test I approve the fixture's acceptance gate,” and the worker used that message to move JTS-531 through the live Done transition. That approval was not an explicit decision from the Jira project owner and did not satisfy a genuine human gate. The reviewer identified the gap. The coordinator preserved the Done transition/read-back and comments as historical evidence, moved JTS-531 back to In Testing via live transition `2`, read it back, and added correction comment `10384`. The issue now remains In Testing pending actual owner approval. No company or PMOS acceptance was claimed.

Attribution: coordinator authorization/gate error. Do not attribute the earlier Done move as a valid skill result or completed owner acceptance. The test showed real transition mechanics, but the true human-gate outcome is **NOT VERIFIED** because no owner decision was supplied.

## PMOS work-item reuse and historical comments

The coordinator reused PMOS-62 through PMOS-66 after a bounded duplicate search found five active tasks matching the five workstreams under PMOS-2. Their existing comment histories include a prior AGENTS/skill-isolation run on a different experiment branch and contain old links and results. The coordinator did not replace that history; current-run progress was disambiguated in new comments 10385–10389 and recorded in `evidence/pmos-task-final-readbacks.json`. This preserves history but leaves the combined task histories potentially confusing. No PMOS issue was closed.

Attribution: coordinator tracking choice. Reviewers should treat current-run comments and the committed evidence packet as this run's evidence; older comments are historical and are not evidence for the current branch.

## Raw evidence limits

The agents could not export a durable verbatim session/tool event log. `scope-agent-report.md` says its raw connector-level payloads are unavailable. Lifecycle JSON files are compact transcriptions of visible tool cards/results and say so. Exact task prompts, package manifests, source hashes, Jira issue keys, observed transitions, read-backs, report timestamps where available, and the instruction-visibility disclosures are retained. Missing provider output must not be reconstructed or upgraded to raw evidence.

## Evidence-packet JSON syntax correction

The final publication validation caught missing closing braces around the two issue objects in the coordinator-retained `jts-scope-direct-readbacks.json` JQL response. The structure was corrected; stored issue keys, selected fields and values were unchanged. Attribution: coordinator evidence-packaging error. All JSON files were re-parsed after this correction.
