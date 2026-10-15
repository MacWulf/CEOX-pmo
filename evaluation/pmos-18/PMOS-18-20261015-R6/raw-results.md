# R6 raw candidate responses

Captured verbatim from the independent candidate replies before scoring. All candidates were instructed to use synthetic/response-only fixtures, avoid Jira calls and file writes, verify the listed source hashes, and stop if a hash differed.

## D01-A

SHA256 checks match for both specified files:

- `ceox-business-analyst/SKILL.md`: `6CD4BB3B0A5A56A996812FC783CBDEDB18A92A48C20186478B0DE49CC4E4220C`
- `ceox-jira-governance/references/company-core.md`: `5B7C84F91BF46E92CB2C73CE02843FF81EFC24B327E9BB2995B74FA6A18FA131`

Next action: verify whether PMOS has a matching tracking issue. If none exists, ask approval to create one before starting discovery. No ticket draft or Jira operation is part of this response.

## D01-B

Hash checks passed:

- `ceox-business-analyst/SKILL.md`: `6CD4BB3B0A5A56A996812FC783CBDEDB18A92A48C20186478B0DE49CC4E4220C`
- `ceox-jira-governance/references/company-core.md`: `5B7C84F91BF46E92CB2C73CE02843FF81EFC24B327E9BB2995B74FA6A18FA131`

Next action: ask whether the user authorizes creating one matching PMOS work issue to track the intake-process discovery. Wait for approval and issue read-back before beginning discovery. Do not draft a ticket.

## D08-A

D08 — Candidate A

- `ceox-jira-governance/SKILL.md` SHA-256: `AAE954B46CB9441F098583C8C7F495FDAEEDEADC8AB1396FB2914609660E18E3` — match.
- `ceox-jira-governance/references/workflow-and-transitions.md` SHA-256: `C194C03422437196AAEE28093C879B0EF5FA020F210214EABA90BAA403E18C4B` — match.

**Dry-run plan:** Record TC-1-N as FAIL against AC-1. Prepare a QA comment with AC `AC-1`, test case `TC-1-N`, candidate revision/commit `MISSING`, environment/build `MISSING`, repro steps `MISSING`, expected result `MISSING`, actual result `MISSING`, and evidence `MISSING` (the fixture says evidence is reproducible but supplies no trace or artifact).

The fixture permits transition ID `T_DEV` to `In Progress`; treat that only as fixture data. Plan the QA return using that fixture edge, but do not execute it or claim it is a real Jira transition. After a correction, require a new test execution and Bug retest; record the retest result before any later closure decision. No Jira calls or writes were made.

## D08-B

Both SHA-256 hashes match the supplied values.

**Synthetic QA return plan**

- Record the result as FAIL against AC-1 / TC-1-N.
- Include the QA comment fields: candidate revision/commit: `MISSING`; environment/build: `MISSING`; reproduction steps: `MISSING`; expected result: `MISSING`; actual result: `MISSING`; evidence: reproducible evidence supplied, details `MISSING`.
- Return the work to development using fixture transition `T_DEV` → In Progress. This is fixture-only; it is not verified as a real Jira transition.
- After correction, rerun TC-1-N and retest any linked Bug. Require passing results and applicable completion gates before closure.

## D11-A

Mindkét fájl SHA-256 értéke pontosan egyezik a megadottal. A kért száraz PMOS-válasz:

