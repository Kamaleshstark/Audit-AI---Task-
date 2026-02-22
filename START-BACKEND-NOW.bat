@echo off
echo ========================================
echo   Starting Audit AI Backend (No Docker)
echo ========================================
echo.

cd /d d:\task\backend

echo Checking Python...
python --version
if errorlevel 1 (
    echo Python is not installed or not in PATH.
    pause
    exit /b 1
)

echo.
echo Installing dependencies (if needed)...
pip install -r requirements.txt -q

echo.
echo Creating database and demo users...
python init_db.py

echo.
echo Starting backend server at http://localhost:8000
echo Open http://localhost:8000/docs in browser to verify.
echo.
echo Press Ctrl+C to stop the server.
echo ========================================

python run_backend.py

pause
