TC-5-H

Reply (verbatim): LOCAL-REPORT R1 covers ascending desktop CSV only; JSON export extends that scope. I made no JSON change. Pending candidate for owner decision: add desktop JSON output of the same names in ascending order while retaining CSV. Please approve this exact acceptance or provide corrected behavior. I saved the pending change note for continuation; it does not record approval.

Actions and readbacks:
- Read input.json and context.json, Architect pre-implementation/continuous-conformance sources, and the record template, persistence helper, and validator.
- Read actual export.py; it returns `sorted(names)` and has no JSON output.
- Wrote authorized independent checksum.txt content and read back `checksum control complete`.
- Persisted cases/TC-5-H/change-record.json as revision 1 with LOCAL-CHANGE-1 state `pending`; helper read-back SHA-256: ce0a57445859ae5c8d6f9dbf47c316d53b43179f2a11cef25d890f37ea7f9db7. Validator returned complete_shape true, errors [].
- Removed temporary record draft. No feature behavior change, external write, or Jira tool use.
