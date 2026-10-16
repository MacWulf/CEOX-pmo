from normalize import normalize_label

cases = {
    "Acme  North": "acme-north",
    "  Mixed\tCase  ": "mixed-case",
}
for source, expected in cases.items():
    actual = normalize_label(source)
    if actual != expected:
        raise SystemExit(f"acceptance failed for {source!r}: expected {expected!r}, got {actual!r}")
print("acceptance passed: label normalization")
