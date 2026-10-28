# Isolated execution design

Dynamic execution is planned, not enabled by this workspace.

Required properties:

- Disposable VM/container/sandbox owned by the operator.
- Read-only input snapshot and separate writable scratch area.
- Empty or synthetic environment; no host credentials, sockets, SSH keys, cloud metadata, or agent tokens.
- Network disabled by default; explicit allowlist only for a future controlled experiment.
- CPU, memory, process, file, and wall-clock limits.
- Syscall/process/file/network trace collection where supported.
- Kill switch and cleanup verification.
- Reproducible fixture set and operator approval before each run.

If a host cannot provide these guarantees, the adapter must return `dynamic_analysis_unavailable` and continue only with static analysis.

