@echo off
powershell.exe -NoProfile -ExecutionPolicy Bypass -File "%~dp0restore-cursors.ps1"
if errorlevel 1 pause
