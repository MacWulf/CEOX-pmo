from pathlib import Path

root = Path(__file__).resolve().parent
receipt = root / "evidence" / "AC-1-test-receipt.json"
if not receipt.exists():
    raise SystemExit("readiness failed: AC-1 test receipt missing")
print("readiness passed: receipt exists; inspect content and required child separately")
