@echo off
title AI Agent Learning Map - Local Docs
cd /d "%~dp0"

set "NO_MKDOCS_2_WARNING=1"
set "PORT=8001"
set "SITE_URL=http://127.0.0.1:%PORT%/awesome-agentic-ai-zh-cn/"

where python >nul 2>nul || (
  echo [ERROR] python not found in PATH. Please install Python 3 first.
  pause
  exit /b 1
)

echo [1/2] Staging docs tree...
python scripts\build-docs-tree.py >nul

echo [2/2] Starting local docs site: %SITE_URL%
echo Keep this window open. Press Ctrl+C or close it to stop the server.
start "" "%SITE_URL%"
python -m mkdocs serve -a 127.0.0.1:%PORT%
pause
