@echo off
setlocal
cd /d "%~dp0\.."
where git >nul 2>nul || (echo Git is required. Install Git first. & pause & exit /b 1)
where uv >nul 2>nul
if errorlevel 1 (
  powershell -NoProfile -ExecutionPolicy Bypass -Command "irm https://astral.sh/uv/install.ps1 | iex"
  set "PATH=%USERPROFILE%\.local\bin;%PATH%"
)
where uv >nul 2>nul || (echo uv installation failed or PATH is not available. Restart terminal and retry. & pause & exit /b 1)
if not exist third_party\ACE-Step-1.5 (
  if not exist third_party mkdir third_party
  git clone https://github.com/ACE-Music/ACE-Step-1.5.git third_party\ACE-Step-1.5
)
cd /d third_party\ACE-Step-1.5
uv sync
set ACESTEP_API_HOST=127.0.0.1
set ACESTEP_API_PORT=8001
uv run acestep-api