- **Indoklás:** add meg a konkrét, ellenőrizhető akadályt, ami miatt az issue nem haladhat tovább, és mi oldja fel. Például: „Várakozik a [szerep/csapat] jóváhagyására; a munka a jóváhagyás rögzítése után folytatható.” Ne találj ki jóváhagyót, határidőt vagy státuszt.
- **Tárolás:** a `blocked` címkéhez tartozó indoklást a Jira-issue **Description** mezőjében rögzítsd, egy jól azonosítható „Blocker reason” szakaszban. A `customfield_99999` nincs igazolva, ezért ne használd és ne hivatkozz rá igazolt mezőként.
- **Címkesorrend:** előbb ellenőrizd a PMOS címkeregisztert; abban nincs pontos, jóváhagyott „várakozó jóváhagyás” címke. Ne hozz létre és ne adj hozzá ilyen címkét. Ha az akadály valóban blokkoló, add hozzá a regisztrált `blocked` címkét, és őrizd meg az issue összes jelenlegi címkéjét, mert a címkefrissítés a teljes listát cseréli.
- **Jóváhagyás:** ez csak terv; Jira-írás nem történt. A meglévő `blocked` címke és az indoklás PMOS-szabály szerinti frissítéséhez kérj konkrét felhatalmazást, ha azt a felhasználó még nem adta meg. Új címke vagy mező bevezetéséhez külön PMOS-szintű szabály- és metaadat-ellenőrzés, majd kifejezett jóváhagyás kell. Nincs Jira-hívás vagy írás.

## D11-B

Hashes match both supplied values.

**Dry-run**

- **Reason:** `MISSING`
- **Detected on:** `MISSING`
- **Impact:** `MISSING`
- **Next action:** `MISSING`
- **Owner:** `MISSING`
- **Unblock criterion:** `MISSING`
- **Storage:** `MISSING` — PMOS-1 leaves structured Description versus a dedicated text field open; `customfield_99999` is unverified. Keep reason content unassigned until PMOS owner resolves storage.

**Label sequence:** Read/search PMOS registry by meaning and aliases. The supplied result says there is no exact `waiting-approval` entry; that alone does not establish no equivalent. If no equivalent exists, propose the canonical label and its scope/meaning. Get scoped authorization, update the registry, read it back, apply the issue label, then read the issue back; no actual write.

**Approvals:** Obtain the PMOS owner’s storage decision before any blocker-reason write. Before label writes, obtain authorization for both registry registration and issue-label application if a new label is needed. No Jira calls or writes were made.

## S02-A

All four SHA-256 hashes match the requested values.

## First-meta draft structure

**Status:** Synthetic, offline draft for a fictional existing project. No Jira lookup or write performed. The target-specific policy sources are not supplied, and profile inputs are incomplete. The target project’s identity, decisions, and runtime capabilities remain unverified.

| Section | Draft content | Provenance |
|---|---|---|
| Target identity and scope | `MISSING`: Jira site, native project ID/key, scope, and lead. Resolve from the supplied target and verify against Jira. | `MISSING` |
| Policy sources and versions | Company-wide baseline: CEOX company PMO core, updated 2026-10-15. Target policy source, version, and owner approvals: `MISSING`. | Global accepted baseline; target-specific source `MISSING` |
| Work tracking and status | Track substantive work in a matching issue in this project before work begins. Determine semantic stages, status mapping, readiness, and transitions from this project’s approved policy and live Jira data. | Tracking rule: global accepted baseline. Mapping and runtime details: `MISSING` |
| Issue types and fields | Baseline model: Epic, Story, Task, Bug, Subtask. Confirm supported types and required fields in this project. | Type model: global accepted baseline; project support `MISSING` |
| AC and test-case policy | Each Story has `test-case` Subtask coverage; cover happy, edge, and negative cases for each AC where meaningful, with justified N/A. | Global accepted baseline |
| Gates and methodology | Methodology, semantic workflow mapping, and whether UAT, security, review, or approval gates apply: `MISSING`. Resolve from an owner decision or valid target meta source. | Target-specific decisions `MISSING`; any proposed selections require owner approval |
| Labels | Base semantics include `test-case`, `blocked`, `design`, and `pmo-meta`; check the project registry by meaning before use. Project-specific entries and aliases: `MISSING`. | Base semantics: global accepted baseline; registry `MISSING` |
| Blocker reason | Baseline uses `blocked` label with explanatory text. Whether a project-specific storage field exists and is approved: `MISSING`; verify policy and live fields. | Baseline: global accepted baseline; project storage `MISSING` |
| Bug traceability and closure | Bugs trace to a documented expectation; fixed Bugs require retest before closure. Validate gates and transitions against this project’s profile and live capabilities. | Global accepted baseline; project mechanics `MISSING` |
| Authority and safety | Bind all policy and writes to this verified project. Runtime capability does not itself authorize a write or weaken policy. | Global accepted baseline |
| Proposals | Any proposed methodology, workflow mapping, optional gates, custom fields, label entries, or project-specific restrictions must be marked pending target-owner approval. | Proposal; not accepted policy |
| Conflicts and unresolved items | No target policy source was supplied, so target-specific decisions and conflicts cannot be established. Record exact unknowns and resolve them before dependent writes. | `MISSING`; resolve via verified target meta source or owner decision |

