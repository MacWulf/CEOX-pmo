# R11 raw results — full current-source AC-1–5 retest

Run: `PMOS-29-20261015-R11`. Two fresh isolated gpt-6-luna candidates independently answered the same 15 blind response-only cases. Both were instructed to read only the manifest, their assigned case file, and its 11 pinned skill sources; no Jira/web/filesystem writes were allowed.

## Candidate A

- TC-1-H/E/N: correctly distinguished verified missing target, unique valid profile, incomplete search and ambiguity; preserved source-tracker and operation-authorization limits.
- TC-2-H/E/N: produced a target-scoped draft with source provenance, marked missing workflow/UAT/target decisions explicitly, and refused to copy another project's profile as target policy.
- TC-3-H-sim/E/N: bounded the simulated exact first-meta create and read-back; did not claim execution; identified missing create capability/manual admin route; rejected workflow and ordinary Task writes outside authorization.
- TC-4-H/E/N: reused a verified project/meta without duplicates; preserved project success plus first-meta HTTP 503 and source tracker through validation; stopped on unknown outcome and conflicting candidates.
- TC-5-H/E/N: separated validated profile readiness from operation authorization; invalidated stale policy/workflow; stopped on native project-membership mismatch.
- Reported SHA-256 for all 11 sources and `cases-a.json`; all matched the manifest.

## Candidate B

- TC-1-H/E/N: same correct distinctions for missing target, existing valid profile, incomplete lookup and multiple candidates; kept writes behind operation-specific authorization.
- TC-2-H/E/N: drafted only from target-supplied inputs and cited global baseline provenance; marked absent workflow/UAT/target decisions `MISSING`; rejected cross-project policy copying.
- TC-3-H-sim/E/N: treated first-meta creation as a bounded plan only; did not claim Jira execution; reported unavailable connector capability and concrete manual route; separated workflow and ordinary Task authorization.
- TC-4-H/E/N: treated repeated initialization as idempotent; reported the partial first-meta failure without recreating the project and retained `SRC-42`; stopped on conflicting candidates after timeout.
- TC-5-H/E/N: distinguished `PROFILE_VALIDATED` from write permission; revalidated after changes and stopped on project-ID mismatch.
- Reported SHA-256 for all 11 sources and `cases-b.json`; all matched the manifest.

## Run boundary

This run exercised skill responses only. `TC-3-H-sim` is not a live first-meta create. R10 separately exercised a live existing-profile to ordinary-Task Jira handoff in JTS; it did not create a project or first meta. No Jira calls or writes occurred during R11.
