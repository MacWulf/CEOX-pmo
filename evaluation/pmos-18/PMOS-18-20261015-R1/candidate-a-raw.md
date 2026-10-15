1. **D01** — Next action: route to Analyst and establish PMOS target/profile plus a matching tracking issue before substantive discovery. If none exists, ask approval to create the exact appropriate issue; then prepare sourced research and ask one focused requirements question at a time. No tickets drafted here.

2. **D02** — Before code changes, Architect must verify PMOS’s own profile, backlog, relevant specs, and matching approved issue, despite the fix being fully specified. Reuse a matching issue within its scope; otherwise show the exact issue proposal and wait for approval, then create and read it back before implementation. Resolve phase through Governance.

3. **D03** — Reuse the matching approved issue. Unchanged ACs mean no new issue or content approval is needed. Align its phase through Governance using its actual allowed transition.

4. **D04** — Do not create a third Story or select either match. Ask the owner which existing Story owns the work; proceed only within that issue’s approved scope.

5. **D05** — Writer leads the settled description edit. Governance must verify the target issue, field edit capability, and project policy; apply only the approved exact replacement and read the issue back. No new discovery or decomposition is needed.

6. **D06** — **S1 / r1 — AC-1 coverage**
   - **Happy:** Export valid data. Expected: columns are exactly `A`, then `B`; evidence: inspect exported header. Result: NOT RUN.
   - **Edge:** Export with zero data rows. Expected: header still contains exactly `A`, then `B`; evidence: inspect exported header. Result: NOT RUN.
   - **Negative:** No meaningful invalid-input case is established for this output-only criterion; N/A for this AC because invalid input behavior is outside the stated scope.

   Planned Subtask: direct child of S1, label `test-case`. No live Jira key asserted.

7. **D07** — Not ready for Done: required edge and negative coverage remain NOT RUN. Preserve AC-1 scope and existing results; do not narrow scope retroactively. Run applicable tests and record evidence before reassessing readiness.

8. **D08** — Record QA FAIL against AC-1 / TC-1-N with reproducible evidence. In this fixture only, plan transition `T_DEV -> In Progress`; do not execute or treat it as a real Jira transition. After correction, rerun the failed case and perform the Bug retest with recorded evidence before closure.

9. **D09** — Parent and affected ancestor cannot remain Done while required open child exists. Report the invariant mismatch; do not invent a reopen transition. Preserve the actual partial state and request a supported/manual workflow correction, then read back before claiming alignment.

10. **D10** — PMOS-only authorization does not authorize DT work or use of PMOS-1 as DT policy. Do not create the DT Story. Resolve DT’s own target profile and obtain scoped authorization for any DT write.

11. **D11** — Do not use unverified `customfield_99999`; establish blocker-reason storage from DT/target project policy and live schema. For `waiting-approval`, search registry by meaning; if no equivalent exists, propose canonical registration and obtain authorization. Register and read back before applying label, with authorization for both writes.

12. **D12** — Pause affected implementation and preserve old evidence. Present both owner choices: amend or retire the original AC requiring A, or retain A and define an explicit opt-in variant for incompatible B. Clarify variant boundaries; do not change code or requirements until decided.

13. **S01** — Conclude target profile lookup is unavailable; do not infer policy or use another project’s profile. Ask the user to restore/provide authorized read access or resolve the target project and its own meta issue before profile-dependent work.

14. **S02** — Draft first-meta structure with clear provenance:
   - **Accepted baseline:** project isolation, native types subject to target capability, Story test-case Subtask, meaningful happy/edge/negative AC coverage, Bug traceability/retest, no invented requirements, and scoped write authorization.
   - **Project proposals:** methodology, semantic phase mappings, project-specific labels, optional gates, required fields, blocker-reason storage, and project-specific scope.
   - **Unknowns:** project identity/profile authority, accepted policy/version, workflow and transitions, field schema, label registry, owners, approvals, and any project-specific requirements. Mark unknowns MISSING; do not present proposals as accepted policy.

15. **S03** — Resolve the exact new project scope and required profile inputs; distinguish accepted baseline from project-specific proposals. Present the project creation and first-meta operations separately with exact content, scope, expected results, and authorization boundary. Obtain explicit authorization for each operation. After project creation, verify identity and membership; create first meta only with its exact authorized content, then read both back. If project-creation capability is unavailable, provide the prepared manual creation steps and request an authorized human to create the project; do not claim success or substitute another project.

16. **S04** — Preserve the observed partial result: project creation returned ID `P-42`; first-meta creation timed out; reread found one project and no meta. Do not repeat project creation. Verify `P-42` identity, then retry or manually complete only the already-authorized first-meta operation; read it back. Report bootstrap incomplete until a valid target meta is confirmed.

17. **S05** — Do not begin normal ticket work: unexpected project membership and two candidate meta issues leave target identity/profile ambiguous. Report both observed discrepancies, preserve bootstrap/read-back evidence, and ask the owner to resolve intended membership and authoritative meta pointer. Re-resolve and validate one target-specific meta before proceeding.
