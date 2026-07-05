@echo off
echo ============================================================
echo    AIRCRAFT FLIGHT TELEMETRY ANALYTICS PLATFORM
echo                API SERVER LAUNCHER
echo ============================================================
echo.
echo Starting API Server...
echo.
echo API will be available at: http://127.0.0.1:8000
echo API Docs: http://127.0.0.1:8000/docs
echo.
echo Press CTRL+C to stop the server
echo ============================================================
echo.

cd /d "%~dp0"
python backend\api.py

pause
