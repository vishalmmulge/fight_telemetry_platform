@echo off
echo ============================================================
echo    AIRCRAFT FLIGHT TELEMETRY ANALYTICS PLATFORM
echo              UNIFIED DASHBOARD LAUNCHER
echo ============================================================
echo.
echo Starting Unified Platform with ALL Features...
echo.
echo Platform will be available at: http://127.0.0.1:8060
echo.
echo Features Available:
echo   - Home Dashboard
echo   - Analytics Overview
echo   - 3D Visualization
echo   - ML Models Performance
echo   - Reports and Exports
echo   - Data Explorer
echo   - Navigation between all pages
echo.
echo Press CTRL+C to stop the server
echo ============================================================
echo.

cd /d "%~dp0"
python dashboards\app_unified.py

pause
