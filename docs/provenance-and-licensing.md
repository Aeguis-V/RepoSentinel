# Provenance and licensing policy

RepoSentinel's implementation, prompts, rule descriptions, and reports should be authored in this project. External projects may influence design, but their code must not be copied without an explicit license review.

## Rules

1. Prefer adapters that call an already-installed tool and normalize its output.
2. Prefer public schemas, specifications, and APIs over copying implementation code.
3. Record every external tool, feed, schema, or specification used in `NOTICE.md` and the report metadata.
4. Preserve required copyright and license notices when code or bundled assets are used.
5. Do not present third-party findings or databases as RepoSentinel's proprietary source.
6. Keep original RepoSentinel rules and prompts separately authored, tested, and versioned.
7. Generate an SBOM for RepoSentinel releases and include dependency licenses.

The product can have its own name, interface, report format, policy language, and orchestration logic while remaining legally honest about external components.

## Security provenance additions

- Verify signed releases or attestations when available.
- Record the repository commit/archive hash and default branch.
- Record tool versions, advisory database versions, and timestamps.
- Support in-toto/SLSA-style provenance for future RepoSentinel releases.
- Support Sigstore/Cosign verification for release artifacts where applicable.

