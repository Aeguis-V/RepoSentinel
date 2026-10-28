"""Report renderers for human and machine consumption."""

from __future__ import annotations

import html
import json
from pathlib import Path


def markdown(result: dict) -> str:
    source = result["source"]
    meta = result["metadata"]
    findings = result["findings"]
    actionable = [item for item in findings if not item.get("expected", False)]
    expected = [item for item in findings if item.get("expected", False)]
    actionable = [item for item in findings if not item.get("expected", False)]
    expected = [item for item in findings if item.get("expected", False)]
    lines = ["# RepoSentinel security audit", "", f"- Source: `{source['source']}`", f"- Acquisition: `{source['kind']}`", f"- Mode: `{result['mode']}`", f"- Files: `{result['file_count']}`", f"- Findings: `{len(findings)}`", f"- Actionable findings: `{result.get('actionable_finding_count', len(actionable))}`", "", "## What was scanned", ""]
    for label, key in (("Languages", "languages"), ("Dependency files", "dependency_files"), ("Dependency entries", "dependency_entries"), ("Install script files", "install_script_files"), ("Lifecycle hooks", "lifecycle_hook_files"), ("Agent/skill files", "agent_skill_files"), ("MCP files", "mcp_files"), ("Network hosts", "network_hosts"), ("Tool references", "tool_references"), ("Permission indicators", "permission_indicator_files"), ("Prompt-injection indicators", "prompt_injection_indicator_files")):
        value = meta[key]
        if isinstance(value, dict):
            display = '; '.join(f"{name}: {', '.join(entries) if isinstance(entries, list) and entries else 'unparsed'}" for name, entries in value.items())
        else:
            display = ', '.join(map(str, value)) if value else 'None detected'
        lines.append(f"- **{label}:** {display or 'None detected'}")
    lines.extend(["", "## Actionable findings", ""])
    if not actionable:
        lines.append("No actionable repository-content findings were found. This is not proof that the source is safe.")
    for item in actionable:
        lines.extend([f"### {item['severity'].upper()} — {item['rule_id']} — `{item['path']}:{item['line']}`", "", f"Classification: **Actionable repository content** (`{item.get('classification', 'unknown')}`)", item["message"], f"Remediation: {item['remediation']}", ""])
    lines.extend(["## Expected detector-test findings", "", f"{len(expected)} expected findings were retained to prove the scanner detects dangerous patterns in its own tests. They are not user-repository findings.", ""])
    lines.extend(f"- `{item['rule_id']}` `{item.get('classification', 'expected')}` at `{item['path']}:{item['line']}`" for item in expected)
    lines.extend(["## External checks", "", "No external scanner is invoked automatically. Optional integrations are reported separately and require explicit enablement.", "", "## Limitations", "", *[f"- {item}" for item in result["limitations"]], ""])
    return "\n".join(lines)


