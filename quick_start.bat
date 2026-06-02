@echo off
REM Colors and setup
setlocal enabledelayedexpansion

echo.
echo ========================================
echo AI Resume Analyzer - Quick Start (Windows)
echo ========================================
echo.

REM Check Python
echo Checking Python installation...
python --version >nul 2>&1
if %errorlevel% neq 0 (
    echo Python is not installed or not in PATH
    exit /b 1
)
echo Python found
echo.

REM Check Node
echo Checking Node.js installation...
node --version >nul 2>&1
if %errorlevel% neq 0 (
    echo Node.js is not installed or not in PATH
    exit /b 1
)
echo Node.js found
echo.

REM Setup Backend
echo Setting up Backend...
cd backend
if not exist "venv" (
    echo Creating virtual environment...
    python -m venv venv
)
call venv\Scripts\activate
echo Installing dependencies...
pip install -r requirements.txt >nul 2>&1
echo Downloading spacy model...
python -m spacy download en_core_web_sm >nul 2>&1
if not exist ".env" (
    echo Creating .env file...
    copy .env.example .env
)
echo Backend setup complete
cd ..
echo.

REM Setup Frontend
echo Setting up Frontend...
cd frontend
echo Installing dependencies...
call npm install >nul 2>&1
if not exist ".env" (
    echo Creating .env file...
    echo REACT_APP_API_URL=http://localhost:5000/api > .env
)
echo Frontend setup complete
cd ..
echo.

echo ========================================
echo Setup Complete!
echo ========================================
echo.
echo To start the application:
echo.
echo Terminal 1 (Backend):
echo   cd backend
echo   venv\Scripts\activate
echo   python wsgi.py
echo.
echo Terminal 2 (Frontend):
echo   cd frontend
echo   npm start
echo.
echo Access the application at: http://localhost:3000
echo.
pause
