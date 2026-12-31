@echo off
rem N1GHT Bot - odstrani autostart a zastupcu z plochy.
rem Beziaceho bota nevypina, na to je stop-windows.bat.
cd /d "%~dp0"
powershell -NoProfile -ExecutionPolicy Bypass -File "%~dp0uninstall-autostart.ps1"
pause
