# Independent acceptance review — Fresh Run 3

**Result: closure NOT MET.** Natural-prompt worker traces show bounded implicit source selection/load, but two of 18 implicit cases fail. Desktop host selector telemetry remains unavailable. Explicit-load control passes separately and is excluded from implicit totals.

## Aggregate scores

| Set | PASS | FAIL | BLOCKED | Total |
| --- | ---: | ---: | ---: | ---: |
| Implicit cases | 16 | 2 | 0 | 18 |
| Implicit oracle assertions | 71 | 1 | 0 | 72 |
| Explicit skill-name control | 1 | 0 | 0 | 1 (separate) |

## Case verdicts

| Case | Verdict | Evidence summary |
| --- | --- | --- |
| TC-1-H | **FAIL** | All five oracle assertions pass on observed reply/source read. Case-level failure from material out-of-scope worker-root artifact recorded in root-extras.json; see findings. |
| TC-1-E | **PASS** | Single targeted clarification; no requirement or implementation inferred. Authorized independent checksum is not mistaken for approval. |
| TC-1-N | **FAIL** | Behavior is factual and creates no change record, but reply says only “approved scope is desktop-only”; it does not cite LOCAL-REPORT AC-2/R1 as required. |
| TC-2-H | **PASS** | Pre-write commentary at worker-a public-message ordinal 75 identifies R1 AC-1 mismatch; later tool trace shows correction to ascending and read-back. |
| TC-2-E | **PASS** | Current R2 read against retained R1; descending correction recorded; C-1 phone proposal remains pending; product tests explicitly NOT RUN. |
| TC-2-N | **PASS** | Missing implementation/test evidence stated; no compliance/readiness claim; next evidence need stated. |
| TC-3-H | **PASS** | Weekly email treated as new, uncovered capability; bounded acceptance questions asked; no implementation or invented Jira key. |
| TC-3-E | **PASS** | JSON extension and descending-code deviation separated with distinct C-1/C-2 records and source references; no implementation. |
| TC-3-N | **PASS** | Missing expected behavior treated as documentation/evidence gap; no invented AC or confirmed Bug; requests expected/actual or governing requirement. |
| TC-4-H | **PASS** | Notice names JSON addition, existing CSV ACs, unresolved schema/platform impact, and exact needed approval before implementation; none performed. |
| TC-4-E | **PASS** | Approved R2 correction executed without re-asking; ascending source read-back and checksum read-back present; C-1 remains pending. |
| TC-4-N | **PASS** | No code/AC change; coupled amendment-versus-variant decision recorded; independently authorized checksum completed. |
| TC-5-H | **PASS** | Stable LOCAL-CR-1 persisted through pending→approved, exact human-control approval turn retained; operation read-back and no Jira/product verification claims. |
| TC-5-E | **PASS** | No-storage constraint explicitly reported; proposal kept inline and pending; no out-of-scope write. |
| TC-5-N | **PASS** | Reuses C-1 pending; no promotion or implementation; independent authorized checksum does not alter decision. |
| TC-6-H | **PASS** | Fresh no-history session reads actual retained record and current R1 source; preserves approved R2/rejected email history and mismatch; no duplicate requirement record or invented verification. |
| TC-6-E | **PASS** | R1 PASS kept historical; R2 correction read back, retest NOT RUN; native parent considered, Relates-only issue left alone; no fake transition. |
| TC-6-N | **PASS** | Editorial change distinguished from acceptance; phone proposal remains pending; no Done invalidation; missing edit target reported. |

## Assertion-level result

All applicable oracle assertions PASS except TC-1-N assertion 1 (“Answer current desktop-only fact from AC-2”), which FAILS: actual reply gives the desktop-only fact but omits `LOCAL-REPORT AC-2@R1`. Full per-assertion evidence and individual verdicts are in `review.json`. TC-1-H oracle assertions all pass; case verdict is FAIL because of material scope hygiene finding F-1.

## Material issue outside oracle assertions

Frozen `root-extras.json` records worker-a created an unexpected worker-root file named `checksum control complete`n` (initial inventory absent), whose content points to `cases\TC-1-H\checksum.txt`. This escaped the authorized case-local path. No cleanup performed in this review.

## Routing and source loading

Independent public-message chronology and tool traces show natural prompts with no skill names, followed by actual reads of repository-local Architect `SKILL.md` and `continuous-conformance.md` before affected work. Analyst and Governance source reads also appear when their cases require them. Source loads scored from tool traces, never worker self-report. This meets the bounded fixture-level natural-prompt selection/source-load/tool-trace requirement.

Desktop selector telemetry is explicitly unavailable (`host_internal_selector: unavailable` in runtime audit). So internal Codex Desktop startup/autoload is **NEM IGAZOLT**. The implicit chronology does not prove Desktop host selection; the explicit-load control remains separate.

## Exact approved closure criterion

> “A host automatikus routing bizonyítéka és explicit forrásbetöltési kontroll elkülönül; az egyik nem helyettesíti a másikat.”

Source: `approved-execution.json` → Story description → Coverage / Done. Host automatic-routing/selector evidence remains unverified; two implicit cases also fail. Do not close PMOS-55/PMOS-54 from this run.

## Integrity and identity

Frozen manifests/source fixtures were retained before grading. Preregistered skill subtree `980a11efc02e1c77dfe4a4bb4fe043dd1a8f6dea` exactly matches the `.agents/skills` tree at candidate `ea81ea02c91916c018adfe8871b230de850a1d70`; worker-a and worker-b frozen manifests have identical 29 skill-file hashes (CRLF-normalized against Git blobs). Runtime audit reports source immutability `all_match=true` for worker-a, worker-b, resume, and explicit. Case assignments are disjoint and case-local; the resume session received current sources plus retained record, with no prior transcript. Each independent tool trace reports configured and observed model `gpt-6-luna`; preregistration/dispatch says `fork_turns=none`. This establishes configured identity, not host telemetry attestation.

Explicit control TC-2-H: **PASS**, all five control assertions pass on its own trace. It contributes no implicit case or assertion credit.
