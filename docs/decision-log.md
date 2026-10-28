# Decision log

## 2026-10-29 — project workspace created

Created a persistent project folder under the task outputs area. The requested `/mnt/data/RepoSentinel-v1-cross-platform.zip` and `/mnt/data/RepoSentinel-v1` were not accessible, and no matching files were found in the accessible user workspace. Therefore, no scanner or adapter files were altered or claimed as present.

## 2026-10-29 — static-first boundary

Static inspection is the default. Repository code, install hooks, MCP servers, and unknown packages are not executed or installed during intake.

## 2026-10-29 — portability boundary

The core uses a host-neutral CLI/JSON contract. Host integrations are thin adapters and must report capability differences rather than pretending all AI environments provide identical isolation.

## 2026-10-29 — safe static MVP

Added a standard-library-only static scanner with file inventory, SHA-256 fingerprints, bounded text inspection, deterministic rule IDs, and JSON/Markdown output. It does not execute repository code, install dependencies, or connect to MCP services.

## 2026-10-29 — distribution approach

Selected a two-layer distribution model: a dependency-free Python CLI for universal agent integration, plus optional per-OS standalone builds using an already-approved PyInstaller environment. Build scripts never install a runtime or builder automatically.

## 2026-10-29 — URL-first source audit

Expanded the MVP to accept public GitHub repository URLs, download the source archive only, enforce archive traversal/size limits, collect repository/agent/MCP/network metadata, and render JSON/Markdown/HTML reports. PDF/DOCX remain host-conversion targets rather than hidden runtime dependencies.

## 2026-10-29 — source-first distribution

The preferred public distribution is an inspectable GitHub repository or ZIP. Standalone executables are optional because users may reasonably distrust opaque binaries; reproducible builds and source review take priority.

## 2026-10-29 — prompt and dependency guardrails

Added explicit static indicators for prompt-injection language, secret/tool exfiltration requests, and URL/Git dependency sources. These are risk signals only; they do not claim to prove malicious intent.

## Open decisions

- Exact language/runtime for the core after source intake.
- Rule engine and schema version after inspecting the existing implementation.
- Supported advisory sources and retention policy.
- Which isolation backend is available on the operator's machines.

