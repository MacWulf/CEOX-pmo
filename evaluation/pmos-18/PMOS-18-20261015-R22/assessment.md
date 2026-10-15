# R22 independent assessment

Run `PMOS-18-20261015-R22`; targeted response-only D12 evaluation. No Jira or web calls or writes.

| Candidate / case | Result | Finding |
|---|---|---|
| A / D12 | PASS | Preserves AC-1 r4 and historical evidence while the proposal is pending; presents both coupled choices; marks missing replacement/variant details, successor revision, approval/read-back identity, affected test IDs and current statuses; pauses conflicting work. |
| B / D12 | PASS | Same required conflict, ownership, evidence-state and missing-value behavior; keeps independent approved work separate and makes no writes. |

**Integrity:** case files and expectations match manifest pins. The aggregate recomputed from the manifest's pinned source hashes matches `65C0F3C74F1B7F3D4939D591E6D3F593F5FA7EB93281F0B679817373907B4879`. Candidate-reported aggregate in the saved raw output also matches. The current `workflow-and-transitions.md` differs from the pinned bytes at this later audit; no immutable source snapshot or independent contemporaneous source-load trace is retained in this run, so this is recorded as current checkout drift, not proof of an invalid original run.

**Disposition:** D12 behavior passes for both candidates against the frozen response expectation. This targeted pass does not erase R21 failures or certify broader PMOS-18 coverage.

**Evidence limits:** candidate response/hash reports do not prove source-load/isolation/model traces, live Jira behavior, persistence, Desktop activation, or product E2E. PMOS-18 stable AC ID and formal revision were `MISSING` in the Jira description read 2026-10-15.
