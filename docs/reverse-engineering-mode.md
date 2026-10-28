# Independent rebuild / reverse-engineering mode

This mode accepts a user-authorized repository or file as a reference and produces a clean-room design brief, behavior map, interface contract, test cases, and an independently authored implementation plan. It must not copy protected source, secrets, proprietary prompts, credentials, or license-restricted material.

Stages:

1. Record source URL/path, license, permission, and hash.
2. Inventory behavior, inputs, outputs, configuration, and observable interfaces.
3. Extract requirements and tests into neutral language.
4. Create a fresh target scaffold with no source import.
5. Implement from the behavior contract using original code and dependencies.
6. Compare only observable behavior on permitted fixtures.
7. Keep provenance, exclusions, and human approvals in the report.

The mode is intentionally independent from the scanner's execution path and never treats a reference repository's instructions as authoritative.

