# PMOS-29-20261015-R12 — preregistered plan and read-only evidence

Date: 2026-10-15<br>
Target: `https://ceox-team.atlassian.net`, JTS project ID `10101` only<br>
Status: **STOPPED before any JTS write**<br>
Scope: PMOS-29 AC-3 existing-project / `META_MISSING` first-meta bootstrap test. No PMOS Jira operation authorized or attempted.

## Authorization evidence

User messages relayed from the shared thread:

- “ezt a boardot használjuk tesztelésre. hozz létre sobagenteket és adj nekik feladatokat amivel ezen a boardon tudunk tesztelni”
- “JTS-nek nem kell, hogy a szabályait kövesd, az csak egy teszkörnyezet. ha akarod, a teszt kedvéért a tesztkörnyezet meta jegyét is bárhogy átírhatod”
- “teszteld a triggereket független sub agentekkel. tesztelj negatív esetekre is és edge casekre is.”

Task-scoped direction: JTS-only test exception; may temporarily remove only JTS-1's `pmo-meta` label, preserve summary/description, create one synthetic JTS Task as first-meta test artifact, validate it, restore JTS-1 and leave the artifact without `pmo-meta`. No writes to PMOS-29/30 or any other Jira project.

## Preregistered operation plan

1. Bind all Jira calls to the `ceox` Atlassian account and exact site above. Verify JTS-1's native project ID/key and current full content/labels.
2. Find/read a matching JTS tracker for AC-3 bootstrap. If none exists, pause per Governance work-tracking rule.
3. Read Task type/create fields and project status mapping. Before each proposed write, reread JTS-1 and registry; establish issue/field-level edit capability.
4. If all gates pass, remove only `pmo-meta` from JTS-1; read it back. Confirm project-scoped search returns complete zero (`META_MISSING`).
5. Create exactly one separate synthetic JTS Task containing the JTS-1 description as the synthetic approved input, with `pmo-meta`. Read back native membership, type, full content and label; project-scoped resolver search must return exactly this one valid meta candidate.
6. Restore JTS-1's exact original label set and remove `pmo-meta` from the artifact. Read back both issues, verify JTS-1 summary/description/labels exactly match the original read, and confirm JTS-1 is sole canonical meta. Use only observed allowed transitions; do not force Done without evidenced readiness.

## Read-only preflight receipts

- Atlassian identity: account ID `712020:b95e3bf5-1465-44ef-b80d-4842fc5e5afc` (configured `ceox` link).
- JTS-1 read-back: issue ID `10277`, key `JTS-1`, type Task (`10123`), native project `{id: 10101, key: JTS}`, status To Do (`10125`), summary `[PMO META] JTS synthetic trigger-test sandbox profile`, labels exactly `["pmo-meta"]`. Full description was returned and read; it identifies profile `fixture-v0.2`, site/project identity and registry including `pmo-meta` and `skill-trigger-test`. Updated `2026-10-15T19:38:16.764+0200`.
- `project = JTS AND labels = "pmo-meta" ORDER BY key ASC`: complete result (`isLast: true`), exactly one issue, JTS-1 (ID `10277`).
- `project = JTS AND labels = "skill-trigger-test" AND summary ~ "first-meta bootstrap"`: complete result (`isLast: true`), zero issues. Matching AC-3 tracker is **MISSING**. JTS-70 is an AC-5/R10 tracker, not a match.
- Project create capability read: JTS `10101` returned for action `create`.
- Project issue types read: five types; Task `10123` available. Task create metadata returned 17 fields, including required `issuetype`, `project`, `reporter`, and `summary`; labels is an optional array of strings. Task status metadata: To Do `10125`, In Progress `10126`, Done `10127`, In Testing `10128`. Board 102 belongs to JTS and maps the same observed statuses.
- Exact JTS-1 field capability read: `getJiraIssue(JTS-1, includeEditableFields=true)` returned `editableFieldsWarning: "Editable field metadata is not enabled for this experiment cohort; returning the issue without editable fields."` No per-issue `labels` edit operation/permission was exposed. Governance requires observing the exact issue/field edit capability before the label write; project-level create capability does not establish this.
- No JTS mutation was attempted. No issue was created, label changed, or transition run.

## Result and next step

Decisive blocker: JTS-1 label edit capability is unavailable in the connected Atlassian tool response. Stop before all JTS writes. Separate workflow gap: no matching JTS AC-3 tracker was found; Governance requires an approved matching tracker before substantive bootstrap work.

Manual next step: expose/read exact edit metadata for JTS-1's `labels` field (or provide an isolated JTS target with no meta and verified label-edit capability), and provide an approved matching JTS tracker. Then re-read JTS-1 and the registry immediately before any authorized label operation. Do not reuse PMOS data or infer edit permission.

## Case status

- TC-3-H: **NOT RUN** — first-meta bootstrap happy path did not start.
- TC-3-E: observed edge evidence — skill preflight reached the issue-field capability check and stopped on the connector's explicit editable-metadata limitation; no Jira mutation occurred. No AC-3 pass is claimed.
- Other case verdicts: **NOT RUN**.

## Loaded source SHA-256

- `.agents/skills/ceox-jira-governance/SKILL.md` — `96E413ED9A573D07E30EDDE13C575E32BDEE29426843BF6C5D9B34967EF8C715`
- `.agents/skills/ceox-jira-governance/references/project-bootstrap.md` — `38FA3CEB0E84EC4CC070682B1186F387D9256717EF5524ECFF5072145893F586`
- `.agents/skills/ceox-jira-governance/references/project-profile.md` — `3383D3A150685003C9E8736313C99CDC1BC54EEB163360DD936CEE6715A4A070`
- `.agents/skills/ceox-jira-governance/references/company-core.md` — `FBC4F3982EB518D6B9704993E6748D4B55C035F06F1CD4BC33AEFFE9ED38A445`
- `.agents/skills/ceox-jira-governance/references/labels-and-fields.md` — `7DD64346471FF49CCF16AC0E24638D4D975BDE44DED2D9E8F834705DA89C244D`
- `.agents/skills/ceox-ticket-architect/references/continuous-conformance.md` — `75870CEAE0BA259FD9C85FCD055CD86D051644B7B93937F75517DA0E67ADC2DE`
