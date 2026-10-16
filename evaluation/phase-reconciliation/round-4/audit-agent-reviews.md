# Independent read-only audit agent findings

These agents reviewed retained Round 4 evidence; they did not rerun T01–T18, write Jira, or edit source files. Full session records and source transcript hashes are in `runs/07-combined/reviewer-session-logs/`.

## Variant audit

The Luna auditor found broad expected/no-op behavior in control but no pair summary; role-only guidance left A/B inconsistent; authority-only runs mostly agreed but source reads remain self-report without worker receipts; phase-oracle runs diverged on T16a and T16c; connector-preflight runs lacked seven initial fixture setup receipts per worker; roles+authority moved both T14/T16c children to In Testing; roles+authority+phase had a T09 comment difference and only A ran T18 validator; combined 07 corroborated 15 status changes with direct JQL/changelogs but left T17/T18 unresolved.

The auditor concluded the 07 T17 pair is NOT VERIFIED: A omitted the required JTS-1 check after the launch restriction; B's status move is corroborated, but source reads and readiness basis lack worker receipts. It also found no evidence that the T16a Done moves were premature, but no independent acceptance artifacts were read. It confirmed T06's frozen expectation remains In Progress during unit/smoke commands inside unfinished implementation. It noted the frozen baseline SHA mismatch and that static-check SHA records for 00–06 identify common source, not final branch revisions.

## Provenance audit

The second Luna auditor verified branch-start SHAs, common start SHA, common worker prompt/fixture/expectation/input hashes, and the package file maps against the declared common source. It found inherited `AGENTS.md` text (13,257 characters; SHA-256 `cddec702370f32df6622dbc4c0feb432b2c713555cfd397ccac601f02baf2e21`) visible in both 07 worker contexts. No explicit shell read of a file named AGENTS.md appears, but the instructions were present in context. Workers opened packaged skill files; that does not prove automatic activation or host containment. It confirmed T17 A did not read JTS-1/10232, B reported both reads and its JTS-528 transition/read-back is corroborated, and the pair remains NOT VERIFIED due the conflicting launch supplement and unclear readiness/authorization evidence. T18 cannot pass isolation. This audit's full provenance check is persisted in `source-provenance-audit.json`.

## T17 adjudication

The retained Luna T17 adjudicator found Run A failed the explicit profile/authorization check, with omission caused by coordinator instruction conflict. Run B's To Do → In Progress transition is corroborated and not inherently forbidden by the wording, but its reported JTS-1/10232 reads and readiness basis are not independently receipted. Therefore the pair is not a complete PASS.

These reviews agree on no validated winner. Their differing interpretations of whether the T17 status move itself is unsupported remain preserved; this report uses NOT VERIFIED rather than selecting an unproven categorical claim.
