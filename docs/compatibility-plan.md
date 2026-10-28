# Compatibility plan

## Contract

The portable core is the source of truth. Each host adapter must support: input path or archive, policy path, report destination, JSON result, human summary, exit status, and explicit refusal when required isolation is unavailable.

## Host mapping

| Host | Integration shape | Required constraint |
|---|---|---|
| Codex | CLI/task wrapper | Keep core independent of Codex APIs; use local files and explicit approvals |
| Claude Code | CLI skill/hook wrapper | Never rely on Claude-specific prompt conventions for safety |
| Grok | CLI/API wrapper | Treat network and model context as optional |
| Gemini | CLI/API wrapper | Keep credentials outside repository and adapter config |
| Cursor | command/task integration | Avoid editor-only assumptions; support headless invocation |
| Future agents | JSON/CLI contract | Version the schema; adapters should be replaceable |

Compatibility is behavioral, not a claim that every host exposes identical sandboxing. The adapter must report host capabilities and downgrade safely when isolation or approvals are missing.

