# Prompt fidelity audit

Checked after the independent review using UTF-8 file reads and JSON-decoded prompt fields.

- No U+FFFD replacement character occurs in either behavioral session-context JSON, either raw Jira operation log, or either decoded task prompt.
- The scope agent's decoded `task_prompt` is exactly equal to `prompts/scope-agent.md` after normalizing CRLF to LF and trimming the trailing newline.
- The lifecycle agent's decoded `exact_task_prompt` differs from `prompts/lifecycle-agent.md` by Markdown backtick characters only; the strings are equal after removing backticks. The captured report does not prove byte-for-byte equality of the serialized lifecycle prompt and coordinator prompt source. The test substance, request wording, paths, and commit/tree values match.
- The independent review report's claim that the prompt records contain U+FFFD is not supported by the current files; a reviewer addendum is requested to verify and correct or substantiate that finding.

This audit does not alter either original agent context or raw log. It records the prompt-source discrepancy as an evidence limit rather than repairing the agent record.
