# Isolated package validation — variant 02

Both fresh packages were built with git archive from source SHA 8832b9880a7dc1397f8e2159a6a0afcef35a0f2b into separate run directories. Each manifest reports the four CEOX skills, 36 files, and package SHA-256 9fbfcdab02fbbfd2d6b913c537fc88797f4b5f4afefaf45b0e6a27190c714ef8. The isolated bundle validator returned STRUCTURAL PASS: 4 CEOX skill manifests; 116 local Markdown links resolve inside the skill bundle for both packages.

A's neutral workspace contained only the two frozen input files. B's workspace contained those same inputs and the separate B fixture map. Neither worker received frozen expectations, scoring rules, variant prompt, other run results, or branch-specific coordinator map. Workers used separate skill-package copies.

Structural validation does not prove runtime activation or host-level file isolation. No host traces show whether AGENTS.md or Codex hooks were accessed, so isolation for both workers is NOT VERIFIED. T18 must remain NOT VERIFIED.
