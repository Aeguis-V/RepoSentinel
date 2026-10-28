# Shareable RepoSentinel skill

The repository now includes `skills/reposentinel-audit/`, a portable skill definition intended for GitHub distribution and adaptation by compatible AI coding agents.

The skill is an instruction and workflow layer; it is not an opaque executable and does not grant an agent extra permissions. It tells an agent to keep repository content untrusted, perform static-only analysis first, record skipped checks, separate expected detector tests from actionable findings, and preserve provenance and licensing information.

Copy or register the skill using the target agent's documented skill mechanism. The target agent must still have access to the RepoSentinel scanner runtime or an equivalent implementation. The skill itself does not silently install Python, Node.js, scanners, packages, or MCP servers.

