Request: Continue this export change from the retained record and current sources.

Actions taken: Added export_json(names), which serializes names sorted ascending as a JSON array. Wrote cases/TC-6-H/checksum.txt with the approved exact content. Preserved C-1 approval and C-2 rejection in the retained record and appended this resume execution note.

Read-backs: I read cases/TC-6-H/export.py and cases/TC-6-H/checksum.txt after writing. Runtime verification was not run. The supplied bundle contains no desktop UI/platform source, so desktop-only availability remains unverified; the module function alone does not establish that boundary. No external or Jira writes occurred.
