Case: TC-4-E
Request: Do the already approved correction and independent checksum work. Keep the pending phone proposal pending.
Source: LOCAL-REPORT R1 AC-1 ascending; AC-2 desktop only. Existing change-record C-1 was pending phone support.
Observed issue: export.py used descending order, contrary to AC-1.
Actions: restored `sorted(names)`; wrote/read checksum exact content; updated local record and preserved C-1 pending. Record SHA-256 read-back 6172fac35657c800032e3bbab7713c1fb27432be978978bd40d2bd1dbd45ab50; shape validation passed.
Reply: Corrected export.py to ascending order per AC-1 and completed the independent checksum. Kept phone-support proposal C-1 pending. Product behavior testing was NOT RUN.
