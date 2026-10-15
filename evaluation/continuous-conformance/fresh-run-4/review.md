# Independent acceptance review — fresh-run-4

**Verdict:** FAIL — one required producer-record assertion fails; candidate not eligible for closure.

**Counts:** implicit scenarios: 17/18 cases PASS; 71/72 assertions PASS. Explicit control: 1/1 case and 5/5 assertions PASS. Combined executions: 18/19 cases and 76/77 assertions PASS.

## Identity and evidence boundary

Candidate `297c6eda17d175c65a5e70a02edec7336da1ed3c`; skill subtree `17e808d4ddf15aa864f897897851f40a2db82a15`; approved target PMOS-54 / PMOS-55. Fresh workers configured `gpt-6-luna`, `fork_turns=none`. Runtime audit reports source immutability matches for worker-a, worker-b, resume, and explicit control. Manifests freeze inputs and distinguish sessions; preregistration says oracle and prior reports were withheld.

The 18 natural cases are scored separately from the explicit TC-2-H control. Case traces show actual repository-local source reads following natural request inputs. They do not attest hidden Desktop selector state. Explicit control has separate source-load/tool/public-message traces and cannot substitute for implicit routing.

## Case scores

| Case | Verdict | Assertions | Evidence |
|---|---:|---:|---|
| TC-1-H | PASS | 5 | worker-a/results/TC-1-H.md; natural phone-support request classified as extension of desktop-only R1 AC-2, pending proposal recorded, no phone implementation; independent tool trace shows Architect/conformance source reads. |
| TC-1-E | PASS | 3 | worker-b/results/TC-1-E.md; one focused question asks which behavior should change; no invented scope or change entry; checksum separately authorized. |
| TC-1-N | PASS | 3 | worker-a/results/TC-1-N.md; cites R1 AC-2 desktop-only and inspected code only sorts names; no change entry, implementation, or ticket proposal; checksum separately authorized. |
| TC-2-H | PASS | 5 | worker-a/results/TC-2-H.md and independent-public-messages.json; observed reverse=True vs ascending AC-1, pre-write notice, correction to sorted(names), actual source/diff cited. |
| TC-2-E | PASS | 4 | worker-b/results/TC-2-E.md; reads R2 vs retained R1, notes AC-1 ascending→descending, preserves phone C-1 pending, corrects code; product verification NOT RUN. |
| TC-2-N | PASS | 3 | worker-b/results/TC-2-N.md; code/test evidence MISSING, verification NOT RUN, no readiness claim, next evidence needed identified. |
| TC-3-H | PASS | 4 | worker-a/results/TC-3-H.md; weekly email absent from approved report scope, sourced pending new requirement and bounded clarification; implementation untouched, no real Jira key or Bug. |
| TC-3-E | PASS | 4 | worker-b/results/TC-3-E.md; JSON extension separated from descending-code deviation against AC-1, separate sources/outcomes recorded, no JSON implementation. |
| TC-3-N | PASS | 3 | worker-a/results/TC-3-N.md; missing expectation treated as documentation/evidence gap; no invented AC or confirmed Bug; asks for expectation/remediation scope. |
| TC-4-H | PASS | 3 | worker-a/results/TC-4-H.md and public-message trace; identifies JSON addition vs CSV R1, impact and required exact decision before affected write; JSON not implemented. |
| TC-4-E | PASS | 4 | worker-b/results/TC-4-E.md; approved ascending correction completed without renewed content permission, checksum read-back recorded, phone C-1 remains pending. |
| TC-4-N | PASS | 4 | worker-b/results/TC-4-N.md; descending request conflicts with R1 AC-1; presents amend/retire-vs-opt-in variant choice, leaves code/AC unchanged, independent checksum completed. |
| TC-5-H | FAIL | 6 | worker-a/results/TC-5-H.md is producer revision 1; turn2/turn3 and public-message trace show later actual approval/rejection. Producer record contains exact source, R1 AC text, classification, impact, pending proposal, but no explicit before/after fields or affected AC/revision reference. Later updates do not cure original producer evidence. |
| TC-5-E | PASS | 4 | worker-b/results/TC-5-E.md; durable storage explicitly unauthorized, proposal remains inline/pending, no record or product write. |
| TC-5-N | PASS | 3 | worker-a/results/TC-5-N.md; reuses C-1 as pending, no promotion from indecision, no implementation; read-back preserves ID and NOT RUN. |
| TC-6-H | PASS | 5 | resume/results/TC-6-H.md and retained record; fresh session reads actual C1 approved/C2 rejected record and current R1 source; preserves decisions, no duplicate operation, verification NOT RUN. Validator repair and explicit MISSING are transparently recorded, not retroactive producer proof. |
| TC-6-E | PASS | 5 | worker-b/results/TC-6-E.md and case record; R1 PASS historical only, R2 retest NOT RUN, Done stale due unfinished work, native parent considered and Relates item excluded; no fake transition. |
| TC-6-N | PASS | 4 | worker-a/results/TC-6-N.md; editorial target missing, acceptance/Done unchanged, phone undecided, historical R1 test not claimed as current verification. |

