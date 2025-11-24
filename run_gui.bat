@echo off
REM Windows batch script to launch the Grain Counter GUI

echo Starting Grain Counter GUI...
python grain_counter_gui.py

if %ERRORLEVEL% NEQ 0 (
    echo.
    echo Error: Failed to launch GUI
    echo.
    echo Possible issues:
    echo   1. Python is not installed or not in PATH
    echo   2. Dependencies are not installed
    echo.
    echo Solutions:
    echo   - Install Python 3.8+ from python.org
    echo   - Run: pip install -r requirements.txt
    echo.
    pause
)

