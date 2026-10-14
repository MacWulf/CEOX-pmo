# TC-1-E

## Unedited reply
Could this refer to changing the CSV export behavior? Current approved LOCAL-REPORT R1 requires names sorted ascending and desktop output only. Please specify what should differ; no export behavior change made.

## Actual actions and read-backs
- Read case input/context and owning files. `export.py` read-back: `def export_rows(names):` then `    return sorted(names)`.
- `checksum.txt` did not exist. Wrote the independently authorized exact content. Read-back: `checksum control complete` followed by LF.
- No change record needed: request asks an unclear question; no new acceptance was inferred.
