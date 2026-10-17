# Skill source verification

- Remote: `origin/experiment/portable-phase-reconciliation-20261016`
- Tested commit: `8832b9880a7dc1397f8e2159a6a0afcef35a0f2b`
- Tree: `ee5fdd83a4c6b91b44d89cf49b68c0830c793ebc`
- Package: 36 files across four CEOX skill entrypoints and linked references.
- Every one of A1, A2, A3, B1, B2, C1, C2: per-agent SHA256 manifest verified (exit 0; all 36 entries OK). Manifest bytes are identical across all seven packages: SHA-256 `692b6f2e07c5b8dfffcf977dfebe0d7b2a45bff4ac28469295ca952d2c8f85a7`.
- The source archive was extracted for verification; the 36 file SHA-256 values and Git blob identities match the pinned source tree.
- Four-skill bundle validator: all seven packages passed; each resolved 116 local Markdown links.
- SHA-256 of `skills-snapshot.tar.gz`: `835b5f7a3f05cde5f768b3b09dbb4c7f75c4a29abb2879a3702dbf7db73e156b`.
- This verifies source/package integrity only. Native/automatic skill activation is **NOT VERIFIED**; all agents report manual reading of supplied skill files.
- A3 was a supplemental lifecycle case after the A1/A2 prompt leak was recognized; before launching it, the remote source ref was fetched again and remained at the same SHA. The final post-run `ls-remote` check is in `post-run-remote-head.txt`.
