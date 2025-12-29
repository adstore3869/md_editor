#!/bin/bash
# Markdown Editor & Viewer 설치 스크립트
# Installation script for Markdown Editor & Viewer

set -e

echo "========================================="
echo "Markdown Editor & Viewer 설치 프로그램"
echo "========================================="
echo ""

# Check Python version
echo "Python 버전 확인 중..."
if command -v python3 &> /dev/null; then
    PYTHON_CMD=python3
elif command -v python &> /dev/null; then
    PYTHON_CMD=python
else
    echo "오류: Python이 설치되어 있지 않습니다."
    echo "Python 3.6 이상을 설치해주세요."
    exit 1
fi

PYTHON_VERSION=$($PYTHON_CMD --version 2>&1 | awk '{print $2}')
echo "Python 버전: $PYTHON_VERSION"

# Check if Python version is 3.6 or higher
PYTHON_MAJOR=$($PYTHON_CMD -c 'import sys; print(sys.version_info[0])')
PYTHON_MINOR=$($PYTHON_CMD -c 'import sys; print(sys.version_info[1])')

if [ "$PYTHON_MAJOR" -lt 3 ] || ([ "$PYTHON_MAJOR" -eq 3 ] && [ "$PYTHON_MINOR" -lt 6 ]); then
    echo "오류: Python 3.6 이상이 필요합니다."
    echo "현재 버전: $PYTHON_VERSION"
    exit 1
fi

echo "✓ Python 버전 확인 완료"
echo ""

# Check pip
echo "pip 확인 중..."
if ! $PYTHON_CMD -m pip --version &> /dev/null; then
    echo "오류: pip이 설치되어 있지 않습니다."
    echo "pip을 먼저 설치해주세요."
    exit 1
fi

echo "✓ pip 확인 완료"
echo ""

# Ask user for installation type
echo "설치 방법을 선택하세요:"
echo "1) 일반 설치 (권장)"
echo "2) 개발자 모드 설치"
echo "3) 의존성만 설치 (소스에서 직접 실행)"
echo ""
read -p "선택 (1-3): " choice

case $choice in
    1)
        echo ""
        echo "일반 설치를 시작합니다..."
        echo ""
        $PYTHON_CMD -m pip install .
        echo ""
        echo "✓ 설치 완료!"
        echo ""
        echo "프로그램 실행 방법:"
        echo "  터미널에서 'md-editor' 또는 'md-editor-gui' 명령어를 입력하세요."
        ;;
    2)
        echo ""
        echo "개발자 모드 설치를 시작합니다..."
        echo ""
        $PYTHON_CMD -m pip install -e .
        echo ""
        echo "✓ 설치 완료!"
        echo ""
        echo "프로그램 실행 방법:"
        echo "  터미널에서 'md-editor' 또는 'md-editor-gui' 명령어를 입력하세요."
        echo "  소스 코드를 수정하면 즉시 반영됩니다."
        ;;
    3)
        echo ""
        echo "의존성 설치를 시작합니다..."
        echo ""
        $PYTHON_CMD -m pip install -r requirements.txt
        echo ""
        echo "✓ 의존성 설치 완료!"
        echo ""
        echo "프로그램 실행 방법:"
        echo "  $PYTHON_CMD md_editor.py"
        ;;
    *)
        echo "잘못된 선택입니다."
        exit 1
        ;;
esac

echo ""
echo "========================================="
echo "설치가 완료되었습니다!"
echo "========================================="
echo ""

# Check if tkinter is available
echo "tkinter 확인 중..."
if ! $PYTHON_CMD -c "import tkinter" &> /dev/null; then
    echo ""
    echo "⚠️  경고: tkinter가 설치되어 있지 않습니다."
    echo ""
    echo "다음 명령어로 설치해주세요:"
    echo ""
    if command -v apt-get &> /dev/null; then
        echo "  sudo apt-get install python3-tk"
    elif command -v dnf &> /dev/null; then
        echo "  sudo dnf install python3-tkinter"
    elif command -v yum &> /dev/null; then
        echo "  sudo yum install python3-tkinter"
    elif command -v pacman &> /dev/null; then
        echo "  sudo pacman -S tk"
    else
        echo "  패키지 관리자에서 python3-tk 또는 python3-tkinter를 설치하세요."
    fi
    echo ""
else
    echo "✓ tkinter 확인 완료"
    echo ""
fi

echo "감사합니다!"
