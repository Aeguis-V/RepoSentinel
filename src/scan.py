"""Orchestration for safe RepoSentinel scans."""

from __future__ import annotations

from pathlib import Path

from .metadata import collect
from .reposentinel import audit


def run(root: Path, source: dict, excluded_dirs: set[str] | None = None) -> dict:
    result = audit(root, excluded_dirs)
    for finding in result["findings"]:
        path = finding["path"].replace("\\", "/")
        if path.startswith("tests/safe-fixtures/"):
            finding["classification"] = "intentional_test_fixture"
            finding["expected"] = True
        elif path in {"src/reposentinel.py", "src/metadata.py"}:
            finding["classification"] = "detector_definition"
            finding["expected"] = True
        elif path.startswith("reports/"):
            finding["classification"] = "generated_report_artifact"
            finding["expected"] = True
        else:
            finding["classification"] = "repository_content"
            finding["expected"] = False
    result["source"] = source
    result["metadata"] = collect(root, excluded_dirs)
    result["mode"] = "static_only"
    result["limitations"] += [
        "The source archive was downloaded/extracted as data; repository code was not executed.",
        "External tools such as Semgrep, Trivy, CodeQL, Scorecard, and MCP Scan were not invoked unless explicitly configured.",
        "A static scan cannot prove the absence of malware or prompt injection.",
    ]
    result["actionable_finding_count"] = sum(1 for item in result["findings"] if not item.get("expected", False))
    result["expected_finding_count"] = len(result["findings"]) - result["actionable_finding_count"]
    return result

