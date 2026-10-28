# Distribution plan

RepoSentinel is distributed primarily as source, a Git repository, or a ZIP. A standalone executable is optional and is not the recommended initial distribution model.

## Universal CLI package

The source package is portable across Windows, macOS, and Linux with Python 3.10 or newer. It has no third-party runtime dependencies. Run:

```text
python src/reposentinel.py PATH --json report.json --markdown report.md
```

The CLI is host-neutral: Codex, Claude Code, Gemini, Grok, Cursor, or another agent can call it as a local command and consume the JSON result. An adapter should pass a user-approved path and never pass credentials or hidden host state.

On Windows, `Invoke-RepoSentinel.ps1` is the simple user-facing launcher. Example:

```powershell
.\Invoke-RepoSentinel.ps1 -Source "https://github.com/OWNER/REPOSITORY" -Format html
```

## Standalone executable

On a build machine with Python and an already-approved PyInstaller installation, use:

- Windows: `powershell -ExecutionPolicy Bypass -File packaging/build.ps1`
- macOS/Linux: `PYTHON=python3 sh packaging/build.sh`

The build scripts do not install packages, access the network, or execute the audited repository. They only bundle the RepoSentinel source into a single executable. Build separately on each target operating system; do not assume a Windows binary works on macOS or Linux.

The source ZIP/GitHub project is the preferred form for public review because users can inspect the code and reproduce the build. No `.exe` is required for the source-based workflow.

## Sharing checklist

- Share the ZIP or a versioned Git repository.
- Include the license, version, SHA-256, and release notes.
- Tell users that reports are risk signals, not proof of safety.
- Keep network access, package installation, MCP connections, and target-code execution disabled by default.
- Publish the exact policy and scanner version used for each report.

