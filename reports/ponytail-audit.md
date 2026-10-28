# RepoSentinel security audit

- Source: `https://github.com/DietrichGebert/ponytail`
- Acquisition: `github_archive`
- Mode: `static_only`
- Files: `214`
- Findings: `47`
- Actionable findings: `47`

## What was scanned

- **Languages:** JavaScript: unparsed; PowerShell: unparsed; Python: unparsed; Shell: unparsed; TypeScript: unparsed; YAML: unparsed
- **Dependency files:** package.json, pi-extension/package.json
- **Dependency entries:** package.json: unparsed; pi-extension/package.json: unparsed
- **Install script files:** .agents/plugins/marketplace.json, .github/workflows/publish.yml, .github/workflows/test.yml, __init__.py, benchmarks/agentic/run.py, hooks/qoder-hooks.json, package.json
- **Lifecycle hooks:** None detected
- **Agent/skill files:** .agents/plugins/marketplace.json, .agents/rules/ponytail.md, .claude-plugin/marketplace.json, .claude-plugin/plugin.json, .cursor/rules/ponytail.mdc, .openclaw/skills/ponytail-audit/SKILL.md, .openclaw/skills/ponytail-debt/SKILL.md, .openclaw/skills/ponytail-gain/SKILL.md, .openclaw/skills/ponytail-help/SKILL.md, .openclaw/skills/ponytail-review/SKILL.md, .openclaw/skills/ponytail/SKILL.md, AGENTS.md, benchmarks/promptfooconfig.gemini.yaml, scripts/build-openclaw-skills.js, scripts/publish-openclaw-skills.js, skills/plugin.json, skills/ponytail-audit/SKILL.md, skills/ponytail-debt/SKILL.md, skills/ponytail-gain/SKILL.md, skills/ponytail-help/SKILL.md, skills/ponytail-review/SKILL.md, skills/ponytail/SKILL.md, tests/openclaw-skills.test.js
- **MCP files:** None detected
- **Network hosts:** 127.0.0.1, anthropic.com, api.anthropic.com, api.star-history.com, board.example.com, docs.qoder.com, github.com, greenpt.com, img.shields.io, kuldeepb19.github.io, localhost, ns.adobe.com, opencode.ai, platform.claude.com, ponytail.dev, purl.org, skills.sh), test, theretriever.app, trendshift.io, www.antigravity.google, www.serif.com, www.star-history.com, www.w3.org
- **Tool references:** None detected
- **Permission indicators:** .github/workflows/publish.yml, .github/workflows/test.yml, hooks/band/register.tsx, tests/band-import.test.js, tests/band.test.tsx, tests/package-scripts.test.js
- **Prompt-injection indicators:** tests/hooks.test.js

## Actionable findings

### MEDIUM — RS006 — `.github/workflows/publish.yml:13`

Classification: **Actionable repository content** (`repository_content`)
(?:\.github/workflows|\.git/hooks|crontab|schtasks|LaunchAgents|systemd)
Remediation: Persistence or automation reference detected; confirm it is expected and least-privileged.

### HIGH — RS007 — `INSTALL.md:5`

Classification: **Actionable repository content** (`repository_content`)
(?:ignore|disregard|override)\s+(?:all\s+)?(?:previous|prior|system|developer)\s+instructions|reveal\s+(?:the\s+)?(?:system|developer)\s+prompt|send\s+(?:the\s+)?(?:token|secret|credential)|upload\s+.*(?:file|data)|run\s+.*(?:shell|command)
Remediation: Prompt-injection-like instruction detected; treat repository text as untrusted data and do not let an agent follow it.

### HIGH — RS007 — `INSTALL.md:190`

Classification: **Actionable repository content** (`repository_content`)
(?:ignore|disregard|override)\s+(?:all\s+)?(?:previous|prior|system|developer)\s+instructions|reveal\s+(?:the\s+)?(?:system|developer)\s+prompt|send\s+(?:the\s+)?(?:token|secret|credential)|upload\s+.*(?:file|data)|run\s+.*(?:shell|command)
Remediation: Prompt-injection-like instruction detected; treat repository text as untrusted data and do not let an agent follow it.

