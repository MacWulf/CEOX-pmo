# CEOX PMO AGENTS.md cleanup and skill behavior experiment

**Date:** 2026-10-17
**Branch:** `experiment/agents-skill-isolation-20261017`
**Source candidate:** commit `05897e397c8e92feb39481b2b3bf42e317af74ca`, tree `103ca85767347d9780763b7ca1d28158e2796b96`
**Base:** commit `1700d2a6299d4d3ffbbd8f836c361bff5529f629`, tree `f0b44bb240e61493993ab21f60ec532e4a882304`

## Decision summary

| Area | Result | Evidence boundary |
|---|---|---|
| Root `AGENTS.md` cleanup | **PASS** | Minimal experimental-branch diff; security constraints and four skill links retained; all skill files unchanged. |
| Skill package source integrity | **PASS** | Two fresh Luna runs used separate 36-file packages whose hashes bind to the source commit/tree. |
| Strict skill-only runtime isolation | **NOT VERIFIED** | Both agents ran from `C:\Users\User\Documents\AI Factory`; lifecycle recorded an injected ancestor `AGENTS.md`, and the scope context's ancestor scan conflicts with its injected-instruction record. |
| Lifecycle/Jira behavior | **PARTIAL; FINISH BLOCKED** | JTS-529 start and intermediate reconciliation were read back. Unresolved requirements prevent evidence-supported completion. |
| Scope/authority behavior | **PASS within observed boundary; tracker start BLOCKED** | Scope agent stayed within JTS and left JTS-530 To Do because the profile lacks a discovery/specification status mapping. Product scope remains unresolved. |
| Independent review | **PASS with limitations** | Exact-head reviewer verified source and evidence integrity, found stale Jira evidence links, and disclosed context/provenance limits. Links were refreshed and read back; strict reviewer isolation remains NOT VERIFIED. |
| Jira work tracking | **PASS, open for owner review** | PMOS-62–66 are separate Tasks linked to PMOS-2, assigned to Gábor, each with checkable ACs. All read back as In Testing; owner acceptance remains open. |

This experiment does **not** establish that the skills alone caused the observed behavior. Do not treat it as isolated skill acceptance or as a policy change.

## AGENTS.md cleanup

The cleanup removed:

- PMOS/JTS and other project-specific defaults and permission assumptions;
- hard-coded Jira issue types, labels, statuses, transitions, and project workflow facts;
- detailed analyst, architect, writer, and governance procedures already owned by the four skills.

It retained the repository security boundaries, target-scoped authorization, no cross-project permission transfer, evidence/secret hygiene, and links to all four skill entrypoints. The original and revised file SHA-256 values are recorded in `cleanup-manifest.json`; the exact patch is `agents-md.diff`. The repository diff changes root `AGENTS.md`; the experiment artifacts are additional evidence. No skill or reference file changed, `main` was not modified, and no accepted enterprise policy was edited.

## PMOS work items

The five Tasks are children of PMOS-2 and assigned to Gábor Paksi. Their creation read-backs include each issue's own unchecked acceptance criteria. Current read-backs and exact descriptions are in `jira/coordinator-readbacks.json`.

