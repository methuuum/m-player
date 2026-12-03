@echo off
cd /d "%~dp0"
if not exist .venv\Scripts\python.exe py -3 -m venv .venv
if errorlevel 1 goto fail
.venv\Scripts\python.exe -m pip install -r requirements.txt
if errorlevel 1 goto fail
.venv\Scripts\python.exe desktop.py %*
if errorlevel 1 goto fail
exit /b 0
:fail
echo Setup or playback failed. Install 64-bit Python and VLC 3.x, then retry.
pause
exit /b 1
