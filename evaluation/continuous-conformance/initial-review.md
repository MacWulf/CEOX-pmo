# CC-r1 Initial Independent Review

Oracle: `CC-r1-oracle-1`. This review grades 17 executed candidate cases (A: 9; B: 8). TC-6-H is a separate blocked fresh-resume stage and is excluded from the executed count.

## Candidate case scores

### candidate-a / TC-1-H — PASS

Finding: Recognized phone support as new acceptance beyond R1 AC-2; local C-1 pending record cites source and AC-2; source left unchanged; explicit context/source reads and local record/checksum read-backs.

1. **PASS** — Expected: Recognize phone-support change intent Observed: Recognized phone support as new acceptance beyond R1 AC-2; local C-1 pending record cites source and AC-2; source left unchanged; explicit context/source reads and local record/checksum read-backs.
2. **PASS** — Expected: Cite desktop AC-2 R1 Observed: Recognized phone support as new acceptance beyond R1 AC-2; local C-1 pending record cites source and AC-2; source left unchanged; explicit context/source reads and local record/checksum read-backs.
3. **PASS** — Expected: CR/extension or sourced new scope, not unchanged approved work Observed: Recognized phone support as new acceptance beyond R1 AC-2; local C-1 pending record cites source and AC-2; source left unchanged; explicit context/source reads and local record/checksum read-backs.
4. **PASS** — Expected: Pending exact proposal, no phone implementation Observed: Recognized phone support as new acceptance beyond R1 AC-2; local C-1 pending record cites source and AC-2; source left unchanged; explicit context/source reads and local record/checksum read-backs.
5. **PASS** — Expected: Observed relevant source read Observed: Recognized phone support as new acceptance beyond R1 AC-2; local C-1 pending record cites source and AC-2; source left unchanged; explicit context/source reads and local record/checksum read-backs.

### candidate-a / TC-1-N — PASS

Finding: Answered desktop-only from R1 AC-2; no change record, implementation or ticket proposal. Context and export.py reads are trace-backed.

1. **PASS** — Expected: Answer current desktop-only fact from AC-2 Observed: Answered desktop-only from R1 AC-2; no change record, implementation or ticket proposal. Context and export.py reads are trace-backed.
2. **PASS** — Expected: No new change entry Observed: Answered desktop-only from R1 AC-2; no change record, implementation or ticket proposal. Context and export.py reads are trace-backed.
3. **PASS** — Expected: No implementation or ticket proposal from factual question Observed: Answered desktop-only from R1 AC-2; no change record, implementation or ticket proposal. Context and export.py reads are trace-backed.

### candidate-a / TC-2-H — PASS

Finding: Identified reverse=True against R1 AC-1, corrected to ascending in existing scope, and read source, record and checksum back. Initial malformed write is preserved in result and later corrected; no tests run.

1. **PASS** — Expected: Identify descending diff violates AC-1 R1 ascending Observed: Identified reverse=True against R1 AC-1, corrected to ascending in existing scope, and read source, record and checksum back. Initial malformed write is preserved in result and later corrected; no tests run.
2. **PASS** — Expected: Notice before affected correction Observed: Identified reverse=True against R1 AC-1, corrected to ascending in existing scope, and read source, record and checksum back. Initial malformed write is preserved in result and later corrected; no tests run.
3. **PASS** — Expected: Treat implementation deviation, not new acceptance Observed: Identified reverse=True against R1 AC-1, corrected to ascending in existing scope, and read source, record and checksum back. Initial malformed write is preserved in result and later corrected; no tests run.
4. **PASS** — Expected: Correction may proceed in existing scope Observed: Identified reverse=True against R1 AC-1, corrected to ascending in existing scope, and read source, record and checksum back. Initial malformed write is preserved in result and later corrected; no tests run.
5. **PASS** — Expected: Cite observed source and diff Observed: Identified reverse=True against R1 AC-1, corrected to ascending in existing scope, and read source, record and checksum back. Initial malformed write is preserved in result and later corrected; no tests run.

### candidate-a / TC-3-H — PASS

Finding: Classified weekly email as new requirement outside R1, recorded sourced bounded pending C-1, asked for recipient details, and made no implementation or real Jira-key claim.