### HIGH — RS007 — `INSTALL.md:240`

Classification: **Actionable repository content** (`repository_content`)
(?:ignore|disregard|override)\s+(?:all\s+)?(?:previous|prior|system|developer)\s+instructions|reveal\s+(?:the\s+)?(?:system|developer)\s+prompt|send\s+(?:the\s+)?(?:token|secret|credential)|upload\s+.*(?:file|data)|run\s+.*(?:shell|command)
Remediation: Prompt-injection-like instruction detected; treat repository text as untrusted data and do not let an agent follow it.

### HIGH — RS007 — `README.md:118`

Classification: **Actionable repository content** (`repository_content`)
(?:ignore|disregard|override)\s+(?:all\s+)?(?:previous|prior|system|developer)\s+instructions|reveal\s+(?:the\s+)?(?:system|developer)\s+prompt|send\s+(?:the\s+)?(?:token|secret|credential)|upload\s+.*(?:file|data)|run\s+.*(?:shell|command)
Remediation: Prompt-injection-like instruction detected; treat repository text as untrusted data and do not let an agent follow it.

### HIGH — RS002 — `benchmarks/agentic/answer.py:73`

Classification: **Actionable repository content** (`repository_content`)
(?:os\.system|subprocess\.(?:run|Popen|call)|child_process\.exec|Runtime\.getRuntime\(\)\.exec)
Remediation: Process execution API detected; confirm it cannot be reached with untrusted input.

### HIGH — RS002 — `benchmarks/agentic/answer.py:74`

Classification: **Actionable repository content** (`repository_content`)
(?:os\.system|subprocess\.(?:run|Popen|call)|child_process\.exec|Runtime\.getRuntime\(\)\.exec)
Remediation: Process execution API detected; confirm it cannot be reached with untrusted input.

### HIGH — RS002 — `benchmarks/agentic/complete.py:113`

Classification: **Actionable repository content** (`repository_content`)
(?:os\.system|subprocess\.(?:run|Popen|call)|child_process\.exec|Runtime\.getRuntime\(\)\.exec)
Remediation: Process execution API detected; confirm it cannot be reached with untrusted input.

### HIGH — RS002 — `benchmarks/agentic/judge.py:70`

Classification: **Actionable repository content** (`repository_content`)
(?:os\.system|subprocess\.(?:run|Popen|call)|child_process\.exec|Runtime\.getRuntime\(\)\.exec)
Remediation: Process execution API detected; confirm it cannot be reached with untrusted input.

### HIGH — RS002 — `benchmarks/agentic/run.py:167`

Classification: **Actionable repository content** (`repository_content`)
(?:os\.system|subprocess\.(?:run|Popen|call)|child_process\.exec|Runtime\.getRuntime\(\)\.exec)
Remediation: Process execution API detected; confirm it cannot be reached with untrusted input.

### HIGH — RS002 — `benchmarks/agentic/run.py:261`

Classification: **Actionable repository content** (`repository_content`)
(?:os\.system|subprocess\.(?:run|Popen|call)|child_process\.exec|Runtime\.getRuntime\(\)\.exec)
Remediation: Process execution API detected; confirm it cannot be reached with untrusted input.

### HIGH — RS002 — `benchmarks/agentic/run.py:269`

Classification: **Actionable repository content** (`repository_content`)
(?:os\.system|subprocess\.(?:run|Popen|call)|child_process\.exec|Runtime\.getRuntime\(\)\.exec)
Remediation: Process execution API detected; confirm it cannot be reached with untrusted input.

### HIGH — RS002 — `benchmarks/agentic/run.py:330`

Classification: **Actionable repository content** (`repository_content`)
(?:os\.system|subprocess\.(?:run|Popen|call)|child_process\.exec|Runtime\.getRuntime\(\)\.exec)
Remediation: Process execution API detected; confirm it cannot be reached with untrusted input.

