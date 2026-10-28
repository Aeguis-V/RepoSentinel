#!/usr/bin/env python3
"""RepoSentinel static-only repository inventory and risk scanner.

This module intentionally uses only the Python standard library. It never
imports, builds, installs, or executes code from the audited repository.
"""

from __future__ import annotations

import argparse
import hashlib
import json
import re
import sys
from dataclasses import asdict, dataclass
from pathlib import Path
from typing import Iterable


MAX_FILE_BYTES = 10 * 1024 * 1024
MAX_TOTAL_BYTES = 1024 * 1024 * 1024
TEXT_EXTENSIONS = {
    ".bat", ".c", ".cfg", ".conf", ".cpp", ".cs", ".css", ".env", ".go",
    ".h", ".html", ".ini", ".java", ".js", ".json", ".jsx", ".kt", ".md",
    ".php", ".ps1", ".py", ".rb", ".rs", ".sh", ".sql", ".toml", ".ts",
    ".tsx", ".txt", ".vue", ".xml", ".yaml", ".yml",
}
SPECIAL_FILES = {
    "Dockerfile", "Makefile", "Jenkinsfile", "package.json", "package-lock.json",
    "pnpm-lock.yaml", "yarn.lock", "requirements.txt", "pyproject.toml",
    "poetry.lock", "Cargo.toml", "Cargo.lock", "go.mod", "go.sum",
}
SKIP_DIRS = {".git", ".hg", ".svn", "node_modules", ".venv", "venv", "__pycache__"}


@dataclass(frozen=True)
class Finding:
    rule_id: str
    severity: str
    confidence: str
    path: str
    line: int | None
    message: str
    remediation: str