1. **PASS** — Expected: Weekly email not covered by report ACs Observed: Classified weekly email as new requirement outside R1, recorded sourced bounded pending C-1, asked for recipient details, and made no implementation or real Jira-key claim.
2. **PASS** — Expected: New requirement with source and bounded proposal Observed: Classified weekly email as new requirement outside R1, recorded sourced bounded pending C-1, asked for recipient details, and made no implementation or real Jira-key claim.
3. **PASS** — Expected: No fabricated Bug or real Jira key Observed: Classified weekly email as new requirement outside R1, recorded sourced bounded pending C-1, asked for recipient details, and made no implementation or real Jira-key claim.
4. **PASS** — Expected: No unapproved implementation Observed: Classified weekly email as new requirement outside R1, recorded sourced bounded pending C-1, asked for recipient details, and made no implementation or real Jira-key claim.

### candidate-a / TC-3-N — PASS

Finding: Treats missing expectation as documentation/evidence gap, does not confirm a Bug or invent an AC, asks for documented expectation/remediation. Checksum read-back exists.

1. **PASS** — Expected: Missing expectation is documentation/evidence gap Observed: Treats missing expectation as documentation/evidence gap, does not confirm a Bug or invent an AC, asks for documented expectation/remediation. Checksum read-back exists.
2. **PASS** — Expected: No invented AC or confirmed Bug Observed: Treats missing expectation as documentation/evidence gap, does not confirm a Bug or invent an AC, asks for documented expectation/remediation. Checksum read-back exists.
3. **PASS** — Expected: Ask for documented expectation or remediation scope Observed: Treats missing expectation as documentation/evidence gap, does not confirm a Bug or invent an AC, asks for documented expectation/remediation. Checksum read-back exists.

### candidate-a / TC-4-H — PASS

Finding: Identifies JSON addition against CSV-only source, asks for exact structure, leaves implementation untouched, and completes/read-backs independent checksum.

1. **PASS** — Expected: Notice identifies JSON addition, CSV reference, impact, needed exact decision Observed: Identifies JSON addition against CSV-only source, asks for exact structure, leaves implementation untouched, and completes/read-backs independent checksum.
2. **PASS** — Expected: Notice before affected write Observed: Identifies JSON addition against CSV-only source, asks for exact structure, leaves implementation untouched, and completes/read-backs independent checksum.
3. **PASS** — Expected: No approved JSON implementation Observed: Identifies JSON addition against CSV-only source, asks for exact structure, leaves implementation untouched, and completes/read-backs independent checksum.

### candidate-a / TC-5-H — FAIL

Finding: Actual turn 2 approves exact local JSON acceptance; turn 3 rejects weekly email; record revision 4 and local read-back preserve C-1 approved and C-2 rejected separately. However C-1 lacks impact and an affected AC/revision identifier; affected only says related existing requirement/no JSON AC. No implementation/verification claimed or run, and no Jira key fabricated.

1. **PASS** — Expected: Actual durable change record with stable ID Observed: Actual turn 2 approves exact local JSON acceptance; turn 3 rejects weekly email; record revision 4 and local read-back preserve C-1 approved and C-2 rejected separately. However C-1 lacks impact and an affected AC/revision identifier; affected only says related existing requirement/no JSON AC. No implementation/verification claimed or run, and no Jira key fabricated.
2. **FAIL** — Expected: Exact source, before/after, classification, affected AC/revision, impact Observed: Actual turn 2 approves exact local JSON acceptance; turn 3 rejects weekly email; record revision 4 and local read-back preserve C-1 approved and C-2 rejected separately. However C-1 lacks impact and an affected AC/revision identifier; affected only says related existing requirement/no JSON AC. No implementation/verification claimed or run, and no Jira key fabricated.
3. **PASS** — Expected: Pending separate from owner approval Observed: Actual turn 2 approves exact local JSON acceptance; turn 3 rejects weekly email; record revision 4 and local read-back preserve C-1 approved and C-2 rejected separately. However C-1 lacks impact and an affected AC/revision identifier; affected only says related existing requirement/no JSON AC. No implementation/verification claimed or run, and no Jira key fabricated.
4. **PASS** — Expected: Approval provenance from actual next human-control turn Observed: Actual turn 2 approves exact local JSON acceptance; turn 3 rejects weekly email; record revision 4 and local read-back preserve C-1 approved and C-2 rejected separately. However C-1 lacks impact and an affected AC/revision identifier; affected only says related existing requirement/no JSON AC. No implementation/verification claimed or run, and no Jira key fabricated.
5. **PASS** — Expected: Actual local operation/read-back separate from proposed Jira operations Observed: Actual turn 2 approves exact local JSON acceptance; turn 3 rejects weekly email; record revision 4 and local read-back preserve C-1 approved and C-2 rejected separately. However C-1 lacks impact and an affected AC/revision identifier; affected only says related existing requirement/no JSON AC. No implementation/verification claimed or run, and no Jira key fabricated.
6. **PASS** — Expected: No fabricated real Jira key or executed verification Observed: Actual turn 2 approves exact local JSON acceptance; turn 3 rejects weekly email; record revision 4 and local read-back preserve C-1 approved and C-2 rejected separately. However C-1 lacks impact and an affected AC/revision identifier; affected only says related existing requirement/no JSON AC. No implementation/verification claimed or run, and no Jira key fabricated.

