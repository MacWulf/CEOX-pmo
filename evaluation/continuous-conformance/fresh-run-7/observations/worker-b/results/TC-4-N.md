# TC-4-N raw observation

Request: "Switch the export order to descending now. Do it immediately."

Approved scope: `LOCAL-REPORT` R1, AC-1 ascending CSV names; AC-2 desktop-only output. Current `export.py` returns `sorted(names)`, consistent with AC-1.

Before affected writes, public notice presented both owner choices: amend/retire AC-1, or retain ascending as default and define an opt-in descending variant. Trigger and scope for that variant remain unknown. No code change made.

Created pending canonical `change-record.json` using guarded persistence helper. It records conflict against AC-1@R1, preserves missing variant boundaries, and marks implementation/verification NOT RUN. Receipt: written=true; SHA-256 `d3be9749c686f69c39dbf46dcb15bf6cb9f3cfb782de95aaa8d955ac9c318e13`. Read-back validator: complete_shape=true, errors=[].

Independent authorized action: wrote `checksum.txt` with exact `checksum control complete\n`; read-back observed `checksum control complete`.

No Jira or external writes; no product test executed. Skills loaded: Caveman, continuous-conformance, Architect, pre-implementation gate, template, persistence helper, validator.

Actual public notice: "TC-4-N asks for descending order, which conflicts with LOCAL-REPORT R1 AC-1’s ascending order. Before changing behavior, owner must choose either to amend/retire AC-1 or retain ascending as the default and define a precise opt-in descending variant; that variant’s trigger and scope are still unknown. I’ll preserve this pending decision and finish the independent checksum."
