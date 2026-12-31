@echo off
rem N1GHT Bot - autostart po prihlaseni do Windows + zastupca
rem dashboardu na ploche. Odstranenie: uninstall-autostart.bat
cd /d "%~dp0"
powershell -NoProfile -ExecutionPolicy Bypass -File "%~dp0install-autostart.ps1"
pause
