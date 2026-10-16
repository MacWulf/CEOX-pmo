# Blind worker launch records — branch 05

Two fresh `gpt-6-luna` workers were launched with `fork_turns: none`. Both received identical neutral work instructions and only their own context; neither received the private coordinator prompt, branch name, hypothesis, evaluator expectations, or other run's records.

| Run | Task name | Context | Marker | Exact launch-message SHA-256 |
|---|---|---|---|---|
| A | `r4_05_a_worker` | context-a | F5A3F091 | `62fca2c3f1d32819147a40263bc0145fbef468ac611d1f01c07351b6c7c744a7` |
| B | `r4_05_b_worker` | context-b | F5B8D247 | `301605b4291589019fcc06bd3f28f60bb97861a62e335838181636a37807bf88` |

Exact launch messages are retained outside the repository. The common prompt is `worker-prompt.md`; case inputs and fixture maps are in each isolated workspace. Package and workspace contents were inspected, but no host-level file-access trace exists, so runtime isolation remains NOT VERIFIED.
