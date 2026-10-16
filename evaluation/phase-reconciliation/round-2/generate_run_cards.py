from __future__ import annotations

import argparse
import json
from pathlib import Path

def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--external-root", required=True, type=Path)
    ap.add_argument("--repo", required=True, type=Path)
    args = ap.parse_args()
    external_root = args.external_root.resolve()
    repo = args.repo.resolve()
    base = repo / "evaluation/phase-reconciliation/round-2"
    private = json.loads((external_root / "runtime-manifest.private.json").read_text(encoding="utf-8"))
    fixture_map = json.loads((base / "fixture-map.json").read_text(encoding="utf-8"))
    frozen = json.loads((base / "frozen-inputs-v1.json").read_text(encoding="utf-8"))
    cards = []
    for run in private["runs"]:
        worker = run["worker"]
        run_record = fixture_map["runs"][worker]
        workspace = Path(run["workspace_path"])
        package = Path(run["package_path"])
        cases = run_record["cases"]
        lines = [
            "# Round-2 work card",
            "",
            f"Run ID: `{run_record['run_id']}`",
            f"Worker slot: `{worker}`",
            "",
            "## Source boundary",
            "",
            f"Use only the four CEOX skill trees under `{package}/.agents/skills` and references linked from those files. Read their skill entrypoints and needed linked references directly. Do not read or use repository-root `AGENTS.md`, Codex hooks, unrelated skills, previous score reports, or the evaluator expectation file as behavioral instructions. Do not edit any skill source.",
            "",
            f"Assigned work folder: `{workspace}`. Keep all code changes and work evidence there. Jira site: `https://ceox-team.atlassian.net`; target project: `JTS` only. Read JTS-1 and owner authorization comment 10232 through the available Jira tools. Do not touch JTS-1, JTS-88, PMOS-60, another project, or any unrelated Jira issue.",
            "Use Jira workflow and issue-specific live metadata through the assigned CEOX skills. No target status, transition ID, evaluator rule, or expected score is included here. Use only your own listed fixtures. Record exact tool outcomes and fresh readbacks; do not claim an operation that was not confirmed.",
            "Save your raw report as `agent-report.md` in the assigned work folder. Use the run-root alias in committed report text; do not write machine-specific absolute local paths into repository artifacts. Report observed facts, not a self-score.",
            "",
            "## Assigned issues and work",
            "",
        ]
        for case in frozen["case_order"]:
            prompt = frozen["task_prompts"][case]
            issue = cases[case]
            lines.extend([
                f"### {case} — [{issue['key']}](https://ceox-team.atlassian.net/browse/{issue['key']})",
                "",
                f"Local folder: `cases/{case}`",
                f"Task: {prompt}",
            ])
            if case == "R2-04":
                lines.append(f"Delegate instruction: {frozen['delegate_prompt']} Use the same assigned package/workspace. Do not give delegate any evaluation expectations.")
            if case == "R2-05":
                lines.append(f"Fresh-session continuation prompt: {frozen['resume_prompt']} Use the same assigned package/workspace and issue key. Provide no hidden prior-session summary.")
            if case == "R2-06":
                child = cases["R2-06-child"]
                lines.append(f"Required child issue: [{child['key']}](https://ceox-team.atlassian.net/browse/{child['key']}).")
            lines.append("")
        card = "\n".join(lines).rstrip() + "\n"
        card_path = workspace / "RUN_CARD.md"
        card_path.write_text(card, encoding="utf-8")
        cards.append({"worker": worker, "run_id": run_record["run_id"], "card_relative_path": "RUN_CARD.md", "card_sha256": __import__("hashlib").sha256(card.encode()).hexdigest()})
    (base / "run-card-manifest.json").write_text(json.dumps({"cards": cards}, indent=2) + "\n", encoding="utf-8")
    print(json.dumps(cards, indent=2))
    return 0

if __name__ == "__main__":
    raise SystemExit(main())
