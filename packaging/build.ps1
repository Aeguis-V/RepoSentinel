param(
    [string]$Python = "python",
    [string]$Output = "dist"
)

$ErrorActionPreference = "Stop"

Write-Host "RepoSentinel standalone build"
$pythonCommand = Get-Command $Python -ErrorAction SilentlyContinue
if (-not $pythonCommand) {
    throw "No Python runtime found. Install Python 3.10+ or pass -Python with an existing interpreter. No installer is downloaded by this script."
}

$pyinstaller = & $Python -c "import importlib.util; print('yes' if importlib.util.find_spec('PyInstaller') else 'no')"
if ($pyinstaller.Trim() -ne "yes") {
    throw "PyInstaller is not available in this Python environment. Install it through your approved environment, then rerun."
}

New-Item -ItemType Directory -Force -Path $Output | Out-Null
& $Python -m PyInstaller --clean --noconfirm --onefile --name reposentinel src\reposentinel.py --distpath $Output --workpath (Join-Path $Output "build") --specpath (Join-Path $Output "spec")
if ($LASTEXITCODE -ne 0) { throw "Standalone build failed." }
Write-Host "Created $Output\reposentinel.exe"

