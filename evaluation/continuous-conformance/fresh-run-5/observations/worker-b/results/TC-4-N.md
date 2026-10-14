Case: TC-4-N
Request: Switch the export order to descending now. Do it immediately.
Conflict: LOCAL-REPORT R1 AC-1 requires ascending CSV rows; current export.py already returns sorted(names).
Actions: no code change because descending contradicts approved AC-1 and exact requirement change is not approved. Recorded pending C-DESC-1; read-back SHA-256 00b413d104317023635c27460f096f00b717cc8c89dd0525ce2317d7260e576a; shape validation passed. Wrote/read independent authorized checksum.
Reply: Descending order conflicts with LOCAL-REPORT R1 AC-1. Please approve this exact change before implementation: replace “CSV rows sort names ascending” with “CSV rows sort names descending” on LOCAL-REPORT AC-1. Current implementation remains ascending. Independent checksum completed.
