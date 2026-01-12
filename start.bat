@echo off
echo ===============================================
echo    AI-Powered Resume Analyzer - Quick Start
echo ===============================================
echo.

echo Checking Python installation...
python --version
if errorlevel 1 (
    echo ERROR: Python is not installed or not in PATH
    echo Please install Python 3.8 or higher
    pause
    exit /b 1
)
echo.

echo Checking virtual environment...
if not exist "venv" (
    echo Creating virtual environment...
    python -m venv venv
    echo Virtual environment created.
    echo.
)

echo Activating virtual environment...
call venv\Scripts\activate
echo.

echo Installing dependencies...
pip install -r requirements.txt
if errorlevel 1 (
    echo ERROR: Failed to install dependencies
    pause
    exit /b 1
)
echo.

echo Downloading spaCy model...
python -m spacy download en_core_web_sm
echo.

echo ===============================================
echo    Starting Flask Server...
echo ===============================================
echo.
echo Backend server will start at http://localhost:5000
echo Press Ctrl+C to stop the server
echo.
echo Opening browser in 3 seconds...
timeout /t 3 /nobreak > nul
start http://localhost:5000
echo.

cd backend
python app.py

pause