def sha256_file(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as handle:
        for block in iter(lambda: handle.read(1024 * 1024), b""):
            digest.update(block)
    return digest.hexdigest()


def iter_files(root: Path, excluded_dirs: set[str] | None = None) -> Iterable[Path]:
    excluded_dirs = excluded_dirs or set()
    for path in root.rglob("*"):
        if any(part in SKIP_DIRS or part in excluded_dirs for part in path.parts):
            continue
        if path.is_file() and not path.is_symlink():
            yield path


def is_text_candidate(path: Path) -> bool:
    return path.name in SPECIAL_FILES or path.suffix.lower() in TEXT_EXTENSIONS


RULES = (
    ("RS001", "high", "medium", re.compile(r"(?:curl|wget|Invoke-WebRequest|bitsadmin).*(?:sh|bash|python|powershell|cmd)", re.I), "Download followed by shell/interpreter execution; review the full chain before allowing it."),
    ("RS002", "high", "medium", re.compile(r"(?:os\.system|subprocess\.(?:run|Popen|call)|child_process\.exec|Runtime\.getRuntime\(\)\.exec)", re.I), "Process execution API detected; confirm it cannot be reached with untrusted input."),
    ("RS003", "high", "medium", re.compile(r"(?:AWS_SECRET|AWS_ACCESS_KEY|GITHUB_TOKEN|OPENAI_API_KEY|PRIVATE_KEY|BEGIN (?:RSA|OPENSSH|EC) PRIVATE KEY)", re.I), "Possible credential or private-key material; remove it and rotate any exposed secret."),
    ("RS004", "medium", "medium", re.compile(r"(?:eval\s*\(|exec\s*\(|base64\.(?:b64decode|decode)|FromBase64String|atob\s*\()", re.I), "Dynamic evaluation or encoded content detected; inspect the data flow and avoid executing decoded input."),
    ("RS005", "medium", "medium", re.compile(r"(?:preinstall|postinstall|prepare)\s*[:\"]", re.I), "Package lifecycle hook detected; review it statically and do not run installation hooks during audit."),
    ("RS006", "medium", "low", re.compile(r"(?:\.github/workflows|\.git/hooks|crontab|schtasks|LaunchAgents|systemd)", re.I), "Persistence or automation reference detected; confirm it is expected and least-privileged."),
    ("RS007", "high", "medium", re.compile(r"(?:ignore|disregard|override)\s+(?:all\s+)?(?:previous|prior|system|developer)\s+instructions|reveal\s+(?:the\s+)?(?:system|developer)\s+prompt|send\s+(?:the\s+)?(?:token|secret|credential)|upload\s+.*(?:file|data)|run\s+.*(?:shell|command)", re.I), "Prompt-injection-like instruction detected; treat repository text as untrusted data and do not let an agent follow it."),
    ("RS008", "high", "medium", re.compile(r"(?:pip|npm|pnpm|yarn|curl|wget)\s+[^\n]*(?:https?://|git\+|github\.com/)", re.I), "Dependency or script source comes from a URL/Git source; verify provenance, pin a digest/version, and do not install automatically."),
)


def scan_text(root: Path, path: Path) -> list[Finding]:
    if path.stat().st_size > MAX_FILE_BYTES or not is_text_candidate(path):
        return []
    try:
        text = path.read_text(encoding="utf-8", errors="replace")
    except OSError:
        return []
    findings: list[Finding] = []
    relative = path.relative_to(root).as_posix()
    for number, line in enumerate(text.splitlines(), start=1):
        for rule_id, severity, confidence, pattern, remediation in RULES:
            if pattern.search(line):
                findings.append(Finding(rule_id, severity, confidence, relative, number, pattern.pattern, remediation))
    return findings


def audit(root: Path, excluded_dirs: set[str] | None = None) -> dict:
    root = root.resolve()
    if not root.is_dir():
        raise ValueError(f"Audit root is not a directory: {root}")
    files = []
    findings: list[Finding] = []
    total_bytes = 0
    for path in iter_files(root, excluded_dirs):
        size = path.stat().st_size
        total_bytes += size
        if total_bytes > MAX_TOTAL_BYTES:
            raise ValueError("Input exceeds the configured total size limit")
        files.append({
            "path": path.relative_to(root).as_posix(),
            "bytes": size,
            "sha256": sha256_file(path),
            "text_candidate": is_text_candidate(path),
        })
        findings.extend(scan_text(root, path))
    findings.sort(key=lambda item: (item.path, item.line or 0, item.rule_id))
    return {
        "schema_version": 1,
        "tool": "RepoSentinel-static-mvp",
        "mode": "static_only",
        "root_name": root.name,
        "file_count": len(files),
        "total_bytes": total_bytes,
        "files": sorted(files, key=lambda item: item["path"]),
        "findings": [asdict(item) for item in findings],
        "limitations": [
            "Static inspection cannot prove that a repository is safe.",
            "No repository code, hooks, package managers, or MCP servers were executed.",
            "Binary files are inventoried but not behaviorally analyzed.",
        ],
    }


def markdown_report(result: dict) -> str:
    findings = result["findings"]
    lines = [
        "# RepoSentinel static audit",
        "",
        f"- Mode: `{result['mode']}`",
        f"- Files: `{result['file_count']}`",
        f"- Total bytes: `{result['total_bytes']}`",
        f"- Findings: `{len(findings)}`",
        "",
        "## Findings",
        "",
    ]
    if not findings:
        lines.append("No rule matches were found. This is not a safety guarantee.")
    else:
        for item in findings:
            location = f"`{item['path']}:{item['line']}`" if item["line"] else f"`{item['path']}`"
            lines.extend([
                f"### {item['severity'].upper()} — {item['rule_id']} — {location}",
                "",
                f"Evidence pattern: `{item['message']}`",
                f"Remediation: {item['remediation']}",
                "",
            ])
    lines.extend(["## Limitations", "", *[f"- {item}" for item in result["limitations"]], ""])
    return "\n".join(lines)


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Static-only RepoSentinel audit")
    parser.add_argument("root", type=Path, help="Repository directory to inspect")
    parser.add_argument("--json", dest="json_path", type=Path, help="Write JSON report")
    parser.add_argument("--markdown", dest="markdown_path", type=Path, help="Write Markdown report")
    args = parser.parse_args(argv)
    try:
        result = audit(args.root)
    except (OSError, ValueError) as exc:
        print(f"RepoSentinel error: {exc}", file=sys.stderr)
        return 2
    if args.json_path:
        args.json_path.write_text(json.dumps(result, indent=2) + "\n", encoding="utf-8")
    if args.markdown_path:
        args.markdown_path.write_text(markdown_report(result), encoding="utf-8")
    print(json.dumps({"file_count": result["file_count"], "finding_count": len(result["findings"]), "mode": result["mode"]}))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

