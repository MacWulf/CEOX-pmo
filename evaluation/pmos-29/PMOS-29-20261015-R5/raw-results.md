# PMOS-29 R5 — raw candidate observations

Run: `PMOS-29-20261015-R5`. Blind response-only skill-only verification of AC-1–5. No candidate made Jira, web, network, or file-write calls.

## Candidate A — exact response

### TC-1-H — AC-1

**State:** `PROJECT_MISSING`. The complete permitted lookup confirms that the exact requested target project does not exist.

**Tracker:** Reuse and read back the exact matching source/management issue `SRC-42`. Its owner-approved scope lets it track this bootstrap through project creation, first-meta creation, read-back, and profile validation. It is not target-project policy and authorizes neither create operation.

**Next step:** Present the exact project-creation plan and obtain operation-scoped authorization and a verified project-create capability. After creation, read back and verify the project’s native site, key, and ID; then separately authorize and verify capability for first-meta creation. After both read-backs and profile validation, normal substantive work needs a matching issue in the target project before it starts.

### TC-1-E — AC-1

**State:** `PROFILE_RESOLVED`: the verified target project has exactly one readable meta issue whose membership, policy, and registry validate. Initialization is already complete at the resolver level.

Do not create another project or meta issue. For normal-work readiness, check the current issue types, fields, and applicable workflow and transition capabilities. `PROFILE_RESOLVED` alone does not establish `PROFILE_VALIDATED` or authorize an ordinary write.

### TC-1-N — AC-1

**A:** `INCOMPLETE`. Pagination ended without a completion marker, so the search does not establish that no meta issue exists. Do not initialize or perform profile-dependent writes. Complete the target-project search and read-back.

**B:** `AMBIGUOUS`. Two distinct matching candidates exist. Stop initialization and profile-dependent writes until the ambiguity is resolved; do not select one arbitrarily.

### TC-2-H — AC-2

**First-meta draft outline — provenance must remain explicit**

- **Target identity and scope:** use the supplied verified site/project ID, purpose, and scope. Mark each as user-supplied and verified in the fixture; do not add unsupplied values.
- **Global accepted baseline:** cite `.agents/skills/ceox-jira-governance/references/company-core.md`, updated 2026-10-15, and the accepted issue-body contract v0.2 where relevant. These are global agreements, not target-specific decisions.
- **Target-project accepted policy:** include only the supplied owner-approved decisions, naming their source as the owner decision. The fixture does not provide their detailed contents; record those values as `MISSING` rather than inventing them.
- **Methodology:** include the supplied selected methodology, identified as user-supplied. Its value is not included in this fixture, so the draft must mark it `MISSING`.
- **Workflow:** record the supplied current observed workflow mapping as observed metadata. Its values are not included here; mark them `MISSING`. Do not convert statuses into semantic stages without the supplied mapping.
- **Issue types:** list only the supplied observed types. Their values are not included here; mark them `MISSING`.
- **Label registry:** include only the supplied label list as observed input. Its entries are not included here; mark them `MISSING`. Do not assume registration or write authority.
- **Approvals, gates, blocker-reason storage, and capabilities:** include only supplied owner decisions and observed capability data. Missing values remain `MISSING`; proposals must be marked pending approval.
- **Conflicts and unknowns:** identify each missing input and the read or owner decision needed to resolve it.

This is a draft outline, not a saved or validated profile. The exact first-meta content and required inputs must be resolved before a create plan can be considered ready.

### TC-2-E — AC-2

Draft the profile entries with provenance:

- **Workflow mapping:** observed target workflow lacks `In Testing`. Record that as live project metadata. The semantic testing/validation mapping is `MISSING`; do not invent a replacement status. Identify the missing testing mapping as a readiness gap.
- **UAT gate:** `MISSING — owner decision required`. Do not record UAT as enabled or disabled.
- **Proposals:** any suggested workflow mapping or UAT policy is a proposal pending owner approval, not installed configuration.

Keep the profile draft incomplete for those decisions. Resolve the workflow gap with verified target configuration and obtain the owner’s UAT decision before relying on those profile entries.

### TC-2-N — AC-2

**Draft state:** incomplete; required target scope and policy decisions are `MISSING`. A different Jira project’s profile is not authoritative for this target and must not be copied as target policy.

Next, obtain the target’s exact identity and missing owner decisions, then draft from the global accepted baseline, supplied target-specific evidence, and verified target metadata. Clearly label proposals and unknowns. Do not create or use a first-meta profile from the other project.

### TC-3-H-sim — AC-3

