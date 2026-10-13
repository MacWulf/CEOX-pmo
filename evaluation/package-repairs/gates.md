# Package gates and durable delivery

Owner: sequential P1–P7 implementation plus final verification, independent `gpt-6-luna` tests, automatic evidenced Jira phase alignment; human approval only at real gates. GitHub publication authorized 2026-10-13 during P4. Separate L/B/E/ENV supporting packages deferred by explicit owner reply.

| Gate | Candidate | Evidence / outcome |
| --- | --- | --- |
| P1 | f55ac050b8d92c032e804e454f940f4207c592fd | [Direct probes](p1/direct-probes.md); two independent workers, 12 bounded cases + JTS-27/28 controls. Instruction repairs/retests 19/20/21/33/51/52 Done. |
| P2 | 28ec93c54c9f6d535961a7efa6e06013b2456597 | [Responses](p2/luna-responses.md), [live controls](p2/luna-live.md). Unregistered fixture label FAIL retained, removed and read back. Bugs 22–27/44–45 Done; final matrix acceptance 7/8 open. |
| P3 | d77eec14e8cd8456d65892a5476f4b25c4caac6f; repair b012a428f39fa6f5132fd499be00e6529cc9a065 | [Coordinator](p3/coordinator.md), fresh reload and same-ID retest; initial duplicated pending-question FAIL and premature Done retained/retracted. Final explicit-decision completion [brief](p3/retest-complete/brief.md); 34/35 Done. |
| P4 | 764caecb17c114c5dc0183d242b7781b37fdfe20; repair a28ca44f53f3207d12135858d341afb776645602 | [Live graph](p4/luna-graph.md), [responses](p4/luna-decisions.md), [fresh retest](p4/retest/responses.md). Typed unresolved identity/blocked preview; JTS-32/33 read back, lost run marker restored. 9 invalid graphs rejected; A/B/C and display-string D6 structurally accepted. D6 remains a documented semantic check, not native-metadata proof. Bugs 39/40/42/48 Done after coordinator checks. |
| P5 | 7ea602d7aa72b068cf5fb6adb7bdf0317d428464 | [Coordinator](p5/coordinator.md), two independent workers; 11 actual request responses, no writes. Deliverability/reach/sizing 36/37/38 Done after bounded retests. |
| P6 | 9704d6de83025e4b234ef635e4fefec73825ddb5; repair e28fdf95e38f2588b481893b5622348eb02e4f25 | [Coordinator](p6/coordinator.md), independent native PMOS/QA/progress/Task/Epic/Story controls and fresh completion review/probes. Premature test-case Done, stale stdout pointer and altered probe inputs retained as failures and corrected/retested. Owner-approved four-state PMOS workflow published; native statuses/edges/board/Bug visibility verified. 9/10/11/41/43/46/47 Done via actual Testing→Done3; parent4 children checked, then Testing2→Done3. |
| P7 | db79160d0b755c7161653074596eea5b640f8883 | [Coordinator](p7/coordinator.md); two fresh Luna workers. Live JTS-42 create/update/read-back plus direct partial/foreign/unverified/no-key reports; actual four-file staging cleanup with eight protected hashes and unrelated source preserved. Shell policy rejection and malformed manifest retained; bounded accepted run verified. 49/50 Done through actual Testing2→Done3. |
| Final | pending | Integration/source routing/bundle verification; no Desktop selector telemetry claim. |

## GitHub delivery

Verified repository: `MacWulf/CEOX-pmo`; delivery branch: [codex/pmo-package-repairs](https://github.com/MacWulf/CEOX-pmo/tree/codex/pmo-package-repairs). P1–P3 historical commits/evidence published first through `5b0e6211d5aff850a4e65e93b58272c0a4715c0e`; `git ls-remote` matched. Each subsequent completed gate publishes source and execution evidence together, then verifies the remote branch SHA. No merge authorized.

Evidence distinctions: executed model responses, live Jira identity/hierarchy/transition controls and structural checks are separately identified. Synthetic Story test plans kept NOT RUN unless actually executed. Earlier failures/history remain. Unrelated `evaluation/status-automation/` preserved. See package reports for loaded skills/tools and observed adapter limitations.