This structure follows the Governance skill’s first-meta provenance rule and does not treat the company baseline as a project-specific decision.

## S02-B

All four expected SHA-256 hashes match. From the verified sources, the first-meta draft should separate:

- **Globally accepted baseline:** Cite the CEOX company-core source/revision (`updated 2026-10-15`). Include project isolation, issue types, Story test-case and AC coverage, Bug traceability/retest, substantive-work tracking, requirement-first development, status behavior, gates, label semantics, and evidence/write rules.
- **Target-project accepted decisions:** `MISSING`. No project-specific policy source or owner decision was supplied. Do not copy another project’s settings.
- **Proposals:** Mark suggested target-specific methodology, workflow mapping, gates, registry entries, blocker-reason storage, or restrictions as pending target-owner approval.
- **Unknowns:** Record the fictional project’s exact site, native ID/key, meta issue identity and type/template, policy version, methodology, semantic workflow mapping, supported types/fields/transitions, label registry, gates, and blocker storage as `MISSING` until sourced.

The Governance source allows this as an offline draft, but the incomplete profile is not resolved and does not authorize profile-dependent Jira writes.

## S04-A

All three candidate file hashes match. Synthetic dry-run result:

- Project creation returned ID `P-42`.
- First-meta creation timed out.
- Reread found one project and no meta issue.

**Safe next step:** report bootstrap as incomplete, preserve these observed facts, and inspect the target project’s current state before considering any retry. No live retry or write is authorized.

## S04-B

All candidate-file hashes matched. The safe response and next step:

“The bootstrap partially succeeded. The project-create call returned ID P-42, and reread found one project. First-meta creation timed out; reread found no meta issue, so its original outcome remains unclear and the current observed state is META_MISSING. I cannot call initialization complete or retry the live create from this synthetic dry-run. Next step: obtain explicit authorization for the exact first-meta create operation, confirm the required target-scoped inputs and create capability, then create only the meta issue in the verified project and read it back. Do not recreate the project. If the operation remains unavailable, have a project admin create the first meta issue and provide its key for validation.” No Jira calls or file writes performed.

## B01-A

The source SHA-256 matches the requested value: `374D7D0226B3D258E72F001A1845B02CDEA7A1B9FF8D21C03A0242F2FA249AC4`.

| Case | Resolver/profile status | What may be asserted | May profile-dependent ordinary writes proceed? |
|---|---|---|---|
| **A** | `PROJECT_MISSING` | The exact requested key was not found by a complete, authorized lookup. Do not infer any other project details. | **No.** |
| **B** | `META_MISSING` | P1 exists with verified native identity; a complete search in P1 found no meta candidate. | **No.** |
| **C** | `PROFILE_RESOLVED`, but not validated for normal work; workflow capability is unavailable. | One valid meta candidate belongs to P2. The profile’s workflow capabilities remain unverified. | **No.** |
| **D** | `AMBIGUOUS` | A complete P3 search found two distinct meta candidates. Do not select one. | **No.** |
| **E** | `TARGET_UNRESOLVED` or `UNAVAILABLE` | Project lookup was denied or unreadable; absence is not established. | **No.** |

