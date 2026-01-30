import sys
import os
import json
from ppt_parser import PPTSemanticParser
from html_generator import HTMLGenerator
from create_dummy_ppt import create_dummy_pptx

def main():
    # 1. Setup Input
    target_file = "test_presentation.pptx"
    
    if len(sys.argv) > 1:
        target_file = sys.argv[1]
    
    if not os.path.exists(target_file):
        print(f"File {target_file} not found. Creating a dummy file...")
        create_dummy_pptx(target_file)
        
    print(f"Starting Agent for: {target_file}")
    
    # 2. Parse PPT (Agent Step 1)
    print("Step 1: Parsing PowerPoint...")
    parser = PPTSemanticParser(target_file)
    parsed_data = parser.parse()
    
    json_path = f"{target_file}_parsed.json"
    with open(json_path, "w", encoding="utf-8") as f:
        json.dump(parsed_data, f, ensure_ascii=False, indent=2)
    print(f"Parsed data saved to {json_path}")
    
    # 3. Generate HTML (Agent Step 2)
    print("Step 2: Generating HTML with Gemini...")
    api_key = os.getenv("GEMINI_API_KEY")
    
    if not api_key:
        print("WARNING: GEMINI_API_KEY not found. Skipping HTML generation user step.")
        print("Please set GEMINI_API_KEY environment variable to enable this feature.")
        return

    try:
        generator = HTMLGenerator(api_key)
        html_content = generator.generate_html(parsed_data)
        
        # Clean up code blocks if Gemini included them
        html_content = html_content.replace("```html", "").replace("```", "")
        
        html_path = f"{target_file}.html"
        with open(html_path, "w", encoding="utf-8") as f:
            f.write(html_content)
        print(f"HTML output saved to {html_path}")
        print("Success! Agent task completed.")
        
    except Exception as e:
        print(f"Failed to generate HTML: {e}")

if __name__ == "__main__":
    main()
