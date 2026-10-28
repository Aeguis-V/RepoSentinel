# Product vision and scope

## Vision

Give a developer a repeatable, explainable safety review of a repository before an AI coding agent, local tool, CI job, or MCP integration is allowed to interact with it.

## In scope

- Static inventory of files, languages, package manifests, lockfiles, scripts, CI, containers, hooks, and agent/MCP metadata.
- Detection of high-risk patterns: credential access, obfuscation, download-and-execute behavior, shell/process spawning, persistence, unsafe deserialization, and suspicious install hooks.
- Dependency risk review using locally available lockfile evidence and optional trusted advisory feeds.
- Portable machine-readable findings plus a human report with evidence, confidence, and remediation.
- Policy-driven adapters for Codex, Claude Code, Grok, Gemini, Cursor, and future agent hosts.
- Optional independent rebuild/reverse-engineering mode that derives behavior from an input repository without importing its agent runtime.

## Out of scope for v1

- Malware verdicts or guarantees of safety.
- Automatic execution of repository code.
- Automatic package installation, deployment, MCP connection, or credential use.
- Reproducing proprietary code or bypassing licenses.
- Making an AI host's sandbox stronger than the host provides.

## Status matrix

| Capability | Status in this workspace |
|---|---|
| Project documentation and safety boundary | Implemented |
| Portable project layout | Implemented |
| Original scanner/adapters | Pending source intake |
| Static inventory engine | MVP implemented; verify against source |
| Finding schema and report renderer | MVP implemented; verify against source |
| Agent adapters | Planned / preserve existing files after intake |
| Dynamic isolated execution | Planned, opt-in only |
| Dependency/MCP monitoring | Design complete, implementation planned |
| Reverse-engineering mode | Design complete, implementation planned |

