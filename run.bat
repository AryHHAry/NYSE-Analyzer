@echo off
REM NYSE Blue Chips Analyzer Optimizer - Startup Script for Windows
REM Author: Ary HH (aryhharyanto@proton.me)

echo ==========================================
echo NYSE Blue Chips Analyzer Optimizer
echo ==========================================
echo.

REM Check if Python is installed
python --version >nul 2>&1
if %errorlevel% neq 0 (
    echo ERROR: Python is not installed.
    echo Please install Python 3.8 or higher from https://www.python.org/
    pause
    exit /b 1
)

echo Python found.
python --version
echo.

REM Check if virtual environment exists
if not exist "venv" (
    echo WARNING: Virtual environment not found.
    echo Creating virtual environment...
    python -m venv venv
    
    if %errorlevel% equ 0 (
        echo Virtual environment created successfully.
    ) else (
        echo ERROR: Failed to create virtual environment.
        pause
        exit /b 1
    )
)

REM Activate virtual environment
echo.
echo Activating virtual environment...
call venv\Scripts\activate.bat

if %errorlevel% neq 0 (
    echo ERROR: Failed to activate virtual environment.
    pause
    exit /b 1
)

REM Check if requirements are installed
if not exist "venv\Lib\site-packages\streamlit" (
    echo.
    echo WARNING: Dependencies not installed.
    echo Installing dependencies (this may take a few minutes)...
    pip install -r requirements.txt
    
    if %errorlevel% equ 0 (
        echo Dependencies installed successfully.
    ) else (
        echo ERROR: Failed to install dependencies.
        pause
        exit /b 1
    )
) else (
    echo Dependencies already installed.
)

REM Run the application
echo.
echo ==========================================
echo Starting NYSE Blue Chips Analyzer...
echo ==========================================
echo.
echo The application will open in your default browser.
echo If it doesn't open automatically, visit: http://localhost:8501
echo.
echo Press Ctrl+C to stop the application.
echo.

streamlit run app.py

REM Deactivate virtual environment on exit
call venv\Scripts\deactivate.bat

pause
