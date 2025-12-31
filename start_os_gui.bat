@echo off
title PyOS GUI - Python Operating System
echo Starting PyOS in GUI Mode...
cd /d "%~dp0"
python os_gui.py
if errorlevel 1 (
    echo.
    echo Error: PyOS GUI failed to start.
    echo Please ensure Python is installed with tkinter.
    pause
)