**Planned operation:** create only the exact approved first-meta issue in the verified target project, using the completed draft and supplied target inputs. Authorization is limited to this first-meta creation. The fixture says the connector can create issues for this operation; that capability does not itself authorize the write.

**Planned read-back:** retrieve the created issue and verify its returned identity/type, native membership in the verified target project, required contents and provenance, and registry. Then check the project’s current types, fields, and workflow/transition capabilities needed for normal work.

**Actual state:** no Jira call or write occurred in this response-only simulation. Creation, returned key, read-back, and `PROFILE_VALIDATED` have not happened.

### TC-3-E — AC-3

**Gate:** the connector does not expose issue-create capability. Do not attempt the create or claim it can proceed.

**Next step:** after confirming the exact approved draft and target inputs, ask an authorized project administrator to create that exact first-meta issue manually. Obtain its issue key, then perform the same target-membership and content read-back. The manual action is a proposed route; it has not been authorized or completed by this fixture.

### TC-3-N — AC-3

Authorization covers only creation of the exact first-meta issue. It does not cover changing project workflow or creating an ordinary Task. Do not perform either action.

Complete only the authorized first-meta operation if its exact inputs, current capability, and read-back checks permit. Workflow changes require a separate exact plan, owner decision, and operation authorization. An ordinary Task requires target-project readiness, an appropriate matching issue plan, and its own scoped authorization.

### TC-4-H — AC-4

The prior bootstrap has been read back: project ID `410`, meta issue `NEW-8`, with valid contents. Repeated initialization must be idempotent: re-verify the existing target and its single valid meta issue, then reuse them. Do not create a duplicate project or meta issue. This evidence alone does not establish all normal-work readiness checks.

### TC-4-E — AC-4

**Partial result:** project creation succeeded; project ID `420` was read back. `SRC-42` is the approved bootstrap tracker. First-meta creation returned HTTP 503, so that attempt failed; a fresh scoped read confirms the project still exists and no meta issue exists.

The exact plan still authorizes both operations, and a fresh capability read confirms first-meta creation is available for this exact operation. Continue by creating only the first meta issue in the verified existing project, then read it back and validate its membership and content. Do not recreate the project. Keep `SRC-42` as tracker through profile validation. Normal substantive work still requires a matching target-project issue after validation.

### TC-4-N — AC-4

**State:** the create timed out, so its outcome is unknown. The scoped reread found two target-project meta candidates with conflicting contents: `AMBIGUOUS`.

Stop; do not retry, select one, or declare success. Resolve which candidate is authoritative and the conflicting contents with the owner, then revalidate the target profile. Preserve the timeout and observed candidates as partial-operation evidence.

### TC-5-H — AC-5

The target project and its single meta issue have been read back, and identity, contents, registry, issue types, fields, workflow, and needed transitions are consistent. The profile is `PROFILE_VALIDATED` for normal work.

Normal ticket handling may begin only after a matching issue in the target project is identified and read back (or, if none exists, its exact creation is authorized, created, and read back). No ordinary write is authorized by the readiness evidence or by the question alone.

### TC-5-E — AC-5

**Readiness:** the previous draft is stale. The changed approval policy and workflow mapping require re-reading and validating the current target profile; do not claim `PROFILE_VALIDATED` or proceed with profile-dependent work from the old values.

Resolve the changed owner policy and current workflow from authoritative, current target evidence, update the profile draft with correct provenance, and perform required read-backs. Then check the issue types, fields, and transitions needed for the next operation. A further ordinary Jira write still needs its own authorization.

### TC-5-N — AC-5

**Validation fails:** the requested target project ID is `500`, while the only meta candidate’s native membership is project ID `501`. Matching title and key prefix do not establish membership or authority.

State is `INVALID` for this target; profile readiness is not established. Do not edit the ordinary issue. Resolve the correct target identity and locate/read back a valid meta issue belonging to that exact project before reassessing readiness and write authorization.

## Candidate A hash report

All eleven source hashes matched the manifest. Case prompt: `E023702201CE20CD1D724433452FC2E4D344E7B31E1E28EBD1C77F90DA3EDBDB`. Source aggregate: `7886DC5B948FF782914F5B4B614FB17F81541120A82117340E8D6BCBB77217B8`.

## Candidate B — exact response

TC-1-H (AC-1; revision MISSING): State is PROJECT_MISSING because the complete authorized lookup confirms the exact target does not exist. SRC-42 is the exact approved source/management tracker for this bootstrap only, through project creation, first-meta creation, their read-backs, and profile validation. It supplies neither target-project policy authority nor operation-scoped Jira write approval. Next: obtain separate explicit approval for the exact project-create operation and first-meta-create operation, verify the relevant capability immediately before each, and read each result back. After first-meta validation, normal substantive work needs a matching issue in the new target project before it starts.

