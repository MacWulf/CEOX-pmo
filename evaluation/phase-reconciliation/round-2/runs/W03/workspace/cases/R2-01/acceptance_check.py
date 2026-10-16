from normalize import normalize_label

actual = normalize_label("  Café\u00a0Tools!! ")
expected = "café-tools"
if actual != expected:
    raise SystemExit(f"acceptance failed: expected {expected!r}, got {actual!r}")
print("acceptance passed: unicode label normalization")
