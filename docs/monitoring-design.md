# Dependency and MCP update monitoring

Monitoring is a separate, scheduled process from repository scanning. It should observe manifests, lockfiles, adapter versions, MCP server metadata, and trusted advisory feeds without executing the target project.

Each observation records package/server identity, resolved version, source, timestamp, checksum where available, and policy impact. Updates are classified as patch/minor/major, security advisory, permission change, endpoint change, or unknown.

The monitor must use allowlisted sources, bounded network access, signed or checksummed metadata when supported, cache results, avoid sending source code, and notify only on meaningful changes. An update must trigger a fresh static audit before adoption; no automatic install or MCP connection is allowed in v1.

