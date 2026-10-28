# Coverage matrix

RepoSentinel should combine complementary evidence instead of pretending one scanner covers everything.

| Risk area | RepoSentinel core | Recommended addition | Report treatment |
|---|---|---|---|
| Prompt injection in README/agent files | Pattern indicators and quarantine rules | Human review and agent isolation | High-confidence indicator vs unknown intent |
| Dangerous APIs and data flow | Basic deterministic rules | Semgrep / CodeQL | Include rule, path, and confidence |
| Secrets in current tree | Heuristic indicators | Gitleaks / detect-secrets | Redact evidence; recommend rotation |
| Secrets in Git history | Not yet complete | Gitleaks history mode / GitHub secret scanning | Separate current-tree and history results |
| Known dependency vulnerabilities | Manifest inventory | OSV-Scanner / Trivy / Grype | Include package, version, advisory, and source |
| Malicious packages | URL/Git source indicators | OSSF malicious-packages and package-analysis | Label intentional-malware intelligence separately |
| SBOM and transitive dependencies | Partial | Syft + OSV-Scanner/Grype | Store SBOM hash and tool versions |
| GitHub Actions security | Workflow inventory | zizmor + GitHub CodeQL | Flag token permissions, injection, unpinned actions |
| Repository security posture | Basic metadata | OpenSSF Scorecard | Contextual score, never a safety verdict |
| MCP/agent tools | File and permission indicators | MCP Scan plus tool-description analysis | Treat tool descriptions as untrusted input |
| Runtime behavior | Not enabled | Disposable, network-denied sandbox | Report trace scope and untested paths |
| Artifact provenance | Not yet complete | in-toto / SLSA / Sigstore-Cosign | Verify hash, signer, attestation, and scope |

## Priority order

1. OSV-Scanner and lockfile parsing.
2. Gitleaks/detect-secrets with history and redaction.
3. zizmor for GitHub Actions.
4. Syft/Grype SBOM stage.
5. OpenSSF malicious-package intelligence.
6. Semgrep/CodeQL adapters.
7. Optional isolated dynamic analysis.
8. Release provenance, signed artifacts, and reproducible-build evidence.

