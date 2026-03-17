@echo off
setlocal enabledelayedexpansion

echo.
echo ========================================
echo   SALON AI PROJECT - STARTUP SCRIPT
echo ========================================
echo.

REM Check if Python is installed
python --version >nul 2>&1
if errorlevel 1 (
    echo ERROR: Python is not installed or not in PATH
    echo Please install Python from https://www.python.org/
    pause
    exit /b 1
)

echo [1/3] Checking dependencies...
pip list | find "gradio" >nul 2>&1
if errorlevel 1 (
    echo [2/3] Installing required packages...
    pip install -r requirements.txt
) else (
    echo [2/3] Dependencies already installed
)

echo.
echo [3/3] Generating analysis reports...
python run_all_analyses.py

echo.
echo ========================================
echo   LAUNCHING GRADIO DASHBOARD
echo ========================================
echo.
echo Opening browser to: http://localhost:7860/
echo Press Ctrl+C to stop the server
echo.

python dashboard_gradio.py

pause
