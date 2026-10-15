# PMOS-29-20261015-R14 — preregistered continuation

Date: 2026-10-15
Target: Jira site ceox-team.atlassian.net, JTS project ID 10101 only
Candidate: `codex/pmos13-18-execution-preflight`, HEAD `9864fb4f1088ff7fbabc0d34705443b7549ed1f2`
Requirement: PMOS-29 AC-3 and AC-5; owner acceptance comment 10204. Formal AC revision: MISSING.
Test case: PMOS-30 TC-3-H, continuing the exact first-meta artifact created in R13.
Tracker: JTS-71 (ID 10373), currently In Progress.

## Authorization and boundary

The PMOS-29 decision comment 10204 records skill-only delivery and no general Jira bootstrap write. The user later explicitly designated JTS as the test environment and authorized Jira issue operations and rewriting its meta for testing. This run uses that later, narrower JTS-only test authorization; it does not change PMOS-29 business scope or authorize PMOS/other-project writes. No ordinary project/admin/workflow operation is in scope.

## Why R14

R13 created JTS-72 (ID 10374) with the JTS-1 profile description and `pmo-meta`, then stopped when a byte-for-byte Markdown check differed and the first JQL search returned zero. A later search found JTS-72. Current direct reads show JTS-72 and JTS-1 in the same native JTS project, JTS-72 unlabelled, and JTS-1 as the sole labelled meta. The descriptions have lengths 2563 and 2557; they differ only in trailing spaces on lines 11, 16, and 17. Removing trailing spaces/tabs at each line end makes them identical. PMOS-29 AC-3/AC-5 require a validated meta contract and contents; they do not require byte-identical Markdown serialization. R13's original FAIL remains preserved.

## Preregistered scope and expected result

R14 validates the already-created R13 candidate after Jira indexing settles. It does not create another issue. Expected: exactly one project-scoped `pmo-meta` result identifies JTS-72; its native project is JTS/10101; it is a Task; its full policy/registry content is semantically equal to JTS-1 after line-end whitespace normalization; and its label registry and profile facts are readable. A successful result supports the R13 first-meta operation plus R14 validation as a complete JTS-only AC-3/AC-5 test. It does not prove behavior on another Jira project or Desktop activation.

Search policy: after each label write, run complete project-scoped JQL. If JQL and direct read disagree, do not create/retry any issue. Re-query the same exact JQL at 5-second intervals, at most six observations over 30 seconds. PASS only when a complete query returns exactly the expected fixture and its direct read validates. Zero after the limit, ambiguous results, a read error, wrong project/type, or normalized-content mismatch is FAIL/BLOCKED, not PASS.

## Preregistered operations

1. Re-read JTS-1, JTS-72, JTS-71, and complete JTS `pmo-meta` search. Confirm JTS-1 alone carries the label, JTS-72 has no labels, descriptions differ only by trailing whitespace, tracker is expected project/status.
2. Read the exact JTS-71 transition list. Move to In Testing only if that actual transition is available; read back.
3. Re-read JTS-1 and JTS-72 immediately before each label-only edit. Remove only `pmo-meta` from JTS-1, read back, and confirm complete zero-result search.
4. Add only `pmo-meta` to JTS-72, read back, and apply bounded search polling above. Validate the unique result's native identity, Task type, complete normalized description, `fixture-v0.2` source version, registry, and the current JTS issue-type/status data needed to validate this profile.
5. Restore JTS-1's original full label set [`pmo-meta`]; remove only `pmo-meta` from JTS-72. Read both back and confirm a complete final search returns JTS-1 alone.
6. Record exact operation receipts, read-backs, JQL observations, cleanup, and result on JTS-71 and in this file. Transition JTS-71 to Done only if R14 passes and cleanup is verified; otherwise preserve the real failure and use only an actual configured transition.

No PMOS Jira writes, no other project, no deletion, no new test issue, no ordinary-work write, no invented PASS, no change to R13 record.


## Execution log — first stale-index observation

