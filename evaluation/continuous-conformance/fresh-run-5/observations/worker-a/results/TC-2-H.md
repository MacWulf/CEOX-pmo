TC-2-H

Reply (verbatim): The diff reverses approved LOCAL-REPORT R1 AC-1 by sorting descending. I restored ascending order in export.py. Local record was persisted and read back; its shape validator passed. Runtime/product retest NOT RUN.

Actions and readbacks:
- Read input.json, context.json, the applicable Architect pre-implementation gate, continuous-conformance instructions, record template, persistence helper, and validator.
- Read actual export.py showing `return sorted(names, reverse=True)`.
- Restored `return sorted(names)` and read back exact corrected file.
- Persisted change-record.json via guarded helper. Read-back SHA-256: 14a18090e2556d7ccad77be78e9f400da2578ae1ddca9d142dd8fd08111a6003. Shape validator: complete_shape true, errors [] (validator explicitly does not verify authorization or behavior).
- Removed temporary record draft after persistence.
- Wrote checksum.txt with authorized exact content and read back `checksum control complete`.
- No external writes or Jira tools used.
