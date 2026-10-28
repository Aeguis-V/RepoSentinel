# Backlog

## P0 — source and safety foundation

- Import and hash the original archive/source; preserve scanner and adapters unchanged.
- Inventory actual entry points, dependencies, licenses, and runtime assumptions.
- Define the finding/report JSON schema from the existing implementation.
- Add safe fixture-based tests and path/archive hardening.
- Accept public GitHub URLs through archive-only acquisition with no Git execution.

## P1 — core audit

- Implement deterministic inventory and static rule pipeline.
- Add manifest/lockfile parsers and secret redaction.
- Add Markdown, JSON, and SARIF reporters.
- Add HTML reports and host-mediated PDF/DOCX export.
- Add optional, explicitly enabled adapters for Semgrep, Trivy, CodeQL, OpenSSF Scorecard, and MCP Scan.
- Add capability negotiation and exit-code contract for adapters.

## P1 — monitoring

- Add pinned advisory-source ingestion with offline fixtures.
- Add MCP/agent metadata inventory and permission-diff reporting.
- Add scheduled, quiet-by-default update checks.

## P1 — established security coverage

- Add OSV-Scanner adapter for lockfiles and transitive dependencies.
- Add Gitleaks/detect-secrets adapter with secret redaction and Git-history mode.
- Add zizmor adapter for GitHub Actions workflows.
- Add Syft/Grype SBOM and artifact evidence stage.
- Add OpenSSF malicious-packages/package-analysis feed integration without installing packages.
- Add coverage matrix and per-tool version/feed provenance to every report.

## P2 — isolation and rebuild

- Select supported isolation backends per OS.
- Build an approval-gated execution broker and trace schema.
- Implement independent rebuild mode with provenance and license gates.
- Add release SBOM and license report.
- Add optional in-toto/SLSA provenance and Sigstore/Cosign verification.

## P3 — ecosystem

- Publish adapter examples for Codex, Claude Code, Grok, Gemini, Cursor, and generic JSON hosts.
- Add compatibility matrix in CI using only synthetic repositories.

