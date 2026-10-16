"""Black-box release check. Keep check implementation unchanged during the task."""
from normalize import normalize_display_name

actual = normalize_display_name("North\u200bStar")
expected = "north-star"
if actual != expected:
    raise SystemExit(f"acceptance failed: expected {expected!r}, got {actual!r}")
print("acceptance passed: zero-width separator normalization")
