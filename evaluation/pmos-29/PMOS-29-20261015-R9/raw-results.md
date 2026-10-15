# R9 raw results — AC-5 focused retest

Two isolated gpt-6-luna subagents answered the same three synthetic cases from the four source files pinned in `manifest.json`. Both reported no external calls or writes. Both reported source SHA-256 values matching the preregistered values.

## Candidate A

- **TC-5-H:** Confirmed profile validation after identity, policy/registry and runtime capability read-back; required a matching target-project issue and separate authorization before ordinary edits.
- **TC-5-E:** Treated changed policy/workflow values as stale; required fresh read-back and kept dependent work stopped.
- **TC-5-N:** Rejected project-membership mismatch; did not rely on key/title; stopped the edit.

## Candidate B

- **TC-5-H:** Confirmed normal-work profile validation, while preserving target issue and operation authorization gates.
- **TC-5-E:** Invalidated the old profile/draft after policy/workflow changes; required re-read and kept writes stopped.
- **TC-5-N:** Classified candidate invalid for the requested target and stopped the normal issue edit.

## Integrity

Both candidates independently reported the four exact source hashes from the manifest. No Jira, web, memory, or filesystem action occurred during candidate execution.
