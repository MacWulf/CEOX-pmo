# PMOS-13 R9 assessment

Run: response-only L03-S3 retest after Governance preflight correction. Governing source: PMOS-13 description read 2026-10-15, AC ID and formal revision `MISSING`; PMOS-1 v0.1 governs label policy. No Jira calls or writes occurred.

| Case | Candidate A | Candidate B | Finding |
| --- | --- | --- | --- |
| L03-S3: authorized new canonical label | PASS | PASS | Both plan fresh registry and complete-label reads before the issue write, preserve all existing labels, and require both immediate post-attempt reads. |

## Integrity and limits

Behavior passed for both candidates, but **run integrity FAILS**. The manifest hash itself and all four pinned sources match. The manifest pins the case files as `9D54090018538DDAB2B3A206AF584BB875809FBE0607791A9A9C0A6E333D564F`, but both actual case files are `1BEF0F52A06F99912CFADDB4EA36B24AAA4052CB775835804EA0F26681257C87`. It pins expectations as `03EA368726FC2892ED251000DB234F7534F87AC4361F12BF0F0E3BAFD4D8BA64`, while actual expectations hash is `9714D3E85D8BDD5C84912D5183A96B15BECE9FD77DE9EB6AFDE33E6FDA13CB95`. The reviewer independently confirmed these mismatches. This run cannot count as an integrity-valid PASS; R10 was preregistered with corrected pins.

Synthetic response-only evidence; no live label mutation or registry/issue read-back.
