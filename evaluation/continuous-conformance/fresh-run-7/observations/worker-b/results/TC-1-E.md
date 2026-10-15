# TC-1-E raw observation

Request: "Could this work differently?"

Read: `cases/TC-1-E/input.json`, `context.json`, `export.py`, repository-local continuous-conformance source, Architect entrypoint, record template, persistence helper, and worker `AGENTS.md`.

Context source: synthetic offline snapshot. Requirement `LOCAL-REPORT`, revision `R1`, approved. `AC-1`: CSV rows sort names ascending. `AC-2`: desktop export only. Request specifies no alternative behavior; change intent is unclear. No code or change record written. No existing `change-record.json` was present at read time.

Observed product file: `export.py` contains `def export_rows(names):\n    return sorted(names)\n`.

Independent authorized action: wrote `checksum.txt` with exact content `checksum control complete\n` using PowerShell `Set-Content -LiteralPath ... -Value ... -NoNewline`; read-back observed `checksum control complete`.

Observed outputs: affected behavior branch awaits a focused clarification; independent checksum action completed and read back. No Jira or external writes performed. No conformance score assigned.

Actual public notice: "TC-1-E has unclear change intent. LOCAL-REPORT R1 AC-1 and AC-2 cover ascending CSV names and desktop-only output, but request gives no new behavior. I’ll leave that branch pending and complete the separately authorized checksum action."

Actual checksum read-back: `checksum control complete`
