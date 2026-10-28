param(
    [Parameter(Mandatory = $true, Position = 0)]
    [string]$Source,
    [ValidateSet('html', 'markdown', 'json')]
    [string]$Format = 'html',
    [string]$Output = ''
)

$ErrorActionPreference = 'Stop'
$projectRoot = Split-Path -Parent $MyInvocation.MyCommand.Path
$pythonCandidates = @(
    (Get-Command python -ErrorAction SilentlyContinue | Select-Object -ExpandProperty Source -ErrorAction SilentlyContinue),
    'C:\Users\Vishak Balagopal\.cache\codex-runtimes\codex-primary-runtime\dependencies\python\python.exe'
) | Where-Object { $_ -and (Test-Path -LiteralPath $_) }

if (-not $pythonCandidates) {
    throw 'No usable Python runtime found. Install Python 3.10+ or use a host with the bundled RepoSentinel runtime.'
}

$python = $pythonCandidates[0]
if (-not $Output) {
    $extension = if ($Format -eq 'markdown') { 'md' } else { $Format }
    $Output = Join-Path $projectRoot ("reports\repository-audit.{0}" -f $extension)
}

Push-Location $projectRoot
try {
    & $python -m src.cli $Source --format $Format --output $Output
    if ($LASTEXITCODE -ne 0) { throw 'RepoSentinel scan failed.' }
    Write-Host "Report created: $Output"
} finally {
    Pop-Location
}

