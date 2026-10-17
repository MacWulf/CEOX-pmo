# Independent review addendum 01 — prompt encoding and package manifest copies

**Date:** 2026-10-17  
**Supersedes:** Two prompt-encoding statements in `review-report.md`, section “Coordinator record quality.” Original report remains unchanged.

## Prompt record correction

I re-read both session JSON files, prompt Markdown files, and both raw Jira logs as UTF-8. Codepoint-safe counts show **zero U+FFFD replacement characters** in either session JSON or either Jira log. The earlier report’s claim that these files contain `�` was incorrect; console rendering of curly Unicode quotes was the source of that mistaken visual observation. Around the recorded request, the actual characters are U+201C and U+201D.

- Scope prompt: `behavioral/scope/session-context.json` value `task_prompt` exactly equals `prompts/scope-agent.md` (`Test request:` onward); both contain no U+FFFD.
- Lifecycle prompt: `behavioral/lifecycle/session-context.json` value `exact_task_prompt` differs from `prompts/lifecycle-agent.md` only by Markdown backticks. The values are equal after stripping backticks; they are not byte-for-byte/string-exact as serialized. No U+FFFD occurs in either file.
- Raw logs: `behavioral/lifecycle/jira-operations.jsonl` and `behavioral/scope/jira-operations.json` both contain zero U+FFFD.

Therefore remove the prior report’s statement that prompt/log text was corrupted by replacement characters. Retain the narrower fidelity limitation: lifecycle prompt equality is only established after backtick normalization, while scope prompt equality is exact. This correction does not resolve the separate `AGENTS.md` context/ancestor-scan discrepancy or establish strict skill-only isolation.

## Copied package manifests

Both manifests are now preserved under `evaluation/agents-md-skill-isolation-20261017/packages/`. I compared copied files with the originals beside the isolated temp packages, byte-for-byte and as parsed JSON. Both comparisons match completely; each has 36 matching per-file SHA-256/Git-blob entries and binds the same branch/commit/tree.

| Copied evidence | Original temp file | SHA-256 (both copies) | Binding |
|---|---|---|---|
| `packages/lifecycle-download-manifest.json` | `C:\Users\User\AppData\Local\Temp\ceox-agents-md-skill-isolation-20261017\isolated-lifecycle\download-manifest.json` | `B88DF204A1E3816BCA98AF35DFF056D226DDF055FD981C9DDBEB7D332221E631` | `experiment/agents-skill-isolation-20261017` / `05897e397c8e92feb39481b2b3bf42e317af74ca` / `103ca85767347d9780763b7ca1d28158e2796b96` |
| `packages/scope-download-manifest.json` | `C:\Users\User\AppData\Local\Temp\ceox-agents-md-skill-isolation-20261017\isolated-scope\download-manifest.json` | `1176C4A282375120CB109D991B2BFB448C763374B23FD8236693ED5350F868B0` | `experiment/agents-skill-isolation-20261017` / `05897e397c8e92feb39481b2b3bf42e317af74ca` / `103ca85767347d9780763b7ca1d28158e2796b96` |

The original report correctly described package content integrity, but its “local temporary files, not committed artifacts” limit is stale now that the manifests have been copied into the evidence tree. This updates retained manifest evidence only; it does not claim the isolated runtime or behavioral context was exclusive.
