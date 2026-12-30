@echo off
cd /d "%~dp0"
where node >nul 2>nul || (echo Install Node.js 24 first. & pause & exit /b 1)
echo Review only. Dummy responses. Keep your code private.
node station.cjs "%LOCALAPPDATA%\SourceTrace16\Review" invite || exit /b 1
node station.cjs "%LOCALAPPDATA%\SourceTrace16\Review"
pause
