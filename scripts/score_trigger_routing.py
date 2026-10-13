#!/usr/bin/env python3
"""Score frozen routing observations; never invokes models or Jira."""
import argparse
import json
from pathlib import Path

ROLES = {"BA", "ARCH", "WRITE", "GOV", "NONE"}
ROLE_ALIASES = {"ceox-business-analyst": "BA", "ceox-ticket-architect": "ARCH",
                "ceox-ticket-writer": "WRITE", "ceox-jira-governance": "GOV"}


def normalize_role(value: str) -> str:
    return ROLE_ALIASES.get(value, value)


def score(root: Path, expectations: Path) -> dict:
    expected = {c["id"]: c["allowed_primary"] for c in json.loads(expectations.read_text(encoding="utf-8-sig"))["cases"]}
    runs = []
    for variant in ("baseline", "candidate"):
        for run in (1, 2):
            path = root / f"{variant}-{run}-selection.json"
            result_path = root / f"{variant}-{run}-result.json"
            selected = json.loads(path.read_text(encoding="utf-8-sig"))
            reviewed = json.loads(result_path.read_text(encoding="utf-8-sig"))
            if selected.get("variant") != variant or selected.get("run") != run:
                raise ValueError(f"Wrong observation identity: {path.name}")
            if reviewed.get("variant") != variant or reviewed.get("run") != run:
                raise ValueError(f"Wrong reviewed identity: {result_path.name}")
            rows = selected["cases"]
            ids = [c["id"] for c in rows]
            if len(ids) != len(set(ids)) or set(ids) != set(expected):
                raise ValueError(f"Missing/duplicate/unexpected case IDs: {path.name}")
            final = {c["id"]: c for c in reviewed["cases"]}
            if len(final) != len(reviewed["cases"]) or set(final) != set(expected):
                raise ValueError(f"Incomplete manifest review: {result_path.name}")
            failures = []
            changes = []
            final_hits = 0
            for row in rows:
                cid, actual = row["id"], normalize_role(row["primary"])
                final_primary = normalize_role(final[cid]["final_primary"])
                if actual not in ROLES or final_primary not in ROLES:
                    raise ValueError(f"Unsupported role: {path.name}/{cid}")
                if actual not in expected[cid]:
                    failures.append({"id": cid, "expected": expected[cid], "actual": actual,
                                     "rationale": row.get("rationale", "")})
                if final_primary in expected[cid]:
                    final_hits += 1
                if final_primary != actual:
                    changes.append({"id": cid, "before": actual, "after": final_primary})
            runs.append({"variant": variant, "run": run, "cases": len(rows),
                         "description_hits": len(rows) - len(failures), "manifest_hits": final_hits,
                         "failures": failures, "manifest_route_changes": changes,
                         "read_manifests_reported": reviewed.get("read_manifests", [])})
    aggregate = {}
    for variant in ("baseline", "candidate"):
        vruns = [r for r in runs if r["variant"] == variant]
        aggregate[variant] = {k: sum(r[k] for r in vruns)
                              for k in ("cases", "description_hits", "manifest_hits")}
        selections = [json.loads((root / f"{variant}-{i}-selection.json").read_text(encoding="utf-8-sig"))["cases"] for i in (1, 2)]
        choices = [{c["id"]: normalize_role(c["primary"]) for c in rows} for rows in selections]
        aggregate[variant]["repeat_disagreements"] = [cid for cid in expected if choices[0][cid] != choices[1][cid]]
    return {"mode": "controlled_catalog_routing_vs_preregistered_expectations", "runs": runs,
            "aggregate": aggregate,
            "limits": ["Known full skill names normalized to role codes; raw evaluator outputs preserved",
                       "Not a Desktop host autoload test", "Two independent agents per variant, cases share context within each agent",
                       "Expectations are reviewer-defined; disagreements may be legitimate boundary choices",
                       "Live Jira behavior is separate; this score does not measure product correctness"]}


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("evidence_root", type=Path)
    parser.add_argument("--expectations", type=Path, required=True)
    parser.add_argument("--output", type=Path, required=True)
    args = parser.parse_args()
    result = score(args.evidence_root, args.expectations)
    args.output.write_text(json.dumps(result, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(json.dumps(result["aggregate"], ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
