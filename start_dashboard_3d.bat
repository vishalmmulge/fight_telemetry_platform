@echo off
echo ============================================================
echo    AIRCRAFT FLIGHT TELEMETRY ANALYTICS PLATFORM
echo           3D VISUALIZATION DASHBOARD LAUNCHER
echo ============================================================
echo.
echo Starting Enhanced 3D Dashboard...
echo.
echo Dashboard will be available at: http://127.0.0.1:8051
echo.
echo Features:
echo   - Interactive 3D scatter plot
echo   - Customizable X, Y, Z axes
echo   - 3 projection views (XY, XZ, YZ)
echo   - 5000 flight samples
echo   - Real-time rotation and zoom
echo.
echo Press CTRL+C to stop the server
echo ============================================================
echo.

cd /d "%~dp0"
python dashboards\app_3d.py

pause
