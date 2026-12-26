@echo off
cd /d "%~dp0"
where py >nul 2>nul
if errorlevel 1 (
  python nexus.py
) else (
  py -3 nexus.py
)
if errorlevel 1 pause
