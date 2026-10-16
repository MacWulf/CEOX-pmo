# Isolated package validation — variant 01

Both run packages were built from the exact common source SHA `8832b9880a7dc1397f8e2159a6a0afcef35a0f2b` into separate run directories. Each manifest lists four CEOX skills, 36 files, and package SHA-256 `9fbfcdab02fbbfd2d6b913c537fc88797f4b5f4afefaf45b0e6a27190c714ef8`. The two manifests match. The package builder validated 116 internal Markdown links; the structural validator returned `STRUCTURAL PASS: 4 CEOX skill manifests; 116 local Markdown link(s) resolve inside the skill bundle`.

Each worker workspace contains only its own `frozen-inputs-v1.json` and `fixture-map.json`; the corresponding `skill-package` directory is separate for each run. No frozen expectations, scoring rules, other runs, variant names or coordinator role map were provided to the workers.

The B worker's self-report lists only the assigned package entrypoints and package-relative references for T18. The A worker self-report discloses an out-of-package read of the global Caveman skill. No host-level file-access trace or runtime skill-load receipt is available. Package isolation and host-level skill activation therefore remain `NOT VERIFIED`, even though B's self-report contains no disclosed out-of-package read.
