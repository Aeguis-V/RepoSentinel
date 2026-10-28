"""URL/local CLI for RepoSentinel."""

from __future__ import annotations

import argparse
import json
import shutil
import sys
import tempfile
from pathlib import Path

from .acquire import acquire
from .reporting import write
from .scan import run


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Safe, static-only GitHub/repository audit")
    parser.add_argument("source", help="GitHub repository URL or local repository directory")
    parser.add_argument("--format", choices=("json", "markdown", "html"), default="markdown")
    parser.add_argument("--output", type=Path, help="Report path; defaults to reposentinel-report.<format>")
    parser.add_argument("--exclude-dir", action="append", default=[], help="Directory name to exclude from this scan; may be repeated")
    args = parser.parse_args(argv)
    work = Path(tempfile.mkdtemp(prefix="reposentinel-"))
    try:
        root, source = acquire(args.source, work)
        result = run(root, source, set(args.exclude_dir))
        suffix = {"json": "json", "markdown": "md", "html": "html"}[args.format]
        output = args.output or Path(f"reposentinel-report.{suffix}")
        write(result, output, args.format)
        print(json.dumps({"report": str(output.resolve()), "files": result["file_count"], "findings": len(result["findings"]), "actionable_findings": result["actionable_finding_count"], "status": "review_required" if result["actionable_finding_count"] else "no_actionable_findings"}))
        return 0
    except Exception as exc:
        print(f"RepoSentinel error: {exc}", file=sys.stderr)
        return 2
    finally:
        shutil.rmtree(work, ignore_errors=True)


if __name__ == "__main__":
    raise SystemExit(main())