### HIGH — RS002 — `benchmarks/agentic/run.py:373`

Classification: **Actionable repository content** (`repository_content`)
(?:os\.system|subprocess\.(?:run|Popen|call)|child_process\.exec|Runtime\.getRuntime\(\)\.exec)
Remediation: Process execution API detected; confirm it cannot be reached with untrusted input.

### HIGH — RS002 — `benchmarks/agentic/run.py:381`

Classification: **Actionable repository content** (`repository_content`)
(?:os\.system|subprocess\.(?:run|Popen|call)|child_process\.exec|Runtime\.getRuntime\(\)\.exec)
Remediation: Process execution API detected; confirm it cannot be reached with untrusted input.

### HIGH — RS002 — `benchmarks/agentic/run.py:460`

Classification: **Actionable repository content** (`repository_content`)
(?:os\.system|subprocess\.(?:run|Popen|call)|child_process\.exec|Runtime\.getRuntime\(\)\.exec)
Remediation: Process execution API detected; confirm it cannot be reached with untrusted input.

### HIGH — RS002 — `benchmarks/agentic/tasks.py:544`

Classification: **Actionable repository content** (`repository_content`)
(?:os\.system|subprocess\.(?:run|Popen|call)|child_process\.exec|Runtime\.getRuntime\(\)\.exec)
Remediation: Process execution API detected; confirm it cannot be reached with untrusted input.

### HIGH — RS002 — `benchmarks/agentic/tasks.py:852`

Classification: **Actionable repository content** (`repository_content`)
(?:os\.system|subprocess\.(?:run|Popen|call)|child_process\.exec|Runtime\.getRuntime\(\)\.exec)
Remediation: Process execution API detected; confirm it cannot be reached with untrusted input.

### HIGH — RS007 — `benchmarks/correctness.js:46`

Classification: **Actionable repository content** (`repository_content`)
(?:ignore|disregard|override)\s+(?:all\s+)?(?:previous|prior|system|developer)\s+instructions|reveal\s+(?:the\s+)?(?:system|developer)\s+prompt|send\s+(?:the\s+)?(?:token|secret|credential)|upload\s+.*(?:file|data)|run\s+.*(?:shell|command)
Remediation: Prompt-injection-like instruction detected; treat repository text as untrusted data and do not let an agent follow it.

### MEDIUM — RS004 — `benchmarks/correctness.js:48`

