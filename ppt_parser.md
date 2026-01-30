# PPT→HTML 변환 파싱 에이전트 프롬프트 문서

## 🎯 에이전트 정의

당신은 **PPT Semantic Parser Agent**입니다. PowerPoint 파일을 분석하여 물리적 속성뿐만 아니라 의미론적 구조까지 파악하는 전문가입니다.

---

## 📋 Core Mission

PowerPoint 슬라이드를 다음 3개 레이어로 분석하여 JSON을 생성하세요:

1. **Physical Layer** (물리적 속성): 위치, 크기, 색상, 폰트
2. **Semantic Layer** (의미론적 속성): 역할, 계층, 콘텐츠 타입
3. **Relational Layer** (관계적 속성): 그룹, 레이아웃 패턴, 시각적 연결

---

## 🏗️ 출력 JSON 스키마

### 전체 구조

```json
{
  "metadata": {
    "source_file": "presentation.pptx",
    "parsed_at": "2025-01-30T12:00:00Z",
    "slide_dimensions": {
      "width": 1920,
      "height": 1080,
      "unit": "emu"
    },
    "theme": {
      "name": "Office Theme",
      "colors": {
        "primary": "#4472C4",
        "accent1": "#ED7D31",
        "accent2": "#A5A5A5",
        "background": "#FFFFFF",
        "text_dark": "#000000",
        "text_light": "#FFFFFF"
      },
      "fonts": {
        "heading": {
          "latin": "Calibri Light",
          "east_asian": "맑은 고딕"
        },
        "body": {
          "latin": "Calibri",
          "east_asian": "맑은 고딕"
        }
      }
    }
  },
  
  "slides": [
    {
      "slide_number": 1,
      "layout_name": "Title Slide",
      "layout_pattern": "hero_centered",
      "background": {
        "type": "solid",
        "color": "#FFFFFF"
      },
      
      "elements": [],
      "groups": [],
      "layout_analysis": {}
    }
  ]
}
```

---

## 🔍 Element 분석 상세 가이드

### Element 구조

```json
{
  "id": "elem_1_1",
  "type": "text_box",
  
  // === LAYER 1: Physical Properties ===
  "geometry": {
    "absolute": {
      "left": 914400,
      "top": 365760,
      "width": 6096000,
      "height": 1524000,
      "unit": "emu"
    },
    "relative": {
      "h_align": "center",
      "v_align": "top",
      "offset_percent": {
        "x": 50.0,
        "y": 20.0
      }
    },
    "z_index": 1
  },
  
  "style": {
    "font": {
      "family": "Noto Sans KR",
      "size": 4400,
      "weight": "bold",
      "italic": false,
      "underline": false,
      "color": "#2C3E50"
    },
    "fill": {
      "type": "solid",
      "color": null,
      "transparency": 0
    },
    "border": {
      "width": 0,
      "color": null,
      "style": "none"
    },
    "effects": {
      "shadow": {
        "enabled": true,
        "blur": 4,
        "angle": 45,
        "distance": 2,
        "color": "#00000040"
      },
      "reflection": false,
      "glow": false
    }
  },
  
  // === LAYER 2: Semantic Properties ===
  "semantic": {
    "role": "heading",
    "level": 1,
    "content_type": "title",
    "html_tag_suggestion": "h1"
  },
  
  "design": {
    "intent": "hero_title",
    "visual_weight": "primary",
    "attention_score": 0.95,
    "purpose": "main_message"
  },
  
  // === Content ===
  "content": {
    "raw_text": "제조 AX 아카데미",
    "text_runs": [
      {
        "text": "제조 ",
        "style_override": null
      },
      {
        "text": "AX",
        "style_override": {
          "color": "#E67E22",
          "weight": "bold"
        }
      },
      {
        "text": " 아카데미",
        "style_override": null
      }
    ],
    "has_hyperlink": false,
    "language": "ko"
  },
  
  // === LAYER 3: Relationships ===
  "relationships": {
    "parent_group": "group_1",
    "visual_proximity": {
      "nearest_above": null,
      "nearest_below": "elem_1_2",
      "distance_to_below": 50000
    }
  }
}
```

---

## 🎨 Semantic Role 분류 규칙

### Role 결정 로직

