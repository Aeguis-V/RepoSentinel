@echo off
setlocal
where python >nul 2>nul
if errorlevel 1 (
  echo RepoSentinel requires Python 3.10 or newer, or use the standalone executable.
  exit /b 2
)
python src\reposentinel.py %*

