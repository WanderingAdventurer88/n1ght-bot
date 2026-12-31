@echo off
rem Vyrobi N1GHT-Bot.exe (jeden subor, bez konzoloveho okna).
rem Spust na Windowse dvojklikom. Bezne ho nepotrebujes -
rem start-windows.bat + install-autostart.bat stacia.
cd /d "%~dp0"
where python >nul 2>nul || (echo Nainstaluj Python 3 z python.org a zaskrtni "Add python.exe to PATH". & pause & exit /b)
python -m pip install --upgrade pyinstaller || (echo Instalacia PyInstaller zlyhala. & pause & exit /b)
python -m PyInstaller --clean --noconfirm n1ght-bot.spec || (echo Build zlyhal. & pause & exit /b)
copy /y dist\N1GHT-Bot.exe N1GHT-Bot.exe >nul
echo.
echo Hotovo: N1GHT-Bot.exe je v tomto priecinku (bez CMD okna).
echo Dvojklik ho spusti, aplikacia sa sama otvori v prehliadaci.
echo Vypnutie: stop-windows.bat. Data (.env, config.json,
echo points.json) sa ukladaju vedla .exe, logy do logs\n1ght-bot.log.
pause
