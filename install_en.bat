@echo off
REM Markdown Editor & Viewer Installation Script (Windows - English Version)
REM This version uses only ASCII characters for maximum compatibility

setlocal enabledelayedexpansion

echo =========================================
echo Markdown Editor ^& Viewer Installer
echo =========================================
echo.

REM Check Python
echo Checking Python installation...
where python >nul 2>&1
if %errorlevel% neq 0 (
    echo ERROR: Python is not installed.
    echo Please install Python 3.6 or higher.
    echo Download from: https://www.python.org/downloads/
    pause
    exit /b 1
)

python --version
echo [OK] Python found
echo.

REM Check pip
echo Checking pip...
python -m pip --version >nul 2>&1
if %errorlevel% neq 0 (
    echo ERROR: pip is not installed.
    pause
    exit /b 1
)

echo [OK] pip found
echo.

REM Ask for installation type
echo Select installation method:
echo 1) Standard installation (recommended)
echo 2) Development mode installation
echo 3) Install dependencies only (run from source)
echo.
set /p choice="Enter choice (1-3): "

if "%choice%"=="1" (
    echo.
    echo Starting standard installation...
    echo.
    python -m pip install .
    if %errorlevel% neq 0 (
        echo.
        echo ERROR: Installation failed.
        pause
        exit /b 1
    )
    echo.
    echo [OK] Installation complete!
    echo.
    echo To run the program:
    echo   Type 'md-editor' or 'md-editor-gui' in command prompt
) else if "%choice%"=="2" (
    echo.
    echo Starting development mode installation...
    echo.
    python -m pip install -e .
    if %errorlevel% neq 0 (
        echo.
        echo ERROR: Installation failed.
        pause
        exit /b 1
    )
    echo.
    echo [OK] Installation complete!
    echo.
    echo To run the program:
    echo   Type 'md-editor' or 'md-editor-gui' in command prompt
    echo   Source code changes will be reflected immediately.
) else if "%choice%"=="3" (
    echo.
    echo Installing dependencies...
    echo.
    python -m pip install -r requirements.txt
    if %errorlevel% neq 0 (
        echo.
        echo ERROR: Installation failed.
        pause
        exit /b 1
    )
    echo.
    echo [OK] Dependencies installed!
    echo.
    echo To run the program:
    echo   python md_editor.py
) else (
    echo Invalid choice.
    pause
    exit /b 1
)

echo.
echo =========================================
echo Installation completed successfully!
echo =========================================
echo.

REM Check tkinter
echo Checking tkinter...
python -c "import tkinter" >nul 2>&1
if %errorlevel% neq 0 (
    echo.
    echo [WARNING] tkinter is not installed.
    echo.
    echo When reinstalling Python, select "tcl/tk and IDLE" option.
    echo.
) else (
    echo [OK] tkinter found
    echo.
)

echo Thank you for using Markdown Editor ^& Viewer!
echo.
pause
