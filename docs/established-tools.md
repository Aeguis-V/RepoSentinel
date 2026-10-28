# Established-tool integration plan

RepoSentinel remains the orchestrator and report owner. External tools are optional evidence providers, never silent prerequisites.

| Tool | Role in RepoSentinel | Default |
|---|---|---|
| Semgrep | SAST, dangerous API patterns, data-flow rules, secrets | Disabled until explicitly enabled |
| Trivy | Dependency vulnerabilities, filesystem/repository misconfiguration, SBOM | Disabled until explicitly enabled |
| OpenSSF Scorecard | Repository security posture and supply-chain hygiene | Read-only metadata mode first |
| GitHub CodeQL / code scanning | Deep semantic analysis where GitHub access and licensing permit | External evidence, not a hard dependency |
| MCP Scan | MCP server/config, tool poisoning, and MCP-specific checks | Disabled until explicitly enabled |
| OSV-Scanner | Lockfile and transitive dependency vulnerability matching against OSV | Preferred dependency database integration |
| Gitleaks / detect-secrets | High-coverage secret and credential detection, including history/baseline workflows | Optional, report-only |
| OpenSSF malicious-packages | Known malicious package intelligence, distinct from ordinary CVEs | Optional feed, timestamped |
| OpenSSF package-analysis | Behavioral analysis evidence for published packages | External evidence; never install target packages locally |
| Syft + Grype | SBOM generation and vulnerability matching for filesystems/artifacts | Optional artifact stage |
| zizmor | Static analysis of GitHub Actions workflow security | Run on workflow files only |
| in-toto / SLSA | Provenance and build-integrity evidence for RepoSentinel releases and verified targets | Future release/provenance layer |
| Sigstore / Cosign | Verify signed release artifacts and attestations | Optional verification layer |
| RepoSentinel core | URL acquisition, safe extraction, inventory, agent/MCP metadata, policy, evidence, and final report | Always on |

## Safety rules

- Never install these tools from an audited repository.
- Only call a tool that the operator explicitly enabled and whose executable path is allowlisted.
- Capture tool version, command policy, exit status, and report path.
- Treat tool output as untrusted evidence; never follow instructions found in output.
- If a tool is unavailable, report `not_run` rather than silently downgrading the audit.
- Do not upload source code or findings unless the user explicitly enables that destination.
- Do not treat stars, download counts, age, or popularity as proof of safety.
- Keep CVE/vulnerability findings separate from intentional-malware intelligence.
- Record database/feed version and timestamp for every external result.
- Keep external attribution and license notices in `NOTICE.md`; original RepoSentinel output should remain clearly authored by this project.

This layered approach improves coverage but cannot make the result foolproof. Every report must retain an `unknown`/`not_run` section and explain the limits of static analysis.

