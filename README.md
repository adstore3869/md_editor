# Markdown Editor & Viewer

간단하고 우아한 마크다운 편집기 및 뷰어

## 특징

- ✏️ **실시간 편집**: 마크다운 문서를 실시간으로 편집
- 👀 **라이브 미리보기**: 편집 내용을 즉시 미리보기로 확인
- 🎨 **직관적인 UI**: 사용하기 쉬운 인터페이스
- 💾 **파일 관리**: 파일 열기, 저장, 다른 이름으로 저장 기능
- ⌨️ **키보드 단축키**: 빠른 작업을 위한 단축키 지원
- 📊 **상태 표시줄**: 현재 커서 위치, 문자 수, 단어 수 표시
- 🔢 **줄 번호**: 편집기에 줄 번호 표시
- 🛠️ **마크다운 도구**: 굵게, 기울임, 제목, 링크, 코드 삽입 버튼

## 설치 방법

### 방법 1: 설치 스크립트 사용 (가장 쉬움)

#### Windows:
```
install.bat
```
또는 한글 지원 문제가 있는 경우:
```
install_en.bat
```

#### Linux/Mac:
```bash
./install.sh
```

### 방법 2: pip를 사용한 설치 (권장)

```bash
# 저장소 클론
git clone <repository-url>
cd md_editor

# pip를 사용하여 설치
pip install .

# 또는 개발 모드로 설치
pip install -e .
```

### 방법 3: setup.py를 사용한 직접 설치

```bash
# 저장소 클론
git clone <repository-url>
cd md_editor

# 의존성 설치
pip install -r requirements.txt

# 설치
python setup.py install
```

### 방법 4: 소스에서 직접 실행

```bash
# 저장소 클론
git clone <repository-url>
cd md_editor

# 의존성 설치
pip install -r requirements.txt

# 실행
python md_editor.py
```

## 사용 방법

### 설치 후 실행

설치가 완료되면 다음 명령어로 실행할 수 있습니다:

```bash
md-editor
```

또는

```bash
md-editor-gui
```

### 소스에서 직접 실행

```bash
python md_editor.py
```

## 키보드 단축키

| 단축키 | 기능 |
|-------|------|
| `Ctrl+N` | 새 파일 |
| `Ctrl+O` | 파일 열기 |
| `Ctrl+S` | 저장 |
| `Ctrl+Shift+S` | 다른 이름으로 저장 |
| `Ctrl+Q` | 종료 |
| `Ctrl+Z` | 실행 취소 |
| `Ctrl+Y` | 다시 실행 |
| `Ctrl+X` | 잘라내기 |
| `Ctrl+C` | 복사 |
| `Ctrl+V` | 붙여넣기 |

## 지원하는 마크다운 문법

- 제목 (H1-H6)
- 굵게, 기울임, 굵고 기울임
- 링크
- 이미지
- 목록 (순서 있는/없는)
- 코드 블록
- 인라인 코드
- 인용구
- 수평선
- 표 (테이블)

## 필요 사항

- Python 3.6 이상
- tkinter (대부분의 Python 설치에 포함됨)
- markdown 라이브러리

## 의존성

```
markdown>=3.4.0
```

## 라이선스

MIT License

## 기여

버그 리포트나 기능 제안은 이슈 트래커를 통해 제출해 주세요.

## 스크린샷

*편집기와 미리보기가 나란히 표시되어 실시간으로 마크다운을 편집하고 확인할 수 있습니다.*

## 문제 해결

### tkinter 설치 문제

일부 리눅스 배포판에서는 tkinter를 별도로 설치해야 할 수 있습니다:

#### Ubuntu/Debian:
```bash
sudo apt-get install python3-tk
```

#### Fedora:
```bash
sudo dnf install python3-tkinter
```

#### macOS:
macOS의 Python은 기본적으로 tkinter가 포함되어 있습니다.

#### Windows:
Windows의 Python 설치 프로그램은 기본적으로 tkinter를 포함합니다.

### markdown 라이브러리 설치 문제

```bash
pip install --upgrade markdown
```

## 개발

개발 모드로 설치하려면:

```bash
pip install -e .
```

## 테스트

샘플 마크다운 파일로 테스트:

```bash
echo "# Hello World" > test.md
echo "This is a **test** file." >> test.md
python md_editor.py
```

## 향후 계획

- [ ] 다크 모드 지원
- [ ] 테마 설정
- [ ] 플러그인 시스템
- [ ] 내보내기 기능 (PDF, HTML)
- [ ] 검색 및 바꾸기
- [ ] 맞춤법 검사
- [ ] Git 통합