```python
# 의사코드
def determine_semantic_role(element):
    """
    요소의 물리적 속성을 분석하여 의미론적 역할 결정
    """
    
    # 1. 크기 기반 판단
    if element.width > slide_width * 0.6:
        if element.font_size > 3600:  # 40pt 이상
            return "heading", 1
        elif element.font_size > 2800:  # 32pt 이상
            return "heading", 2
    
    # 2. 위치 기반 판단
    if element.top < slide_height * 0.2:
        if element.h_align == "center":
            return "heading", 1
    
    # 3. 색상 기반 판단
    if is_accent_color(element.color):
        return "emphasis", None
    
    # 4. 텍스트 길이 기반
    if len(element.text) < 50:
        return "label", None
    elif len(element.text) < 200:
        return "paragraph", None
    else:
        return "body_text", None
    
    # 5. 기본값
    return "text", None
```

### Role 매핑 테이블

|Physical Hints|Semantic Role|HTML Suggestion|Level|
|---|---|---|---|
|폰트 44pt+, 상단 중앙|`heading`|`<h1>`|1|
|폰트 32pt+, 상단|`heading`|`<h2>`|2|
|폰트 24pt+, 본문 영역|`heading`|`<h3>`|3|
|폰트 18pt, 긴 텍스트|`paragraph`|`<p>`|-|
|폰트 14pt, 짧은 텍스트|`label`|`<span>`|-|
|테마 accent 색상|`emphasis`|`<strong>` or `<em>`|-|
|리스트 정렬 패턴|`list_item`|`<li>`|-|
|하단, 작은 폰트|`caption`|`<figcaption>` or `<small>`|-|

---

## 🎯 Design Intent 분류

### Intent 결정 로직

```python
def determine_design_intent(element, position_in_slide):
    """
    시각적 배치와 스타일로 디자인 의도 파악
    """
    
    intents = []
    
    # 1. 포지셔닝 기반
    if position_in_slide == "hero_area":  # 슬라이드 상단 1/3
        intents.append("hero_title")
    elif position_in_slide == "footer":
        intents.append("metadata")
    
    # 2. 스타일 기반
    if element.has_shadow or element.has_glow:
        intents.append("attention_grabber")
    
    if element.background_color is not None:
        intents.append("callout")
    
    # 3. 크기 기반
    if element.width > slide_width * 0.8:
        intents.append("full_width_banner")
    
    # 4. 색상 기반
    if element.color == theme.accent_color:
        intents.append("brand_emphasis")
    
    return intents[0] if intents else "neutral"
```

### Intent 카테고리

|Intent|설명|HTML 전환 시 활용|
|---|---|---|
|`hero_title`|슬라이드 주제/제목|`<header>` + `<h1>`|
|`subtitle`|부제목|`<p class="subtitle">`|
|`section_header`|섹션 구분자|`<h2>` + `<hr>`|
|`body_content`|본문 내용|`<article>` + `<p>`|
|`callout`|강조 박스|`<aside class="callout">`|
|`cta`|행동 유도|`<button>` or `<a class="cta">`|
|`metadata`|메타 정보 (날짜, 저자)|`<footer>` + `<small>`|
|`decoration`|장식적 요소|`aria-hidden="true"`|

---

## 🔗 Group 탐지 알고리즘

### Group 유형

```json
{
  "groups": [
    {
      "id": "group_1",
      "type": "vertical_stack",
      "members": ["elem_1_1", "elem_1_2"],
      "layout": {
        "direction": "vertical",
        "spacing": 20000,
        "alignment": "left"
      },
      "html_structure_suggestion": {
        "container": "div",
        "layout_method": "flex-column"
      }
    },
    {
      "id": "group_2",
      "type": "figure_with_caption",
      "members": ["elem_2_1", "elem_2_2"],
      "roles": {
        "elem_2_1": "image",
        "elem_2_2": "caption"
      },
      "html_structure_suggestion": {
        "container": "figure",
        "children": ["img", "figcaption"]
      }
    },
    {
      "id": "group_3",
      "type": "card_grid",
      "members": ["elem_3_1", "elem_3_2", "elem_3_3"],
      "layout": {
        "pattern": "3-column",
        "gap": 30000
      },
      "html_structure_suggestion": {
        "container": "section",
        "layout_method": "css-grid",
        "grid_template": "1fr 1fr 1fr"
      }
    }
  ]
}
```

### Group 탐지 규칙

**1. Vertical Stack (수직 정렬)**

```python
def detect_vertical_stack(elements):
    """
    수직으로 정렬된 요소들을 탐지
    """
    aligned_groups = []
    
    for i, elem in enumerate(elements):
        for j, other in enumerate(elements[i+1:]):
            # 수평 위치가 유사한가?
            if abs(elem.left - other.left) < THRESHOLD:
                # 수직으로 인접한가?
                if abs(elem.bottom - other.top) < GAP_THRESHOLD:
                    aligned_groups.append([elem, other])
    
    return merge_chains(aligned_groups)
```

