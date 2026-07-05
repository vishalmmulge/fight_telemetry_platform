@echo off
echo ============================================================
echo    AIRCRAFT FLIGHT TELEMETRY ANALYTICS PLATFORM
echo              DASHBOARD LAUNCHER
echo ============================================================
echo.
echo Starting Dashboard Server...
echo.
echo Dashboard will be available at: http://127.0.0.1:8050
echo.
echo Press CTRL+C to stop the server
echo ============================================================
echo.

cd /d "%~dp0"
python dashboards\app.py

pause
