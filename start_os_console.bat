@echo off
title PyOS Console - Python Operating System
color 0A
echo ========================================
echo   PyOS - Python Operating System
echo ========================================
echo.
echo Starting PyOS in Console Mode...
echo.
cd /d "%~dp0"
python os_main.py
if errorlevel 1 (
    echo.
    echo Error: PyOS failed to start.
    echo.
    echo Please ensure Python is installed and dependencies are installed:
    echo   pip install -r requirements.txt
    echo.
    pause
)

