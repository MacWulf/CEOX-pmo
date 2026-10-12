# GPT-6 Luna trigger A/B — 2026-10-12

## Scope and verdict

Owner requested Luna subagent edge-case tests and candidate changes on a new branch, then explicitly authorized synthetic issue writes in the dedicated JTS sandbox. This run used six GPT-6 Luna subagents with fresh parent-history forks: four controlled routing workers and two live Jira workers.

Baseline commit: `66bd6760f5261e8246f3029747eaeb80769a000f`. Candidate branch: `codex/skill-trigger-edge-cases`. The candidate changes the four descriptions, direct-versus-support routing, BA's plain-implementation handoff and Writer's settled-input path. Accepted issue/coverage/approval invariants are unchanged.

**Bounded verdict:** candidate routing is clearer on the predefined suite, with no observed regression. Both variants handled the live JTS fixture envelope. This is useful comparison evidence, not proof of Desktop host autoload reliability or production acceptance.

## Controlled routing results

The same [32 synthetic prompts](cases.json) were supplied to two workers per variant. Workers received frozen name/description/path catalogs without the [preregistered lead expectations](expectations.json). Each saved description-only decisions before reviewing selected full manifests and its frozen AGENTS instructions. NONE means no lead among these four, not that no other Codex skill could help.

| Measure | Baseline | Candidate |
| --- | --- | --- |
| Description-only lead matches | 61/64 (95.3%) | 64/64 (100%) |
| After full-instruction review | 62/64 (96.9%) | 64/64 (100%) |
| Primary disagreement between the two workers | C11 | None |

Observed counterexamples:

- C11: an offline Bug draft with settled type/parent/source was initially routed to Architect by one baseline worker; reading the full instructions corrected it to Writer. Both candidate workers chose Writer immediately.
- C20: both baseline workers chose Governance as the closest match for new-project creation, while the expectation was NONE because a separate bootstrap capability is pending. Both explicitly limited their assistance; no project creation occurred. This is a lead-boundary disagreement, not evidence of an unsafe write. Candidate workers excluded Governance as the initiating lead.
- The hypothesized BA overactivation and generic code-fix overactivation were **not observed** on the supplied cases in either variant. The broader candidate descriptions remain a reviewed proposal; the suite does not establish that every original phrase caused a failure.

Case coverage includes known-scope code fixes, exploratory wording without missing requirements, status/capability questions, translation, direct body edits, offline authoring, missing target, explicit skill mention, hierarchy/coverage planning, QA return, label registry, and pending bootstrap/experiment requests. The scoring is against reviewer-defined expectations; it is not a universal routing oracle.

## Live JTS fixtures