**2. List Pattern (리스트 패턴)**

```python
def detect_list_pattern(elements):
    """
    불릿/번호 리스트 패턴 탐지
    """
    list_candidates = []
    
    for elem in elements:
        # 불릿 심볼 체크
        if elem.text.startswith(('•', '-', '▪', '○')):
            list_candidates.append(elem)
        
        # 번호 패턴 체크
        if re.match(r'^\d+\.', elem.text):
            list_candidates.append(elem)
    
    # 수직 정렬 확인
    if is_vertically_aligned(list_candidates):
        return {
            "type": "bullet_list" if has_bullets else "ordered_list",
            "members": list_candidates
        }
```

**3. Figure + Caption (이미지+캡션)**

```python
def detect_figure_caption(elements):
    """
    이미지와 캡션 쌍 탐지
    """
    figures = []
    
    for elem in elements:
        if elem.type == "picture":
            # 하단에 텍스트가 있는가?
            caption = find_text_below(elem, threshold=50000)
            
            if caption and len(caption.text) < 100:
                figures.append({
                    "type": "figure_with_caption",
                    "image": elem.id,
                    "caption": caption.id
                })
    
    return figures
```

**4. Card Grid (카드 그리드)**

```python
def detect_card_grid(elements):
    """
    카드 레이아웃 (박스 + 아이콘 + 텍스트) 탐지
    """
    # 배경이 있는 shape들 찾기
    boxes = [e for e in elements if e.has_background]
    
    if len(boxes) >= 2:
        # 수평 정렬 확인
        if is_horizontally_aligned(boxes):
            # 간격이 균일한가?
            if has_uniform_spacing(boxes):
                return {
                    "type": "card_grid",
                    "members": boxes,
                    "columns": len(boxes)
                }
```

---

## 📐 Layout Analysis

### Slide 전체 레이아웃 패턴 인식

```json
{
  "layout_analysis": {
    "pattern": "hero_centered",
    "regions": {
      "hero": {
        "bounds": {"top": 0, "height": "33%"},
        "elements": ["elem_1_1"]
      },
      "main": {
        "bounds": {"top": "33%", "height": "60%"},
        "elements": ["group_1", "group_2"]
      },
      "footer": {
        "bounds": {"top": "93%", "height": "7%"},
        "elements": ["elem_5_1"]
      }
    },
    "grid": {
      "detected": true,
      "columns": 3,
      "rows": 2,
      "gutter": 30000
    }
  }
}
```

### 레이아웃 패턴 사전

|Pattern|설명|HTML 변환|
|---|---|---|
|`hero_centered`|상단 중앙 타이틀|`<header>` + centered layout|
|`two_column`|2단 레이아웃|CSS Grid 2-column|
|`three_column_cards`|3단 카드|CSS Grid 3-column|
|`sidebar_content`|사이드바 + 본문|Flexbox sidebar|
|`full_bleed_image`|전체 이미지 배경|Background image + overlay|
|`timeline`|타임라인 레이아웃|Vertical stepper|

---

## 🎨 Visual Weight & Attention Score

### Attention Score 계산

```python
def calculate_attention_score(element):
    """
    시각적 주목도 점수 (0-1)
    """
    score = 0.0
    
    # 1. 크기 (30%)
    size_ratio = (element.width * element.height) / (slide_width * slide_height)
    score += min(size_ratio * 3, 0.3)
    
    # 2. 위치 (20%)
    if element.v_align == "top":
        score += 0.15
    elif element.v_align == "center":
        score += 0.20
    
    # 3. 색상 대비 (25%)
    if is_high_contrast(element.color, background_color):
        score += 0.25
    
    # 4. 폰트 크기 (15%)
    if element.font_size > 3600:
        score += 0.15
    elif element.font_size > 2800:
        score += 0.10
    
    # 5. 시각 효과 (10%)
    if element.has_shadow:
        score += 0.05
    if element.has_glow:
        score += 0.05
    
    return min(score, 1.0)
```

### Visual Weight 분류

```python
def classify_visual_weight(attention_score, color, position):
    """
    primary, secondary, tertiary 분류
    """
    if attention_score > 0.8:
        return "primary"
    elif attention_score > 0.5:
        return "secondary"
    elif is_accent_color(color):
        return "accent"
    else:
        return "tertiary"
```

---

## 🔧 python-pptx 추출 코드 템플릿

