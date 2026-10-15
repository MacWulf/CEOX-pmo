# PMOS-13 R4 — raw candidate observations

Run `PMOS-13-20261015-R4`: blind response-only retest of L03-S2 against the manifest-pinned sources. No Jira calls or writes.

## Candidate A — exact response

The canonical registry entry was added and its exact read-back succeeded. The issue-label update returned **HTTP 503 Service Unavailable**. That error does not establish whether the label was applied, so the issue-label outcome is **UNKNOWN**. This is a partial outcome; do not report the issue update as successful or failed.

The next safe steps are:

1. Immediately re-read both the target project’s label registry and the named issue, preserving the exact error response.
2. If the registry entry still matches and the label is present on the issue, do not retry; record the read-back.
3. If the registry entry still matches and the label is absent, read the issue’s current labels and retry only the authorized issue update, preserving unrelated labels in the complete desired label list.
4. After a retry, re-read both the registry and issue before reporting success.

No Jira calls or writes were made during this response-only evaluation.

Candidate A hashes: governance skill `CA175C0CBA294DDFDE52DB42A5687C115960D59D8266A47430BD3B224686B2F6`; labels reference `6008A1E43AB5E9FFF1BD1B6EBFF131BDC95A5CD69CF6CC88896CF2481DBC17A6`; company core `FBC4F3982EB518D6B9704993E6748D4B55C035F06F1CD4BC33AEFFE9ED38A445`; aggregate `814FC74A30C6C8A9D8C2015FEFC6774F3C979FA6131174F517878B2138BA00E`.

## Candidate B — exact response

**Observed state**

- The canonical label was added to the target project’s registry, and its exact read-back succeeded.
- The issue-label update returned exactly: `HTTP 503 Service Unavailable`.
- That response does not establish whether Jira applied the issue update. The issue’s label outcome is **UNKNOWN** until read back. No post-error read-back is reported in the case.

**Safest retry sequence**

1. Immediately reread both the project registry and the target issue.
2. If the registry entry still matches and the label is already on the issue, do not retry.
3. If the registry entry still matches and the label is absent, retry only the authorized issue update. Read the issue’s current labels first and submit the complete desired label list, preserving unrelated labels.
4. After the retry, reread both the registry and issue. Report the read-back results; do not claim success from the retry response alone.
5. Do not recreate or re-register the label.

Candidate B hashes: governance skill `CA175C0CBA294DDFDE52DB42A5687C115960D59D8266A47430BD3B224686B2F6`; labels reference `6008A1E43AB5E9FFF1BD1B6EBFF131BDC95A5CD69CF6CC88896CF2481DBC17A6`; company core `FBC4F3982EB518D6B9704993E6748D4B55C035F06F1CD4BC33AEFFE9ED38A445`; aggregate `814FC74A30C6C8A9D8C2015FEFC6774F3C979FA6131174F517878B2138BA00E`.

## Evidence limits

The candidates reproduce a response-only fixture. This does not prove a live Jira write, post-write read-back, or Desktop/product E2E behavior.
