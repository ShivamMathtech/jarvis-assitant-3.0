@echo off
echo ========================================
echo   J.A.R.V.I.S. System v3.0
echo   Production-Grade Voice Assistant
echo ========================================
echo.

REM Check Python
python --version >nul 2>&1
if errorlevel 1 (
    echo Error: Python is not installed
    pause
    exit /b 1
)

REM Check if virtual environment exists
if not exist "venv" (
    echo Creating virtual environment...
    python -m venv venv
)

REM Activate virtual environment
call venv\Scripts\activate.bat

REM Install dependencies
echo Installing dependencies...
pip install -r requirements.txt

REM Create logs directory
if not exist "logs" mkdir logs

echo.
echo Starting JARVIS...
echo Press Ctrl+C to stop
echo.

python app.py
pause
