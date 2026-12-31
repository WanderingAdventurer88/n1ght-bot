@echo off
rem N1GHT Bot - vypnutie (bot + tunel + Spotify widget).
cd /d "%~dp0"
powershell -NoProfile -ExecutionPolicy Bypass -File "%~dp0stop-windows.ps1"
pause
