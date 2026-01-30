# Product Requirements Document (PRD): PPT Semantic Parser Agent

## 1. 개요 (Overview)
**PPT Semantic Parser Agent**는 PowerPoint(.pptx) 파일을 분석하여 단순한 시각적 속성(위치, 크기)뿐만 아니라, 요소의 **의미론적 역할(Semantic Role)**과 **관계(Relationship)**를 파악하여 구조화된 JSON 데이터로 변환하는 지능형 파서입니다. 나아가, 생성형 AI(Gemini)와 연동하여 분석된 데이터를 기반으로 시맨틱한 HTML5 웹 페이지를 자동 생성하는 것을 최종 목표로 합니다.

## 2. 목표 (Goals)
- **다층 분석 (Multi-Layer Analysis)**: PPT 요소를 물리적, 의미적, 관계적 3단계로 심층 분석합니다.
- **구조화된 데이터화**: 비정형 PPT 데이터를 기계 가독성이 높은 JSON 포맷으로 표준화합니다.
- **자동화된 웹 변환**: 디자인 의도를 보존하면서도 웹 표준을 준수하는 HTML 코드를 생성합니다.
- **확장성**: 다양한 디자인 패턴과 템플릿에 대응할 수 있는 유연한 추론 로직을 확보합니다.

## 3. 핵심 기능 (Core Features)

### 3.1. 3-Layer Parsing Engine
파서는 다음 3가지 레이어 정보를 추출해야 합니다.
1.  **Physical Layer (물리적 속성)**
    *   절대/상대 좌표 (EMU, %)
    *   스타일 정보 (폰트, 색상, 정렬 등)
    *   도형 형태 및 타입
2.  **Semantic Layer (의미론적 속성)**
    *   **Role**: Heading, Body, Label, Caption 등 역할 추론
    *   **Level**: 제목의 계층 구조 (H1, H2, H3)
    *   **HTML Suggestion**: 적합한 HTML 태그(`<h1>`, `<p>`, `<li>` 등) 제안
3.  **Relational Layer (관계적 속성)**
    *   **Group Parsing**: 수직 스택, 그리드, 이미지+캡션 등 시각적 그룹핑 감지
    *   **Layout Pattern**: Hero Centered, Two Column 등 전체 레이아웃 패턴 인식

### 3.2. HTML Generation (AI Integration)
- 추출된 JSON 컨텍스트를 LLM(Gemini 2.0 Flash)에 전달하여 HTML/CSS 코드를 생성합니다.
- 반응형 디자인 및 웹 접근성을 고려한 코드를 생성합니다.

## 4. 시스템 아키텍처 (System Architecture)
```
[User Input] (.pptx File)
       │
       ▼
[Parser Core] (Python)
   1. python-pptx Extract (Geometry/Styles)
   2. Inference Engine (Heuristic Rules)
       - Role Inference (Based on Size/Pos)
       - Group Detection (Spatial Analysis)
   3. JSON Builder
       │
       ▼
[Intermediary Artifact] (Parsed JSON)
       │
       ▼
[HTML Generator] (Gemini API)
   - Input: JSON + System Instructions
   - Output: Semantic HTML5 + CSS
       │
       ▼
[Final Output] (.html File)
```

## 5. 데이터 요구사항 (Data Requirements)
- **Input**: `.pptx` 파일 (2007 이후 포맷)
- **Output JSON Schema**:
    - `metadata`: 파일 정보, 테마 색상/폰트, 슬라이드 크기
    - `slides`: 슬라이드별 배열
        - `elements`: 개별 요소 상세 (3-Layer 정보 포함)
        - `groups`: 탐지된 그룹 정보
        - `layout_analysis`: 레이아웃 추론 통계

## 6. 제약 사항 (Constraints)
- **이미지 처리**: 현재 버전에서는 이미지를 바이너리로 추출하지 않고 위치/크기 placeholder로 처리합니다.
- **API 의존성**: HTML 생성 기능은 Gemini API Key가 필요합니다.
- **언어**: 한국어 텍스트의 인코딩 및 폰트 매핑을 완벽하게 지원해야 합니다.
