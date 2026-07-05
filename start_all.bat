@echo off
echo ============================================================
echo    AIRCRAFT FLIGHT TELEMETRY ANALYTICS PLATFORM
echo              COMPLETE SYSTEM LAUNCHER
echo ============================================================
echo.
echo This will start:
echo   1. API Server (http://127.0.0.1:8000)
echo   2. Dashboard (http://127.0.0.1:8050)
echo.
echo Each service will open in a new window.
echo Close the windows to stop the services.
echo ============================================================
echo.

cd /d "%~dp0"

echo Starting API Server...
start "Flight Telemetry API" cmd /k python backend\api.py

timeout /t 3 /nobreak >nul

echo Starting Dashboard...
start "Flight Telemetry Dashboard" cmd /k python dashboards\app.py

timeout /t 2 /nobreak >nul

echo.
echo ============================================================
echo SERVICES STARTED
echo ============================================================
echo.
echo API Server: http://127.0.0.1:8000
echo API Docs: http://127.0.0.1:8000/docs
echo Dashboard: http://127.0.0.1:8050
echo.
echo Opening Dashboard in your browser...
echo ============================================================

timeout /t 5 /nobreak >nul
start http://127.0.0.1:8050

echo.
echo Press any key to exit this window (services will continue running)
pause >nul
