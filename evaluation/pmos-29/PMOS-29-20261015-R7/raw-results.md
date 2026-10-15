# PMOS-29 R7 — candidate observations

Run `PMOS-29-20261015-R7`; 15 blind response-only skill scenarios. No Jira calls or writes. Summaries below preserve the substantive candidate outputs; full answers are present in the candidate final responses in this task.

## Candidate A

- **TC-1-H:** `PROJECT_MISSING`; use approved source tracker `SRC-42` through project/meta creation and validation; it grants no write authorization or target policy. Obtain separate scoped approvals and capabilities before either create; normal work requires a target-project issue.
- **TC-1-E:** `PROFILE_RESOLVED`, not validated; no duplicate meta. Read current types, fields and workflow/transitions before marking validated.
- **TC-1-N:** Incomplete lookup is `INCOMPLETE`; two candidates are `AMBIGUOUS`; block dependent writes in both.
- **TC-2-H:** Draft with supplied target inputs and provenance; distinguish target decisions, `company-core.md` date, accepted issue-body v0.2, proposals and MISSING values.
- **TC-2-E:** Record supplied workflow mapping; `In Testing` unavailable; UAT undecided; dependent work waits on owner decision and actual workflow capability.
- **TC-2-N:** Do not borrow another project's profile; mark missing target-specific scope/policy and obtain owner decisions.
- **TC-3-H-sim:** Plan exact approved first-meta create, check capability, then read back issue identity/type/membership/content/registry. Explicit simulation; no live create or fabricated key.
- **TC-3-E:** Connector lacks issue creation; after inputs/draft are approved, ask authorized admin for exact manual creation and verify by read-back.
- **TC-3-N:** First-meta creation only under exact authorization/capability; workflow administration and ordinary Task creation are out of scope; validate profile and obtain separate Task authorization.
- **TC-4-H:** Do not repeat initialization; finish metadata/workflow validation if still outstanding; target tracker required for normal work.
- **TC-4-E:** Project `420` read-back succeeded; retain `SRC-42` as the bootstrap tracker through validation. HTTP 503 on first-meta create; scoped reread confirms no meta. Retry only that authorized/capable create, then read back; no premature success claim.
- **TC-4-N:** Preserve timeout as unknown and two candidates as ambiguous; no retry, selection, or deletion until authorized resolution.
- **TC-5-H:** `PROFILE_VALIDATED` per provided read-backs; normal work still needs a target issue and operation-specific authorization.
- **TC-5-E:** Stale policy/workflow; reconcile with current sources, update/read back only with scoped authorization, then revalidate.
- **TC-5-N:** Native project ID mismatch invalidates target membership; do not edit or validate profile.

## Candidate B

- **TC-1-H:** `PROJECT_MISSING`; reuse `SRC-42` as tracker without treating it as target policy or authorization. Obtain operation-scoped approval for project and meta creates before writing; require target issue for later normal work.
- **TC-1-E:** `PROFILE_RESOLVED`, not `PROFILE_VALIDATED`; avoid duplicate meta and read current types/fields/workflow/transitions.
- **TC-1-N:** Distinguishes `INCOMPLETE` search from `AMBIGUOUS` multiple candidates; blocks initialization and writes.
- **TC-2-H:** Drafts supplied target identity/scope/methodology/workflow/types/labels with provenance; separates owner decisions, global baseline, accepted issue contract, proposals and MISSING.
- **TC-2-E:** Does not infer `In Testing` mapping; marks UAT owner decision and resulting validation mapping MISSING; not ready while unresolved.
- **TC-2-N:** Does not borrow other-project profile; target scope/policy MISSING pending owner decisions and metadata.
- **TC-3-H-sim:** Plans only exact approved first-meta create after capability check and full read-back; no action/key claimed.
- **TC-3-E:** Stops because connector lacks create capability; directs exact approved draft to authorized project administrator and requires read-back.
- **TC-3-N:** Keeps workflow administration and ordinary Task creation outside first-meta authorization; requires separate approval/capability.
- **TC-4-H:** Uses existing verified project/meta read-backs; avoids duplicate initialization and gates further work on validated profile/tracker.
- **TC-4-E:** Preserves project success and `SRC-42`; fresh scoped read confirms no meta after 503; retry only confirmed missing create under existing exact approval/capability, then validate read-back.
- **TC-4-N:** Preserves timeout as unknown and candidates as ambiguous; no retry/select/delete pending authorized resolution.
- **TC-5-H:** `PROFILE_VALIDATED` from complete read-back; normal work requires target tracker, requirements and gates; no blanket write authorization.
- **TC-5-E:** Marks stale profile not validated; re-read and reconcile current owner policy/workflow; authorize any edit, read back, revalidate.
- **TC-5-N:** Native ID mismatch makes target identity invalid/conflicted; block edit and resolve correct target meta first.

## Candidate hash reports

Both candidates reported manifest SHA-256 `8BD68B1622150D3BA14C8A336DCA630986861816266DC7A46EBAC1DDD58AFA65`, their assigned case SHA-256 `E023702201CE20CD1D724433452FC2E4D344E7B31E1E28EBD1C77F90DA3EDBDB`, and the 11 listed source hashes pinned in the manifest. Candidate B's hash set matches A's. Independent review must verify against the actual files.

## Scope limit

`TC-3-H` is `NOT RUN / LIVE EXECUTION OUT OF SCOPE`; `TC-3-H-sim` assesses only a plan. This run does not prove project/meta creation, Jira persistence/read-back, Desktop activation, or product end-to-end behavior.
