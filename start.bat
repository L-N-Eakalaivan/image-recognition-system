@echo off
echo Image Recognition System - Startup Script
echo ========================================
echo.
echo This script will help you set up and run the Image Recognition System.
echo.

REM Check if Python is installed
python --version >nul 2>&1
if %errorlevel% neq 0 (
    echo ERROR: Python is not installed or not in PATH.
    echo Please install Python 3.7 or higher and try again.
    echo.
    pause
    exit /b 1
)

echo Python is installed.
echo.

REM Check if pip is available
pip --version >nul 2>&1
if %errorlevel% neq 0 (
    echo ERROR: pip is not available.
    echo Please ensure pip is installed with Python.
    echo.
    pause
    exit /b 1
)

echo pip is available.
echo.

REM Install dependencies
echo Installing required dependencies...
pip install -r requirements.txt
if %errorlevel% neq 0 (
    echo ERROR: Failed to install dependencies.
    echo Please check your internet connection and try again.
    echo.
    pause
    exit /b 1
)

echo.
echo Dependencies installed successfully.
echo.

REM Run the setup script
echo Running project setup...
python setup.py
if %errorlevel% neq 0 (
    echo WARNING: Setup script encountered issues, but continuing...
    echo.
)

echo.
echo Setup completed.
echo.

REM Start the application
echo Starting the Image Recognition System...
echo.
echo The application will be available at http://localhost:5000
echo Press Ctrl+C to stop the application.
echo.
python app.py

pause