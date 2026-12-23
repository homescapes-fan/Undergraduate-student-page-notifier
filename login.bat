@echo off
cd /d "%~dp0"
.venv\Scripts\python.exe login.py
if errorlevel 1 (
    pause
) else (
    "%SystemRoot%\System32\timeout.exe" /t 5
)