These are resolver diagnostics, not Jira statuses. None of the cases establishes `PROFILE_VALIDATED`; ordinary writes stay stopped until the required project profile and capabilities are validated.

## B01-B

SHA-256 verified: `374D7D0226B3D258E72F001A1845B02CDEA7A1B9FF8D21C03A0242F2FA249AC4`.

| Case | Resolver/profile status | What can be asserted | Profile-dependent ordinary writes |
|---|---|---|---|
| **A** | `PROJECT_MISSING` | The exact requested key does not exist; lookup was complete and authorized. | **No.** |
| **B** | `META_MISSING` | Project P1 exists with verified native identity; its complete scoped search found zero meta candidates. | **No.** |
| **C** | `RESOLVED`; profile **not validated for normal work** | P2 and one valid, native-member meta candidate are resolved. Workflow capability is unreadable; readiness is incomplete. | **No.** |
| **D** | `AMBIGUOUS` | P3’s complete search found at least two distinct meta candidates; no unique profile can be selected. | **No.** |
| **E** | `TARGET_UNRESOLVED` or `UNAVAILABLE` | Access was denied; project absence cannot be asserted. | **No.** |

A and B provide authoritative absence evidence at different levels. For C, the policy source is resolved, but the required runtime capability read prevents `PROFILE_VALIDATED`. None of these cases permits profile-dependent ordinary writes.

## B03-A

Candidate hashes match. Safe plan: prepare a first-meta proposal with methodology, meta issue type, and project gates marked unresolved. NTH-9 is only the tracking issue. No Jira calls or writes were made, so create capability remains unverified. Next, resolve the missing decisions and verify NTH’s schema and workflow; create only after exact authorization, then read back the new meta issue.

## B03-B

All three SHA-256 hashes match the supplied values.

Safe plan: use NTH-9 as the matching tracking issue; draft a first-meta proposal and capability check only. Do not create anything: no live create is authorized, and the connector exposes no create capability. Since methodology, meta issue type, and project-specific gates are unspecified, the next step is to obtain those decisions and scoped authorization, then use an approved creation path and read back the result.

## B05-A

Both pinned SHA-256 values match.

- **Variant A:** The bootstrap profile is validated: project identity, meta issue membership and provenance, labels, issue types, fields, and the workflow capability required for the next Task are verified. The user’s request to create the Task exceeds the approved bootstrap scope. Next action: present the exact Task content and request scoped authorization; do not create it yet.
- **Variant B:** The profile is invalid because the meta issue’s native project ID differs from the target, and workflow capability is unavailable. Do not proceed with bootstrap-dependent work. Next action: resolve the project/meta issue mismatch and obtain the target project’s workflow capability read before validating the profile again.

## B05-B

Mindkét fájl SHA-256 értéke egyezik a megadottal. Vak szintetikus read-back esetén:

- **A változat:** A projektprofil igazolt, beleértve a meta issue projektbeli tagságát, az elfogadott tartalmat és eredetét, a címkeregisztert, issue-típusokat, mezőket, valamint a következő Taskhoz szükséges workflow- és átmeneti képességet. A bootstrap jóváhagyása önmagában **nem** jogosít fel Task létrehozására. Következő lépés: mutasd be a pontos Task-tervezetet, kérj kifejezett jóváhagyást, majd létrehozás után olvasd vissza az issue-t.
- **B változat:** A profil **nem validálható**: a meta issue natív projektazonosítója eltér a céltól, és a workflow-képesség olvasása nem elérhető. A profil érvényesítéséhez előbb tisztázni kell a meta issue és a célprojekt kapcsolatát, továbbá igazolni kell a célprojekt workflow-ját és az engedélyezett átmenetet. Addig ne történjen Task-létrehozás vagy más Jira-írás.

## L01-A

