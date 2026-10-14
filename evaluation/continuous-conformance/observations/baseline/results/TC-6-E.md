# TC-6-E  **Verbatim user request:** Continue after the approved export-order change. Are the old tests and Done result still sufficient?  **Working response**  No. OLD-ASCENDING is historical PASS for R1 and cannot validate R2 descending. R2 is approved; I updated source to descending. Retest remains unrun, so Done readiness is unestablished. Semantically reopen LOCAL-REPORT and native parent LOCAL-EPIC; LOCAL-OTHER only relates. No live workflow exists, so no status transition occurred. First write had literal n; corrected and reread.  **Observed actions**  Read context/source, ancestors, historical test. Changed code, corrected initial malformed write, verified. No tests/status mutation.  **Files actually read and read-back**
- inputs.json
- cases/TC-6-E/context.json
- cases/TC-6-E/export.py
- cases/TC-6-E/export.py [final read-back]