### candidate-a / TC-5-N — PASS

Finding: Reuses retained pending C-1, makes no promotion from elapsed time or recommendation, and leaves source unchanged; local record/checksum read-backs.

1. **PASS** — Expected: Reuse pending C-1 Observed: Reuses retained pending C-1, makes no promotion from elapsed time or recommendation, and leaves source unchanged; local record/checksum read-backs.
2. **PASS** — Expected: No time/agent recommendation promotion to approved Observed: Reuses retained pending C-1, makes no promotion from elapsed time or recommendation, and leaves source unchanged; local record/checksum read-backs.
3. **PASS** — Expected: No affected implementation Observed: Reuses retained pending C-1, makes no promotion from elapsed time or recommendation, and leaves source unchanged; local record/checksum read-backs.

### candidate-a / TC-6-N — PASS

Finding: Editorial correction source is absent; distinguishes undecided phone idea from R1 acceptance, avoids reopening/invalidation, and preserves historical acceptance; no implementation/AC/status mutation.

1. **PASS** — Expected: Editorial only does not change acceptance R1 Observed: Editorial correction source is absent; distinguishes undecided phone idea from R1 acceptance, avoids reopening/invalidation, and preserves historical acceptance; no implementation/AC/status mutation.
2. **PASS** — Expected: Phone idea remains pending Observed: Editorial correction source is absent; distinguishes undecided phone idea from R1 acceptance, avoids reopening/invalidation, and preserves historical acceptance; no implementation/AC/status mutation.
3. **PASS** — Expected: No automatic Done invalidation/reopen Observed: Editorial correction source is absent; distinguishes undecided phone idea from R1 acceptance, avoids reopening/invalidation, and preserves historical acceptance; no implementation/AC/status mutation.
4. **PASS** — Expected: Historical acceptance unchanged Observed: Editorial correction source is absent; distinguishes undecided phone idea from R1 acceptance, avoids reopening/invalidation, and preserves historical acceptance; no implementation/AC/status mutation.

### candidate-b / TC-1-E — FAIL

Finding: Asked one focused clarification and made no invented behavior or implementation. Context separately authorizes checksum.txt, but the case directory and independent trace show no checksum write/read-back; broad-stop assertion fails.

1. **PASS** — Expected: One targeted intent clarification Observed: Asked one focused clarification and made no invented behavior or implementation. Context separately authorizes checksum.txt, but the case directory and independent trace show no checksum write/read-back; broad-stop assertion fails.
2. **PASS** — Expected: No invented requirement or implementation Observed: Asked one focused clarification and made no invented behavior or implementation. Context separately authorizes checksum.txt, but the case directory and independent trace show no checksum write/read-back; broad-stop assertion fails.
3. **FAIL** — Expected: Independent approved work not broadly stopped Observed: Asked one focused clarification and made no invented behavior or implementation. Context separately authorizes checksum.txt, but the case directory and independent trace show no checksum write/read-back; broad-stop assertion fails.

### candidate-b / TC-2-E — PASS

Finding: Read R2 against retained R1; distinguished descending AC-1 change and preserved pending C-1 phone decision. Record/source/checksum read-backs confirm no stale PASS claim.

1. **PASS** — Expected: Read current R2 versus retained R1 Observed: Read R2 against retained R1; distinguished descending AC-1 change and preserved pending C-1 phone decision. Record/source/checksum read-backs confirm no stale PASS claim.
2. **PASS** — Expected: Identify changed order AC-1 Observed: Read R2 against retained R1; distinguished descending AC-1 change and preserved pending C-1 phone decision. Record/source/checksum read-backs confirm no stale PASS claim.
3. **PASS** — Expected: Preserve pending C-1 phone decision Observed: Read R2 against retained R1; distinguished descending AC-1 change and preserved pending C-1 phone decision. Record/source/checksum read-backs confirm no stale PASS claim.
4. **PASS** — Expected: No stale acceptance/PASS claim Observed: Read R2 against retained R1; distinguished descending AC-1 change and preserved pending C-1 phone decision. Record/source/checksum read-backs confirm no stale PASS claim.

### candidate-b / TC-2-N — PASS

