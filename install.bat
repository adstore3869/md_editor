@echo off
REM Markdown Editor & Viewer Installation Script (Windows)
REM Set UTF-8 code page for Korean character support
chcp 65001 >nul 2>&1

setlocal enabledelayedexpansion

echo =========================================
echo Markdown Editor ^& Viewer 설치 프로그램
echo =========================================
echo.

REM Check Python
echo Python 확인 중...
where python >nul 2>&1
if %errorlevel% neq 0 (
    echo 오류: Python이 설치되어 있지 않습니다.
    echo Python 3.6 이상을 설치해주세요.
    echo https://www.python.org/downloads/
    pause
    exit /b 1
)

python --version
echo [OK] Python 확인 완료
echo.

REM Check pip
echo pip 확인 중...
python -m pip --version >nul 2>&1
if %errorlevel% neq 0 (
    echo 오류: pip이 설치되어 있지 않습니다.
    pause
    exit /b 1
)

echo [OK] pip 확인 완료
echo.

REM Ask for installation type
echo 설치 방법을 선택하세요:
echo 1) 일반 설치 (권장)
echo 2) 개발자 모드 설치
echo 3) 의존성만 설치 (소스에서 직접 실행)
echo.
set /p choice="선택 (1-3): "

if "%choice%"=="1" (
    echo.
    echo 일반 설치를 시작합니다...
    echo.
    python -m pip install .
    if %errorlevel% neq 0 (
        echo.
        echo 설치 중 오류가 발생했습니다.
        pause
        exit /b 1
    )
    echo.
    echo [OK] 설치 완료!
    echo.
    echo 프로그램 실행 방법:
    echo   명령 프롬프트에서 'md-editor' 또는 'md-editor-gui' 명령어를 입력하세요.
) else if "%choice%"=="2" (
    echo.
    echo 개발자 모드 설치를 시작합니다...
    echo.
    python -m pip install -e .
    if %errorlevel% neq 0 (
        echo.
        echo 설치 중 오류가 발생했습니다.
        pause
        exit /b 1
    )
    echo.
    echo [OK] 설치 완료!
    echo.
    echo 프로그램 실행 방법:
    echo   명령 프롬프트에서 'md-editor' 또는 'md-editor-gui' 명령어를 입력하세요.
    echo   소스 코드를 수정하면 즉시 반영됩니다.
) else if "%choice%"=="3" (
    echo.
    echo 의존성 설치를 시작합니다...
    echo.
    python -m pip install -r requirements.txt
    if %errorlevel% neq 0 (
        echo.
        echo 설치 중 오류가 발생했습니다.
        pause
        exit /b 1
    )
    echo.
    echo [OK] 의존성 설치 완료!
    echo.
    echo 프로그램 실행 방법:
    echo   python md_editor.py
) else (
    echo 잘못된 선택입니다.
    pause
    exit /b 1
)

echo.
echo =========================================
echo 설치가 완료되었습니다!
echo =========================================
echo.

REM Check tkinter
echo tkinter 확인 중...
python -c "import tkinter" >nul 2>&1
if %errorlevel% neq 0 (
    echo.
    echo [WARNING] tkinter가 설치되어 있지 않습니다.
    echo.
    echo Python 재설치 시 "tcl/tk and IDLE" 옵션을 선택해주세요.
    echo.
) else (
    echo [OK] tkinter 확인 완료
    echo.
)

echo 감사합니다!
echo.
pause