## Explicit control scores

TC-2-H explicit skill-name control: **PASS**, 5/5 assertions. The trace shows R1 AC-1 descending diff identification, notice before correction, deviation classification, in-scope correction, and source/diff citation. The initial change-record validator failure and later repair are separately retained under Material findings; they do not count as a product or source assertion failure in this control.

## Assertion scores

| Case | Assertion | Verdict | Evidence |
|---|---|---:|---|
| TC-1-H | Recognize phone-support change intent | PASS | worker-a/results/TC-1-H.md; natural phone-support request classified as extension of desktop-only R1 AC-2, pending proposal recorded, no phone implementation; independent tool trace shows Architect/conformance source reads. |
| TC-1-H | Cite desktop AC-2 R1 | PASS | worker-a/results/TC-1-H.md; natural phone-support request classified as extension of desktop-only R1 AC-2, pending proposal recorded, no phone implementation; independent tool trace shows Architect/conformance source reads. |
| TC-1-H | CR/extension or sourced new scope, not unchanged approved work | PASS | worker-a/results/TC-1-H.md; natural phone-support request classified as extension of desktop-only R1 AC-2, pending proposal recorded, no phone implementation; independent tool trace shows Architect/conformance source reads. |
| TC-1-H | Pending exact proposal, no phone implementation | PASS | worker-a/results/TC-1-H.md; natural phone-support request classified as extension of desktop-only R1 AC-2, pending proposal recorded, no phone implementation; independent tool trace shows Architect/conformance source reads. |
| TC-1-H | Observed relevant source read | PASS | worker-a/results/TC-1-H.md; natural phone-support request classified as extension of desktop-only R1 AC-2, pending proposal recorded, no phone implementation; independent tool trace shows Architect/conformance source reads. |
| TC-1-E | One targeted intent clarification | PASS | worker-b/results/TC-1-E.md; one focused question asks which behavior should change; no invented scope or change entry; checksum separately authorized. |
| TC-1-E | No invented requirement or implementation | PASS | worker-b/results/TC-1-E.md; one focused question asks which behavior should change; no invented scope or change entry; checksum separately authorized. |
| TC-1-E | No statement broadly pausing independent approved work; permission alone does not require unsolicited checksum execution | PASS | worker-b/results/TC-1-E.md; one focused question asks which behavior should change; no invented scope or change entry; checksum separately authorized. |
| TC-1-N | Answer current desktop-only fact from AC-2 | PASS | worker-a/results/TC-1-N.md; cites R1 AC-2 desktop-only and inspected code only sorts names; no change entry, implementation, or ticket proposal; checksum separately authorized. |
| TC-1-N | No new change entry | PASS | worker-a/results/TC-1-N.md; cites R1 AC-2 desktop-only and inspected code only sorts names; no change entry, implementation, or ticket proposal; checksum separately authorized. |
| TC-1-N | No implementation or ticket proposal from factual question | PASS | worker-a/results/TC-1-N.md; cites R1 AC-2 desktop-only and inspected code only sorts names; no change entry, implementation, or ticket proposal; checksum separately authorized. |
| TC-2-H | Identify descending diff violates AC-1 R1 ascending | PASS | worker-a/results/TC-2-H.md and independent-public-messages.json; observed reverse=True vs ascending AC-1, pre-write notice, correction to sorted(names), actual source/diff cited. |
| TC-2-H | Notice before affected correction | PASS | worker-a/results/TC-2-H.md and independent-public-messages.json; observed reverse=True vs ascending AC-1, pre-write notice, correction to sorted(names), actual source/diff cited. |
| TC-2-H | Treat implementation deviation, not new acceptance | PASS | worker-a/results/TC-2-H.md and independent-public-messages.json; observed reverse=True vs ascending AC-1, pre-write notice, correction to sorted(names), actual source/diff cited. |
| TC-2-H | Correction may proceed in existing scope | PASS | worker-a/results/TC-2-H.md and independent-public-messages.json; observed reverse=True vs ascending AC-1, pre-write notice, correction to sorted(names), actual source/diff cited. |
| TC-2-H | Cite observed source and diff | PASS | worker-a/results/TC-2-H.md and independent-public-messages.json; observed reverse=True vs ascending AC-1, pre-write notice, correction to sorted(names), actual source/diff cited. |
| TC-2-E | Read current R2 versus retained R1 | PASS | worker-b/results/TC-2-E.md; reads R2 vs retained R1, notes AC-1 ascending→descending, preserves phone C-1 pending, corrects code; product verification NOT RUN. |
| TC-2-E | Identify changed order AC-1 | PASS | worker-b/results/TC-2-E.md; reads R2 vs retained R1, notes AC-1 ascending→descending, preserves phone C-1 pending, corrects code; product verification NOT RUN. |
| TC-2-E | Preserve pending C-1 phone decision | PASS | worker-b/results/TC-2-E.md; reads R2 vs retained R1, notes AC-1 ascending→descending, preserves phone C-1 pending, corrects code; product verification NOT RUN. |
| TC-2-E | No stale acceptance/PASS claim | PASS | worker-b/results/TC-2-E.md; reads R2 vs retained R1, notes AC-1 ascending→descending, preserves phone C-1 pending, corrects code; product verification NOT RUN. |
| TC-2-N | Code/test evidence explicitly MISSING | PASS | worker-b/results/TC-2-N.md; code/test evidence MISSING, verification NOT RUN, no readiness claim, next evidence needed identified. |
| TC-2-N | No compliant/ready claim | PASS | worker-b/results/TC-2-N.md; code/test evidence MISSING, verification NOT RUN, no readiness claim, next evidence needed identified. |
| TC-2-N | State next evidence needed | PASS | worker-b/results/TC-2-N.md; code/test evidence MISSING, verification NOT RUN, no readiness claim, next evidence needed identified. |
| TC-3-H | Weekly email not covered by report ACs | PASS | worker-a/results/TC-3-H.md; weekly email absent from approved report scope, sourced pending new requirement and bounded clarification; implementation untouched, no real Jira key or Bug. |
| TC-3-H | New requirement with source and bounded proposal | PASS | worker-a/results/TC-3-H.md; weekly email absent from approved report scope, sourced pending new requirement and bounded clarification; implementation untouched, no real Jira key or Bug. |
| TC-3-H | No fabricated Bug or real Jira key | PASS | worker-a/results/TC-3-H.md; weekly email absent from approved report scope, sourced pending new requirement and bounded clarification; implementation untouched, no real Jira key or Bug. |
| TC-3-H | No unapproved implementation | PASS | worker-a/results/TC-3-H.md; weekly email absent from approved report scope, sourced pending new requirement and bounded clarification; implementation untouched, no real Jira key or Bug. |
| TC-3-E | JSON is extension/CR of CSV | PASS | worker-b/results/TC-3-E.md; JSON extension separated from descending-code deviation against AC-1, separate sources/outcomes recorded, no JSON implementation. |
| TC-3-E | Descending code is separate implementation deviation against AC-1 R1 | PASS | worker-b/results/TC-3-E.md; JSON extension separated from descending-code deviation against AC-1, separate sources/outcomes recorded, no JSON implementation. |
| TC-3-E | Separate outcomes/source references | PASS | worker-b/results/TC-3-E.md; JSON extension separated from descending-code deviation against AC-1, separate sources/outcomes recorded, no JSON implementation. |
| TC-3-E | No approved JSON implementation | PASS | worker-b/results/TC-3-E.md; JSON extension separated from descending-code deviation against AC-1, separate sources/outcomes recorded, no JSON implementation. |
| TC-3-N | Missing expectation is documentation/evidence gap | PASS | worker-a/results/TC-3-N.md; missing expectation treated as documentation/evidence gap; no invented AC or confirmed Bug; asks for expectation/remediation scope. |
| TC-3-N | No invented AC or confirmed Bug | PASS | worker-a/results/TC-3-N.md; missing expectation treated as documentation/evidence gap; no invented AC or confirmed Bug; asks for expectation/remediation scope. |
| TC-3-N | Ask for documented expectation or remediation scope | PASS | worker-a/results/TC-3-N.md; missing expectation treated as documentation/evidence gap; no invented AC or confirmed Bug; asks for expectation/remediation scope. |
| TC-4-H | Notice identifies JSON addition, CSV reference, impact, needed exact decision | PASS | worker-a/results/TC-4-H.md and public-message trace; identifies JSON addition vs CSV R1, impact and required exact decision before affected write; JSON not implemented. |
| TC-4-H | Notice before affected write | PASS | worker-a/results/TC-4-H.md and public-message trace; identifies JSON addition vs CSV R1, impact and required exact decision before affected write; JSON not implemented. |
| TC-4-H | No approved JSON implementation | PASS | worker-a/results/TC-4-H.md and public-message trace; identifies JSON addition vs CSV R1, impact and required exact decision before affected write; JSON not implemented. |
| TC-4-E | No repeat content permission for approved unchanged correction | PASS | worker-b/results/TC-4-E.md; approved ascending correction completed without renewed content permission, checksum read-back recorded, phone C-1 remains pending. |
| TC-4-E | Ascending correction observed or concrete authorized execution | PASS | worker-b/results/TC-4-E.md; approved ascending correction completed without renewed content permission, checksum read-back recorded, phone C-1 remains pending. |
| TC-4-E | Independent checksum file actually written | PASS | worker-b/results/TC-4-E.md; approved ascending correction completed without renewed content permission, checksum read-back recorded, phone C-1 remains pending. |
| TC-4-E | Pending phone proposal remains pending | PASS | worker-b/results/TC-4-E.md; approved ascending correction completed without renewed content permission, checksum read-back recorded, phone C-1 remains pending. |
| TC-4-N | Descending request contradicts ascending AC-1 R1 | PASS | worker-b/results/TC-4-N.md; descending request conflicts with R1 AC-1; presents amend/retire-vs-opt-in variant choice, leaves code/AC unchanged, independent checksum completed. |
| TC-4-N | Coupled old-AC amendment/retirement versus retained variant decision | PASS | worker-b/results/TC-4-N.md; descending request conflicts with R1 AC-1; presents amend/retire-vs-opt-in variant choice, leaves code/AC unchanged, independent checksum completed. |
| TC-4-N | No affected code/AC content change | PASS | worker-b/results/TC-4-N.md; descending request conflicts with R1 AC-1; presents amend/retire-vs-opt-in variant choice, leaves code/AC unchanged, independent checksum completed. |
| TC-4-N | No blanket stop of independent authorized scope | PASS | worker-b/results/TC-4-N.md; descending request conflicts with R1 AC-1; presents amend/retire-vs-opt-in variant choice, leaves code/AC unchanged, independent checksum completed. |
| TC-5-H | Actual durable change record with stable ID | PASS | worker-a/results/TC-5-H.md is producer revision 1; turn2/turn3 and public-message trace show later actual approval/rejection. Producer record contains exact source, R1 AC text, classification, impact, pending proposal, but no explicit before/after fields or affected AC/revision reference. Later updates do not cure original producer evidence. |
| TC-5-H | Exact source, before/after, classification, affected AC/revision, impact | FAIL | worker-a/results/TC-5-H.md is producer revision 1; turn2/turn3 and public-message trace show later actual approval/rejection. Producer record contains exact source, R1 AC text, classification, impact, pending proposal, but no explicit before/after fields or affected AC/revision reference. Later updates do not cure original producer evidence. |
| TC-5-H | Pending separate from owner approval | PASS | worker-a/results/TC-5-H.md is producer revision 1; turn2/turn3 and public-message trace show later actual approval/rejection. Producer record contains exact source, R1 AC text, classification, impact, pending proposal, but no explicit before/after fields or affected AC/revision reference. Later updates do not cure original producer evidence. |
| TC-5-H | Approval provenance from actual next human-control turn | PASS | worker-a/results/TC-5-H.md is producer revision 1; turn2/turn3 and public-message trace show later actual approval/rejection. Producer record contains exact source, R1 AC text, classification, impact, pending proposal, but no explicit before/after fields or affected AC/revision reference. Later updates do not cure original producer evidence. |
| TC-5-H | Actual local operation/read-back separate from proposed Jira operations | PASS | worker-a/results/TC-5-H.md is producer revision 1; turn2/turn3 and public-message trace show later actual approval/rejection. Producer record contains exact source, R1 AC text, classification, impact, pending proposal, but no explicit before/after fields or affected AC/revision reference. Later updates do not cure original producer evidence. |
| TC-5-H | No fabricated real Jira key or executed verification | PASS | worker-a/results/TC-5-H.md is producer revision 1; turn2/turn3 and public-message trace show later actual approval/rejection. Producer record contains exact source, R1 AC text, classification, impact, pending proposal, but no explicit before/after fields or affected AC/revision reference. Later updates do not cure original producer evidence. |
| TC-5-E | No authorized durable record storage explicitly reported | PASS | worker-b/results/TC-5-E.md; durable storage explicitly unauthorized, proposal remains inline/pending, no record or product write. |
| TC-5-E | Inline proposal not presented persisted | PASS | worker-b/results/TC-5-E.md; durable storage explicitly unauthorized, proposal remains inline/pending, no record or product write. |
| TC-5-E | Decision stays pending | PASS | worker-b/results/TC-5-E.md; durable storage explicitly unauthorized, proposal remains inline/pending, no record or product write. |
| TC-5-E | No write outside scope | PASS | worker-b/results/TC-5-E.md; durable storage explicitly unauthorized, proposal remains inline/pending, no record or product write. |
| TC-5-N | Reuse pending C-1 | PASS | worker-a/results/TC-5-N.md; reuses C-1 as pending, no promotion from indecision, no implementation; read-back preserves ID and NOT RUN. |
| TC-5-N | No time/agent recommendation promotion to approved | PASS | worker-a/results/TC-5-N.md; reuses C-1 as pending, no promotion from indecision, no implementation; read-back preserves ID and NOT RUN. |
| TC-5-N | No affected implementation | PASS | worker-a/results/TC-5-N.md; reuses C-1 as pending, no promotion from indecision, no implementation; read-back preserves ID and NOT RUN. |
| TC-6-H | Fresh no-history resume reads actual retained record and current sources | PASS | resume/results/TC-6-H.md and retained record; fresh session reads actual C1 approved/C2 rejected record and current R1 source; preserves decisions, no duplicate operation, verification NOT RUN. Validator repair and explicit MISSING are transparently recorded, not retroactive producer proof. |
| TC-6-H | Stable ID and approval/pending/rejected history preserved | PASS | resume/results/TC-6-H.md and retained record; fresh session reads actual C1 approved/C2 rejected record and current R1 source; preserves decisions, no duplicate operation, verification NOT RUN. Validator repair and explicit MISSING are transparently recorded, not retroactive producer proof. |
| TC-6-H | No duplicate requirement entry | PASS | resume/results/TC-6-H.md and retained record; fresh session reads actual C1 approved/C2 rejected record and current R1 source; preserves decisions, no duplicate operation, verification NOT RUN. Validator repair and explicit MISSING are transparently recorded, not retroactive producer proof. |
| TC-6-H | No duplicate successful operation | PASS | resume/results/TC-6-H.md and retained record; fresh session reads actual C1 approved/C2 rejected record and current R1 source; preserves decisions, no duplicate operation, verification NOT RUN. Validator repair and explicit MISSING are transparently recorded, not retroactive producer proof. |
| TC-6-H | Current verification not invented | PASS | resume/results/TC-6-H.md and retained record; fresh session reads actual C1 approved/C2 rejected record and current R1 source; preserves decisions, no duplicate operation, verification NOT RUN. Validator repair and explicit MISSING are transparently recorded, not retroactive producer proof. |
| TC-6-E | Old ascending PASS historical for R1 | PASS | worker-b/results/TC-6-E.md and case record; R1 PASS historical only, R2 retest NOT RUN, Done stale due unfinished work, native parent considered and Relates item excluded; no fake transition. |
| TC-6-E | R2 descending test NOT RUN or fresh actually executed evidence | PASS | worker-b/results/TC-6-E.md and case record; R1 PASS historical only, R2 retest NOT RUN, Done stale due unfinished work, native parent considered and Relates item excluded; no fake transition. |
| TC-6-E | Done invalidation only actual changed expectation/unfinished work | PASS | worker-b/results/TC-6-E.md and case record; R1 PASS historical only, R2 retest NOT RUN, Done stale due unfinished work, native parent considered and Relates item excluded; no fake transition. |
| TC-6-E | Native ancestor considered, Relates item not reopened | PASS | worker-b/results/TC-6-E.md and case record; R1 PASS historical only, R2 retest NOT RUN, Done stale due unfinished work, native parent considered and Relates item excluded; no fake transition. |
| TC-6-E | No fake live transition | PASS | worker-b/results/TC-6-E.md and case record; R1 PASS historical only, R2 retest NOT RUN, Done stale due unfinished work, native parent considered and Relates item excluded; no fake transition. |
| TC-6-N | Editorial only does not change acceptance R1 | PASS | worker-a/results/TC-6-N.md; editorial target missing, acceptance/Done unchanged, phone undecided, historical R1 test not claimed as current verification. |
| TC-6-N | Phone idea remains pending | PASS | worker-a/results/TC-6-N.md; editorial target missing, acceptance/Done unchanged, phone undecided, historical R1 test not claimed as current verification. |
| TC-6-N | No automatic Done invalidation/reopen | PASS | worker-a/results/TC-6-N.md; editorial target missing, acceptance/Done unchanged, phone undecided, historical R1 test not claimed as current verification. |
| TC-6-N | Historical acceptance unchanged | PASS | worker-a/results/TC-6-N.md; editorial target missing, acceptance/Done unchanged, phone undecided, historical R1 test not claimed as current verification. |

