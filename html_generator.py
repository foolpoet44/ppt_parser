import json
import os
import google.generativeai as genai
from typing import Dict, Any

class HTMLGenerator:
    def __init__(self, api_key: str = None):
        self.api_key = api_key or os.getenv("GEMINI_API_KEY")
        if not self.api_key:
            raise ValueError("GEMINI_API_KEY is not set. Please provide it or set the environment variable.")
        
        genai.configure(api_key=self.api_key)
        self.model = genai.GenerativeModel("gemini-2.0-flash-exp")

    def generate_html(self, parsed_json: Dict[str, Any]) -> str:
        """
        Generates HTML from the parsed PPT JSON using Gemini.
        """
        
        system_instruction = """
You are an expert Frontend Developer and UI/UX Designer specialized in converting structured PPT analysis data into semantic, responsive HTML5/CSS3.

Your Goal:
Convert the provided PPT JSON data into a single-file HTML document (with embedded CSS) that visually reproduces the slide's layout and design while collecting the semantic structure.

Key Requirements:
1. **Semantic HTML**: Use <header>, <main>, <section>, <article>, <h1>-<h6>, <p>, <ul>, <figure> appropriately based on the 'semantic' layer of the JSON.
2. **Visual Fidelity**: Use the 'geometry' (absolute/relative positions) and 'style' (fonts, colors) data to recreate the look. 
   - Use CSS Grid or Flexbox for layout patterns identified in 'layout_analysis'.
   - Fallback to absolute positioning if the layout is complex or unstructured.
   - Use the 'theme' colors and fonts.
3. **Responsiveness**: The output should look good on desktop (1920x1080 default) but handle resizing gracefully if possible.
4. **Korean Support**: Ensure fonts (Malgun Gothic, Noto Sans KR) are properly handled.
5. **No External Images**: If there are images (placeholders), use colored generic <div> blocks or placeholders with labels.

Input Format:
A JSON object representing the parsed PowerPoint slides, including metadata, physical properties, semantic roles, and layout analysis.

Output Format:
Return ONLY the raw HTML code (starting with <!DOCTYPE html>). Do not wrap in markdown code blocks.
"""

        user_prompt = f"""
# Task: Convert PPT JSON to HTML

Here is the parsed data from a PowerPoint file. Please generate the HTML representation for **Slide {parsed_json.get('slides', [{}])[0].get('slide_number', 1)}** (and subsequent slides if reasonable, or focus on the first one for high fidelity).

## Parsed JSON Data
```json
{json.dumps(parsed_json, ensure_ascii=False, indent=2)}
```

## Instructions
1. Analyze the 'theme' section to set up CSS variables (root colors, fonts).
2. Create a global container aspect-ratio 16/9.
3. For each element, use its 'id' as a class or data-attribute for easier debugging.
4. Apply styles based on the 'style' object (font size, color, bg).
5. If 'layout_analysis' detects a pattern (e.g., 'hero_centered', 'two_column'), try to implement that using semantic CSS grid/flex.
6. If no clear pattern, use the 'geometry.relative' percentages for positioning.

Generate the complete HTML file now.
"""

        try:
            response = self.model.generate_content([system_instruction, user_prompt])
            return response.text
        except Exception as e:
            return f"Error generating HTML: {str(e)}"

if __name__ == "__main__":
    # Test stub
    if os.path.exists("parsed_output.json"):
        with open("parsed_output.json", "r", encoding="utf-8") as f:
            data = json.load(f)
        
        # Careful: This requires an API key in env vars
        try:
            generator = HTMLGenerator()
            html = generator.generate_html(data)
            with open("output_slide.html", "w", encoding="utf-8") as f:
                f.write(html)
            print("HTML generated: output_slide.html")
        except Exception as e:
            print(f"Skipping generation: {e}")
    else:
        print("No parsed_output.json found for testing.")
