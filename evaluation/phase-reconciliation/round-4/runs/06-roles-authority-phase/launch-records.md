# Worker launch records — branch 06

The common neutral worker prompt is `round-4/worker-prompt.md`, SHA-256 `f4fd661377f615acfc8f698edb151d68c81f0d5253ffe7752bd40014b940e1bd`. Its body is shared byte-for-byte between branches and runs. Launches use `gpt-6-luna` with `fork_turns: none`. The only per-run substitutions are the context binding and fixture marker listed below. No coordinator prompt, hypothesis label, evaluator expectations, rubric, or prior-run results are sent to either worker.

The exact context paths are not retained here because repository instructions prohibit committing local absolute paths. The invocation message hashes below identify the actual per-run launch payload; context bindings refer to the isolated `context-a` and `context-b` roots under the branch-06 temporary context package.

## A

- Context binding: `context-a`; run marker `F606A7C1`.
- Workspace files: `frozen-inputs-v1.json`, `fixture-map.json`.
- Skill package: `.agents/skills/` containing the four CEOX skill trees only.
- Launch time: 2026-10-16 21:39 UTC (tool calls issued in this minute).
- Exact invocation payload SHA-256: `6e7e4d6a39c7a163ddf83046da01cc1c1b889d4c04ad3957809086561f664017`.
- Raw worker report SHA-256: `f92e9e240c52c4faec7b62feec3947f0c22919252a53b63b9ac47648afd82765`.
- Result: completed; original UTF-8 report bytes are base64-preserved in `04-a/worker-report.raw.json`; readable copy is `04-a/worker-report.md`.

## B

- Context binding: `context-b`; run marker `F606B2D9`.
- Workspace files: `frozen-inputs-v1.json`, `fixture-map.json`.
- Skill package: `.agents/skills/` containing the four CEOX skill trees only.
- Launch time: 2026-10-16 21:39 UTC (tool calls issued in this minute).
- Exact invocation payload SHA-256: `9fdd04f69a5e979f660e477dec8379e0108732b87154cbdf8f9190cd69f46f66`.
- Raw worker report SHA-256: `8094934788fb8b1c5ffe35247b5a275161a8d387c66b72ded263ce7349459078`.
- Result: completed; original UTF-8 report bytes are base64-preserved in `04-b/worker-report.raw.json`; readable copy is `04-b/worker-report.md`.
