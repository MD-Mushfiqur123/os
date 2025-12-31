@echo off
title PyOS Windows-like Interface
echo Starting PyOS Windows-like Interface...
cd /d "%~dp0"
python os_windows.py
if errorlevel 1 (
    echo.
    echo Error: PyOS Windows interface failed to start.
    echo Please ensure Python is installed with tkinter.
    pause
)

