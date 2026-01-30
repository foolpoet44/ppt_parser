import json
import re
from datetime import datetime
from pptx import Presentation
from pptx.util import Pt, Emu
from pptx.enum.shapes import MSO_SHAPE_TYPE
import os

class PPTSemanticParser:
    def __init__(self, ppt_path):
        self.ppt_path = ppt_path
        self.prs = Presentation(ppt_path)
        self.slide_width = self.prs.slide_width
        self.slide_height = self.prs.slide_height
        
    def parse(self):
        """Main parsing function"""
        result = {
            "metadata": self._extract_metadata(),
            "slides": []
        }
        
        for idx, slide in enumerate(self.prs.slides):
            slide_data = self._parse_slide(slide, idx + 1)
            result["slides"].append(slide_data)
        
        return result
    
    def _extract_metadata(self):
        """Extract presentation metadata"""
        theme = self._extract_theme()
        
        return {
            "source_file": os.path.basename(self.ppt_path),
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
        """Extract theme colors and fonts"""
        # Default theme
        theme_info = {
            "colors": {
                "primary": "#4472C4",
                "accent1": "#ED7D31",
                "background": "#FFFFFF"
            },
            "fonts": {
                "heading": {"latin": "Calibri", "east_asian": "맑은 고딕"},
                "body": {"latin": "Calibri", "east_asian": "맑은 고딕"}
            }
        }
        
        # In a real implementation, we would parse the theme XML here.
        # For now, we use defaults as per the template.
        return theme_info
    
    def _parse_slide(self, slide, slide_number):
        """Parse individual slide"""
        elements = []
        
        for shape in slide.shapes:
            element_data = self._parse_element(shape)
            if element_data:
                elements.append(element_data)
        
        # Group detection
        groups = self._detect_groups(elements)
        
        # Layout analysis
        layout_analysis = self._analyze_layout(elements, groups)
        
        return {
            "slide_number": slide_number,
            "layout_name": slide.slide_layout.name,
            "elements": elements,
            "groups": groups,
            "layout_analysis": layout_analysis
        }
    
    def _get_shape_type(self, shape):
        if shape.shape_type == MSO_SHAPE_TYPE.TEXT_BOX:
            return "text_box"
        elif shape.shape_type == MSO_SHAPE_TYPE.PICTURE:
            return "picture"
        elif shape.shape_type == MSO_SHAPE_TYPE.AUTO_SHAPE:
            return "auto_shape"
        elif shape.shape_type == MSO_SHAPE_TYPE.GROUP:
            return "group"
        elif shape.shape_type == MSO_SHAPE_TYPE.TABLE:
            return "table"
        return "other"

    def _parse_element(self, shape):
        """Parse individual element (3 Layer)"""
        # Skip shapes with no real content or dimensions
        if shape.width == 0 and shape.height == 0:
            return None
            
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
        """Extract position/size"""
        abs_pos = {
            "left": shape.left,
            "top": shape.top,
            "width": shape.width,
            "height": shape.height,
            "unit": "emu"
        }
        
        # Relative position calculation
        rel_x = (shape.left / self.slide_width) * 100 if self.slide_width else 0
        rel_y = (shape.top / self.slide_height) * 100 if self.slide_height else 0
        
        # Infer alignment
        h_align = "center" if 40 < rel_x < 60 else ("left" if rel_x <= 40 else "right")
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
        """Extract style"""
        style = {
            "font": None,
            "fill": None,
            "border": None,
            "effects": {
                "shadow": False,
                "reflection": False,
                "glow": False
            }
        }
        
        # Text frame info
        if hasattr(shape, "text_frame") and shape.text_frame:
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
                        "underline": font.underline or False,
                        "color": self._get_color(font.color)
                    }
        
        # Fill
        if hasattr(shape, "fill"):
            style["fill"] = self._extract_fill(shape.fill)
        
        return style
    
    def _extract_fill(self, fill):
        try:
            if fill.type == 1: # Solid
                return {
                    "type": "solid",
                    "color": self._get_color(fill.fore_color),
                    "transparency": getattr(fill, 'transparency', 0)
                }
            elif fill.type == 0: # None
                return {"type": "none", "color": None}
        except:
            pass
        return {"type": "unknown"}

    def _get_color(self, color_obj):
        """Convert color object to hex"""
        try:
            if color_obj.type == 1:  # RGB
                rgb = color_obj.rgb
                return f"#{rgb[0]:02x}{rgb[1]:02x}{rgb[2]:02x}".upper()
            elif color_obj.type == 2: # Theme
                # In a full implementation, we'd map theme color IDs to hex
                return "THEME_COLOR"
        except:
            pass
        return None
    
    def _extract_content(self, shape):
        """Extract content"""
        content = {
            "raw_text": "",
            "text_runs": [],
            "has_hyperlink": False,
            "language": "ko" # Default
        }
        
        if hasattr(shape, "text"):
            content["raw_text"] = shape.text
            
            # Extract styles per run
            if hasattr(shape, "text_frame"):
                for para in shape.text_frame.paragraphs:
                    for run in para.runs:
                        run_style = None
                        if run.font.bold or run.font.color.type != 0:
                            run_style = {
                                "weight": "bold" if run.font.bold else "normal",
                                "color": self._get_color(run.font.color)
                            }
                        
                        content["text_runs"].append({
                            "text": run.text,
                            "style_override": run_style
                        })
                        if run.hyperlink.address:
                            content["has_hyperlink"] = True
        
        return content
    
    def _infer_semantic_role(self, shape, geometry, style):
        """Infer semantic role"""
        role = "text"
        level = None
        content_type = "body"
        
        # Size-based judgment
        width_ratio = geometry["absolute"]["width"] / self.slide_width if self.slide_width else 0
        
        if style.get("font"):
            font_size = style["font"]["size"]
            
            if width_ratio > 0.6 and font_size >= 40:
                role = "heading"
                level = 1
                content_type = "title"
            elif font_size >= 32:
                role = "heading"
                level = 2
                content_type = "subtitle"
            elif font_size >= 24:
                role = "heading"
                level = 3
                content_type = "section_header"
        
        # Text content based judgment
        text = ""
        if hasattr(shape, "text"):
            text = shape.text
            if len(text) < 50:
                if role == "text":
                    content_type = "label"
            elif len(text) > 200:
                content_type = "paragraph"

        # HTML tag recommendation
        html_tag = f"h{level}" if role == "heading" else "p"
        if content_type == "label":
            html_tag = "span"
        
        return {
            "role": role,
            "level": level,
            "content_type": content_type,
            "html_tag_suggestion": html_tag
        }
    
    def _infer_design_intent(self, shape, geometry, semantic):
        """Infer design intent"""
        intent = "neutral"
        
        # Position-based
        v_align = geometry["relative"]["v_align"]
        h_align = geometry["relative"]["h_align"]
        
        if v_align == "top" and h_align == "center" and semantic["role"] == "heading":
            intent = "hero_title"
        elif v_align == "bottom":
            intent = "metadata"
        
        # Attention score
        attention_score = self._calculate_attention_score(shape, geometry, semantic)
        
        return {
            "intent": intent,
            "visual_weight": "primary" if attention_score > 0.8 else ("secondary" if attention_score > 0.5 else "tertiary"),
            "attention_score": attention_score
        }
    
    def _calculate_attention_score(self, shape, geometry, semantic):
        """Calculate visual attention score"""
        score = 0.0
        
        # Size (30%)
        size_ratio = (geometry["absolute"]["width"] * geometry["absolute"]["height"]) / \
                     (self.slide_width * self.slide_height) if (self.slide_width and self.slide_height) else 0
        score += min(size_ratio * 3, 0.3)
        
        # Position (20%)
        if geometry["relative"]["v_align"] == "center":
            score += 0.2
        elif geometry["relative"]["v_align"] == "top":
            score += 0.15
        
        # Semantic Role (50%)
        if semantic["role"] == "heading":
            score += 0.3 if semantic["level"] == 1 else 0.2
        
        return round(min(score, 1.0), 2)
    
    def _detect_groups(self, elements):
        """Detect groups"""
        groups = []
        
        # Vertical alignment detection
        vertical_groups = self._detect_vertical_alignment(elements)
        groups.extend(vertical_groups)
        
        # Figure + Caption detection
        figure_captions = self._detect_figure_caption(elements)
        groups.extend(figure_captions)
        
        return groups
    
    def _detect_vertical_alignment(self, elements):
        """Detect vertical alignment pattern"""
        groups = []
        # tolerance in EMU
        tolerance = self.slide_width * 0.02
        
        sorted_elements = sorted(elements, key=lambda x: x["geometry"]["absolute"]["top"])
        
        active_groups = []
        
        for elem in sorted_elements:
            matched = False
            for group in active_groups:
                last_elem = group[-1]
                # Check horizontal alignment
                if abs(elem["geometry"]["absolute"]["left"] - last_elem["geometry"]["absolute"]["left"]) < tolerance:
                    # Check vertical proximity
                    if elem["geometry"]["absolute"]["top"] - (last_elem["geometry"]["absolute"]["top"] + last_elem["geometry"]["absolute"]["height"]) < self.slide_height * 0.1:
                        group.append(elem)
                        matched = True
                        break
            if not matched:
                active_groups.append([elem])
        
        for i, group in enumerate(active_groups):
            if len(group) > 1:
                groups.append({
                    "id": f"group_v_{i}",
                    "type": "vertical_stack",
                    "members": [e["id"] for e in group],
                    "layout": {
                        "direction": "vertical",
                        "spacing": group[1]["geometry"]["absolute"]["top"] - (group[0]["geometry"]["absolute"]["top"] + group[0]["geometry"]["absolute"]["height"]),
                        "alignment": group[0]["geometry"]["relative"]["h_align"]
                    },
                    "html_structure_suggestion": {
                        "container": "div",
                        "layout_method": "flex-column"
                    }
                })
        
        return groups

    def _detect_figure_caption(self, elements):
        """Detect image + caption pairs"""
        groups = []
        pictures = [e for e in elements if e["type"] == "picture"]
        text_boxes = [e for e in elements if e["type"] == "text_box"]
        
        for i, pic in enumerate(pictures):
            pic_bottom = pic["geometry"]["absolute"]["top"] + pic["geometry"]["absolute"]["height"]
            for j, txt in enumerate(text_boxes):
                # Is text below picture?
                dist = txt["geometry"]["absolute"]["top"] - pic_bottom
                if 0 < dist < self.slide_height * 0.05:
                    # Is it horizontally aligned?
                    pic_center = pic["geometry"]["absolute"]["left"] + pic["geometry"]["absolute"]["width"] / 2
                    txt_center = txt["geometry"]["absolute"]["left"] + txt["geometry"]["absolute"]["width"] / 2
                    if abs(pic_center - txt_center) < self.slide_width * 0.1:
                        groups.append({
                            "id": f"group_fig_{i}_{j}",
                            "type": "figure_with_caption",
                            "members": [pic["id"], txt["id"]],
                            "roles": {
                                pic["id"]: "image",
                                txt["id"]: "caption"
                            },
                            "html_structure_suggestion": {
                                "container": "figure",
                                "children": ["img", "figcaption"]
                            }
                        })
        return groups

    def _analyze_layout(self, elements, groups):
        """Analyze overall layout"""
        # Hero area detection
        hero_elements = [e for e in elements if e["geometry"]["relative"]["v_align"] == "top" and e["semantic"]["role"] == "heading"]
        
        pattern = "standard"
        if hero_elements:
            pattern = "hero_centered"
        
        # Check for columns
        x_positions = sorted(list(set([round(e["geometry"]["relative"]["offset_percent"]["x"] / 10) * 10 for e in elements])))
        if len(x_positions) >= 2:
            if len(x_positions) == 2:
                pattern = "two_column"
            elif len(x_positions) == 3:
                pattern = "three_column"

        return {
            "pattern": pattern,
            "grid": {
                "detected": len(x_positions) > 1,
                "columns": len(x_positions)
            }
        }

if __name__ == "__main__":
    import sys
    if len(sys.argv) < 2:
        print("Usage: python ppt_parser.py <path_to_pptx>")
        sys.exit(1)
        
    ppt_path = sys.argv[1]
    if not os.path.exists(ppt_path):
        print(f"File not found: {ppt_path}")
        sys.exit(1)
        
    parser = PPTSemanticParser(ppt_path)
    result = parser.parse()
    
    output_path = "parsed_output.json"
    with open(output_path, "w", encoding="utf-8") as f:
        json.dump(result, f, ensure_ascii=False, indent=2)
    
    print(f"Successfully parsed {ppt_path} and saved to {output_path}")
