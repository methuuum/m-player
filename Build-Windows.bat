@echo off
cd /d "%~dp0"
call npm install --no-audit --no-fund || exit /b 1
call npm run build -- --target x86_64-pc-windows-msvc --bundles nsis
exit /b %errorlevel%
