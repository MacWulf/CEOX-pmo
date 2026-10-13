# Preregistration

Run: ceox-live-20261012-mv5ktbto-d7vu1r

Candidate branch/HEAD verified before execution. This run tests 16 new prompts, plus independent fresh-agent repeats for N01, N02, N03, N05, N08, and N11. Prompts contain no skill labels except N15's explicit invocation. Expectations were frozen in `expectations.json` before any worker execution. The previous controlled catalog suite is historical context only and is not counted as fresh evidence. Each prompt goes to a new `gpt-6-luna` agent with fresh parent history; no four-skill catalog or expected answer is supplied.

Scoring occurs only after raw worker responses are saved. Host-side automatic skill selection traces are not presumed available; self-report is not host-selection proof.