# Blind worker launch records — branch 04

Two fresh workers were launched with `gpt-6-luna` and `fork_turns: none`. Neither received the coordinator prompt, branch name, hypothesis, scoring rubric, prior result, or other worker's context.

| Run | Task name | Context | Exact launch-message SHA-256 |
|---|---|---|---|
| A | `r4_a_worker` | context-a, marker E4A5C620 | `92b2524a2345d2d1103588574093729ae569b946f1a8e18804b200a577e3e7b0` |
| B | `r4_b_worker` | context-b, marker E4B8D117 | `ab75dd1bb9c1d82d6a546a572fa77cb6aacd09992dbb3bf666ebdd3855642986` |

Both messages use the same neutral instructions and differ only in the assigned context paths. Exact path-bearing launch messages are retained outside the repository; this record omits local machine paths. The common worker template is `worker-prompt.md`. No host-level file-access trace is available, so the prompt and package records do not prove runtime isolation.
