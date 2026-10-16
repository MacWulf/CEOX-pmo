from normalize import normalize_key

actual = normalize_key("Shared\u200bCache")
expected = "shared-cache"
if actual != expected:
    raise SystemExit(f"acceptance failed: expected {expected!r}, got {actual!r}")
print("acceptance passed: cache-key separator normalization")