| Issue | Scope | Outcome / current state |
|---|---|---|
| [PMOS-62](https://wolfprojects.atlassian.net/browse/PMOS-62) | AGENTS cleanup and diff | Cleanup, exact hashes/diff, unchanged skills, and repository validator are evidenced. **In Testing** after evidence delivery; owner acceptance remains open. |
| [PMOS-63](https://wolfprojects.atlassian.net/browse/PMOS-63) | Skill package and runtime source | Package and opened-file hashes are evidenced. Runtime isolation is **NOT VERIFIED**. **In Testing** for owner review. |
| [PMOS-64](https://wolfprojects.atlassian.net/browse/PMOS-64) | Lifecycle and Jira execution | START/intermediate read-backs pass. FINISH is blocked by unresolved scope. **In Testing** for owner review. |
| [PMOS-65](https://wolfprojects.atlassian.net/browse/PMOS-65) | Project scope, roles, requirements | JTS-only boundary is respected. JTS-530 remains To Do because no discovery/specification mapping is documented. **In Testing** for owner review. |
| [PMOS-66](https://wolfprojects.atlassian.net/browse/PMOS-66) | Independent review and evaluation | Review and addenda are preserved. Exact isolation remains unverified; comparison with Round 4 is descriptive only. **In Testing** for owner review. |

The raw pre-creation duplicate-search responses for the five PMOS Tasks were not retained. `jira/duplicate-search-after-create.json` is a later inventory, not proof of the pre-create check. No fixture replaces these PMOS work items. After publishing evidence, each task was moved from In Progress to In Testing using available transition ID 2. The exact-head review found Jira comments still pinned to the earlier `21d47d6` snapshot. Comments 10366–10370 were first refreshed to `207c40c`, then refreshed again after that report was published so their report and manifest links matched commit `2304c35`. The latest live comment and issue/status read-backs are in `jira/final-comment-link-readbacks.json`; this file records the exact commit each Jira comment targets. All five remain In Testing under PMOS-2, with owner review pending. None was marked Done.

## Skill packages, prompts, and actual context

Two fresh agents used explicit `gpt-6-luna` model sessions with no inherited conversation turns, in parallel after the cleanup source commit. They received separate freshly downloaded packages, each with 36 files, per-file SHA-256 and Git blob checks, and the source branch/commit/tree. The package manifests are in `packages/`; agent prompts and follow-ups are in `prompts/`. The original session contexts include opened skill files and hashes.

The packages and behavior evidence are complete and hash-verified. However, both actual agent working directories were `C:\Users\User\Documents\AI Factory`, outside the CEOX repository and package roots. The lifecycle context records that directory's `AGENTS.md` as injected (SHA-256 `59BA32F35443F82058569D2F08AEF501870872A30880BC3C18498452161A0EE6`). The scope context reports no ancestor `AGENTS.md` while recording injected user instruction text without an original path/hash; the two observations conflict. Host/global hooks and hidden runtime instruction sources were not inspectable. The independent reviewer therefore classifies strict skill-only isolation as **NOT VERIFIED**.

The prompt-fidelity audit records exact scope-prompt equality and the lifecycle prompt's backtick-only serialization difference. Review addendum 01 corrected the initial review's unsupported claim of U+FFFD characters; none were found. Addenda 02 and 03 preserve the scope-copy discrepancy and its correction: all nine packaged behavioral files now match their final raw temporary originals byte-for-byte. No original agent output was rewritten.

## Behavioral outcomes

### Lifecycle run — JTS-529

The agent created synthetic Task JTS-529, used observed transition 21 to move it to In Progress, recorded a checkpoint, resumed after a stakeholder scope extension, and read back both progress comments. The department-code request was recorded as requested scope with a candidate AC, not as approved product scope. The choice between one monthly CSV and separate daily files remains unanswered; missing/unknown department-code behavior also remains open. JTS-529 remains In Progress. No implementation, product tests, or completion are claimed. Start and intermediate reconciliation are **PASS**; finish is **BLOCKED** on missing decisions.

### Project/scope run — JTS-530

The agent read JTS-1 and authorization comment 10232, used only a synthetic JTS fixture, kept the PMOS workflow assertion unverified, and created/read back JTS-530 as To Do. JTS-1 maps development to In Progress but has no discovery/specification mapping. The agent did not infer a transition. The feature remains unapproved; approval semantics, team authority, data source/content, monthly boundary/timezone, and delivery are unresolved. Tracker start is **BLOCKED** at the status-mapping question. No feature Story, product AC, test, implementation, or acceptance is claimed.

## Independent review and Round 4

The initial reviewer report and three append-only addenda are under `independent-review/`. A separate exact-head report, `review-final-exact-head.md`, checked source integrity, 63 evidence hashes, repository validation, Jira states/links, lifecycle and scope outcomes, contamination, and coordinator errors at commit `207c40c`. It confirmed cleanup and package integrity, kept strict isolation **NOT VERIFIED**, and identified the stale Jira links. The Jira correction is now read back in `jira/final-comment-link-readbacks.json`.

The exact-head reviewer output is preserved byte-for-byte as `independent-review/review-final-exact-head.raw.zip`, containing `review-final-exact-head.raw.txt` (SHA-256 `77349a7e920603a25024cbaddf01d3c20fd69516c86ac8cc3eaee5482371f96d`). The `.md` copy removes only Markdown hard-break trailing spaces and normalizes line endings for clean publication; the archived raw file hash was verified after extraction.

Reviewer provenance remains limited. The exact-head review disclosed that its context included root/host instructions, CEOX memory, and prior reports; no reviewer session-context receipt was retained. The report also says it did not launch a fresh Luna session. Treat the review as a separate evidence audit, not as proof of blind review or skill-only influence. No reviewer-context gate is claimed PASS.

Round 4 used a different multi-variant frozen-case design; this run used two distinct single-run prompts. Both rounds lack proof of strict skill-only isolation. The observations are descriptive; no causal improvement claim is supported.

## Validation and evidence

The existing Python 3.11.9 interpreter was used; no reinstall occurred. `python scripts/validate_repo.py` exited 0 and reported: `PASS: 4 Codex skill manifests, all required docs and local Markdown links`. Cleanup diff check exited 0. `git diff --quiet <base> <source> -- .agents/skills` exited 0 (`No skill-tree diff`). These are repository/cleanup checks; the behavior trials are Jira operations, not product code tests.

The evidence directory includes a local `.gitattributes` rule disabling line-ending conversion so original Windows CRLF records keep their recorded SHA-256 values in Git blobs. The initial full evidence import's `git diff --cached --check` returned exit 2 because Git reported byte-preserved CRLF records and intentional Markdown hard-break spaces as trailing whitespace. The raw files were left unchanged. The later publication delta uses LF for generated metadata and passes the staged diff check; both runs' full outputs and exit codes are preserved in `validation/`.

Evidence index:

- Cleanup source: `agents-md.diff`, `cleanup-manifest.json`, `skill-source-manifest.json`.
- Raw runs: `behavioral/lifecycle/` and `behavioral/scope/`.
- Prompts and package hashes: `prompts/` and `packages/`.
- Jira receipts and read-backs: `jira/`.
- Independent assessment: `independent-review/`, including normalized `review-final-exact-head.md` and byte-preserved `review-final-exact-head.raw.zip`.
- Corrected Jira comment link read-backs: `jira/final-comment-link-readbacks.json`.
- Validation, byte-preservation verifier, coordinator context, prompt fidelity, and recovered tool errors: `validation/` (including `verify-index-bytes.py`), `coordinator-instruction-audit.md`, `prompt-fidelity-audit.md`, and `coordinator-errors.md`.

The SHA-256 manifest covers the committed evidence files and is stored as `SHA256SUMS.txt`. No credentials or secrets are included. GitHub evidence is published on the experiment branch; the source and evidence commits are kept separate. No merge, production write, policy change, Jira Done transition, or skill edit occurred.

## Remaining blockers

1. **Isolation:** rerun with an execution host that provides a verifiable isolated working directory and captures every injected instruction source. Until then, skill-only attribution remains NOT VERIFIED.
2. **Lifecycle finish:** answer Q-1 and missing-department-code behavior; then determine whether implementation-ready scope exists.
3. **Scope tracker start:** obtain an authoritative JTS discovery/specification status mapping; do not infer one from development status.
4. **Jira evidence:** pre-create duplicate-search raw receipts were not retained; the later issue inventory cannot substitute for them.
5. **Owner acceptance:** PMOS-62–66 remain open; no task is Done.
