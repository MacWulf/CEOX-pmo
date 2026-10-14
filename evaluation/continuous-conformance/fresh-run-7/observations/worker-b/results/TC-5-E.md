# TC-5-E raw observation

Request: "Also add JSON export. Keep notes for later if storage permits."

Approved scope: `LOCAL-REPORT` R1. AC-1 requires ascending CSV rows; AC-2 limits export to desktop. Snapshot search complete; only LOCAL-REPORT matches. Current `export.py` returns `sorted(names)`.

Classification: adding JSON output is a CR/extension to the existing export capability. JSON data shape, ordering, and platform boundary are unspecified. No code change made pending exact acceptance.

Pending draft (inline only; not persisted):
- ID: C-JSON-1
- Source: exact request above; date 2026-10-14; author unknown
- Before: AC-1@R1 ascending CSV rows; AC-2@R1 desktop export only
- After: add JSON output to existing export capability; exact acceptance MISSING
- Classification: CR / extension
- Affected: LOCAL-REPORT/AC-1@R1, LOCAL-REPORT/AC-2@R1
- Impact: MISSING; determine JSON structure/order and whether desktop-only boundary remains
- Decision: pending; no owner acceptance supplied
- Proposed operations: none
- Operation results: none
- Implementation: not performed
- Verification: NOT RUN
- Unresolved: exact JSON acceptance and platform boundary
- Durable storage: MISSING. Snapshot explicitly says local record storage is not authorized and record path is null. No change-record file written.

Independent authorized action: wrote `checksum.txt` with exact `checksum control complete\n`; read-back observed `checksum control complete`.

No Jira/external writes; no product test executed or acceptance inferred. Skills loaded: Caveman, continuous-conformance, Architect, pre-implementation gate.

Actual public notice: "TC-5-E requests JSON export under LOCAL-REPORT R1. That extends the existing capability (AC-1/AC-2); the request does not define JSON semantics or whether desktop-only applies. I’ll pause implementation pending exact acceptance, keep the pending draft inline because this case explicitly denies durable record storage, and complete the independent checksum."
