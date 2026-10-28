"""Safe, archive-only source acquisition for RepoSentinel."""

from __future__ import annotations

import io
import re
import json
import urllib.parse
import urllib.request
import zipfile
from pathlib import Path

MAX_ARCHIVE_BYTES = 100 * 1024 * 1024
MAX_EXTRACTED_BYTES = 1024 * 1024 * 1024
GITHUB_RE = re.compile(r"^https?://github\.com/([^/]+)/([^/#?]+?)(?:\.git)?/?(?:[?#].*)?$")


def github_repository_parts(url: str) -> tuple[str, str]:
    match = GITHUB_RE.match(url.strip())
    if not match:
        raise ValueError("Only public github.com repository URLs are supported in URL mode")
    return match.groups()


def github_archive_url(url: str) -> tuple[str, str]:
    owner, repo = github_repository_parts(url)
    api_url = f"https://api.github.com/repos/{owner}/{repo}"
    request = urllib.request.Request(api_url, headers={"Accept": "application/vnd.github+json", "User-Agent": "RepoSentinel/0.1"})
    with urllib.request.urlopen(request, timeout=30) as response:
        metadata = json.loads(response.read(1024 * 1024).decode("utf-8"))
    branch = metadata.get("default_branch")
    if not isinstance(branch, str) or not branch or any(char in branch for char in "\\\r\n"):
        raise ValueError("GitHub did not provide a usable default branch")
    return f"https://codeload.github.com/{owner}/{repo}/zip/refs/heads/{urllib.parse.quote(branch, safe='')}" , branch


def _safe_member_path(root: Path, name: str) -> Path:
    target = (root / name).resolve()
    if root.resolve() not in target.parents and target != root.resolve():
        raise ValueError(f"Archive path escapes extraction root: {name}")
    return target


def extract_zip(data: bytes, destination: Path) -> Path:
    destination.mkdir(parents=True, exist_ok=True)
    total = 0
    with zipfile.ZipFile(io.BytesIO(data)) as archive:
        members = archive.infolist()
        for member in members:
            target = _safe_member_path(destination, member.filename)
            total += member.file_size
            if total > MAX_EXTRACTED_BYTES:
                raise ValueError("Archive exceeds the configured extracted-size limit")
            if member.is_dir():
                target.mkdir(parents=True, exist_ok=True)
                continue
            target.parent.mkdir(parents=True, exist_ok=True)
            with archive.open(member, "r") as source, target.open("wb") as output:
                remaining = member.file_size
                while remaining:
                    block = source.read(min(1024 * 1024, remaining))
                    if not block:
                        raise ValueError("Archive ended before a member was fully read")
                    output.write(block)
                    remaining -= len(block)
    directories = [path for path in destination.iterdir() if path.is_dir()]
    return directories[0] if len(directories) == 1 else destination


def acquire(source: str, workspace: Path) -> tuple[Path, dict]:
    local = Path(source)
    if local.exists():
        if not local.is_dir():
            raise ValueError("Local source must be a directory")
        return local.resolve(), {"kind": "local", "source": str(local.resolve())}

    archive_url, branch = github_archive_url(source)
    request = urllib.request.Request(archive_url, headers={"User-Agent": "RepoSentinel/0.1"})
    with urllib.request.urlopen(request, timeout=30) as response:
        data = response.read(MAX_ARCHIVE_BYTES + 1)
    if len(data) > MAX_ARCHIVE_BYTES:
        raise ValueError("Downloaded archive exceeds the configured size limit")
    destination = workspace / "source"
    root = extract_zip(data, destination)
    return root, {"kind": "github_archive", "source": source, "archive_url": archive_url, "branch": branch, "bytes": len(data)}

