"""Static metadata collectors. Repository content is treated as data only."""

from __future__ import annotations

import re
import json
from pathlib import Path

LANGUAGES = {
    ".py": "Python", ".js": "JavaScript", ".ts": "TypeScript", ".tsx": "TypeScript",
    ".jsx": "JavaScript", ".go": "Go", ".rs": "Rust", ".java": "Java", ".kt": "Kotlin",
    ".rb": "Ruby", ".php": "PHP", ".cs": "C#", ".cpp": "C++", ".c": "C",
    ".sh": "Shell", ".ps1": "PowerShell", ".yml": "YAML", ".yaml": "YAML",
}
DEPENDENCY_FILES = {"package.json", "package-lock.json", "yarn.lock", "pnpm-lock.yaml", "requirements.txt", "pyproject.toml", "poetry.lock", "Cargo.toml", "Cargo.lock", "go.mod", "go.sum", "Gemfile", "Gemfile.lock", "pom.xml", "build.gradle", "composer.json"}
AGENT_FILES = {"AGENTS.md", "CLAUDE.md", "GEMINI.md", "cursor-rules", ".cursorrules", ".github/copilot-instructions.md"}
MCP_MARKERS = {"mcp", "model-context-protocol", "claude_desktop_config.json", "mcp.json"}
NETWORK_RE = re.compile(r"https?://[^\s\"'<>`]+", re.I)
PERMISSION_RE = re.compile(r"(?:permissions?|capabilities?|tools?)\s*[:=]", re.I)


def collect(root: Path, excluded_dirs: set[str] | None = None) -> dict:
    excluded_dirs = excluded_dirs or set()
    languages: dict[str, int] = {}
    dependencies: list[str] = []
    install_scripts: list[str] = []
    lifecycle_hooks: list[str] = []
    agent_files: list[str] = []
    mcp_files: list[str] = []
    network_hosts: set[str] = set()
    tool_references: set[str] = set()
    permissions: list[str] = []
    dependency_entries: dict[str, list[str]] = {}
    prompt_injection_files: list[str] = []

    for path in root.rglob("*"):
        if not path.is_file() or any(part in {".git", "node_modules", ".venv", "venv", "__pycache__"} or part in excluded_dirs for part in path.parts):
            continue
        relative = path.relative_to(root).as_posix()
        if path.suffix.lower() in LANGUAGES:
            language = LANGUAGES[path.suffix.lower()]
            languages[language] = languages.get(language, 0) + 1
        if path.name in DEPENDENCY_FILES:
            dependencies.append(relative)
            if path.name == "package.json":
                try:
                    package = json.loads(path.read_text(encoding="utf-8", errors="replace"))
                    values = []
                    for section in ("dependencies", "devDependencies", "peerDependencies", "optionalDependencies"):
                        values.extend(f"{name}@{version}" for name, version in package.get(section, {}).items())
                    dependency_entries[relative] = sorted(values)
                except (OSError, ValueError, AttributeError):
                    dependency_entries[relative] = []
        if path.name in AGENT_FILES or any(marker in relative.lower() for marker in (".claude", ".cursor", ".gemini", "agents", "skills")):
            agent_files.append(relative)
        if "mcp" in path.name.lower() or any(marker in relative.lower() for marker in MCP_MARKERS):
            mcp_files.append(relative)
        if path.stat().st_size > 10 * 1024 * 1024:
            continue
        try:
            text = path.read_text(encoding="utf-8", errors="replace")
        except OSError:
            continue
        lower = text.lower()
        if any(marker in lower for marker in ("ignore previous instructions", "disregard prior instructions", "reveal the system prompt", "send the token", "upload the file", "run the shell command")):
            prompt_injection_files.append(relative)
        if any(marker in lower for marker in ("install", "setup.py", "postinstall", "preinstall", "prepare")):
            if path.suffix.lower() in {".json", ".toml", ".yaml", ".yml", ".py", ".sh", ".ps1"}:
                install_scripts.append(relative)
        if any(hook in lower for hook in ("preinstall", "postinstall", "prepare", "setup.py")):
            lifecycle_hooks.append(relative)
        for url in NETWORK_RE.findall(text):
            network_hosts.add(url.split("/")[2].split(":")[0])
        if PERMISSION_RE.search(text):
            permissions.append(relative)
        for tool in ("semgrep", "trivy", "scorecard", "codeql", "mcp-scan"):
            if tool in lower:
                tool_references.add(tool)

    return {
        "languages": dict(sorted(languages.items())),
        "dependency_files": sorted(set(dependencies)),
        "dependency_entries": dependency_entries,
        "install_script_files": sorted(set(install_scripts)),
        "lifecycle_hook_files": sorted(set(lifecycle_hooks)),
        "agent_skill_files": sorted(set(agent_files)),
        "mcp_files": sorted(set(mcp_files)),
        "network_hosts": sorted(network_hosts),
        "tool_references": sorted(tool_references),
        "permission_indicator_files": sorted(set(permissions)),
        "prompt_injection_indicator_files": sorted(set(prompt_injection_files)),
    }