def html_report(result: dict) -> str:
    source = result["source"]
    meta = result["metadata"]
    findings = result["findings"]
    actionable = [item for item in findings if not item.get("expected", False)]
    expected = [item for item in findings if item.get("expected", False)]
    counts = {level: sum(1 for item in findings if item["severity"] == level and not item.get("expected", False)) for level in ("high", "medium", "low")}
    expected_count = sum(1 for item in findings if item.get("expected", False))
    actionable_count = result.get("actionable_finding_count", len(findings))
    status = "Review required" if actionable_count else "No actionable findings"

    def esc(value: object) -> str:
        return html.escape(str(value))

    def list_items(values: object) -> str:
        if isinstance(values, dict):
            values = [f"{name}: {', '.join(entries) if isinstance(entries, list) and entries else 'unparsed'}" for name, entries in values.items()]
        if not values:
            return "<li class='muted'>None detected</li>"
        return "".join(f"<li>{esc(item)}</li>" for item in values)

    finding_rows = "".join(
        f"<tr><td><span class='badge {esc(item['severity'])}'>{esc(item['severity'].upper())}</span></td><td><code>{esc(item['rule_id'])}</code></td><td><code>{esc(item['path'])}:{esc(item['line'])}</code></td><td><span class='muted'>{esc(item.get('classification', 'unknown'))}</span><br>{esc(item['remediation'])}</td></tr>"
        for item in actionable
    ) or "<tr><td colspan='4' class='muted'>No actionable repository-content findings.</td></tr>"

    sections = [
        ("Languages", meta["languages"]),
        ("Dependencies", meta["dependency_files"]),
        ("Dependency entries", meta["dependency_entries"]),
        ("Install scripts", meta["install_script_files"]),
        ("Lifecycle hooks", meta["lifecycle_hook_files"]),
        ("Agent / skill files", meta["agent_skill_files"]),
        ("MCP files", meta["mcp_files"]),
        ("Network hosts", meta["network_hosts"]),
        ("Permission indicators", meta["permission_indicator_files"]),
        ("Prompt-injection indicators", meta["prompt_injection_indicator_files"]),
    ]
    coverage = "".join(f"<div class='coverage'><strong>{esc(name)}</strong><span>{'Completed' if name not in {'Dependency entries'} else 'Collected when parseable'}</span></div>" for name, _ in sections)
    detail_cards = "".join(f"<section class='panel'><h3>{esc(name)}</h3><ul>{list_items(value)}</ul></section>" for name, value in sections)

    return f"""<!doctype html>
<html lang='en'><head><meta charset='utf-8'><meta name='viewport' content='width=device-width,initial-scale=1'>
<title>RepoSentinel Security Dashboard</title>
<style>
:root{{--bg:#09111f;--panel:#111c2e;--panel2:#16243a;--text:#eaf2ff;--muted:#9fb1c9;--line:#263a55;--accent:#5dd6c0;--high:#ff7185;--medium:#ffc857;--low:#72a7ff}}
*{{box-sizing:border-box}} body{{margin:0;background:linear-gradient(135deg,#08101e,#0e1b31 55%,#112b3e);color:var(--text);font:15px/1.55 system-ui,-apple-system,Segoe UI,sans-serif}} main{{max-width:1280px;margin:auto;padding:32px 22px 60px}} h1,h2,h3{{margin-top:0}} h1{{font-size:34px;letter-spacing:-.03em}} h2{{font-size:22px;margin:34px 0 14px}} h3{{font-size:16px;color:#d8e7ff}} .sub{{color:var(--muted);max-width:850px}} .hero,.panel,.stat{{background:rgba(17,28,46,.9);border:1px solid var(--line);border-radius:16px;box-shadow:0 14px 40px #0003}} .hero{{padding:26px}} .status{{display:inline-flex;align-items:center;gap:8px;border-radius:999px;padding:7px 12px;background:#3b2633;color:#ffd9df;font-weight:700}} .status:before{{content:'';width:9px;height:9px;border-radius:50%;background:var(--high)}} .stats{{display:grid;grid-template-columns:repeat(5,1fr);gap:12px;margin-top:20px}} .stat{{padding:18px}} .stat strong{{display:block;font-size:28px}} .stat span{{color:var(--muted);font-size:13px}} .grid{{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:14px}} .panel{{padding:20px}} ul{{padding-left:20px;margin-bottom:0}} li{{margin:5px 0;overflow-wrap:anywhere}} .muted{{color:var(--muted)}} .coverage{{display:flex;justify-content:space-between;padding:11px 0;border-bottom:1px solid var(--line)}} .coverage:last-child{{border-bottom:0}} .coverage span{{color:var(--accent);font-weight:650}} table{{width:100%;border-collapse:collapse;background:var(--panel);border:1px solid var(--line);border-radius:14px;overflow:hidden}} th,td{{padding:13px;text-align:left;border-bottom:1px solid var(--line);vertical-align:top}} th{{color:#b9cbea;font-size:12px;text-transform:uppercase;letter-spacing:.08em}} tr:last-child td{{border-bottom:0}} code{{color:#c8dcff;background:#0a1425;padding:2px 5px;border-radius:5px;overflow-wrap:anywhere}} .badge{{display:inline-block;border-radius:999px;padding:3px 8px;font-size:11px;font-weight:800}} .badge.high{{background:#512635;color:#ffb2bd}} .badge.medium{{background:#51431f;color:#ffe29a}} .badge.low{{background:#1d385d;color:#acd0ff}} .footer{{color:var(--muted);font-size:13px;margin-top:26px}} @media(max-width:800px){{.stats,.grid{{grid-template-columns:1fr 1fr}}}} @media(max-width:520px){{.stats,.grid{{grid-template-columns:1fr}}}} 
</style></head><body><main>
<section class='hero'><span class='status'>{esc(status)}</span><h1>RepoSentinel Security Dashboard</h1><p class='sub'>A static-only, evidence-based review of repository content. This report identifies risk indicators; it does not claim to certify that software is safe.</p><p><strong>Source:</strong> <code>{esc(source['source'])}</code><br><strong>Acquisition:</strong> {esc(source['kind'])} &nbsp; <strong>Mode:</strong> {esc(result['mode'])}</p></section>
<section class='stats'><div class='stat'><strong>{result['file_count']}</strong><span>Files scanned</span></div><div class='stat'><strong>{counts['high']}</strong><span>Actionable high</span></div><div class='stat'><strong>{counts['medium']}</strong><span>Actionable medium</span></div><div class='stat'><strong>{counts['low']}</strong><span>Actionable low</span></div><div class='stat'><strong>{actionable_count}</strong><span>Actionable findings</span></div></section>
<h2>Scan coverage</h2><section class='panel'>{coverage}</section>
<h2>Actionable findings</h2><section class='panel'><table><thead><tr><th>Severity</th><th>Rule</th><th>Location</th><th>Recommended action</th></tr></thead><tbody>{finding_rows}</tbody></table></section>
<h2>Repository details</h2><div class='grid'>{detail_cards}</div>
<h2>Expected detector tests</h2><section class='panel'><p>{len(expected)} expected findings come from RepoSentinel's own detector definitions and intentional fixtures. They prove the checks work; they are not evidence that RepoSentinel is unsafe.</p></section>
<h2>What this report means</h2><div class='grid'><section class='panel'><h3>Completed in this report</h3><ul><li>File inventory and SHA-256 fingerprints</li><li>Static content and suspicious-pattern review</li><li>Prompt-injection indicator review</li><li>Dependency, agent, MCP, permission, and network metadata collection</li><li>Evidence locations and remediation guidance</li><li>{expected_count} expected self-test findings separated from actionable content</li></ul></section><section class='panel'><h3>Not a guarantee</h3><ul><li>No repository code, install hook, package manager, or MCP server was executed.</li><li>Optional external tools are not silently installed or run.</li><li>Static analysis may miss dormant, generated, encrypted, binary, or environment-specific behavior.</li><li>Human review is required before installation, agent connection, or execution.</li></ul></section></div>
<h2>Usage guidance</h2><section class='panel'><p>Use this report to decide whether to investigate further. A finding is a risk signal, not a malware verdict. If a credential is exposed, rotate it. If a repository requests shell, network, tool, or secret access, keep it isolated until independently reviewed.</p></section>
<p class='footer'>Generated by RepoSentinel. External integrations, licenses, and provenance policy are documented in the project NOTICE and documentation.</p>
</main></body></html>"""


def write(result: dict, path: Path, fmt: str) -> None:
    if fmt == "json":
        path.write_text(json.dumps(result, indent=2) + "\n", encoding="utf-8")
    elif fmt == "markdown":
        path.write_text(markdown(result), encoding="utf-8")
    elif fmt == "html":
        path.write_text(html_report(result), encoding="utf-8")
    else:
        raise ValueError("Supported formats are json, markdown, and html; PDF/DOCX require a host converter")

