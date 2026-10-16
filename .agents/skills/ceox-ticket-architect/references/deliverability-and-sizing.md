# Deliverability, proportionate work and platform scope

## Graph completeness

Before handoff, trace the sourced feature's user/value path end to end: required behavior, relevant data/state, integration, design and enablement prerequisites, meaningful verification and release/migration/flag work only where the scope implies them. Map each required deliverable to an owning graph node/existing work or to direct implementation in its Story. Logical ownership means work context, not a person/assignee. A Story may be implemented directly; do not insert an artificial build Task or one Task per team.

Check required behavior without owning work, a named dependency with no corresponding verified deliverable, design with no consuming work, missing persistence where durability is required, and unowned migration/flag/release obligations where evidenced. Explain each gap using the source/AC and graph nodes. Propose bounded work or ask an exact open question; never silently add tickets, invent requirements/files/platforms, or turn associations/parentage into false Blocks links. An unused design may be unnecessary or need a consumer—do not assume it must generate new development.

The completion pass is not a mechanical checklist of every possible NFR. Thin briefs yield explicit unknowns and fewer supported nodes, not imagined work. All retained Stories still need full sourced AC and meaningful H/E/N or reasoned N/A coverage; reducing node count cannot remove required tests.

## Slicing and discretionary decisions

Before deciding Story count, use the [Story atomicity and Epic boundary candidate](story-atomicity-and-epic-boundary.md). One Story represents **one separately meaningful beneficiary-facing want/outcome**, not a cluster of independently acceptable wants. Split source-backed independent outcomes into different Stories; keep the happy/edge/negative cases and inseparable steps of one outcome in that Story's ACs. Multiple screens, implementation components, teams, roles sharing the same outcome, or many ACs alone are **not** valid split triggers. State uncertainty rather than forcing a split.

Prefer independently valuable/testable/startable slices with a clear deliverable and genuine prerequisites. Split by coherent behavior/deliverable, not team boundaries. The legacy 3–7 Story range is a sizing heuristic, never a mandatory quota; one supported Story or more than seven may be correct. Remove speculative proposed Stories from the candidate recommendation, preserving their uncertainty as questions; do not silently rewrite an already agreed graph or requirement.

Surface discretionary type, size or dependency concerns with evidence, recommendation and trade-off. The user decides among valid alternatives. Their preference does not make invalid native hierarchy, fabricated ACs, unapproved writes or missing Story test coverage valid. If chosen structure can satisfy the constraints, follow it; otherwise explain the concrete incompatibility and propose a valid revision.

## Optional platform reach question

Once per feature, when evidence identifies other existing platforms with plausibly equivalent user behavior, allow one nonblocking open scope question citing that evidence: should the change cover those equivalents too? Recommendation is not counterpart approval. Continue the already approved platform scope while this optional decision is unanswered.

Stay silent for explicit single-platform scope, OS/platform-specific defect or capability, no evidence of another existing platform, or a question already asked/resolved. Do not repeat the nudge, invent platforms or create/update counterpart issues without explicit approved scope. Record a relevant answer/remaining optional question in the handoff; it does not block the approved feature.
