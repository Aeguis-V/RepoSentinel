# Test plan

## Safe tests now

- Documentation link and structure checks.
- Deterministic inventory tests on synthetic fixtures.
- Parser tests for manifests and lockfiles using text only.
- Rule tests for benign and intentionally suspicious snippets.
- Prompt-injection fixtures that attempt to override instructions or request secrets/tool use.
- Dependency fixtures with registry, URL, Git, and unpinned sources.
- Path traversal, symlink, size, encoding, and malformed-input tests.
- Exclusion tests proving generated reports and caches do not contaminate a scan when explicitly excluded.
- Golden JSON/Markdown report tests.
- Adapter contract tests using a fake core and no external services.

## Deferred tests

- Dynamic behavior tests in a disposable, network-denied worker.
- Advisory feed integration with pinned fixtures.
- MCP update monitoring against mock metadata.

## Prohibited in routine tests

Running arbitrary project install/build/test scripts, package managers against unknown manifests, remote MCP servers, or user credentials.

