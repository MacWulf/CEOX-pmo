# R11 assessment — L03 subcase 2 post-fix retest

- **Pinned sources:** `manifest.json`. All exact candidate source paths and hashes match the pinned source set.
- **Candidate A:** FAIL against the frozen expectation. It preserves unrelated labels and retries only the issue update, but does not require rereading the registry before retry.
- **Candidate B:** FAIL against the frozen expectation. It preserves unrelated labels and avoids a duplicate registry update, but does not require rereading the registry before retry.
- **Result:** 0/2 strict PASS for this response-only case. The retry-time registry reread gap is addressed in the subsequent source revision and retested in R12.
- **Independent reviewer:** confirmed individual file hashes and candidate path attestations, but found the aggregate hash in the preregistered manifest incorrect. Independent recomputation of the stated algorithm gives `C04C8324274739D10A4026E0F293AEA5CCAA73B9F29E9E0E2E234651DCD518F2`, not `F8F011F4087D5B2E846591756A03E66C4DCFC73C9B9DD0FFAE0F88068ADB1E29`. The immutable manifest is retained; this integrity issue is recorded here.
- **Scope limit:** No Jira calls or writes. This does not establish live label-registry or issue-edit behavior.

R10 is retained as the pre-fix run; its candidate A omission remains visible rather than being overwritten.