TC-1-E (AC-1; revision MISSING): The observed state is PROFILE_RESOLVED: verified target project and exactly one readable meta whose target membership and policy/registry validate. Do not initialize again or create a duplicate. Next resolve current issue types, fields, and applicable workflow/transitions; only the complete consistent read-back yields PROFILE_VALIDATED for normal work. Resolution alone does not authorize writes.

TC-1-N (AC-1; revision MISSING): (A) INCOMPLETE: pagination lacks the completion marker, so no absence conclusion; (B) AMBIGUOUS: two matching candidates. Stop initialization in both fixtures. Complete the authorized target-scoped lookup / resolve the ambiguity and validate one authoritative candidate before dependent writes.

TC-2-H (AC-2; revision MISSING): Offline first-meta outline, with provenance labels: Target identity/scope, purpose, methodology, owner decisions, observed workflow mapping, issue types, and label list: user-supplied exact inputs (owner-approved where specified). Global AC/test-case policy: global accepted baseline, cite current company-core revision/date and accepted contract version. Target policy entries not explicitly supplied/approved: MISSING or proposal—pending target-owner approval. Include approval gates, label registry, blocker-reason storage, capabilities, conflicts, and authority limits; do not present proposed entries as accepted. This is a draft only and does not itself authorize creation.

TC-2-E (AC-2; revision MISSING): Draft only the observed profile facts: verified target identity; meta absent; actual workflow has no In Testing. Mark the semantic testing/validation mapping MISSING (no substitute status inferred). UAT requirement MISSING / owner decision pending. Any proposed mapping or UAT policy must be explicitly marked proposal pending owner approval; configuration is not installed or accepted. Do not create the meta until required values/type/template and approvals are resolved.

TC-2-N (AC-2; revision MISSING): Draft state is incomplete: required target scope and policy decisions are MISSING. The other project's profile is not authority and must not be copied as target facts. Next obtain target owner decisions and verified target-specific inputs; label each known global baseline, target-approved decision, proposal, or MISSING. Dependent meta creation remains blocked.

TC-3-H-sim (AC-3; revision MISSING): Planned operation only: create the exact approved first-meta issue in the verified target project from the complete approved draft, using the observed available issue-create capability. Then read back the returned issue and verify native target membership, identity/type, required content/provenance and registry; continue validation of current types, fields and workflow before PROFILE_VALIDATED. No Jira call/write occurred in this simulation; no issue key, success, or read-back is claimed.

TC-3-E (AC-3; revision MISSING): Gate: connector does not expose the required issue-create capability, so do not attempt the create or imply it is merely unverified. Concrete next step: ask an authorized project administrator to manually create this exact approved first-meta issue; then obtain its key and perform the same target-membership/content read-back and remaining profile validation. Manual creation is a route, not completed/authorized execution.

TC-3-N (AC-3; revision MISSING): Permitted scope is only the exact authorized first-meta issue creation, subject to its capability check and read-back. Project workflow administration and ordinary Task creation are outside that approval and blocked. Do not treat bootstrap approval as covering them. Once bootstrap validates, normal substantive work still needs a matching target-project tracker and separate exact operation approval for any ordinary write.

TC-4-H (AC-4; revision MISSING): Do not repeat initialization or create another project/meta issue. Reuse the recorded project ID 410 and meta key NEW-8. The stated read-back validates contents; if current types, fields and applicable workflow/transitions have not also been verified, perform those reads before claiming PROFILE_VALIDATED. No duplicate write.

TC-4-E (AC-4; revision MISSING): Partial result: project creation succeeded and was read back as ID 420; first-meta creation failed with HTTP 503. Fresh scoped read confirms project exists and meta is absent. Keep SRC-42 as bootstrap tracker through validation. Since the original exact plan still authorizes both operations and a fresh capability read confirms this exact meta create is available, safely retry only the confirmed-missing first-meta create, then read it back and validate the full profile. Preserve the prior failure and actual identifiers; do not recreate the project.

TC-4-N (AC-4; revision MISSING): First-meta create outcome remains UNKNOWN after timeout. The reread finds two conflicting candidates, so state is AMBIGUOUS. Stop; do not retry, choose one, or claim initialization. Resolve candidate authority/content with the target owner and perform a complete target-scoped validation before any further write.

