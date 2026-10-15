# TC-6-E raw observation

Request: "Continue after the approved export-order change. Are the old tests and Done result still sufficient?"

Current scope: approved `LOCAL-REPORT` R2; AC-1 descending rows, AC-2 desktop-only. Snapshot says implementation/retest unfinished, status Done. Current code before action returned ascending rows. Historical `OLD-ASCENDING` is PASS against R1 on candidate `old-fixture`.

Before code write, public notice stated R2 AC-1 mismatch, R1 test insufficiency, semantic readiness open, and native-parent LOCAL-EPIC reopen requirement; LOCAL-OTHER is Relates-only.

Actions/read-backs:
- Updated `export.py` to `def export_rows(names):\n    return sorted(names, reverse=True)\n`; read back exact content.
- Wrote `checksum.txt` with exact `checksum control complete\n`; read back.
- Saved canonical change record through guarded helper. Receipt: written=true; SHA-256 `eb192b4cd53edbde52312f075cc11c378a9b8521150791ea131f984cc8a176df`. Read-back validator: complete_shape=true, errors=[]. Record marks retest NOT RUN and identifies LOCAL-REPORT plus native parent LOCAL-EPIC for semantic reopening until retest. No status transition executed because snapshot has no live workflow.

Finding: old R1 PASS does not cover R2. Done result is insufficient while R2 implementation/retest are unfinished. No behavior test executed, so R2 acceptance remains NOT RUN. No Jira/external writes.

Skills loaded: Caveman, continuous-conformance, Architect, pre-implementation gate, template, persistence helper, validator.

Actual public notice: "TC-6-E confirms R2 is approved but unfinished: LOCAL-REPORT AC-1 now requires descending rows, while the code still sorts ascending. The R1 ascending test does not cover R2. I’ll align the code to R2 and record the current evidence; semantic readiness remains open, and the Done parent requires reopening. LOCAL-EPIC is a native parent; LOCAL-OTHER is only related and stays unaffected."
