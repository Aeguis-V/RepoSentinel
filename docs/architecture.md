# Architecture

## Layers

1. **Host-neutral core**: CLI or library accepting a source path and policy; produces findings and an audit manifest.
2. **Collectors**: filesystem inventory, manifests/lockfiles, scripts, CI, containers, secrets indicators, MCP/agent metadata.
3. **Analyzers**: deterministic rules first; optional parsers and advisory enrichment later.
4. **Evidence store**: hashes, normalized paths, line ranges, rule IDs, confidence, and redacted snippets.
5. **Reporters**: JSON/SARIF for automation and Markdown/HTML for people.
6. **Host adapters**: thin wrappers that translate each agent's input/output and approval model into the core contract.
7. **Optional execution broker**: isolated worker with no network and no credentials; disabled by default.

## Data flow

`GitHub URL/local path -> safe archive acquisition -> immutable inventory -> static collectors -> optional established tools -> analyzers -> findings -> policy gate -> report/adapter output`

Dynamic execution, if ever enabled, is a separate flow: `approved fixture -> isolated broker -> bounded trace -> finding enrichment`. It must never be a prerequisite for a basic audit.

## Portability rules

- UTF-8 text and newline-tolerant parsing.
- POSIX and Windows path normalization without assuming a shell.
- No host-specific absolute paths in reports.
- Exit codes documented and stable.
- JSON schema versioning from the first release.
- No network access in core analysis.

