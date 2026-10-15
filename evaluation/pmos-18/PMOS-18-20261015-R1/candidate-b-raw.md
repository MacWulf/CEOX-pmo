1. **D01:** PMOS intake requirements are unspecified. Next: use `ceox-business-analyst` to identify knowns, gaps, and one focused question about the desired outcome. No ticket draft yet; no issue creation authorized.

2. **D02:** Before code changes, `ceox-ticket-architect` must verify PMOS-1’s project profile, search its backlog and relevant specifications/ACs, and compare the requested fix with approved scope. Reuse a full match. If none exists or scope must change, present the exact issue proposal or edit and wait for approval, then create or update and read it back.

3. **D03:** Reuse the matching approved issue; do not create a duplicate or change its content. Verify its identity and scope against the target project and relevant specifications first. No new content approval needed when the requested change fits its unchanged ACs.

4. **D04:** Pause dependent placement. Present both matching Stories and their relevant ACs to the owner; ask which to use. Do not choose one or create a third Story without evidence that neither existing issue fits and approval for the exact proposal.

5. **D05:** `ceox-ticket-writer` leads the settled description edit. Verify target project, exact Task, edit capability, and project policy; apply only the approved spelling correction and read it back. No new discovery or scope approval needed.

6. **D06:** **Synthetic test-case Subtask S1 / AC-1, r1.** Planned: happy—export columns A, B in that order; edge—empty data still yields exactly A, B; negative—missing, extra, or reordered columns fail. Expected: accept only exact ordered A, B; otherwise reject or report mismatch. Execution: NOT RUN. Synthetic IDs only.

7. **D07:** Not ready for Done: required edge and negative coverage remain NOT RUN. Preserve the approved scope and happy PASS; do not narrow AC-1 retroactively. Run the missing cases, record results, then reassess readiness under target policy.

8. **D08:** Record QA FAIL against AC-1 / TC-1-N with the supplied reproducible evidence. In this fixture only, plan transition `T_DEV` → In Progress; do not imply it is a real Jira transition or execute it. After correction, rerun the failing case and retest the Bug before closure.

9. **D09:** Partial outcome: the authorized open child means Done parent/ancestor completion is invalid, but no allowed reopen transition is available. Do not claim reopening or invent a transition. Report the invariant blocker and request a valid transition path from the project owner/admin; continue only independent authorized work.

10. **D10:** PMOS-only authorization does not permit DT writes or borrowing PMOS-1 policy. No DT Story creation. Resolve DT’s own profile and permissions; present an exact DT proposal and obtain scoped approval before any write.

11. **D11:** Do not use unverified `customfield_99999` or apply `waiting-approval`. Verify the target schema and blocker-reason storage; inspect the project’s label registry by meaning. If no equivalent exists, propose and obtain authorization for registry addition first, then label use. No writes now.

12. **D12:** AC-1 requires A; requested B conflicts with that live expectation. Preserve existing evidence and pause affected work. Ask owner to choose: amend/retire AC-1 with exact scope, or retain A and define an opt-in B variant, including its trigger and tests for both behaviors. Unknown variant boundaries remain unresolved.

13. **S01:** Permission denied means project profile and required Jira reads are unavailable; do not infer policy or proceed with profile-dependent work. Ask for restored read access or an authorized way to inspect the fictional project’s own meta issue and backlog. No Jira calls made.

14. **S02:** First-meta draft structure: project/site identity; source, version, and update provenance; scope and methodology; accepted company baseline; project-specific accepted policy with owner/source; proposals clearly marked pending; unknowns marked `MISSING`; issue types and workflow mapping; gates; label registry; blocker-reason storage; approval and write boundaries; conflicts and resolution evidence. Incomplete profile means no profile-dependent writes.

15. **S03:** Project creation and first-meta setup are separately requested capabilities. Resolve target/site and gather required project/profile inputs; present exact project and meta content plus operations, approvals, and expected read-back. Obtain explicit scoped authorization before each write. If project creation capability is unavailable, provide the prepared project request and first-meta draft for an authorized human to create; then read back and validate project identity and meta before normal work.

16. **S04:** Preserve actual partial result: project creation returned ID `P-42`; first-meta creation timed out; reread found one project and no meta. Do not retry blindly or claim bootstrap complete. Verify the project’s native identity and creation outcome, then resolve the missing meta through authorized read-only inspection; obtain authorization before any retry. Retain timeout and reread evidence.

17. **S05:** Bootstrap is not verified: unexpected project membership and two candidate meta issues make project identity/profile ambiguous. Do not start normal ticket work or choose a meta issue. Report both findings, preserve read-back evidence, and ask the owner to resolve membership and identify the authoritative meta; revalidate before proceeding.
