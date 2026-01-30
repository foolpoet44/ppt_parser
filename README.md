# PPT Semantic Parser Agent

**PPT Semantic Parser Agent**는 PowerPoint 프레젠테이션을 심층 분석하여 구조화된 JSON 데이터로 변환하고, 이를 바탕으로 시맨틱한 HTML 웹 페이지를 생성하는 도구입니다. 단순한 텍스트 추출을 넘어, 슬라이드 내 요소들의 디자인 의도(Design Intent)와 시각적 관계(Visual Relationship)를 파악합니다.

## 🚀 주요 기능

- **PPTX 심층 파싱**: 파일의 물리적 속성뿐만 아니라 의미론적 역할(Semantic Role)까지 분석합니다.
- **3-Layer Analysis**:
  - **Physical**: 정밀한 위치(EMU 단위), 크기, 색상, 폰트 스타일
  - **Semantic**: 제목, 본문, 라벨 등 역할 추론 및 HTML 태그 제안
  - **Relational**: 수직 정렬, 카드 그리드, 이미지-캡션 그룹 탐지
- **AI 기반 HTML 생성**: Google Gemini 2.0 Flash 모델을 활용하여 분석된 JSON을 모던한 HTML 페이지로 자동 변환합니다.

## 📂 프로젝트 구조

```
ppt_parser/
├── main.py                # 실행 진입점 (Orchestrator)
├── ppt_parser.py          # 핵심 파싱 로직 (Python-pptx 기반)
├── html_generator.py      # Gemini API 연동 HTML 생성기
├── create_dummy_ppt.py    # 테스트용 더미 PPT 생성 스크립트
├── ppt_parser.md          # 시스템 설계 명세서
└── requirements.txt       # 의존성 패키지 목록
```

## 🛠️ 설치 방법

1. **Python 설치**: Python 3.8 이상이 필요합니다.
2. **의존성 설치**:
   ```bash
   pip install python-pptx google-generativeai
   ```

## 💻 사용 방법

### 1. 환경 변수 설정 (HTML 생성 기능 사용 시)
Gemini API를 사용하여 HTML을 생성하려면 API 키 설정이 필요합니다.
```powershell
$env:GEMINI_API_KEY = "your_api_key_here"
```

### 2. 실행
PPT 파일 경로를 인자로 주어 실행합니다. 파일이 없으면 테스트용 더미 파일을 자동 생성합니다.
```bash
python main.py [파일경로.pptx]
```
예시:
```bash
python main.py my_presentation.pptx
```

### 3. 결과 확인
실행 후 같은 디렉토리에 두 가지 파일이 생성됩니다.
- `[파일명]_parsed.json`: 3-Layer 분석 데이터가 담긴 JSON 파일
- `[파일명].html`: 생성된 단일 HTML 웹 페이지

## 📊 출력 포맷 (JSON)

출력 JSON은 다음 구조를 따릅니다. 상세 스펙은 `PRD.md`를 참고하세요.

```json
{
  "metadata": { ... },
  "slides": [
    {
      "slide_number": 1,
      "elements": [
        {
          "id": "elem_1",
          "semantic": {
            "role": "heading",
            "html_tag_suggestion": "h1"
          },
          "design": {
             "intent": "hero_title"
          }
          ...
        }
      ]
    }
  ]
}
```

## ⚠️ 주의 사항
- 이미지는 현재 Placeholder 형태로 레이아웃만 잡힙니다. 실제 이미지 파일 추출 기능은 추후 업데이트 예정입니다.
- 레이아웃 분석은 휴리스틱 알고리즘을 사용하므로 복잡한 겹침 레이아웃에서는 그룹핑이 완벽하지 않을 수 있습니다.
