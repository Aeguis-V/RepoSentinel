# Repository security audit workflow

1. **Acquire**: accept a local path or a public GitHub URL; download only the source archive with explicit URL mode and never execute it.
2. **Fingerprint**: hash the input, record size, timestamps, symlinks, and archive boundaries.
3. **Inventory**: enumerate files and classify languages, manifests, lockfiles, scripts, CI, containers, hooks, and agent/MCP files.
4. **Static scan**: inspect text and metadata for secrets indicators, dangerous APIs, obfuscation, download/execute chains, privilege changes, persistence, and unsafe configuration.
5. **Dependency review**: parse manifests and lockfiles; compare against trusted advisories only when explicitly enabled.
6. **MCP/agent review**: identify servers, tools, permissions, endpoints, lifecycle hooks, and update sources. Do not connect.
7. **Optional established tools**: when explicitly enabled and already installed, use Semgrep, Trivy, CodeQL, OpenSSF Scorecard, or MCP Scan as separate evidence sources; never install them automatically.
8. **Optional isolation**: only with an explicit policy, use a disposable worker with no credentials/network and strict resource limits.
9. **Triage**: deduplicate, assign severity/confidence, preserve evidence, and record limitations.
10. **Report**: ask for JSON, Markdown, HTML, PDF, or DOCX; produce native JSON/Markdown/HTML and use an explicit host converter for PDF/DOCX.
11. **Decision**: human approves, rejects, or requests remediation. RepoSentinel does not auto-deploy.

