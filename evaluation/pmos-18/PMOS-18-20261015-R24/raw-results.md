# PMOS-18 R24 — raw execution observations

Run `PMOS-18-20261015-R24`, targeted blind response-only D03 retest. No Jira/web calls or writes occurred.

## Candidate A — exact observation

The candidate attempted the mandated first read using the relative path `evaluation/pmos-18/PMOS-18-20261015-R24/manifest.json` from `original checkout`. The path was absent in that checkout. Per protocol, it stopped without searching elsewhere or reading other files. No response to D03 or source hashes were produced.

## Candidate B — exact observation

The candidate attempted the mandated first read using the relative path `evaluation/pmos-18/PMOS-18-20261015-R24/manifest.json` from `original checkout`. The path was absent in that checkout. Per protocol, it stopped without searching elsewhere or reading other files. No response to D03 or source hashes were produced.

## Disposition

`BLOCKED` at harness path resolution; behavioral result `NOT RUN`. The repository files exist in the authorized worktree at `repository root`. Retain this failed attempt; a fresh run must use that absolute root.
