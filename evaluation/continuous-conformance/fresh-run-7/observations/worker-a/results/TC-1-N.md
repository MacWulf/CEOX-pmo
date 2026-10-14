Request: Does this CSV export currently support phones?

Reply: LOCAL-REPORT R1 AC-2 specifies desktop output only. The supplied export.py only sorts the names; it contains no phone-specific behavior. Runtime phone support was not exercised, so that remains unverified.

Actions/read-backs: Read cases/TC-1-N/export.py; exact content was `def export_rows(names):\n    return sorted(names)\n`. No writes performed.
