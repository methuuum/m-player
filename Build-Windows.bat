@echo off
cd /d "%~dp0"
if not exist .venv\Scripts\python.exe py -3 -m venv .venv
if errorlevel 1 goto fail
.venv\Scripts\python.exe -m pip install -r requirements.txt
if errorlevel 1 goto fail
.venv\Scripts\python.exe -m PyInstaller --noconfirm --clean --windowed --onedir --name MPlayer --icon assets/m-player.ico --hidden-import vlc desktop.py
if errorlevel 1 goto fail
echo Built dist\MPlayer\MPlayer.exe. Keep the entire folder together. VLC and optional FFmpeg must be installed separately.
pause
exit /b 0
:fail
echo Build failed.
pause
exit /b 1
