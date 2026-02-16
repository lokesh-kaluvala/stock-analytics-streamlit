@echo off
REM Quick Setup Script for Stock Analytics Dashboard (Windows)

echo ==========================================
echo Stock Analytics Dashboard - Quick Setup
echo ==========================================
echo.

REM Check Python version
echo Checking Python version...
python --version

if errorlevel 1 (
    echo ❌ Python is not installed. Please install Python 3.8 or higher.
    pause
    exit /b 1
)

echo ✅ Python is installed
echo.

REM Create virtual environment
echo Creating virtual environment...
python -m venv venv

if errorlevel 1 (
    echo ❌ Failed to create virtual environment
    pause
    exit /b 1
)

echo ✅ Virtual environment created
echo.

REM Activate virtual environment
echo Activating virtual environment...
call venv\Scripts\activate

if errorlevel 1 (
    echo ❌ Failed to activate virtual environment
    pause
    exit /b 1
)

echo ✅ Virtual environment activated
echo.

REM Install dependencies
echo Installing dependencies...
python -m pip install --upgrade pip
pip install -r requirements.txt

if errorlevel 1 (
    echo ❌ Failed to install dependencies
    pause
    exit /b 1
)

echo ✅ Dependencies installed
echo.

REM Collect initial data
echo Collecting initial stock data (this will take 2-3 minutes)...
echo Press Ctrl+C after 2-3 fetch cycles to stop and proceed
echo.

python collect_data.py

echo.
echo ==========================================
echo Setup Complete! 🎉
echo ==========================================
echo.
echo To start the dashboard:
echo   venv\Scripts\activate
echo   streamlit run app.py
echo.
echo Or run data collector separately:
echo   venv\Scripts\activate
echo   python collect_data.py
echo.
echo ==========================================
pause