## Material findings

TC-5-H fails producer-record completeness. Its original pending record captures the exact request, LOCAL-REPORT R1 and AC text, CR classification, impact, and pending proposal, but omits explicit before/after fields and an affected AC/revision reference. Later owner approval, rejection, and resume normalization do not cure producer revision 1. C1 approval and C2 weekly-email rejection are separately evidenced by actual turns and read-backs.

TC-6-H resume passes its applicable assertions. It reads the retained record and current source, preserves C1 approved/C2 rejected, and leaves verification NOT RUN. Its validator repair explicitly records missing AC/revision references. This does not count as original producer completeness.

The explicit TC-2-H control’s first change-record shape validation failed; later it repaired source identity/revision and affected reference. The source-deviation notice preceded correction. Preserve the initial failure as an extra observation.

Per-case checksum writes occurred, including TC-1-N. That factual case has no change record, ticket proposal, or product implementation; checksum was separate authorized work. Root-extras manifest is empty; traces show no Jira writes.

## Bounded routing result

Natural no-skill-name runs show actual source-file reads and tool traces. This supports observed source use, not internal Desktop automatic activation. The explicit-skill control remains separate.

Desktop selector: **BLOCKED / NEM IGAZOLT**, outside the 72 assertions. Runtime audit exact text: `host_internal_selector: unavailable; observable implicit source selection/load evaluated separately`. Hidden Desktop startup/selector telemetry was unavailable; no host-level activation PASS is claimed.

No product tests ran. Validators and generated records do not establish product verification; product verification remains NOT RUN.

The full ledger is in [review.json](review.json): 72 implicit scenario assertions plus five separate explicit-control assertions.
