from pptx import Presentation
from pptx.util import Inches, Pt
from pptx.dml.color import RGBColor
from pptx.enum.text import PP_ALIGN

def create_dummy_pptx(filename="test_presentation.pptx"):
    prs = Presentation()

    # Slide 1: Title Slide
    title_slide_layout = prs.slide_layouts[0]
    slide = prs.slides.add_slide(title_slide_layout)
    title = slide.shapes.title
    subtitle = slide.placeholders[1]

    title.text = "제조 AX 아카데미"
    subtitle.text = "CDP 전문가 양성 프로그램\n2026.01.30"

    # Style Title
    title.text_frame.paragraphs[0].font.name = "맑은 고딕"
    title.text_frame.paragraphs[0].font.size = Pt(44)
    title.text_frame.paragraphs[0].font.bold = True
    title.text_frame.paragraphs[0].font.color.rgb = RGBColor(0x44, 0x72, 0xC4) # Blue

    # Slide 2: Content
    bullet_slide_layout = prs.slide_layouts[1]
    slide2 = prs.slides.add_slide(bullet_slide_layout)
    shapes = slide2.shapes
    
    title_shape = shapes.title
    title_shape.text = "프로그램 개요"
    title_shape.text_frame.paragraphs[0].font.name = "맑은 고딕"

    body_shape = shapes.placeholders[1]
    tf = body_shape.text_frame
    tf.text = "1. 교육 목표"
    
    p = tf.add_paragraph()
    p.text = "  - 현장 데이터 분석 능력 강화"
    p.level = 1
    
    p = tf.add_paragraph()
    p.text = "  - AI 모델 설계 및 활용"
    p.level = 1

    p = tf.add_paragraph()
    p.text = "2. 주요 일정"
    
    p = tf.add_paragraph()
    p.text = "  - 1차: 2월 15일"
    p.level = 1

    prs.save(filename)
    print(f"Created {filename}")

if __name__ == "__main__":
    create_dummy_pptx()
