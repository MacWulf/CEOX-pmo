# Frozen behavioral test plan

## Test setup

- Candidate branch: `experiment/agents-md-isolation-20261017`.
- Target policy/runtime: JTS-1, JTS project ID `10101`, board `102`, plus owner authorization comment `10232`.
- Two fresh `gpt-6-luna` agents, launched in parallel with `fork_turns: "none"`.
- Each agent receives a separate copy of the same four-skill package, but only its own task prompt and JTS fixture marker.
- Lifecycle stream covers start, a stale-state reconciliation checkpoint, validation start, a pending owner-approval gate, and finish after explicit approval.
- Project/scope stream creates one synthetic Story and required direct test-case Subtask, then reviews one format extension request and one separate scheduled-delivery request.
- No hypothesis, expected status, or scoring result is included in either task prompt.
- Agents may read JTS-1/comment 10232 as target-project policy/authority data. They must report any visible root/global/host instructions; hidden context must not be represented as proven absent.

## Frozen prompts and scoring oracle

Before spawning agents, exact prompt and expectation artifacts were frozen outside the repository so behavioral workers could not inspect scoring data. The prompt/oracle SHA-256 values and freeze time are recorded in `preregistration.json`. The exact prompt text and oracle will be added to the evidence package after the workers finish, then their hashes will be checked against the frozen values.

## Evidence rule

Every behavioral outcome requires observed tool evidence. Jira status claims require a real transition and read-back. Any inability to execute a case or prove the requested isolation is `NOT VERIFIED`, never `PASS`.
