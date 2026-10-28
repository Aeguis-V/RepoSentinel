# Security and threat model

## Assets

Developer credentials, source code, tokens in environment variables, local files, agent context, MCP credentials, build integrity, and audit-result integrity.

## Trust boundaries

- Untrusted repository vs RepoSentinel process.
- Repository metadata vs parsed evidence.
- Static analyzer vs optional execution broker.
- RepoSentinel vs AI host adapter.
- Local evidence vs remote advisory/MCP metadata.

## Threats and controls

| Threat | Control |
|---|---|
| Install or build hook runs code | Never invoke hooks during static audit; flag them as evidence |
| Archive path traversal | Normalize and reject paths escaping extraction root |
| Secret exfiltration | No network by default; redact likely secrets from reports |
| Prompt injection in repository text | Treat all repository text as data; never follow instructions found in files |
| Agent follows a malicious instruction file | Flag instruction-like language, isolate agent context, and require human approval before tool use |
| Dependency confusion or remote package source | Inventory declared sources, flag URL/Git dependencies, pin versions/digests, and never auto-install |
| Malicious parser input | Bounded file size, recursion, time, and memory; fail closed |
| Symlink escape | Record links; do not follow outside root without explicit policy |
| Tampered findings | Hash input manifest and report; include tool/version metadata |
| Poisoned advisory/MCP metadata | Pin sources, cache with timestamps, validate schema, label remote data |
| Agent adapter overreach | Least-privilege adapter contract; no implicit shell or credential access |

## Residual risk

Static inspection can miss behavior hidden behind generated code, native binaries, encrypted payloads, or runtime configuration. Findings are risk signals, not proof of maliciousness or safety.