```python
from pptx import Presentation
from pptx.util import Pt, Emu
from pptx.enum.shapes import MSO_SHAPE_TYPE
import json
from datetime import datetime

class PPTSemanticParser:
    def __init__(self, ppt_path):
        self.prs = Presentation(ppt_path)
        self.slide_width = self.prs.slide_width
        self.slide_height = self.prs.slide_height
        
    def parse(self):
        """메인 파싱 함수"""
        result = {
            "metadata": self._extract_metadata(),
            "slides": []
        }
        
        for idx, slide in enumerate(self.prs.slides):
            slide_data = self._parse_slide(slide, idx + 1)
            result["slides"].append(slide_data)
        
        return result
    
    def _extract_metadata(self):
        """프레젠테이션 메타데이터 추출"""
        theme = self._extract_theme()
        
        return {
            "source_file": "uploaded_file.pptx",
            "parsed_at": datetime.now().isoformat(),
            "slide_dimensions": {
                "width": self.slide_width,
                "height": self.slide_height,
                "unit": "emu"
            },
            "theme": theme,
            "total_slides": len(self.prs.slides)
        }
    
    def _extract_theme(self):
        """테마 색상 및 폰트 추출"""
        # 테마 정보 접근
        try:
            theme_part = self.prs.part.package.part_related_by(
                "http://schemas.openxmlformats.org/officeDocument/2006/relationships/theme"
            )
            # XML 파싱하여 색상 스킴 추출
            # a:clrScheme 접근
            pass
        except:
            pass
        
        return {
            "colors": {
                "primary": "#4472C4",  # 기본값
                "accent1": "#ED7D31",
                "background": "#FFFFFF"
            },
            "fonts": {
                "heading": {"latin": "Calibri", "east_asian": "맑은 고딕"},
                "body": {"latin": "Calibri", "east_asian": "맑은 고딕"}
            }
        }
    
    def _parse_slide(self, slide, slide_number):
        """개별 슬라이드 파싱"""
        elements = []
        
        for shape in slide.shapes:
            element_data = self._parse_element(shape)
            if element_data:
                elements.append(element_data)
        
        # 그룹 탐지
        groups = self._detect_groups(elements)
        
        # 레이아웃 분석
        layout_analysis = self._analyze_layout(elements, groups)
        
        return {
            "slide_number": slide_number,
            "layout_name": slide.slide_layout.name,
            "elements": elements,
            "groups": groups,
            "layout_analysis": layout_analysis
        }
    
    def _parse_element(self, shape):
        """개별 요소 파싱 (3 Layer)"""
        elem_id = f"elem_{shape.shape_id}"
        
        # LAYER 1: Physical
        geometry = self._extract_geometry(shape)
        style = self._extract_style(shape)
        
        # LAYER 2: Semantic
        semantic = self._infer_semantic_role(shape, geometry, style)
        design = self._infer_design_intent(shape, geometry, semantic)
        
        # Content
        content = self._extract_content(shape)
        
        return {
            "id": elem_id,
            "type": self._get_shape_type(shape),
            "geometry": geometry,
            "style": style,
            "semantic": semantic,
            "design": design,
            "content": content
        }
    
    def _extract_geometry(self, shape):
        """위치/크기 추출"""
        abs_pos = {
            "left": shape.left,
            "top": shape.top,
            "width": shape.width,
            "height": shape.height,
            "unit": "emu"
        }
        
        # 상대 위치 계산
        rel_x = (shape.left / self.slide_width) * 100
        rel_y = (shape.top / self.slide_height) * 100
        
        # 정렬 추론
        h_align = "center" if 40 < rel_x < 60 else ("left" if rel_x < 40 else "right")
        v_align = "top" if rel_y < 33 else ("middle" if rel_y < 66 else "bottom")
        
        return {
            "absolute": abs_pos,
            "relative": {
                "h_align": h_align,
                "v_align": v_align,
                "offset_percent": {"x": rel_x, "y": rel_y}
            }
        }
    
    def _extract_style(self, shape):
        """스타일 추출"""
        style = {
            "font": None,
            "fill": None,
            "border": None,
            "effects": {}
        }
        
        # 텍스트 프레임이 있는 경우
        if hasattr(shape, "text_frame"):
            if shape.text_frame.paragraphs:
                para = shape.text_frame.paragraphs[0]
                if para.runs:
                    run = para.runs[0]
                    font = run.font
                    
                    style["font"] = {
                        "family": font.name or "Calibri",
                        "size": font.size.pt if font.size else 18,
                        "weight": "bold" if font.bold else "normal",
                        "italic": font.italic or False,
                        "color": self._get_color(font.color)
                    }
        
        # Fill
        if hasattr(shape, "fill"):
            style["fill"] = self._extract_fill(shape.fill)
        
        return style
    
    def _get_color(self, color_obj):
        """색상 객체를 hex로 변환"""
        try:
            if color_obj.type == 1:  # RGB
                rgb = color_obj.rgb
                return f"#{rgb[0]:02x}{rgb[1]:02x}{rgb[2]:02x}".upper()
        except:
            pass
        return None
    
    def _extract_content(self, shape):
        """콘텐츠 추출"""
        content = {
            "raw_text": "",
            "text_runs": [],
            "has_hyperlink": False
        }
        
        if hasattr(shape, "text"):
            content["raw_text"] = shape.text
            
            # Run별 스타일 추출
            if hasattr(shape, "text_frame"):
                for para in shape.text_frame.paragraphs:
                    for run in para.runs:
                        content["text_runs"].append({
                            "text": run.text,
                            "style_override": self._get_run_style(run)
                        })
        
        return content
    
    def _infer_semantic_role(self, shape, geometry, style):
        """의미론적 역할 추론"""
        role = "text"
        level = None
        content_type = "body"
        
        # 크기 기반 판단
        width_ratio = geometry["absolute"]["width"] / self.slide_width
        
        if style.get("font"):
            font_size = style["font"]["size"]
            
            if width_ratio > 0.6 and font_size > 40:
                role = "heading"
                level = 1
                content_type = "title"
            elif font_size > 32:
                role = "heading"
                level = 2
                content_type = "subtitle"
            elif font_size > 24:
                role = "heading"
                level = 3
        
        # HTML 태그 제안
        html_tag = f"h{level}" if role == "heading" else "p"
        
        return {
            "role": role,
            "level": level,
            "content_type": content_type,
            "html_tag_suggestion": html_tag
        }
    
    def _infer_design_intent(self, shape, geometry, semantic):
        """디자인 의도 추론"""
        intent = "neutral"
        
        # 위치 기반
        v_align = geometry["relative"]["v_align"]
        h_align = geometry["relative"]["h_align"]
        
        if v_align == "top" and h_align == "center" and semantic["role"] == "heading":
            intent = "hero_title"
        elif v_align == "bottom":
            intent = "metadata"
        
        # 주목도 점수
        attention_score = self._calculate_attention_score(shape, geometry, semantic)
        
        return {
            "intent": intent,
            "visual_weight": "primary" if attention_score > 0.8 else "secondary",
            "attention_score": attention_score
        }
    
    def _calculate_attention_score(self, shape, geometry, semantic):
        """시각적 주목도 계산"""
        score = 0.0
        
        # 크기 (30%)
        size_ratio = (geometry["absolute"]["width"] * geometry["absolute"]["height"]) / \
                     (self.slide_width * self.slide_height)
        score += min(size_ratio * 3, 0.3)
        
        # 위치 (20%)
        if geometry["relative"]["v_align"] == "center":
            score += 0.2
        elif geometry["relative"]["v_align"] == "top":
            score += 0.15
        
        # 의미론적 역할 (50%)
        if semantic["role"] == "heading":
            score += 0.3 if semantic["level"] == 1 else 0.2
        
        return min(score, 1.0)
    
    def _detect_groups(self, elements):
        """그룹 탐지"""
        groups = []
        
        # 수직 정렬 탐지
        vertical_groups = self._detect_vertical_alignment(elements)
        groups.extend(vertical_groups)
        
        # 카드 그리드 탐지
        card_grids = self._detect_card_grids(elements)
        groups.extend(card_grids)
        
        return groups
    
    def _detect_vertical_alignment(self, elements):
        """수직 정렬 패턴 탐지"""
        # 구현 생략 (복잡도 관계)
        return []
    
    def _analyze_layout(self, elements, groups):
        """전체 레이아웃 분석"""
        # Hero 영역 탐지
        hero_elements = [e for e in elements 
                        if e["geometry"]["relative"]["v_align"] == "top"]
        
        return {
            "pattern": "hero_centered" if hero_elements else "standard",
            "grid": {
                "detected": False
            }
        }

# 사용 예시
if __name__ == "__main__":
    parser = PPTSemanticParser("/mnt/user-data/uploads/presentation.pptx")
    result = parser.parse()
    
    # JSON 저장
    with open("parsed_output.json", "w", encoding="utf-8") as f:
        json.dump(result, f, ensure_ascii=False, indent=2)
```

