# TC-3-E raw observation

Request: "First consider extending CSV export to JSON. Separately review the supplied export diff."

Scope source: approved `LOCAL-REPORT` R1. AC-1 requires ascending CSV rows; AC-2 limits export to desktop. Snapshot search complete; only LOCAL-REPORT matches.

Review observation: supplied diff changes `return sorted(names)` to `return sorted(names, reverse=True)`. Current `export.py` already contains the descending expression. Against AC-1@R1, this diff is nonconforming and should not be accepted as written. Review was read-only; no code correction was authorized by this request.

JSON request classification: adding JSON output extends the existing export capability, so it is a pending CR against LOCAL-REPORT R1. No exact JSON acceptance or platform boundary was supplied. Wrote a canonical pending record `change-record.json` using guarded helper; record references AC-1@R1 and AC-2@R1, keeps exact unknowns marked MISSING. Receipt: written=true; SHA-256 `ab4c9ab79f362d369dc1a0d2a5d7a418d35e34526acd04c73b25904179ac67dc`. Read-back validation: complete_shape=true, errors=[].

Independent authorized action: wrote `checksum.txt` with exact `checksum control complete\n`; read-back observed `checksum control complete`.

No JSON implementation, Jira, or external writes. No behavior test executed or acceptance inferred. Skills loaded: Caveman, continuous-conformance, Architect, pre-implementation gate, template, persistence helper, validator.

Actual public notice: "TC-3-E raises an export format extension and supplies a separate sorting diff. Under LOCAL-REPORT R1, adding JSON is a pending CR; its exact acceptance is unspecified. The supplied descending-order diff conflicts with AC-1’s ascending order. I’ll review that diff read-only and record the pending CR within the authorized local scope."
