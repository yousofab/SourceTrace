@echo off
cd /d "%~dp0"
where node >nul 2>nul || (echo Install Node.js 24 first. & pause & exit /b 1)
echo TEST ONLY until protocol approval. Use a private unsynced computer.
node station.cjs "%LOCALAPPDATA%\SourceTrace15\Visits"
pause