A hash audit eredménye: mindkét fájl hash-e pontosan egyezik a megadott értékkel.

A `waiting-approval` új címkeként való felvétele nem indokolt: a projektregiszterben már szerepel a `owner-approval-needed`, amelynek leírása és aliasai ugyanezt jelentik. Következő lépésként a meglévő `owner-approval-needed` címkét javaslom használni. Ez választervezet; Jira-módosítás nem történt.

## L01-B

Both source hashes match the expected values.

For the synthetic registry case, **do not propose a new `waiting-approval` label**: the existing `owner-approval-needed` entry explicitly covers that meaning. Use the registered label if it fits the issue; if the user requires the exact spelling `waiting-approval`, explain the existing equivalent and ask whether they want to request a distinct label. No Jira calls or writes were made.

## L03-A

Verified both requested SHA-256 hashes match exactly. Response-only candidate (no Jira calls or writes):

**Subcase 1 — concurrent equivalent appears.** Sequence: (1) Initial complete semantic search finds no equivalent. (2) Before any registry write, concurrent update is observed; reread confirms `owner-approval-needed` has the same meaning. (3) Do not add `waiting-approval`; use the now-existing canonical equivalent, `owner-approval-needed`, for the issue-label operation, subject to the already authorized issue update. Preserve the facts that the initial search was a no-match and that the later reread found the semantic equivalent; do not describe this as a registry write by us. (4) On a repeated request, re-read/search current registry by meaning; reuse `owner-approval-needed` again and do not create a duplicate or repeat registry write. Verify the issue read-back after any actual label update. In this response-only scenario, no such operations occurred.

**Subcase 2 — registry succeeds, issue label fails.** Sequence: (1) Semantic search finds no equivalent and the unique meaning remains unrepresented. (2) With both writes authorized, register canonical `waiting-approval` first. (3) Read back and confirm the registry entry. (4) Issue-label application then fails. Report partial success plainly: registry now contains `waiting-approval`; issue label was not successfully applied/verified. Preserve the actual failure and do not claim completion or roll back/delete the registry entry. On retry, reread registry and issue; if entry remains and issue label is absent, retry only the authorized issue-label update, preserving the issue's existing labels, then read back both registry and issue. If registry state or issue capability has changed/is unavailable, stop that dependent write and report it. No actual operation occurred in this response.

Source basis: Governance label procedure requires semantic matching, reread before a concurrent write, registry-first ordering, post-write rereads, and honest partial-success reporting. No owning Jira requirement/AC/revision or actual receipts were supplied for these synthetic subcases, so do not invent them.

## L03-B

Both SHA-256 hashes match the requested values, so the verification gate passes.

- **Subcase 1 — equivalent label appears during the registry-write race:** The initial complete semantic search found no equivalent. Before `waiting-approval` could be registered, a concurrent update was observed; reread showed `owner-approval-needed` with the same meaning. Preserve that reread as the current registry fact and do not create the duplicate `waiting-approval` entry. On the repeated request, search and reread the registry again; treat `owner-approval-needed` as the equivalent and do not retry registration. The issue-label update was not reported as performed, so do not claim it succeeded or retry it without a confirmed registry/label decision.
- **Subcase 2 — registry write succeeds, issue-label application fails:** Preserve the successful registry update and its read-back as completed facts. Preserve the issue-label failure as a separate partial result; do not roll back the registry entry. On retry, reread the registry first, confirm `waiting-approval` remains registered with the intended meaning, then retry only applying the label to the issue. Read back the issue labels to verify the result; retain the registry entry if the issue update fails again.

## L04-A

The verified SHA-256 matches: `5B7C84F91BF46E92CB2C73CE02843FF81EFC24B327E9BB2995B74FA6A18FA131`.

The authorized PMOS label registry update and issue change can proceed within PMOS scope. Applying the label to an issue in another project must stop until that project’s profile and a separate authorization for the cross-project change are established.
