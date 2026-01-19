@echo off
REM Avi Test Framework - Full Stack Startup Script for Windows
REM Runs both backend API server and frontend React app

title Avi Test Framework - Backend + Frontend
color 0A

echo.
echo ======================================================================
echo   Avi Load Balancer Test Automation Framework
echo   Starting Backend API + Frontend UI
echo ======================================================================
echo.

REM Check Python
python --version >nul 2>&1
if errorlevel 1 (
    echo ERROR: Python is not installed or not in PATH
    pause
    exit /b 1
)

REM Check Node.js
node --version >nul 2>&1
if errorlevel 1 (
    echo ERROR: Node.js is not installed or not in PATH
    pause
    exit /b 1
)

echo Checking dependencies...

REM Install Python dependencies if needed
python -c "import flask" >nul 2>&1
if errorlevel 1 (
    echo Installing Python dependencies...
    pip install -r requirements.txt
)

REM Install frontend dependencies if needed
if not exist "frontend\node_modules" (
    echo Installing frontend dependencies...
    cd frontend
    call npm install
    cd ..
)

echo.
echo Dependencies ready!
echo.

REM Start backend API server
echo Starting Backend API Server (Port 8000)...
start "Avi Backend API" cmd /k python api_server.py
timeout /t 3 /nobreak

REM Start frontend
echo Starting Frontend Dev Server (Port 3000)...
cd frontend
start "Avi Frontend UI" cmd /k npm run dev
cd ..

echo.
echo ======================================================================
echo Backend API:    http://localhost:8000
echo Frontend UI:    http://localhost:3000
echo ======================================================================
echo.
echo Press any key to continue...
pause

echo.
echo To stop the servers, close the command windows.
echo.
