@echo off
rem N1GHT Bot - spustenie bez CMD okna (pythonw). Dashboard sa otvori
rem v prehliadaci. Ak bot uz bezi, otvori sa len jeho dashboard.
cd /d "%~dp0"
where pythonw >nul 2>nul
if %errorlevel%==0 (
  start "" pythonw "%~dp0main.py" %*
  exit /b 0
)
if exist "%~dp0N1GHT-Bot.exe" (
  start "" "%~dp0N1GHT-Bot.exe" %*
  exit /b 0
)
where python >nul 2>nul
if %errorlevel%==0 (
  rem Bez pythonw zostane minimalizovane CMD okno - bot bezi v nom.
  echo Pythonw sa nenasiel, spustam minimalizovane. Pre skryte
  echo spustenie preinstaluj Python 3 z python.org.
  start "N1GHT Bot" /min python "%~dp0main.py" %*
  exit /b 0
)
echo Nainstaluj Python 3 z python.org a zaskrtni "Add python.exe to PATH".
pause