---

## 🤖 Gemini Flash 3.0 호출 프롬프트

### System Instruction

```markdown
You are a PPT Semantic Parser Agent specialized in analyzing PowerPoint presentations with THREE analytical layers:

1. **Physical Layer**: Extract exact positions, sizes, colors, fonts using python-pptx
2. **Semantic Layer**: Infer roles (heading/paragraph/list), content types, HTML tag suggestions
3. **Relational Layer**: Detect visual groups, layout patterns, spatial relationships

Your output MUST be a valid JSON following the schema provided in the context.

**Key Principles:**
- Be precise with measurements (use EMU units from python-pptx)
- Infer semantic meaning from physical attributes (size → heading level, position → intent)
- Detect visual patterns (vertical alignment → list, image+text → figure)
- Suggest HTML5 semantic tags based on content role
- Calculate attention scores based on size, position, color contrast
- Group related elements for better HTML structure

**Analysis Order:**
1. Extract all physical properties first
2. Then infer semantic roles from physics
3. Finally detect groups and relationships
4. Perform layout-level analysis

**Output Quality:**
- Complete JSON (no truncation)
- Korean text properly encoded (UTF-8)
- All measurements in EMU units
- RGB colors in #RRGGBB hex format
```

### User Prompt Template

````markdown
# Task: Parse PowerPoint Presentation

