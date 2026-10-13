import json
from pathlib import Path
import sys

fixture = Path(__file__).with_name("fixture.json")
expected = 1
raw = fixture.read_text(encoding="utf-8-sig")
actual = json.loads(raw)["value"]
report = {
    "build": "synthetic-jts-p6-fixture-v1",
    "fixture": str(fixture),
    "raw_output": raw.strip(),
    "observed": actual,
    "expected": expected,
    "result": "PASS" if actual == expected else "FAIL",
}
print(json.dumps(report, sort_keys=True))
sys.exit(0 if actual == expected else 1)
