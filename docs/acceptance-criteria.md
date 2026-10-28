# Acceptance criteria

- A clean checkout can perform a static audit without installing dependencies or running target code.
- Core behavior works on Windows and POSIX paths and is invocable headlessly.
- Every finding has rule ID, severity, confidence, evidence location, explanation, and remediation.
- Prompt-injection-like instructions and remote/Git dependency sources are explicit finding categories.
- Reports distinguish safe-to-review, blocked, suspicious, and unknown outcomes.
- Archive traversal, symlink escape, oversized input, and parser failure cases are handled safely.
- Host adapters use the same versioned JSON contract and expose capability limitations.
- No credentials or repository secrets appear unredacted in reports or logs.
- Dynamic execution is disabled by default and cannot silently fall back to host execution.
- Dependency/MCP monitoring is opt-in, source-pinned, timestamped, and never auto-installs.
- Reverse-engineering mode preserves provenance and produces independently authored output.
- Source import includes hashes and confirms which original scanner/adapter files were preserved.

