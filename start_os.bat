@echo off
title PyOS - Python Operating System
color 0A

:menu
cls
echo ========================================
echo   PyOS - Python Operating System
echo ========================================
echo.
echo Select mode:
echo.
echo   1. Windows-like Interface (Recommended)
echo   2. Modern GUI Mode
echo   3. Console Mode
echo   4. Exit
echo.
set /p choice="Enter choice (1-4): "

if "%choice%"=="1" goto windows
if "%choice%"=="2" goto gui
if "%choice%"=="3" goto console
if "%choice%"=="4" goto end
goto menu

:windows
cls
echo ========================================
echo   Starting PyOS Windows-like Interface...
echo ========================================
echo.
cd /d "%~dp0"
python os_windows.py
if errorlevel 1 (
    echo.
    echo Error: PyOS Windows interface failed to start.
    echo.
    echo Please ensure Python is installed with tkinter.
    echo.
    pause
)
goto end

:gui
cls
echo ========================================
echo   Starting PyOS in GUI Mode...
echo ========================================
echo.
cd /d "%~dp0"
python os_gui.py
if errorlevel 1 (
    echo.
    echo Error: PyOS GUI failed to start.
    echo.
    echo Please ensure Python is installed with tkinter.
    echo.
    pause
)
goto end

:console
cls
echo ========================================
echo   Starting PyOS in Console Mode...
echo ========================================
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
goto end

:end
exit

