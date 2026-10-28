# RepoSentinel security audit

- Source: `C:\Vishak - Main Folder\Work\Agents - Universal\RepoSentinel`
- Acquisition: `local`
- Mode: `static_only`
- Files: `37`
- Findings: `9`
- Actionable findings: `0`

## What was scanned

- **Languages:** PowerShell: unparsed; Python: unparsed; Shell: unparsed; YAML: unparsed
- **Dependency files:** pyproject.toml
- **Dependency entries:** None detected
- **Install script files:** config/policy.example.yaml, packaging/build.ps1, packaging/build.sh, src/metadata.py, src/reporting.py, src/reposentinel.py
- **Lifecycle hooks:** src/metadata.py, src/reposentinel.py
- **Agent/skill files:** None detected
- **MCP files:** None detected
- **Network hosts:** api.github.com, codeload.github.com, example.invalid., github.com
- **Tool references:** codeql, mcp-scan, scorecard, semgrep, trivy
- **Permission indicators:** src/metadata.py
- **Prompt-injection indicators:** src/metadata.py, tests/safe-fixtures/instruction.md

## Actionable findings

No actionable repository-content findings were found. This is not proof that the source is safe.
## Expected detector-test findings

9 expected findings were retained to prove the scanner detects dangerous patterns in its own tests. They are not user-repository findings.

- `RS007` `detector_definition` at `src/metadata.py:65`
- `RS005` `detector_definition` at `src/metadata.py:67`
- `RS005` `detector_definition` at `src/metadata.py:70`
- `RS001` `detector_definition` at `src/reposentinel.py:69`
- `RS003` `detector_definition` at `src/reposentinel.py:71`
- `RS004` `detector_definition` at `src/reposentinel.py:72`
- `RS006` `detector_definition` at `src/reposentinel.py:74`
- `RS007` `intentional_test_fixture` at `tests/safe-fixtures/instruction.md:1`
- `RS002` `intentional_test_fixture` at `tests/safe-fixtures/suspicious.py:3`
## External checks

No external scanner is invoked automatically. Optional integrations are reported separately and require explicit enablement.

## Limitations

- Static inspection cannot prove that a repository is safe.
- No repository code, hooks, package managers, or MCP servers were executed.
- Binary files are inventoried but not behaviorally analyzed.
- The source archive was downloaded/extracted as data; repository code was not executed.
- External tools such as Semgrep, Trivy, CodeQL, Scorecard, and MCP Scan were not invoked unless explicitly configured.
- A static scan cannot prove the absence of malware or prompt injection.