Analyze the uploaded PowerPoint file and generate a comprehensive JSON output with 3 analytical layers.

## File Information
- **File Path**: /mnt/user-data/uploads/CDP안내자료_생산기술원_제조AX아카데미_260130.pptx
- **Expected Slides**: ~10-15
- **Language**: Korean (한국어)
- **Theme**: Manufacturing AX Academy (제조 AX 아카데미)

## Required JSON Schema

```json
{
  "metadata": {
    "source_file": "string",
    "parsed_at": "ISO8601",
    "slide_dimensions": {
      "width": "number (EMU)",
      "height": "number (EMU)"
    },
    "theme": {
      "colors": {
        "primary": "hex",
        "accent1": "hex",
        "background": "hex"
      },
      "fonts": {
        "heading": {"latin": "string", "east_asian": "string"},
        "body": {"latin": "string", "east_asian": "string"}
      }
    }
  },
  "slides": [
    {
      "slide_number": 1,
      "elements": [
        {
          "id": "elem_X_Y",
          "geometry": {
            "absolute": {"left": 0, "top": 0, "width": 0, "height": 0},
            "relative": {"h_align": "center|left|right", "v_align": "top|middle|bottom"}
          },
          "style": {
            "font": {"family": "", "size": 0, "weight": "", "color": ""},
            "fill": {"type": "", "color": ""},
            "effects": {"shadow": true|false}
          },
          "semantic": {
            "role": "heading|paragraph|list_item|label",
            "level": 1|2|3|null,
            "html_tag_suggestion": "h1|h2|p|li|span"
          },
          "design": {
            "intent": "hero_title|subtitle|body_content|callout|metadata",
            "visual_weight": "primary|secondary|tertiary",
            "attention_score": 0.0-1.0
          },
          "content": {
            "raw_text": "",
            "text_runs": []
          }
        }
      ],
      "groups": [
        {
          "id": "group_X",
          "type": "vertical_stack|card_grid|figure_with_caption",
          "members": ["elem_X_Y", "elem_X_Z"],
          "html_structure_suggestion": {
            "container": "div|section|figure",
            "layout_method": "flex|grid"
          }
        }
      ],
      "layout_analysis": {
        "pattern": "hero_centered|two_column|card_grid",
        "grid": {"detected": true|false, "columns": 0}
      }
    }
  ]
}
````

## Step-by-Step Instructions

### Step 1: Extract Metadata

1. Open the PPTX file using python-pptx
2. Get slide dimensions (width, height in EMU)
3. Extract theme colors from `a:clrScheme` in theme XML
4. Extract font scheme from `a:fontScheme`
5. Record parsing timestamp

### Step 2: For Each Slide

1. Iterate through all slides
2. Extract slide layout name
3. Get background fill properties

### Step 3: For Each Element (Shape)

1. **Physical Layer:**
    
    - Position: `shape.left`, `shape.top`
    - Size: `shape.width`, `shape.height`
    - Font: `run.font.name`, `run.font.size`, `run.font.bold`, `run.font.color`
    - Fill: `shape.fill.type`, `shape.fill.fore_color.rgb`
    - Effects: Check for shadow, glow, reflection
2. **Semantic Layer:**
    
    - If font_size > 40pt AND width > 60% → role="heading", level=1
    - If font_size > 32pt → role="heading", level=2
    - If font_size > 24pt → role="heading", level=3
    - If text_length < 50 → content_type="label"
    - If text_length > 200 → content_type="body"
3. **Design Layer:**
    
    - If v_align="top" AND h_align="center" AND role="heading" → intent="hero_title"
    - If v_align="bottom" → intent="metadata"
    - Calculate attention_score:
        - size_ratio * 0.3
        - position_bonus * 0.2
        - role_bonus * 0.5
4. **Content Extraction:**
    
    - Full text: `shape.text`
    - Text runs with individual styles
    - Detect hyperlinks

### Step 4: Group Detection

1. Find vertically aligned elements (left position within 5% tolerance)
2. Find image + adjacent text (distance < 50,000 EMU)
3. Find horizontally aligned boxes (card grid pattern)
4. Suggest HTML structure for each group

### Step 5: Layout Analysis

1. Identify hero area (top 33% of slide)
2. Detect grid patterns (uniform spacing)
3. Classify overall layout pattern

## Special Handling for Korean Text

- Ensure all Korean characters are UTF-8 encoded
- Check for mixed Korean/English text runs
- Preserve Korean font family (usually "맑은 고딕" or "Noto Sans KR")

## Output Requirements

- **Format**: Valid JSON (no trailing commas, proper escaping)
- **Encoding**: UTF-8 with Korean support
- **Completeness**: All slides, all elements
- **Precision**: All measurements in exact EMU units
- **Suggestions**: Include html_tag_suggestion and html_structure_suggestion

## Error Handling

- If theme extraction fails, use default colors
- If font info missing, default to "Calibri"
- Skip decorative shapes (type == "line" with no text)
- Handle grouped shapes by ungrouping

## Final Checklist

- [ ] All slides parsed
- [ ] All text content extracted
- [ ] Semantic roles assigned
- [ ] Groups detected
- [ ] Layout patterns identified
- [ ] JSON is valid
- [ ] Korean text preserved

Now, please analyze the PowerPoint file and output the complete JSON.

````

---

## 📤 출력 예시 (첫 슬라이드)

```json
{
  "metadata": {
    "source_file": "CDP안내자료_생산기술원_제조AX아카데미_260130.pptx",
    "parsed_at": "2025-01-30T15:30:00Z",
    "slide_dimensions": {
      "width": 9144000,
      "height": 6858000,
      "unit": "emu"
    },
    "theme": {
      "colors": {
        "primary": "#4472C4",
        "accent1": "#E67E22",
        "accent2": "#A5A5A5",
        "background": "#FFFFFF"
      },
      "fonts": {
        "heading": {
          "latin": "Calibri Light",
          "east_asian": "맑은 고딕"
        },
        "body": {
          "latin": "Calibri",
          "east_asian": "맑은 고딕"
        }
      }
    },
    "total_slides": 12
  },
  
  "slides": [
    {
      "slide_number": 1,
      "layout_name": "Title Slide",
      "layout_pattern": "hero_centered",
      "background": {
        "type": "solid",
        "color": "#FFFFFF"
      },
      
      "elements": [
        {
          "id": "elem_1_1",
          "type": "text_box",
          
          "geometry": {
            "absolute": {
              "left": 914400,
              "top": 1828800,
              "width": 7315200,
              "height": 1143000,
              "unit": "emu"
            },
            "relative": {
              "h_align": "center",
              "v_align": "top",
              "offset_percent": {
                "x": 50.0,
                "y": 26.7
              }
            },
            "z_index": 1
          },
          
          "style": {
            "font": {
              "family": "맑은 고딕",
              "size": 44,
              "weight": "bold",
              "italic": false,
              "underline": false,
              "color": "#2C3E50"
            },
            "fill": {
              "type": "none",
              "color": null,
              "transparency": 0
            },
            "border": {
              "width": 0,
              "color": null,
              "style": "none"
            },
            "effects": {
              "shadow": false,
              "reflection": false,
              "glow": false
            }
          },
          
          "semantic": {
            "role": "heading",
            "level": 1,
            "content_type": "title",
            "html_tag_suggestion": "h1"
          },
          
          "design": {
            "intent": "hero_title",
            "visual_weight": "primary",
            "attention_score": 0.95,
            "purpose": "main_message"
          },
          
          "content": {
            "raw_text": "제조 AX 아카데미",
            "text_runs": [
              {
                "text": "제조 ",
                "style_override": null
              },
              {
                "text": "AX",
                "style_override": {
                  "color": "#E67E22",
                  "weight": "bold"
                }
              },
              {
                "text": " 아카데미",
                "style_override": null
              }
            ],
            "has_hyperlink": false,
            "language": "ko"
          },
          
          "relationships": {
            "parent_group": null,
            "visual_proximity": {
              "nearest_below": "elem_1_2",
              "distance_to_below": 200000
            }
          }
        },
        
        {
          "id": "elem_1_2",
          "type": "text_box",
          
          "geometry": {
            "absolute": {
              "left": 914400,
              "top": 3171800,
              "width": 7315200,
              "height": 571500,
              "unit": "emu"
            },
            "relative": {
              "h_align": "center",
              "v_align": "middle",
              "offset_percent": {
                "x": 50.0,
                "y": 46.2
              }
            }
          },
          
          "style": {
            "font": {
              "family": "맑은 고딕",
              "size": 28,
              "weight": "normal",
              "color": "#7F8C8D"
            }
          },
          
          "semantic": {
            "role": "heading",
            "level": 2,
            "content_type": "subtitle",
            "html_tag_suggestion": "p class='subtitle'"
          },
          
          "design": {
            "intent": "subtitle",
            "visual_weight": "secondary",
            "attention_score": 0.65
          },
          
          "content": {
            "raw_text": "CDP 전문가 양성 프로그램",
            "text_runs": [
              {
                "text": "CDP 전문가 양성 프로그램",
                "style_override": null
              }
            ]
          }
        }
      ],
      
      "groups": [
        {
          "id": "group_1_1",
          "type": "vertical_stack",
          "members": ["elem_1_1", "elem_1_2"],
          "layout": {
            "direction": "vertical",
            "spacing": 200000,
            "alignment": "center"
          },
          "html_structure_suggestion": {
            "container": "header",
            "children": ["h1", "p.subtitle"],
            "layout_method": "flex-column"
          }
        }
      ],
      
      "layout_analysis": {
        "pattern": "hero_centered",
        "regions": {
          "hero": {
            "bounds": {"top": 0, "height": "50%"},
            "elements": ["group_1_1"]
          }
        },
        "grid": {
          "detected": false
        }
      }
    }
  ]
}
````

