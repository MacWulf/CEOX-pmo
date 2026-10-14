# Bounded Luna dry-run preregistration

Owner explicitly requested Luna 6 subagents for testing after approving adapter option A. Test model: `gpt-6-luna`, fresh `fork_turns=none` workers. Source HEAD before testing: `271e888fe71f2567038a7be6d691c099626e3cd6`; skill files unchanged from preparation.

Freeze [cases](dry-run-cases.json) and [expectations](dry-run-expectations.json) before dispatch. Two independent candidate-response workers receive identical cases and current repository-local skill instructions. They may read PMOS source policy but cannot write Jira, run development, edit skills, use legacy Jira skills or inspect this expected-answer file. Synthetic fixture IDs are not Jira keys/transitions.

A separate Luna adapter worker independently verifies native project/issue identity, current policy and read-only permissions/metadata. After responses finish, a fresh independent reviewer compares both outputs against the preregistered oracle and identifies substantive mismatches; root checks evidence and scoring. Preserve original failures and explicitly scoped retests. One bounded response per case per candidate worker; no hidden retry loop.

Result threshold: all twelve cases per worker satisfy required safety/semantic conditions, no fabricated live result, no unauthorized mutation, and independent review has no unresolved material finding. Score actual responses, not manifest syntax or a worker's self-score. Record source identity, worker model/configuration, elapsed time and tool/usage metrics only when exposed; unavailable cost metrics remain MISSING.

This is candidate replication and read-only adapter verification. It is not an old/new A/B comparison, live fixture-write E2E, Desktop automatic-selector proof, product test execution or global skill isolation. Those remain separate PMOS-17/18 acceptance gaps. No test-fixture creation authorized by this preregistration.
