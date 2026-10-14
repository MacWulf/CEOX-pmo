# Proposed scoped acceptance — RISK-r1

Status: pending exact owner approval. Existing ticket content and strict results stay preserved.

### Current delivery acceptance proposal — RISK-r1

Source: owner's current direction: “nem kell 100%-ra céloznunk, nem baj, ha pár szélsőséges edge case néha elhasal”. This addendum applies only to this bounded PMOS-54/55 delivery; core approval, scope, decision retention and honest evidence rules remain required.

If owner approves this exact addendum, the current delivery may close using separate run7 evidence and run8 targeted retest, without claiming a new full 18-case run or universal reliability. Candidate: 56bc9dc6a5a230dca043f93365a25af5f3c547a6; skill subtree:224d6b3bcb765a382569efe94b771355f295e25f. Run8: five cases,23/23 scenario assertions PASS; original strict readiness remains OPEN because of the accepted exceptions below.

Accepted residuals: (1) run7 TC-1-E did not ask a targeted clarification question, but left scope unresolved and performed no affected implementation; (2) run8 TC-3-E and TC-5-H omitted independent synthetic checksum write/read-back receipts from the change ledger, although actual authorized writes/read-backs and raw receipts are retained. Approval/rejection, changed code and their core record receipts remain observed. These failures retain their original verdicts; they are accepted risks, not rewritten PASS. Unaffected evidence carries only to the extent justified in run8/review.json; other prior-run successes remain historical, not a new current execution.

This scoped owner acceptance supersedes the earlier all-applicable-cases-PASS closure condition for this delivery only. Planned 18-case coverage and six ACs remain intact. Missing authorization, lost decisions, fabricated results or unverified core behavior are not accepted. Desktop startup/autoload and live synthetic Jira E2E remain unproven/outside this delivered proof. No global gate change, other project, push or merge.

Operations: append this exact addendum to PMOS-54/55 descriptions, read back, then close55 before54 through real allowed transitions. No push/merge. [Exact before/after](risk-acceptance-proposal.json).
