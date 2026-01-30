# 사용자 매뉴얼 (User Manual)

## 1. 소개
이 매뉴얼은 **PPT Semantic Parser Agent**의 설치부터 실행, 결과 해석까지의 과정을 안내합니다. 이 도구는 파워포인트 파일을 분석하여 개발자가 활용 가능한 JSON 데이터로 바꾸고, 나아가 바로 볼 수 있는 웹 페이지(HTML)로 변환해줍니다.

## 2. 필수 준비 사항
도구를 사용하기 위해 다음 항목들이 설치되어 있어야 합니다.

- **Python**: 3.8 버전 이상 ([다운로드 링크](https://www.python.org/downloads/))
- **Google Gemini API Key**: HTML 자동 생성을 위해 필요합니다. ([키 발급 링크](https://aistudio.google.com/))

## 3. 설치 가이드
터미널(CMD 또는 PowerShell)을 열고 다음 명령어를 순서대로 입력하세요.

1. **프로젝트 폴더로 이동**
   ```bash
   cd d:\2026\ppt_parser
   ```

2. **라이브러리 설치**
   필요한 Python 라이브러리를 설치합니다.
   ```bash
   pip install python-pptx google-generativeai
   ```

## 4. 실행 가이드

### 기본 실행 (테스트)
아무런 파일 없이 실행하면, 자동으로 샘플 PPT 파일을 만들고 분석을 시작합니다.
```bash
python main.py
```
*성공 시 메시지:* `HTML output saved to test_presentation.pptx.html`

### 특정 파일 분석
가지고 있는 PPT 파일을 분석하려면 파일 경로를 뒤에 적어주세요.
```bash
python main.py "C:\Users\MyName\Documents\project.pptx"
```

### HTML 생성 활성화 (API Key 설정)
HTML 파일까지 만들려면 실행 전에 API 키를 환경 변수에 등록해야 합니다.

**Windows PowerShell:**
```powershell
$env:GEMINI_API_KEY = "AIzaSy..."  # 발급받은 실제 키 입력
python main.py
```

**Command Prompt (cmd):**
```cmd
set GEMINI_API_KEY=AIzaSy...
python main.py
```

## 5. 결과물 해석 가이드

### 5.1. JSON 파일 (`_parsed.json`)
PPT의 내부 구조를 보고 싶을 때 확인합니다.

- **`elements`**: 슬라이드 안에 있는 상자나 글자 하나하나의 정보입니다.
    - `geometry.relative`: 슬라이드에서 위치가 가로/세로 몇 %인지 보여줍니다. (반응형 웹 구현 시 유용)
    - `semantic.role`: 이 글자가 '제목(heading)'인지 '본문(body)'인지 AI가 판단한 결과입니다.
- **`groups`**: 서로 관련된 요소들(예: 아이콘과 설명 텍스트)이 묶여 있습니다.
- **`layout_analysis`**: 슬라이드가 '2단 컬럼'인지 '중앙 정렬'인지 전체 틀을 알려줍니다.

### 5.2. HTML 파일 (`.html`)
브라우저에서 바로 열어볼 수 있는 파일입니다.
- PPT의 디자인을 웹 표준 코드로 옮긴 결과물입니다.
- 텍스트는 드래그 및 복사가 가능합니다.
- 이미지는 색깔 있는 박스(Placeholder)로 표시될 수 있습니다.

## 6. 문제 해결 (Troubleshooting)

**Q. `ModuleNotFoundError: No module named 'pptx'` 에러가 나요.**
A. `pip install python-pptx` 명령어가 제대로 실행되지 않았습니다. 다시 설치해주세요.

**Q. JSON 파일만 생기고 HTML 파일이 안 생겨요.**
A. `GEMINI_API_KEY` 환경 변수가 설정되지 않았기 때문입니다. 키를 설정하고 다시 실행해주세요. 키가 없다면 JSON 생성까지만 수행되는 것이 정상입니다.

**Q. 글자가 깨져서 나와요.**
A. JSON 파일은 `UTF-8`로 저장됩니다. 메모장이나 VS Code에서 열 때 인코딩을 UTF-8로 맞춰주세요.

**Q. PPT의 복잡한 그림이나 차트가 안 보여요.**
A. 현재 버전은 텍스트와 기본 도형 위주로 분석합니다. 복잡한 차트나 그룹화된 이미지는 단순한 박스로 인식될 수 있습니다.