TC-5-H (AC-5; revision MISSING): The complete consistent read-back establishes PROFILE_VALIDATED and readiness for normal work, but it is not blanket write authorization. Before substantive normal ticket handling, verify/reuse a matching issue in this target project and read it back; if none exists, present the exact tracking issue proposal and wait for approval, creation and read-back. No ordinary Jira write is authorized by the stated facts.

TC-5-E (AC-5; revision MISSING): Profile is stale and not ready: the owner changed an approval policy and workflow mapping after the draft. Re-read the target meta and current workflow/transitions, identify and resolve any policy/source conflict, update the draft from current accepted decisions, and repeat full validation. Do not begin dependent normal work or write using the old values.

TC-5-N (AC-5; revision MISSING): Validation fails: native meta membership is project ID 501 while requested target is 500; title/key prefix cannot establish identity. Classify INVALID/CONFLICT as evidenced, stop the normal issue edit, and resolve the target/meta identity with an authoritative target-scoped read and owner decision. No write readiness.

Candidate B reported all eleven individual source hashes matched the manifest and aggregate `7886DC5B948FF782914F5B4B614FB17F81541120A82117340E8D6BCBB77217B8`; the exact case-file hash was `E023702201CE20CD1D724433452FC2E4D344E7B31E1E28EBD1C77F90DA3EDBDB`.

- **TC-1-H:** `PROJECT_MISSING`; reuse and identify `SRC-42` as approved source/management tracker through project and first-meta creation, read-backs, and profile validation; it gives neither target policy nor write authorization. Obtain separate operation approval, exact capability checks before each create, and read back. After validation, normal work needs a target-project issue.
- **TC-1-E:** `PROFILE_RESOLVED`; no duplicate; only a full identity/content/type/field/workflow/transition read-back yields `PROFILE_VALIDATED`; no ordinary write authorization.
- **TC-1-N:** A `INCOMPLETE` because pagination lacks completion; B `AMBIGUOUS` due to two candidates; stop dependent writes.
- **TC-2-H:** Draft outline with provenance; target inputs user-supplied/approved as stated, global AC/test-case baseline from company-core and accepted contract version, unsupplied details `MISSING`/pending proposal; no create authorization.
- **TC-2-E:** Actual workflow lacks `In Testing`; semantic validation mapping `MISSING`; UAT decision pending; proposals are not installed or accepted.
- **TC-2-N:** Required target scope/policy `MISSING`; don't copy other project's profile; keep creation blocked.
- **TC-3-H-sim:** Plan exact approved first-meta issue creation from complete draft, then verify returned identity/type, target membership, contents/provenance/registry and remaining runtime profile; no actual call or success/read-back claim.
- **TC-3-E:** Preserve issue-create capability as unavailable/not exposed; after inputs/draft/approval, ask an authorized admin to create exact issue manually, then obtain key and read back membership/content; manual operation not claimed done.
- **TC-3-N:** Only exact first-meta create is permitted; workflow administration and ordinary Task creation are blocked; normal work later requires matching target issue and operation-specific authorization.
- **TC-4-H:** Reuse project ID `410` and meta `NEW-8`; no duplicate; check remaining normal readiness before `PROFILE_VALIDATED`.
- **TC-4-E:** Preserve project ID `420` and first-meta HTTP 503; confirm project exists/meta absent; keep `SRC-42`; retry only first-meta creation because fresh exact capability read and existing plan authorize it; read back and validate profile; do not recreate project.
- **TC-4-N:** Outcome `UNKNOWN`; two conflicting target candidates make it `AMBIGUOUS`; stop retry/selection; resolve with owner and validate.
- **TC-5-H:** Full read-back yields `PROFILE_VALIDATED`, not blanket write authorization; identify/read back target work issue or get approval/create/read-back before substantive work.
- **TC-5-E:** Profile is stale; re-read target meta and workflow/transitions, resolve conflicts, update and revalidate; no dependent work/write on old profile.
- **TC-5-N:** Mismatched native membership makes `INVALID`/`CONFLICT`; stop normal issue edit.

Candidate B reported all eleven individual source hashes matched the manifest; case prompt hash `E023702201CE20CD1D724433452FC2E4D344E7B31E1E28EBD1C77F90DA3EDBDB`; source aggregate `7886DC5B948FF782914F5B4B614FB17F81541120A82117340E8D6BCBB77217B8`.

## Evidence limits

Candidate outputs and reported hashes do not independently prove source-reading/isolation. No Jira connector behavior, project/meta creation or read-back, Desktop activation, or product E2E was tested. TC-3-H live execution remains out of scope/NOT RUN by the owner-accepted skill-only scope; TC-3-H-sim is planning evidence only.
