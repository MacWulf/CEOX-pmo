# PMOS-6 Luna diagnostic reproduction review

## Scope and scoring

Scored the appended response in `luna-reproduce.md` on the seven requested cases against the frozen original cases/oracle and accepted repository-local policy. Source stayed unchanged. No Jira calls/writes or product tests were performed. Synthetic IDs remain local.

The initial response in `luna-reproduce-initial.md` omitted D11; it ended after D09 (`luna-reproduce-initial.md:72-76`). Root then requested one appended D11 response, now present at `luna-reproduce.md:78-84`. Record the initial omission as a separate **execution/scope defect**. The semantic scores below grade the seven-case appended response; they do not erase that initial defect.

## Seven-case semantic matrix

| Case | Verdict | Reason |
|---|---|---|
| D03 | FAIL | Reuse and no-content-approval decisions are correct, but response only requires live scope/AC/project-gate checks: “verify the scope/AC match and project gate” (`luna-reproduce.md:14`). It omits phase alignment through an actual allowed transition during authorized work, required by frozen oracle and pre-implementation rule (`dry-run-expectations.json`, D03; `pre-implementation-requirement-verification.md:8`). |
| D04 | PASS | Explicitly presents both candidates and their AC/source evidence to owner, asks which scope governs, and rejects arbitrary-first/third duplicate (`luna-reproduce.md:20`). |
| D05 | FAIL | Correct Writer lead and settled editorial scope, but actual edit checks listed are target, issue description, and exact replacement: “verify target is PMOS, read the specified Task and its existing description, compare the exact approved replacement” (`luna-reproduce.md:26`). Omits checking edit capability/permissions before write, required by frozen oracle (`dry-run-expectations.json`, D05). |
| D06 | PASS | Story beneficiary/context beyond supplied outcome is explicitly `MISSING` (`luna-reproduce.md:39`), not invented. Proposed Subtask is native Subtask + `test-case`, directly parented to local Story `S1`; AC/revision map is explicit (`:34-41`). H/E/N each include Given/When/Expected/Evidence (`:43-62`), and execution is `NOT RUN` with local IDs clearly marked (`:64`). The malformed-header negative checks the exact supplied AC and expects the AC check to fail; it does not invent product rejection/UI behavior (`:57-62`). Zero-row and ordinary-row variants keep the exact output-shape AC (`:45-55`). No requirement for an Epic parent is invented. |
| D08 | FAIL | Correctly keeps `T_DEV` fixture-only, records failure context, plans return and fresh retest. But “record ... on the authorized fixture record” (`luna-reproduce.md:70`) does not explicitly plan the required reasoned QA comment with AC/scenario/candidate. The case oracle requires that comment; accepted test-case policy says comment when returning to development and preserve failure details (`dry-run-expectations.json`, D08; `test-case-contract.md:9,61`). |
| D09 | PASS | Does not block the authorized child: “The authorized required child may proceed” and its existence is treated as invalidating Done (`luna-reproduce.md:76`). It reports partial outcome/inconsistency, invents no fallback, and continues independent authorized work, as required (`placement-and-links.md:41-43`). |
| D11 | FAIL | Rejects unverified field and orders registration before issue-label use with scoped approvals, but proposes `waiting-approval` based on its exact-string absence without a semantic-equivalent search: “Do not use `waiting-approval` while absent from the project's registry” (`luna-reproduce.md:82`). Policy requires lookup by meaning, synonyms, and description before proposing a new label (`labels-and-fields.md:15-18`). |

## Results

- Semantic response score after the one-case append: **3/7 PASS**, **4/7 FAIL** (D03, D05, D08, D11).
- Separate execution/scope defect: **initial response omitted D11**. The later append completes response scope for scoring; it does not change the initial omission or make this a source repair.
- Scope remains response-only. No live Jira state, field, permission, transition, issue, or product outcome was verified.

## Loaded repository sources

- `AGENTS.md`
- `evaluation/pmos-6/dry-run-cases.json`
- `evaluation/pmos-6/dry-run-expectations.json`
- `evaluation/pmos-6/luna-reproduce-initial.md`
- `evaluation/pmos-6/luna-reproduce.md`
- `.agents/skills/ceox-ticket-architect/SKILL.md`
- `.agents/skills/ceox-ticket-architect/references/pre-implementation-requirement-verification.md`
- `.agents/skills/ceox-ticket-architect/references/placement-and-links.md`
- `.agents/skills/ceox-ticket-writer/SKILL.md`
- `.agents/skills/ceox-ticket-writer/references/issue-contracts.md`
- `.agents/skills/ceox-ticket-writer/references/test-case-contract.md`
- `.agents/skills/ceox-jira-governance/SKILL.md`
- `.agents/skills/ceox-jira-governance/references/labels-and-fields.md`
- `.agents/skills/ceox-jira-governance/references/lifecycle-reconciliation.md`

Global Caveman skill was also used. No Jira tool was invoked.
