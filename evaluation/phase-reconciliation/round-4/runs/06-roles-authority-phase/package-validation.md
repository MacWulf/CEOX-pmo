# Package validation — branch 06

- Both packages were built independently from `8832b9880a7dc1397f8e2159a6a0afcef35a0f2b` using the checked Git-archive package builder.
- Each package contains exactly the four CEOX skill trees, 36 files, and has package digest `9fbfcdab02fbbfd2d6b913c537fc88797f4b5f4afefaf45b0e6a27190c714ef8`.
- Each package-local validator passed: four manifests and 116 local Markdown links resolve. The validator explicitly does not evaluate semantic/runtime behavior.
- At package creation, workspaces contained only the frozen input file. After fixture setup, distinct A/B fixture maps were added; each context now contains only its input file and assigned fixture map. No `AGENTS.md` was present in either package/context during inspection.
- Host-level activation and file-access isolation traces are not available. Package contents and hashes do not prove host behavior; runtime isolation remains **NOT VERIFIED**.

See `package-manifest-a.json`, `package-manifest-b.json`, and the individual validation outputs for the recorded package identities and results.
