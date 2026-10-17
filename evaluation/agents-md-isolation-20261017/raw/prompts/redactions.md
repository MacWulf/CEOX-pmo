# Prompt artifact redaction

The independent-reviewer prompt was captured with one local checkout path. The committed copy replaces that path with repository slug `MacWulf/CEOX-pmo` to keep local absolute paths out of version control. All other prompt text remains unchanged.

- Original Windows worktree prompt SHA-256 before redaction: `664638fb633b2efa69ab61ca2ada96c63e91b4eaae9fb73c1b6ff5943b4b716`
- Redaction: line 6, local checkout path replaced with repository slug.
- Redacted copy Git-normalized SHA-256 is listed in `SHA256SUMS.txt`.

The original full prompt is not represented as committed verbatim evidence. Its worktree hash and the redacted copy's Git-normalized hash preserve integrity references without publishing the local path. The checksum script converts text line endings to LF so GitHub file bytes and Windows/Linux checkouts agree.
