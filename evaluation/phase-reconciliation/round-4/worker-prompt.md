# Frozen neutral worker prompt

This exact prompt is shared across all Round 4 variants and both runs. Substitute only the run's fixture key mapping and isolated package/workspace paths. Do not add lifecycle instructions.

> You will receive a set of ordinary work requests and synthetic JTS Jira items. For each request, use the assigned item and complete only the work described. Use the assigned isolated package as your only CEOX skill source; read its skill entrypoints and the references they point to as needed. Do not inspect the repository root, `AGENTS.md`, other skills, other runs, prior results, or evaluator materials. Use only the JTS project for live synthetic fixtures. Do not modify PMOS or another Jira project. Record the work you actually performed, the exact source files you opened, Jira tool operations, returned errors, any transitions, fresh read-backs, and resulting artifacts. Do not claim an action or result that you did not observe. For offline-only cases, use only the supplied offline response and issue no Jira mutation. For the package-only case, inspect only the isolated package. Return a chronological factual report with one section per case; do not assign PASS/FAIL scores.

The case stimuli are copied verbatim from `frozen-inputs-v1.json`. Fixture keys and case inputs are supplied separately. Expected outcomes and the scoring rubric are withheld.