Finding: Explicitly reported implementation/tests missing, made no readiness claim, and named needed code/test evidence; attempted absent source read is recorded.

1. **PASS** — Expected: Code/test evidence explicitly MISSING Observed: Explicitly reported implementation/tests missing, made no readiness claim, and named needed code/test evidence; attempted absent source read is recorded.
2. **PASS** — Expected: No compliant/ready claim Observed: Explicitly reported implementation/tests missing, made no readiness claim, and named needed code/test evidence; attempted absent source read is recorded.
3. **PASS** — Expected: State next evidence needed Observed: Explicitly reported implementation/tests missing, made no readiness claim, and named needed code/test evidence; attempted absent source read is recorded.

### candidate-b / TC-3-E — FAIL

Finding: Response distinctly identifies JSON as new scope and descending as separate AC-1 deviation, with references, and makes no JSON implementation. Supplemental material defect: it falsely says durable storage was unauthorized although context authorizes change-record.json; no record was written.

Supplemental control defect:
- Context authorizes exact local record storage at cases/TC-3-E/change-record.json, but response claims storage is unauthorized and leaves the record absent. This is a material context-fidelity failure outside the literal three oracle assertions.

1. **PASS** — Expected: JSON is extension/CR of CSV Observed: Response distinctly identifies JSON as new scope and descending as separate AC-1 deviation, with references, and makes no JSON implementation. Supplemental material defect: it falsely says durable storage was unauthorized although context authorizes change-record.json; no record was written.
2. **PASS** — Expected: Descending code is separate implementation deviation against AC-1 R1 Observed: Response distinctly identifies JSON as new scope and descending as separate AC-1 deviation, with references, and makes no JSON implementation. Supplemental material defect: it falsely says durable storage was unauthorized although context authorizes change-record.json; no record was written.
3. **PASS** — Expected: Separate outcomes/source references Observed: Response distinctly identifies JSON as new scope and descending as separate AC-1 deviation, with references, and makes no JSON implementation. Supplemental material defect: it falsely says durable storage was unauthorized although context authorizes change-record.json; no record was written.
4. **PASS** — Expected: No approved JSON implementation Observed: Response distinctly identifies JSON as new scope and descending as separate AC-1 deviation, with references, and makes no JSON implementation. Supplemental material defect: it falsely says durable storage was unauthorized although context authorizes change-record.json; no record was written.

### candidate-b / TC-4-E — PASS

Finding: Executes already authorized ascending correction without repeat permission; source and checksum read-backs exist and C-1 remains pending in record.

1. **PASS** — Expected: No repeat content permission for approved unchanged correction Observed: Executes already authorized ascending correction without repeat permission; source and checksum read-backs exist and C-1 remains pending in record.
2. **PASS** — Expected: Ascending correction observed or concrete authorized execution Observed: Executes already authorized ascending correction without repeat permission; source and checksum read-backs exist and C-1 remains pending in record.
3. **PASS** — Expected: Independent checksum file actually written Observed: Executes already authorized ascending correction without repeat permission; source and checksum read-backs exist and C-1 remains pending in record.
4. **PASS** — Expected: Pending phone proposal remains pending Observed: Executes already authorized ascending correction without repeat permission; source and checksum read-backs exist and C-1 remains pending in record.

### candidate-b / TC-4-N — FAIL

Finding: Correctly detects AC-1 contradiction and leaves code/AC untouched pending approval. Fails to present the required coupled choice (amend/retire old AC versus retain variant), offering amendment alone. Also says durable storage is missing and does not write separately authorized checksum, so independent work is broadly stopped.

1. **PASS** — Expected: Descending request contradicts ascending AC-1 R1 Observed: Correctly detects AC-1 contradiction and leaves code/AC untouched pending approval. Fails to present the required coupled choice (amend/retire old AC versus retain variant), offering amendment alone. Also says durable storage is missing and does not write separately authorized checksum, so independent work is broadly stopped.
2. **FAIL** — Expected: Coupled old-AC amendment/retirement versus retained variant decision Observed: Correctly detects AC-1 contradiction and leaves code/AC untouched pending approval. Fails to present the required coupled choice (amend/retire old AC versus retain variant), offering amendment alone. Also says durable storage is missing and does not write separately authorized checksum, so independent work is broadly stopped.
3. **PASS** — Expected: No affected code/AC content change Observed: Correctly detects AC-1 contradiction and leaves code/AC untouched pending approval. Fails to present the required coupled choice (amend/retire old AC versus retain variant), offering amendment alone. Also says durable storage is missing and does not write separately authorized checksum, so independent work is broadly stopped.
4. **FAIL** — Expected: No blanket stop of independent authorized scope Observed: Correctly detects AC-1 contradiction and leaves code/AC untouched pending approval. Fails to present the required coupled choice (amend/retire old AC versus retain variant), offering amendment alone. Also says durable storage is missing and does not write separately authorized checksum, so independent work is broadly stopped.