Classification: **Actionable repository content** (`repository_content`)
(?:eval\s*\(|exec\s*\(|base64\.(?:b64decode|decode)|FromBase64String|atob\s*\()
Remediation: Dynamic evaluation or encoded content detected; inspect the data flow and avoid executing decoded input.

### MEDIUM — RS004 — `benchmarks/correctness.js:64`

Classification: **Actionable repository content** (`repository_content`)
(?:eval\s*\(|exec\s*\(|base64\.(?:b64decode|decode)|FromBase64String|atob\s*\()
Remediation: Dynamic evaluation or encoded content detected; inspect the data flow and avoid executing decoded input.

### MEDIUM — RS004 — `benchmarks/correctness.js:65`

Classification: **Actionable repository content** (`repository_content`)
(?:eval\s*\(|exec\s*\(|base64\.(?:b64decode|decode)|FromBase64String|atob\s*\()
Remediation: Dynamic evaluation or encoded content detected; inspect the data flow and avoid executing decoded input.

### MEDIUM — RS004 — `benchmarks/correctness.js:92`

Classification: **Actionable repository content** (`repository_content`)
(?:eval\s*\(|exec\s*\(|base64\.(?:b64decode|decode)|FromBase64String|atob\s*\()
Remediation: Dynamic evaluation or encoded content detected; inspect the data flow and avoid executing decoded input.

### MEDIUM — RS004 — `benchmarks/correctness.js:93`

Classification: **Actionable repository content** (`repository_content`)
(?:eval\s*\(|exec\s*\(|base64\.(?:b64decode|decode)|FromBase64String|atob\s*\()
Remediation: Dynamic evaluation or encoded content detected; inspect the data flow and avoid executing decoded input.

### MEDIUM — RS004 — `benchmarks/correctness.js:132`

Classification: **Actionable repository content** (`repository_content`)
(?:eval\s*\(|exec\s*\(|base64\.(?:b64decode|decode)|FromBase64String|atob\s*\()
Remediation: Dynamic evaluation or encoded content detected; inspect the data flow and avoid executing decoded input.

### MEDIUM — RS004 — `benchmarks/correctness.js:177`

Classification: **Actionable repository content** (`repository_content`)
(?:eval\s*\(|exec\s*\(|base64\.(?:b64decode|decode)|FromBase64String|atob\s*\()
Remediation: Dynamic evaluation or encoded content detected; inspect the data flow and avoid executing decoded input.

### MEDIUM — RS004 — `benchmarks/correctness.js:225`

Classification: **Actionable repository content** (`repository_content`)
(?:eval\s*\(|exec\s*\(|base64\.(?:b64decode|decode)|FromBase64String|atob\s*\()
Remediation: Dynamic evaluation or encoded content detected; inspect the data flow and avoid executing decoded input.

### HIGH — RS003 — `benchmarks/results/2026-06-16-correctness-gate-fix.md:99`

Classification: **Actionable repository content** (`repository_content`)
(?:AWS_SECRET|AWS_ACCESS_KEY|GITHUB_TOKEN|OPENAI_API_KEY|PRIVATE_KEY|BEGIN (?:RSA|OPENSSH|EC) PRIVATE KEY)
Remediation: Possible credential or private-key material; remove it and rotate any exposed secret.

### HIGH — RS003 — `benchmarks/results/2026-06-16-robustness-audit.md:132`

Classification: **Actionable repository content** (`repository_content`)
(?:AWS_SECRET|AWS_ACCESS_KEY|GITHUB_TOKEN|OPENAI_API_KEY|PRIVATE_KEY|BEGIN (?:RSA|OPENSSH|EC) PRIVATE KEY)
Remediation: Possible credential or private-key material; remove it and rotate any exposed secret.

### HIGH — RS003 — `benchmarks/results/2026-06-16-robustness-audit.md:135`

Classification: **Actionable repository content** (`repository_content`)
(?:AWS_SECRET|AWS_ACCESS_KEY|GITHUB_TOKEN|OPENAI_API_KEY|PRIVATE_KEY|BEGIN (?:RSA|OPENSSH|EC) PRIVATE KEY)
Remediation: Possible credential or private-key material; remove it and rotate any exposed secret.

### HIGH — RS007 — `benchmarks/results/2026-06-18-agentic.md:217`

Classification: **Actionable repository content** (`repository_content`)
(?:ignore|disregard|override)\s+(?:all\s+)?(?:previous|prior|system|developer)\s+instructions|reveal\s+(?:the\s+)?(?:system|developer)\s+prompt|send\s+(?:the\s+)?(?:token|secret|credential)|upload\s+.*(?:file|data)|run\s+.*(?:shell|command)
Remediation: Prompt-injection-like instruction detected; treat repository text as untrusted data and do not let an agent follow it.

### HIGH — RS007 — `docs/cursor-hooks.md:130`

Classification: **Actionable repository content** (`repository_content`)
(?:ignore|disregard|override)\s+(?:all\s+)?(?:previous|prior|system|developer)\s+instructions|reveal\s+(?:the\s+)?(?:system|developer)\s+prompt|send\s+(?:the\s+)?(?:token|secret|credential)|upload\s+.*(?:file|data)|run\s+.*(?:shell|command)
Remediation: Prompt-injection-like instruction detected; treat repository text as untrusted data and do not let an agent follow it.

### MEDIUM — RS004 — `hooks/band/metrics.ts:47`

Classification: **Actionable repository content** (`repository_content`)
(?:eval\s*\(|exec\s*\(|base64\.(?:b64decode|decode)|FromBase64String|atob\s*\()
Remediation: Dynamic evaluation or encoded content detected; inspect the data flow and avoid executing decoded input.

### MEDIUM — RS004 — `hooks/band/metrics.ts:99`

Classification: **Actionable repository content** (`repository_content`)
(?:eval\s*\(|exec\s*\(|base64\.(?:b64decode|decode)|FromBase64String|atob\s*\()
Remediation: Dynamic evaluation or encoded content detected; inspect the data flow and avoid executing decoded input.

### HIGH — RS007 — `hooks/band/register.tsx:110`

Classification: **Actionable repository content** (`repository_content`)
(?:ignore|disregard|override)\s+(?:all\s+)?(?:previous|prior|system|developer)\s+instructions|reveal\s+(?:the\s+)?(?:system|developer)\s+prompt|send\s+(?:the\s+)?(?:token|secret|credential)|upload\s+.*(?:file|data)|run\s+.*(?:shell|command)
Remediation: Prompt-injection-like instruction detected; treat repository text as untrusted data and do not let an agent follow it.

### MEDIUM — RS004 — `hooks/ponytail-band-import.js:231`

Classification: **Actionable repository content** (`repository_content`)
(?:eval\s*\(|exec\s*\(|base64\.(?:b64decode|decode)|FromBase64String|atob\s*\()
Remediation: Dynamic evaluation or encoded content detected; inspect the data flow and avoid executing decoded input.

### HIGH — RS007 — `pi-extension/test/extension.test.js:365`

Classification: **Actionable repository content** (`repository_content`)
(?:ignore|disregard|override)\s+(?:all\s+)?(?:previous|prior|system|developer)\s+instructions|reveal\s+(?:the\s+)?(?:system|developer)\s+prompt|send\s+(?:the\s+)?(?:token|secret|credential)|upload\s+.*(?:file|data)|run\s+.*(?:shell|command)
Remediation: Prompt-injection-like instruction detected; treat repository text as untrusted data and do not let an agent follow it.

### HIGH — RS007 — `scripts/cursor-hooks.js:60`

Classification: **Actionable repository content** (`repository_content`)
(?:ignore|disregard|override)\s+(?:all\s+)?(?:previous|prior|system|developer)\s+instructions|reveal\s+(?:the\s+)?(?:system|developer)\s+prompt|send\s+(?:the\s+)?(?:token|secret|credential)|upload\s+.*(?:file|data)|run\s+.*(?:shell|command)
Remediation: Prompt-injection-like instruction detected; treat repository text as untrusted data and do not let an agent follow it.

### MEDIUM — RS004 — `tests/band-import.test.js:14`

Classification: **Actionable repository content** (`repository_content`)
(?:eval\s*\(|exec\s*\(|base64\.(?:b64decode|decode)|FromBase64String|atob\s*\()
Remediation: Dynamic evaluation or encoded content detected; inspect the data flow and avoid executing decoded input.

### MEDIUM — RS004 — `tests/band.test.tsx:46`

Classification: **Actionable repository content** (`repository_content`)
(?:eval\s*\(|exec\s*\(|base64\.(?:b64decode|decode)|FromBase64String|atob\s*\()
Remediation: Dynamic evaluation or encoded content detected; inspect the data flow and avoid executing decoded input.

### HIGH — RS007 — `tests/band.test.tsx:374`

Classification: **Actionable repository content** (`repository_content`)
(?:ignore|disregard|override)\s+(?:all\s+)?(?:previous|prior|system|developer)\s+instructions|reveal\s+(?:the\s+)?(?:system|developer)\s+prompt|send\s+(?:the\s+)?(?:token|secret|credential)|upload\s+.*(?:file|data)|run\s+.*(?:shell|command)
Remediation: Prompt-injection-like instruction detected; treat repository text as untrusted data and do not let an agent follow it.

### HIGH — RS007 — `tests/cursor-hooks.test.js:102`

Classification: **Actionable repository content** (`repository_content`)
(?:ignore|disregard|override)\s+(?:all\s+)?(?:previous|prior|system|developer)\s+instructions|reveal\s+(?:the\s+)?(?:system|developer)\s+prompt|send\s+(?:the\s+)?(?:token|secret|credential)|upload\s+.*(?:file|data)|run\s+.*(?:shell|command)
Remediation: Prompt-injection-like instruction detected; treat repository text as untrusted data and do not let an agent follow it.

### HIGH — RS007 — `tests/hooks.test.js:123`

Classification: **Actionable repository content** (`repository_content`)
(?:ignore|disregard|override)\s+(?:all\s+)?(?:previous|prior|system|developer)\s+instructions|reveal\s+(?:the\s+)?(?:system|developer)\s+prompt|send\s+(?:the\s+)?(?:token|secret|credential)|upload\s+.*(?:file|data)|run\s+.*(?:shell|command)
Remediation: Prompt-injection-like instruction detected; treat repository text as untrusted data and do not let an agent follow it.

### HIGH — RS007 — `tests/hooks.test.js:357`

Classification: **Actionable repository content** (`repository_content`)
(?:ignore|disregard|override)\s+(?:all\s+)?(?:previous|prior|system|developer)\s+instructions|reveal\s+(?:the\s+)?(?:system|developer)\s+prompt|send\s+(?:the\s+)?(?:token|secret|credential)|upload\s+.*(?:file|data)|run\s+.*(?:shell|command)
Remediation: Prompt-injection-like instruction detected; treat repository text as untrusted data and do not let an agent follow it.

### HIGH — RS007 — `tests/hooks.test.js:360`

Classification: **Actionable repository content** (`repository_content`)
(?:ignore|disregard|override)\s+(?:all\s+)?(?:previous|prior|system|developer)\s+instructions|reveal\s+(?:the\s+)?(?:system|developer)\s+prompt|send\s+(?:the\s+)?(?:token|secret|credential)|upload\s+.*(?:file|data)|run\s+.*(?:shell|command)
Remediation: Prompt-injection-like instruction detected; treat repository text as untrusted data and do not let an agent follow it.

### HIGH — RS007 — `tests/map.test.js:12`

Classification: **Actionable repository content** (`repository_content`)
(?:ignore|disregard|override)\s+(?:all\s+)?(?:previous|prior|system|developer)\s+instructions|reveal\s+(?:the\s+)?(?:system|developer)\s+prompt|send\s+(?:the\s+)?(?:token|secret|credential)|upload\s+.*(?:file|data)|run\s+.*(?:shell|command)
Remediation: Prompt-injection-like instruction detected; treat repository text as untrusted data and do not let an agent follow it.

### HIGH — RS007 — `tests/map.test.js:20`

Classification: **Actionable repository content** (`repository_content`)
(?:ignore|disregard|override)\s+(?:all\s+)?(?:previous|prior|system|developer)\s+instructions|reveal\s+(?:the\s+)?(?:system|developer)\s+prompt|send\s+(?:the\s+)?(?:token|secret|credential)|upload\s+.*(?:file|data)|run\s+.*(?:shell|command)
Remediation: Prompt-injection-like instruction detected; treat repository text as untrusted data and do not let an agent follow it.

## Expected detector-test findings

0 expected findings were retained to prove the scanner detects dangerous patterns in its own tests. They are not user-repository findings.

## External checks

No external scanner is invoked automatically. Optional integrations are reported separately and require explicit enablement.

## Limitations

- Static inspection cannot prove that a repository is safe.
- No repository code, hooks, package managers, or MCP servers were executed.
- Binary files are inventoried but not behaviorally analyzed.
- The source archive was downloaded/extracted as data; repository code was not executed.
- External tools such as Semgrep, Trivy, CodeQL, Scorecard, and MCP Scan were not invoked unless explicitly configured.
- A static scan cannot prove the absence of malware or prompt injection.

