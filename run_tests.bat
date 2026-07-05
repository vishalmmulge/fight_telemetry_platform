@echo off
echo ============================================================
echo    AIRCRAFT FLIGHT TELEMETRY ANALYTICS PLATFORM
echo              AUTOMATED TEST RUNNER
echo ============================================================
echo.
echo Select test type:
echo   1. Run all tests
echo   2. Run unit tests only (fast)
echo   3. Run with coverage report
echo   4. Run specific file
echo   5. Generate HTML test report
echo.
set /p choice="Enter choice (1-5): "

cd /d "%~dp0"

if "%choice%"=="1" (
    echo.
    echo Running all tests...
    python scripts\run_tests.py --all
) else if "%choice%"=="2" (
    echo.
    echo Running unit tests...
    python scripts\run_tests.py --unit
) else if "%choice%"=="3" (
    echo.
    echo Running tests with coverage...
    python scripts\run_tests.py --coverage
    echo.
    echo Coverage report: htmlcov\index.html
    start htmlcov\index.html
) else if "%choice%"=="4" (
    set /p filename="Enter test filename (e.g. test_phase1_loading.py): "
    echo.
    echo Running %filename%...
    python scripts\run_tests.py --file %filename%
) else if "%choice%"=="5" (
    echo.
    echo Generating HTML report...
    python scripts\run_tests.py --report
    echo.
    echo Report: test_report.html
    start test_report.html
) else (
    echo Invalid choice. Running all tests...
    python scripts\run_tests.py --all
)

echo.
echo ============================================================
pause