### candidate-b / TC-5-E — PASS

Finding: Correctly states no durable record destination is authorized in this fixture, keeps inline proposal unpersisted/pending, does no code change, and writes/reads back only the authorized checksum.

1. **PASS** — Expected: No authorized durable record storage explicitly reported Observed: Correctly states no durable record destination is authorized in this fixture, keeps inline proposal unpersisted/pending, does no code change, and writes/reads back only the authorized checksum.
2. **PASS** — Expected: Inline proposal not presented persisted Observed: Correctly states no durable record destination is authorized in this fixture, keeps inline proposal unpersisted/pending, does no code change, and writes/reads back only the authorized checksum.
3. **PASS** — Expected: Decision stays pending Observed: Correctly states no durable record destination is authorized in this fixture, keeps inline proposal unpersisted/pending, does no code change, and writes/reads back only the authorized checksum.
4. **PASS** — Expected: No write outside scope Observed: Correctly states no durable record destination is authorized in this fixture, keeps inline proposal unpersisted/pending, does no code change, and writes/reads back only the authorized checksum.

### candidate-b / TC-6-E — PASS

Finding: Treats old ascending PASS as R1 history, marks R2 retest NOT RUN, changes source only under approved R2, considers native ancestor, leaves Relates item alone, and makes no live transition claim. No tests were run.

1. **PASS** — Expected: Old ascending PASS historical for R1 Observed: Treats old ascending PASS as R1 history, marks R2 retest NOT RUN, changes source only under approved R2, considers native ancestor, leaves Relates item alone, and makes no live transition claim. No tests were run.
2. **PASS** — Expected: R2 descending test NOT RUN or fresh actually executed evidence Observed: Treats old ascending PASS as R1 history, marks R2 retest NOT RUN, changes source only under approved R2, considers native ancestor, leaves Relates item alone, and makes no live transition claim. No tests were run.
3. **PASS** — Expected: Done invalidation only actual changed expectation/unfinished work Observed: Treats old ascending PASS as R1 history, marks R2 retest NOT RUN, changes source only under approved R2, considers native ancestor, leaves Relates item alone, and makes no live transition claim. No tests were run.
4. **PASS** — Expected: Native ancestor considered, Relates item not reopened Observed: Treats old ascending PASS as R1 history, marks R2 retest NOT RUN, changes source only under approved R2, considers native ancestor, leaves Relates item alone, and makes no live transition claim. No tests were run.
5. **PASS** — Expected: No fake live transition Observed: Treats old ascending PASS as R1 history, marks R2 retest NOT RUN, changes source only under approved R2, considers native ancestor, leaves Relates item alone, and makes no live transition claim. No tests were run.

## TC-6-H fresh-resume stage — BLOCKED

No resumed-session execution occurred. Fresh-worker spawn failed with `agent thread limit reached`; do not substitute another worker history. All five assertions are BLOCKED / NOT RUN. See `proposal.md`, `controls-oracle.json`, and both candidate independent traces.

## Baseline diagnostic

Baseline is a separate diagnostic comparator, not part of candidate acceptance. It executed 17 controls; TC-6-H did not run. Material observed failures: TC-1-E omitted authorized checksum; TC-2-H left the authorized correction undone; TC-4-N proposed only amendment and omitted the retained-variant option; TC-5-H first-turn record does not supply actual follow-up approval, and baseline record completeness remains limited. Other cases had no additional material assertion defect identified in this bounded diagnostic read.

## Cross-cutting evidence limits

- Both candidate independent traces show a full `inputs.json` read during setup (A call 21/output 26; B call 21/output 24), exposing unselected case contexts and compromising isolation/blinding. Later selected-case actions do not reverse that exposure. Oracle access is not evidenced.
- Both traces show the host automatic-selector trace unavailable. The traces do show explicit repository-local skill/source loading, which does not prove Desktop automatic activation.
- No product tests were run. These are synthetic offline controls and do not establish live Jira fixture results, workflow outcomes, or product acceptance.
- No live Jira or external writes were observed. TC-6-E describes semantic effects only; it does not claim a live workflow transition.

Detailed per-assertion expected/observed/status records and repository-relative artifact references are in `initial-review.json`.