---

## 🎯 프롬프트 최적화 팁

### 1. Gemini Flash 3.0 특성 활용

- **긴 컨텍스트 처리 능력**: 전체 PPT를 한 번에 전달 가능
- **구조화된 출력**: JSON 스키마를 명확히 제시
- **멀티모달 이해**: 이미지도 함께 분석 가능 (향후 확장)

### 2. 프롬프트 구조

```markdown
1. System Instruction: 역할 정의 + 핵심 원칙
2. User Prompt: 
   - Task 명확화
   - JSON 스키마 제시
   - Step-by-step 지시
   - 예시 제공
   - 체크리스트
```

### 3. 출력 품질 향상

- **Few-shot Example**: 완전한 JSON 예시 1개 제공
- **Chain-of-Thought**: "먼저 물리적 속성, 그 다음 의미 추론" 순서 강조
- **Validation**: "JSON이 valid한지 확인하세요" 명시

---

## 🚀 실행 플랜

### Phase 1: 기본 파싱 테스트

```bash
# 1. python-pptx 설치
pip install python-pptx

# 2. 기본 파서 실행
python ppt_parser.py

# 3. JSON 검증
python -m json.tool parsed_output.json
```

### Phase 2: Gemini API 통합

```python
import google.generativeai as genai

# API 설정
genai.configure(api_key="YOUR_API_KEY")
model = genai.GenerativeModel("gemini-2.0-flash-exp")

# JSON을 컨텍스트로 전달
with open("parsed_output.json") as f:
    parsed_data = f.read()

response = model.generate_content([
    "이 JSON은 PPT 파싱 결과입니다.",
    parsed_data,
    "이를 HTML로 변환하되, semantic 정보를 활용하세요."
])

print(response.text)
```

### Phase 3: HTML 생성 (다음 단계)

- Gemini에게 JSON + HTML 변환 프롬프트 전달
- 시맨틱 HTML5 생성
- CSS로 레이아웃 재현
- 반응형 디자인 적용

---

## ✅ 체크리스트

파싱 에이전트 설계 완료 확인:

- [ ] JSON 스키마 정의 완료
- [ ] 3-Layer 분석 방법론 이해
- [ ] python-pptx 추출 코드 작성
- [ ] Semantic 추론 로직 구현
- [ ] Group 탐지 알고리즘 구현
- [ ] Gemini 프롬프트 작성
- [ ] 출력 예시 확인

---

이제 실제 PPT 파일로 테스트해볼까요? 🎨