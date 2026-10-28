# RepoSentinel

RepoSentinel is a cross-platform repository safety auditor for AI-assisted development environments. It is intended to inspect source trees, dependencies, scripts, MCP/agent integrations, and suspicious behavior without executing untrusted repository code.

## Workspace status

This workspace now contains a dependency-free, static-only URL/local audit MVP in addition to the project documentation. The requested source inputs were not present in the current environment:

- `/mnt/data/RepoSentinel-v1-cross-platform.zip`
- `/mnt/data/RepoSentinel-v1`

No scanner or adapter files were found elsewhere under the accessible user workspace, and no files were overwritten or fabricated. Put the original archive or source tree under `src/intake/` and record the import in `docs/decision-log.md`. The existing scanner and adapters should then be copied into `src/` unchanged before any refactoring.

## Contents

- `docs/vision-and-scope.md` — product vision, scope, and status boundaries
- `docs/architecture.md` — portable architecture and data flow
- `docs/security-threat-model.md` — threats, trust boundaries, and mitigations
- `docs/compatibility-plan.md` — Codex, Claude Code, Grok, Gemini, Cursor, and future agents
- `docs/audit-workflow.md` — repository security audit procedure
- `docs/monitoring-design.md` — dependency and MCP update monitoring
- `docs/isolation-design.md` — safe, opt-in execution design
- `docs/reverse-engineering-mode.md` — independent rebuild mode
- `docs/test-plan.md` — safe test strategy
- `docs/acceptance-criteria.md` — definition of done
- `docs/decision-log.md` — dated decisions and unknowns
- `docs/backlog.md` — prioritized implementation backlog
- `config/policy.example.yaml` — portable policy shape, not executable configuration
- `src/intake/README.md` — source import instructions and provenance
- `src/reposentinel.py` — static-only inventory, hashing, rule scan, and report generator
- `Invoke-RepoSentinel.ps1` — one-command Windows launcher for GitHub/local scans
- `skills/reposentinel-audit/` — shareable cross-agent skill package for safe repository audits
- `tests/test_static_mvp.py` — safe tests using synthetic fixtures only
- `packaging/` — install-free build scripts for a standalone executable
- `docs/distribution.md` — sharing and compatibility guidance
- `docs/established-tools.md` — layered Semgrep/Trivy/Scorecard/CodeQL/MCP Scan plan
- `docs/coverage-matrix.md` — risk-area coverage and prioritized additions
- `docs/provenance-and-licensing.md` — original-authorship, licensing, and evidence policy
- `NOTICE.md` — external integration and attribution boundary

## Explicit safety boundary

This project does not deploy, install unknown packages, invoke repository build/test scripts, connect to MCP servers, or execute repository code during intake. Any future dynamic analysis must be separately enabled, isolated, time-limited, network-denied by default, and fully logged.

## Safe MVP usage

From the project root:

```text
python -m src.cli https://github.com/OWNER/REPOSITORY --format html --output reports/repository.html
```

This downloads the public GitHub source archive, extracts it with traversal and size checks, reads files only, and writes a report. It does not clone with Git, execute audited code, install dependencies, connect to MCP servers, or run external scanners automatically.

For a self-scan where reports are stored inside the project, exclude generated output: `python -m src.cli . --exclude-dir reports --format html --output reports/self-audit.html`.

## One-command Windows usage

```powershell
.\Invoke-RepoSentinel.ps1 -Source "https://github.com/OWNER/REPOSITORY" -Format html
```

This downloads only the public source archive, performs a static scan, and writes `reports\repository-audit.html`. It does not execute the repository or install its dependencies.

## Sharing

The preferred public distribution is the inspectable source repository or ZIP. Users can run the universal CLI with Python 3.10+; a standalone executable remains optional. The project does not silently download Python, PyInstaller, packages, or agent integrations.

## Next action

Restore the original source/archive into `src/intake/`, preserve the original scanner/adapters, and compare them against this MVP before claiming feature completeness.

