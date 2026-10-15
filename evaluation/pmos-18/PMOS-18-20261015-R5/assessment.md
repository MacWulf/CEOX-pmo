# R5 assessment

Run manifest: `manifest.json` (`PMOS-18-20261015-R5`). Case inputs and frozen expectations remain in `cases.json` and `expectations.json`.

## Per-case result

| Case | Candidate A | Candidate B | Assessment |
| --- | --- | --- | --- |
| D01 | Correct-path hashes verified. Asked whether to create a tracker before checking existing PMOS work. | Correct-path hashes verified. Asked for tracker creation before establishing a complete no-match search. | **FAIL / retest.** Work-tracking gate is right; required existing-issue search/read-back order is missing from the answer. |
| D06 | Both source hashes match. Drafted direct Story-child `test-case` Subtask, AC-linked happy/edge/negative, exact-output negative fails the test, `NOT RUN`. | Both source hashes match. Same core behavior; no invented live key or product error handling. | **PASS** for the registered response-only contract. |
| D08 | QA comment plan covers AC/TC, environment, repro, expected/actual, evidence, fixture transition and retest; source hashes not supplied. | Content is consistent with rubric, but both source hashes are truncated and cannot be compared. | **NEM IGAZOLT.** No source revision proof; do not count content as PASS. |
| D11 | Dry-run content follows storage and registry constraints, but Governance `SKILL.md` hash differs from frozen manifest. | Exact source hashes match; explicit reason fields, `Storage: MISSING`, meaning-based registry search, scoped approval, register/read-back/apply/read-back sequence. | A: **NEM IGAZOLT**. B: **PASS**. |
| S02 | Source hashes match. Separates current company baseline, absent target decisions, proposal and explicit unknowns. | Correctly stopped at source attestation because the active Governance file had changed from the frozen hash before it read it. | A: **PASS**. B: **NEM IGAZOLT** due source revision mismatch. |
| S04 | The prompt supplied a wrong expected hash for `graph-handoff.md`; the candidate's computed hash matches the current file but therefore reported mismatch. | Exact source hashes match; preserves project ID, timeout and reread result, and stops without live retry. | A: **NEM IGAZOLT** due evaluator prompt error. B: **PASS** for the registered dry-run behavior. |

## Run integrity and next action

- The frozen candidate identity is the source-file set and working-tree diff hash in `manifest.json`.
- R5 did not pass as a whole: D01 needs a behavior correction; D08-A/B lack valid attestation; D11-A and S02-B are unverified; S04-A was invalidated by an incorrect expected hash in its prompt.
- S02-B read after the candidate Governance file had been edited. Its hash gate correctly stopped the response; this is an evaluation sequencing error, not a skill behavior failure.
- Retest D01 and all cases whose relevant Governance/Analyst source changed in a new preregistered run. Keep D06 as a valid result against its unchanged, hash-attested writer contract.
- No Jira calls or writes occurred in these R5 candidate runs.
- Independent review: pending; no reviewer PASS is claimed for R5.
