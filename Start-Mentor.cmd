@echo off
cd /d "%~dp0"

set "BUNDLED_PY=C:\Users\umarf\.cache\codex-runtimes\codex-primary-runtime\dependencies\python\python.exe"

if exist "%BUNDLED_PY%" (
  "%BUNDLED_PY%" scripts\mentor.py %*
  pause
  exit /b %ERRORLEVEL%
)

where py >nul 2>nul
if %ERRORLEVEL% EQU 0 (
  py scripts\mentor.py %*
  pause
  exit /b %ERRORLEVEL%
)

where python >nul 2>nul
if %ERRORLEVEL% EQU 0 (
  python scripts\mentor.py %*
  pause
  exit /b %ERRORLEVEL%
)

echo Python was not found.
echo Install Python from https://www.python.org/downloads/ or run this inside Codex where bundled Python is available.
pause