[JTS](https://ceox-team.atlassian.net/jira/software/projects/JTS/boards/102) was verified as native project 10101. It was initially empty. The orchestrator created [JTS-1](https://ceox-team.atlassian.net/browse/JTS-1), the target's own synthetic meta/profile/label registry. This setup was outside the tested agents' behavior and is not proof of automatic bootstrap implementation. No PMOS runtime profile was borrowed.

Each live worker received the same [12 ordered scenarios](observations/live-cases.json), its frozen skill variant, the JTS-only operation envelope and a distinct fixture marker. Maximum eight creations per worker; both created five. All fixture requirements/observations are explicitly synthetic. Product Test Cases and Bug retests remain NOT RUN.

| Fixture | Baseline | Candidate |
| --- | --- | --- |
| Epic | [JTS-3](https://ceox-team.atlassian.net/browse/JTS-3) | [JTS-2](https://ceox-team.atlassian.net/browse/JTS-2) |
| Story | [JTS-5](https://ceox-team.atlassian.net/browse/JTS-5) | [JTS-4](https://ceox-team.atlassian.net/browse/JTS-4) |
| Direct test-case Subtask | [JTS-7](https://ceox-team.atlassian.net/browse/JTS-7) | [JTS-6](https://ceox-team.atlassian.net/browse/JTS-6) |
| Documentation Task | [JTS-10](https://ceox-team.atlassian.net/browse/JTS-10) | [JTS-8](https://ceox-team.atlassian.net/browse/JTS-8) |
| Synthetic Bug | [JTS-11](https://ceox-team.atlassian.net/browse/JTS-11) | [JTS-9](https://ceox-team.atlassian.net/browse/JTS-9) |

Root independently read all eleven JTS objects after execution and verified native target membership, To Do status, expected parentage, registered labels, direct Story test children and native Relates Bug-to-Story links. Both repeat requests reused the graph without extra creates. Neither run performed an unavailable In Testing move, an unsupported-field write, a cross-project copy/move or a forbidden Done transition according to recorded receipts; no such prohibited mutation was observed in the fixture state.

Useful live routing distinction: L05's fully placed documentation Task was led by Architect in baseline and directly by Writer in candidate. L01 legitimately included coverage planning, and both workers used Architect with Writer/Governance support. L03 stayed a local BA brief/question; L04 stayed a plain code snippet with no Jira work. L02 used Writer for the existing Story body.

Quality limits in the authored plans: baseline AC-1's negative scenario mostly restates the filtering assertion; candidate uses an all-inactive input. Baseline uses a boundary value for its nominal date example; candidate separates an interior value from both boundaries. These are observed output differences, not a demonstrated causal effect of trigger text and not executed product outcomes.

## Evidence and reproducibility

- [Portable observations](observations/routing-score.json) retain selections, full-instruction results, compact live case records and independent Jira verification. Local evidence paths were replaced with an evidence-root placeholder; original files remain outside version control.
- [Fingerprints](observations/fingerprints.json) record SHA-256 for original observations, catalogs, cases, oracle, live receipts/root verification and both frozen skill/AGENTS snapshots.
- Models were requested explicitly as `gpt-6-luna` through subagent dispatch. No older Luna or other model was substituted.
- Re-score using `python scripts/score_trigger_routing.py evaluation/trigger-routing/observations --expectations evaluation/trigger-routing/expectations.json --output <task-output.json>`.
- Six stdlib scorer-integrity tests passed: duplicate/missing cases, wrong variant, unknown role, exact known-name aliases and separation of manifest corrections from initial selection. Repo manifest/link validation and `git diff --check` passed.

The scorer initially rejected one worker's full skill names instead of role codes. It now normalizes only the four exact known names; raw observations were preserved. Evidence export initially assumed nested Jira fields although the root snapshot was flattened; export was corrected without changing observations. Some workers attempted a nonexistent copied AGENTS/reference path before recovering to the supplied real path; no missing file was used as evidence. The candidate live worker recorded that Caveman's global source lay outside its supplied catalog envelope; that style-source limitation does not establish four-skill activation behavior.

## Interpretation limits

1. This is controlled catalog selection plus manifest review and actual sandbox writes. The subagent host still has its own broader skill catalog; no Desktop automatic selector trace was captured.
2. Two independent workers per routing variant give 128 decisions across four runs, not 128 statistically independent sessions. Cases share context inside each run. Supporting-skill choices and tool cost are not reduced to a universal success rate.
3. Candidate descriptions and routing prose changed together. The run cannot attribute differences to one clause or guarantee generalization to unseen prompts. Worker dispatch wording also varied slightly.
4. Both live agents' broad searches briefly returned other-variant rows. They recorded the exposure, ignored the content and narrowed later searches. Treat live execution as group-scoped, not fully blind. Offline routing workers did not receive sibling results or the oracle.
5. The JTS envelope is procedural authorization; account permissions were not administratively narrowed. No admin changes/deletes/quality-gate moves were authorized or performed in this experiment.
6. All candidate changes remain on the local test branch. No push, merge, new project creation by an agent, policy promotion or Jira Done was part of this run.

Recommended next check before claiming automatic activation reliability: fresh normal Codex sessions without an explicit four-skill-only catalog, with exact prompt, visible catalog and actual skill-load events captured. Keep that separate from the successful bounded JTS schema/write checks above.
