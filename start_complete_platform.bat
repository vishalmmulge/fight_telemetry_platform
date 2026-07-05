@echo off
echo ============================================================
echo    AIRCRAFT FLIGHT TELEMETRY ANALYTICS PLATFORM
echo           COMPLETE SYSTEM LAUNCHER (ALL SERVICES)
echo ============================================================
echo.
echo This will start ALL platform services:
echo   1. FastAPI Backend (Port 8000)
echo   2. Unified Dashboard (Port 8060) - RECOMMENDED
echo.
echo Each service will open in a new window.
echo Close the windows to stop the services.
echo ============================================================
echo.

cd /d "%~dp0"

echo [1/2] Starting FastAPI Backend...
start "Flight Telemetry API" cmd /k python backend\api.py

timeout /t 5 /nobreak >nul

echo [2/2] Starting Unified Dashboard...
start "Unified Dashboard" cmd /k python dashboards\app_unified.py

timeout /t 3 /nobreak >nul

echo.
echo ============================================================
echo ALL SERVICES STARTED
echo ============================================================
echo.
echo [UNIFIED PLATFORM - RECOMMENDED]
echo   URL: http://127.0.0.1:8060
echo   Features: ALL pages with navigation
echo.
echo [API BACKEND]
echo   URL: http://127.0.0.1:8000
echo   Docs: http://127.0.0.1:8000/docs
echo.
echo Opening Unified Platform in your browser...
echo ============================================================

timeout /t 5 /nobreak >nul
start http://127.0.0.1:8060

echo.
echo ============================================================
echo Platform is ready! Use the navigation menu to explore.
echo Press any key to exit this window (services will continue)
echo ============================================================
pause >nul
