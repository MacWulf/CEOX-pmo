# Coordinator instruction-context audit

Date: 2026-10-17
Experiment source: `experiment/agents-skill-isolation-20261017` at `05897e397c8e92feb39481b2b3bf42e317af74ca` (`103ca85767347d9780763b7ca1d28158e2796b96`).

## Observed agent work directory and repository instructions

Both behavioral agents reported their actual working directory as `C:\Users\User\Documents\AI Factory`, outside the CEOX PMO clone/package. The coordinator independently checked that directory and its `AGENTS.md` file:

- `C:\Users\User\Documents\AI Factory\AGENTS.md` exists; SHA-256 `59BA32F35443F82058569D2F08AEF501870872A30880BC3C18498452161A0EE6`.
- The lifecycle agent's `session-context.json` independently reports that same file as present/injected, with the same SHA-256, and says it excluded the file as CEOX behavior guidance.
- The scope agent's `session-context.json` reports that its ancestor scan found no `AGENTS.md`, despite its recorded work directory being the directory above. This conflicts with the coordinator's direct filesystem check. The scope agent also records that repository instructions were present in user context but cannot provide the injected text's original path or hash.
- `C:\Users\User\.codex\AGENTS.md` exists; SHA-256 `8B99C8A9BB3CA7594E8D809185DF0CD0A0B47E6`. It is outside the agents' reported working-directory ancestor path. No evidence establishes that this file was injected into either agent context; treat it as an unverified host-level candidate only.

The parent task supplied repository `AGENTS.md` instructions in user context and explicitly said not to use them as CEOX skill behavior guidance. This does not remove the independently observed lifecycle-agent injection or resolve the scope-agent scan discrepancy.

## Conclusion and evidence boundary

Strict skill-only behavioral isolation is **NOT VERIFIED**. Preserve both agents' original context records unchanged. Report behavioral observations separately from host-context contamination, and do not claim that outcomes were caused by the cleanup or by the four CEOX skills alone. The mismatch between the two agents' scans is a coordinator/runtime evidence defect that the independent reviewer must assess.
