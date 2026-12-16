@echo off
rem Startet die FISI-Oberflaeche (Windows).
rem Aufruf: start-windows.bat [Projektordner] [weitere Optionen]
rem   Ohne Projektordner wird "mein-projekt" neben dieser Datei benutzt (und angelegt).
rem   Einen anderen Ordner kannst du auch auf diese Datei ziehen.
rem   FISI_NO_BROWSER=1 verhindert, dass der Browser geoeffnet wird.
setlocal
chcp 65001 >nul
set "START_DIR=%CD%"
cd /d "%~dp0"

set "PY="
py -3 -c "import sys" >nul 2>&1 && set "PY=py -3"
if not defined PY (
  python -c "import sys" >nul 2>&1 && set "PY=python"
)
if not defined PY (
  echo.
  echo FEHLER: Python wurde nicht gefunden.
  echo Bitte Python 3.10 oder neuer installieren: https://www.python.org/downloads/
  echo Beim Installieren den Haken bei "Add python.exe to PATH" setzen.
  goto :fehler
)

%PY% -c "import sys; sys.exit(0 if sys.version_info >= (3, 10) else 1)" >nul 2>&1
if errorlevel 1 (
  echo.
  echo FEHLER: Python ist zu alt. Gebraucht wird Python 3.10 oder neuer.
  echo Gefunden:
  %PY% --version
  echo Download: https://www.python.org/downloads/
  goto :fehler
)

if not exist "gui\fisi-gui.py" (
  echo.
  echo FEHLER: Der Ordner "gui" fehlt neben dieser Datei.
  echo Bitte das Paket noch einmal komplett entpacken ^(Rechtsklick, "Alle extrahieren"^).
  goto :fehler
)

set "PROJECT=%~1"
if not defined PROJECT goto :standardprojekt
if "%PROJECT:~0,1%"=="-" goto :standardprojekt
shift
rem Relativer Pfad gilt ab dem Ordner, aus dem gestartet wurde.
pushd "%START_DIR%"
for %%I in ("%PROJECT%") do set "PROJECT=%%~fI"
popd
if not exist "%PROJECT%\" (
  echo.
  echo FEHLER: Projektordner nicht gefunden: %PROJECT%
  goto :fehler
)
goto :start

:standardprojekt
set "PROJECT=mein-projekt"
if not exist "%PROJECT%\" mkdir "%PROJECT%"

:start
set "EXTRA="
if "%FISI_NO_BROWSER%"=="1" set "EXTRA=--no-browser"

rem Restliche Argumente einsammeln (%* beachtet "shift" nicht).
set "REST="
:rest
if "%~1"=="" goto :los
rem Adresse sofort ausgeben, auch wenn die Ausgabe umgeleitet wird.
set "PYTHONUNBUFFERED=1"
set "REST=%REST% %1"
shift
goto :rest

:los
rem Adresse sofort ausgeben, auch wenn die Ausgabe umgeleitet wird.
set "PYTHONUNBUFFERED=1"
echo Starte die FISI-Oberflaeche. Dieses Fenster offen lassen. Beenden mit Strg+C.
%PY% gui\fisi-gui.py --project "%PROJECT%" %EXTRA% %REST%
if errorlevel 1 goto :fehler
endlocal
exit /b 0

:fehler
echo.
echo Hilfe steht in der Datei LIESMICH.md, Abschnitt "Wenn etwas nicht klappt".
pause
endlocal
exit /b 1