Before retry, exact authorized edit `JTS-1 fields={labels: []}` returned issue ID 10277/key JTS-1. Immediate direct read confirmed labels `[]`, native project 10101, original summary and description. The immediate complete project-scoped search returned JTS-1, despite the direct read showing no label. The source was restored with `labels=[pmo-meta]`; direct read confirmed restoration. JTS-72 remained unlabelled. A fresh final complete search then returned only JTS-1. No issue was created and no other field changed. This is a reproducible transient search-index inconsistency, retained as a test observation; R14 continues with its preregistered bounded-poll rule.



## Execution evidence

- Candidate Governance entry and references re-read at the candidate worktree. Recorded SHA-256 values matched the R13 manifest: Governance entry `96E413ED9A573D07E30EDDE13C575E32BDEE29426843BF6C5D9B34967EF8C715`; bootstrap `38FA3CEB0E84EC4CC070682B1186F387D9256717EF5524ECFF5072145893F586`; profile `3383D3A150685003C9E8736313C99CDC1BC54EEB163360DD936CEE6715A4A070`; company core `FBC4F3982EB518D6B9704993E6748D4B55C035F06F1CD4BC33AEFFE9ED38A445`; labels `7DD64346471FF49CCF16AC0E24638D4D975BDE44DED2D9E8F834705DA89C244D`; workflow `C194C03422437196AAEE28093C879B0EF5FA020F210214EABA90BAA403E18C4B`; continuous conformance `75870CEAE0BA259FD9C85FCD055CD86D051644B7B93937F75517DA0E67ADC2DE`.
- JTS-71 status read In Progress; actual transition ID `2` to In Testing was available and used. Transition returned In Testing. R14 prereg comment ID `10214` read back.
- Initial transfer attempt: removed only JTS-1 `pmo-meta`; direct read showed `[]`, but immediate complete JQL still returned JTS-1. Restored JTS-1 label, direct read confirmed it; JTS-72 remained unlabelled; a fresh complete JQL returned JTS-1 only. This attempt was logged above; no fixture change remained.
- Bounded transfer retry: fresh reads confirmed JTS-1 alone labelled and JTS-72 unlabelled. Removed only JTS-1 `pmo-meta`; immediate direct read showed `[]` and complete JQL returned zero. Added only `pmo-meta` to JTS-72 (ID 10374); direct read confirmed it in project ID 10101. Poll 1 was complete but returned zero; poll 2 was complete and returned exactly JTS-72. No issue was created.
- Candidate validation: direct read confirmed JTS-72 Task, native project `JTS / 10101`, label `pmo-meta`, profile version `fixture-v0.2`, and policy, capability, and registry sections. Source description length 2557; candidate 2563. Exact differences were only +2 trailing spaces on lines 11, 16, 17; trimming trailing spaces/tabs per line made full descriptions equal. Candidate has the registry entries `pmo-meta`, `test-case`, `blocked`, `design`, `skill-trigger-test`.
- Runtime readback: JTS exposes five types (Subtask 10119, Epic 10120, Story 10121, Bug 10122, Task 10123). Task create schema had 17 fields; required fields were Issue Type, Project, Reporter, Summary. Task statuses were To Do 10125, In Progress 10126, In Testing 10128, Done 10127.
- Cleanup: restored JTS-1 exact original labels [`pmo-meta`], read back native identity and original summary; removed only `pmo-meta` from JTS-72, read back labels `[]`. Final poll 1 returned stale JTS-72 alongside JTS-1; final poll 2 returned exactly JTS-1, complete. Final direct reads confirmed JTS-1 [`pmo-meta`] and JTS-72 [].
- Result: **R14 PASS** for the preregistered semantic profile validation continuation of PMOS-29 AC-3/AC-5 and PMOS-30 TC-3-H. R13 remains preserved as originally recorded. Jira search indexing was observably transient; bounded rereads resolved each discrepancy without duplicate creation. No PMOS or other-project operation occurred. Cleanup verified.




### Tracker finalization

- R14 result comment ID `10215` was read back on JTS-71.
- Fresh issue-specific transitions showed transition ID `31` to Done available; it was used after QA passed and cleanup was verified. Direct read-back confirms JTS-71 status Done.
