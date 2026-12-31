@echo off
rem N1GHT Bot - AKTUALIZOVAT: aktualizacia z noveho zipu.
rem Najprv sa skopiruje do TEMP a spusti odtial - inak by aktualizacia
rem prepisala tento subor pocas behu a okno by sa zavrelo bez hlasky.
rem Okno aktualizacie zostane otvorene, kym nestlacis Enter.
setlocal
if "%~1"=="" (
  set "APPDIR=%~dp0"
  if "%APPDIR:~-1%"=="\" set "APPDIR=%APPDIR:~0,-1%"
  copy /y "%~f0" "%TEMP%\n1ght-aktualizovat.bat" >nul
  copy /y "%~dp0aktualizovat.ps1" "%TEMP%\n1ght-aktualizovat.ps1" >nul
  start "N1GHT Bot - aktualizacia" "%TEMP%\n1ght-aktualizovat.bat" "%APPDIR%"
  exit /b 0
)
title N1GHT Bot - aktualizacia
set "APPDIR=%~1"
echo === N1GHT Bot - aktualizacia ===
echo Priecinok bota: %APPDIR%
echo.
if not exist "%TEMP%\n1ght-aktualizovat.ps1" (
  echo CHYBA: Chyba aktualizacny skript aktualizovat.ps1.
  echo Stiahni novy zip, rozbal ho cez priecinok bota rucne
  echo a potom spusti AKTUALIZOVAT.bat znova.
  goto :koniec_chyba
)
powershell -NoProfile -ExecutionPolicy Bypass -File "%TEMP%\n1ght-aktualizovat.ps1" -AppDir "%APPDIR%"
set "KOD=%errorlevel%"
echo.
if "%KOD%"=="0" (
  echo Aktualizacia skoncila v poriadku.
) else (
  echo Aktualizacia skoncila s CHYBOU ^(kod %KOD%^).
  echo Pozri hlasku vyssie a subor aktualizacia.log v priecinku bota.
)
echo.
pause
exit /b %KOD%

:koniec_chyba
echo.
pause
exit /b 1
